"""Card settings side by side.   python3 analysis/compare.py <bot> control=data/a.jsonl.gz small=data/b.jsonl.gz ...
The first one is the control. Prints Markdown.
Decks and seeds are the same in every file, so each match is paired with its own control match: a match the change
does not touch plays out the same and adds 0, which makes the paired difference far more precise than two rates."""
import sys, tempfile
from pathlib import Path

from load import load
from report import card_scores, estimate, health, pct, true_spread


def compare(bot, files, allow_holdout=False):
    names, rates, sick, rules, seeds = list(files), {}, {}, {}, {}
    with tempfile.TemporaryDirectory() as tmp:
        for name, path in files.items():
            db = load(Path(tmp, name + ".db"), [path], allow_holdout)
            titles = {c: f"{t} ({k})" for c, t, k in db.execute("SELECT card, title, cost FROM cards")}
            seeds[name] = {c: s for (b, c), s in card_scores(db).items() if b == bot}
            rates[name] = {c: estimate(list(s.values())) for c, s in seeds[name].items()}
            sick[name] = health(db, bot)
            rules[name] = db.execute("SELECT MIN(rules) FROM matches").fetchone()[0]
            db.close()
    def paired(name, card):
        base, other = seeds[names[0]][card], seeds[name][card]
        if base.keys() != other.keys():
            raise SystemExit(f"{name}: not the same matches as {names[0]}")
        return estimate([other[k] - base[k] for k in base])
    table = lambda head: ["| " + head + " | " + " | ".join(names) + " |", "|---|" + "--:|" * len(names)]
    out = [f"- **{n}:** `{rules[n]}`" for n in names] + [""] + table("Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan)")
    for c in sorted(titles, key=lambda c: -rates[names[0]][c][0]):
        out.append(f"| {titles[c]} | {pct(rates[names[0]][c][0])} ± {pct(rates[names[0]][c][1])} | "
                   + " | ".join("{:+.1f} ± {}".format(100 * d, pct(m)) for d, m in (paired(n, c) for n in names[1:])) + " |")
    out += ["| **En zayıf – en güçlü (ham oran)** | " + " | ".join(f"{pct(min(rates[n].values())[0])} – {pct(max(rates[n].values())[0])}" for n in names) + " |",
            "| **Şans payı çıkarılmış std. sapma** | " + " | ".join(pct(true_spread(list(rates[n].values()))) for n in names) + " |", ""] + table("Maçın sağlığı")
    out += [f"| {k} | " + " | ".join(sick[n][k] for n in names) + " |" for k in sick[names[0]]]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    args = [a for a in sys.argv[2:] if a != "--holdout"]  # --holdout: only for the final check (PROTOCOL.md)
    print(compare(sys.argv[1], dict(a.split("=", 1) for a in args), "--holdout" in sys.argv))
