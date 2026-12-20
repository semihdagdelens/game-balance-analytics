"""Final check on the locked matches.   python3 analysis/holdout.py <bot> control.jsonl.gz package.jsonl.gz
Prints the spread between cards for both settings and a bootstrap interval for its change (see PROTOCOL.md)."""
import random, sys, tempfile
from math import sqrt
from pathlib import Path

from load import load
from report import Z95, card_scores, health, true_spread, estimate

REPS = 1000


def per_seed(path, bot):
    with tempfile.TemporaryDirectory() as tmp:
        db = load(Path(tmp, "h.db"), [path], allow_holdout=True)
        scores = {c: s for (b, c), s in card_scores(db).items() if b == bot}
        return scores, health(db, bot), sorted({k for s in scores.values() for k in s})


def spread(scores, weight):
    """True spread (as in report.py) with each match counted weight[seed] times."""
    rates = []
    for s in scores.values():
        n = sum(weight[k] for k in s)
        m = sum(weight[k] * v for k, v in s.items()) / n
        var = sum(weight[k] * (v - m) ** 2 for k, v in s.items()) / (n - 1)
        rates.append((m, Z95 * sqrt(var / n)))
    return true_spread(rates), min(r for r, _ in rates), max(r for r, _ in rates)


def main(bot, control, package):
    a, ha, seeds = per_seed(control, bot)
    b, hb, seeds_b = per_seed(package, bot)
    if seeds != seeds_b:
        raise SystemExit("the two files are not the same matches")
    ones = dict.fromkeys(seeds, 1)
    sa, sb = spread(a, ones), spread(b, ones)
    # resample matches, the same ones for both settings, since they share seeds and decks
    rng, diffs = random.Random(0), []
    for _ in range(REPS):
        w = dict.fromkeys(seeds, 0)
        for k in rng.choices(seeds, k=len(seeds)):
            w[k] += 1
        diffs.append(spread(b, w)[0] - spread(a, w)[0])
    diffs.sort()
    lo, hi = diffs[int(0.025 * REPS)], diffs[int(0.975 * REPS) - 1]
    print(f"| {bot} | kontrol | paket |\n|---|--:|--:|")
    print(f"| Kartlar arası fark (şans payı çıkarılmış std. sapma, puan) | {100 * sa[0]:.1f} | {100 * sb[0]:.1f} |")
    print(f"| En zayıf – en güçlü | %{100 * sa[1]:.1f} – {100 * sa[2]:.1f} | %{100 * sb[1]:.1f} – {100 * sb[2]:.1f} |")
    for k in ha:
        print(f"| {k} | {ha[k]} | {hb[k]} |")
    print(f"\nDeğişim: {100 * (sb[0] - sa[0]):+.1f} puan, %95 bootstrap aralığı [{100 * lo:+.1f}, {100 * hi:+.1f}] ({REPS} tekrar)")


if __name__ == "__main__":
    main(*sys.argv[1:4])
