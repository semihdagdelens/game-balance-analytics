"""Card balance report from the SQLite file.   python3 analysis/report.py matches.db report/"""
import sqlite3, sys
from collections import defaultdict
from math import sqrt
from pathlib import Path
from statistics import NormalDist, mean, variance

ROOT = Path(__file__).resolve().parent.parent
Z95 = NormalDist().inv_cdf(0.975)
BOTS = ("random", "saving")


def estimate(values):
    """Mean and its 95 % margin. The sample variance also covers draws counted as 0.5."""
    return mean(values), Z95 * sqrt(variance(values) / len(values))


def card_scores(db):
    scores = defaultdict(dict)  # (bot, card) -> seed -> score
    for bot, card, seed, score in db.execute((ROOT / "sql/card_scores.sql").read_text()):
        scores[bot, card][seed] = score
    return scores


def true_spread(rates):
    """Standard deviation between cards once the part explained by chance is taken out."""
    noise = mean((margin / Z95) ** 2 for _, margin in rates)
    return sqrt(max(0.0, variance([r for r, _ in rates]) - noise))


def verdict(rate, margin, strict):
    """strict: the margin widened for looking at all cards at once (Bonferroni)."""
    if abs(rate - 0.5) > margin * strict / Z95:
        return "güçlü" if rate > 0.5 else "zayıf"
    return "belirsiz" if abs(rate - 0.5) > margin else "–"


def build(db):
    cards = {c: (t, cost) for c, t, cost in db.execute("SELECT card, title, cost FROM cards")}
    plays = {(b, c): r for b, c, r in db.execute((ROOT / "sql/play_rate.sql").read_text())}
    scores = card_scores(db)
    strict = NormalDist().inv_cdf(1 - 0.025 / len(cards))
    rows = []
    for card, (title, cost) in cards.items():
        row = {"card": card, "title": title, "cost": cost}
        for bot in BOTS:
            s = list(scores[bot, card].values())
            rate, margin = estimate(s)
            row[bot] = dict(n=len(s), rate=rate, margin=margin, plays=plays[bot, card], verdict=verdict(rate, margin, strict))
        # same seeds and decks under both bots, so the difference is measured match by match
        a, b = scores["random", card], scores["saving", card]
        row["diff"], row["diff_margin"] = estimate([b[k] - a[k] for k in a.keys() & b.keys()])
        row["diff_real"] = abs(row["diff"]) > row["diff_margin"] * strict / Z95
        rows.append(row)
    rows.sort(key=lambda r: -r["saving"]["rate"])
    return rows


def health(db, bot):
    m = db.execute("SELECT status, score_a + score_b, seconds, winner, overtime FROM matches WHERE bot = ?", (bot,)).fetchall()
    done = [r for r in m if r[0] == "finished"]
    return {"Maç": str(len(m)), "Yarım kalan / hatalı": str(len(m) - len(done)),
            "Maç başı gol": "%.2f ± %.2f" % estimate([r[1] for r in done]),
            "Süre (sn)": "%.1f ± %.1f" % estimate([r[2] for r in done]),
            "Beraberlik": "%%%.1f ± %.1f" % tuple(100 * x for x in estimate([float(r[3] == "draw") for r in done])),
            "Uzatma": "%%%.1f ± %.1f" % tuple(100 * x for x in estimate([float(r[4]) for r in done])),
            "A tarafının puanı": "%%%.1f ± %.1f" % tuple(100 * x for x in estimate([{"A": 1.0, "B": 0.0, "draw": 0.5}[r[3]] for r in done]))}


def pct(x): return f"{100 * x:.1f}"


def markdown(db, rows):
    commit, rules = db.execute("SELECT group_concat(DISTINCT commit_sha), group_concat(DISTINCT rules) FROM matches").fetchone()
    lo, hi = db.execute("SELECT MIN(seed), MAX(seed) FROM matches").fetchone()
    out = ["# Kart denge raporu", "", f"Seed {lo}–{hi}, oyun sürümü `{commit}`, kart ayarı `{rules}`.", "",
           "Kazanma oranı: kartın **sadece bir tarafın destesinde** olduğu maçlar. Galibiyet 1, beraberlik 0,5, mağlubiyet 0 puan; yarım kalan maç sayılmaz. ± %95 hata payı.",
           "**güçlü / zayıf**: 18 karta aynı anda bakıldığı hesaba katılınca da %50'den farklı. *belirsiz*: tek başına farklı görünüyor ama şans olabilir.", "",
           "![Kazanma oranları](winrates.svg)", "",
           "| Kart | İksir | Maç | Biriktiren bot % | | Mevcut bot % | | Fark (puan) | Oynanma: biriktiren / mevcut |", "|---|--:|--:|--:|---|--:|---|--:|--:|"]
    for r in rows:
        s, q = r["saving"], r["random"]
        out.append(f"| {r['title']} | {r['cost']} | {s['n']} | {pct(s['rate'])} ± {pct(s['margin'])} | {s['verdict']} | {pct(q['rate'])} ± {pct(q['margin'])} | {q['verdict']} "
                   f"| {100 * r['diff']:+.1f} ± {pct(r['diff_margin'])}{' *' if r['diff_real'] else ''} | {s['plays']:.2f} / {q['plays']:.2f} |")
    out += ["", "\\* iki bot arasındaki fark şansla açıklanamayacak kadar büyük (18 kart için düzeltilmiş).", "", "## Kartlar arası açıklık", "",
            "| | Biriktiren bot | Mevcut bot |", "|---|--:|--:|"]
    rates = {b: [(r[b]["rate"], r[b]["margin"]) for r in rows] for b in BOTS}
    out.append("| En zayıf – en güçlü | " + " | ".join(f"%{pct(min(rates[b])[0])} – %{pct(max(rates[b])[0])}" for b in ("saving", "random")) + " |")
    out.append("| Şans payı çıkarılmış standart sapma (puan) | " + " | ".join(pct(true_spread(rates[b])) for b in ("saving", "random")) + " |")
    out += ["", "## Maçın sağlığı", "", "| | Biriktiren bot | Mevcut bot |", "|---|--:|--:|"]
    a, b = health(db, "saving"), health(db, "random")
    out += [f"| {k} | {a[k]} | {b[k]} |" for k in a]
    return "\n".join(out) + "\n"


SERIES = (("saving", "#1f6fb2", "Biriktiren bot"), ("random", "#d9822b", "Mevcut bot"))


def svg(rows, series=SERIES, title="Kart kazanma oranı (%95 hata payıyla)"):
    left, width, top, step = 130, 520, 70, 26
    rates = [(r[b]["rate"], r[b]["margin"]) for r in rows for b, _, _ in series]
    lo = int(min(r - m for r, m in rates) * 20) / 20
    hi = -int(-max(r + m for r, m in rates) * 20 // 1) / 20
    x = lambda v: left + (v - lo) / (hi - lo) * width
    bottom = top + step * len(rows)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {left + width + 30} {bottom + 40}" font-family="system-ui, sans-serif" font-size="13" fill="#222">',
         '<rect width="100%" height="100%" fill="#fff"/><text x="12" y="24" font-size="16" font-weight="600">' + title + '</text>']
    for i, (_, color, label) in enumerate(series):
        o.append(f'<circle cx="{left + 6 + i * 130}" cy="44" r="5" fill="{color}"/><text x="{left + 17 + i * 130}" y="48">{label}</text>')
    v = lo
    while v <= hi + 1e-9:
        mid = abs(v - 0.5) < 1e-9
        o.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top - 6}" y2="{bottom}" stroke="{"#555" if mid else "#e2e2e2"}"/><text x="{x(v):.1f}" y="{bottom + 20}" text-anchor="middle" fill="#555">%{100 * v:.0f}</text>')
        v += 0.05
    for i, r in enumerate(rows):
        y = top + step * i + step / 2
        o.append(f'<text x="{left - 10}" y="{y + 4}" text-anchor="end">{r["title"]} ({r["cost"]})</text>')
        for (bot, color, _), dy in zip(series, (-4, 4)):
            c, m = r[bot]["rate"], r[bot]["margin"]
            o.append(f'<line x1="{x(c - m):.1f}" x2="{x(c + m):.1f}" y1="{y + dy}" y2="{y + dy}" stroke="{color}" stroke-width="2"/><circle cx="{x(c):.1f}" cy="{y + dy}" r="4" fill="{color}"/>')
    return "\n".join(o) + "\n</svg>\n"


if __name__ == "__main__":
    db = sqlite3.connect(sys.argv[1])
    folder = Path(sys.argv[2]); folder.mkdir(exist_ok=True)
    rows = build(db)
    (folder / "report.md").write_text(markdown(db, rows), encoding="utf-8")
    (folder / "winrates.svg").write_text(svg(rows), encoding="utf-8")
    print((folder / "report.md").read_text())
