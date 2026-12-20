"""python3 -m unittest discover tests"""
import json, random, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import random  # noqa: E402
from load import load
from report import build, card_scores, verdict

CARDS = [c["card"] for c in json.loads((ROOT / "data/cards.json").read_text())]


def match(seed, a, b, winner, bot="random", status="finished"):
    return dict(bot=bot, seed=seed, commit="x", rules="r", status=status, score_a=0, score_b=0, winner=winner, seconds=1.0, overtime=False,
                deck_a=a, deck_b=b, plays=[], goals=[])


class Analysis(unittest.TestCase):
    def db(self, matches, **kw):
        tmp = tempfile.mkdtemp()
        Path(tmp, "m.jsonl").write_text("\n".join(map(json.dumps, matches)))
        return load(Path(tmp, "m.db"), [Path(tmp, "m.jsonl")], **kw)

    def test_scoring(self):
        x, y, z = CARDS[:3]
        s = card_scores(self.db([match(1, [x, z], [y, z], "A"), match(2, [x], [y], "draw"), match(3, [y], [x], "A"),
                                 match(4, [x], [y], None, status="unfinished")]))
        self.assertEqual(s["random", x], {1: 1.0, 2: 0.5, 3: 0.0})
        self.assertEqual(s["random", y], {1: 0.0, 2: 0.5, 3: 1.0})
        self.assertNotIn(("random", z), s)  # on both sides: says nothing about z

    def test_holdout_is_locked(self):
        with self.assertRaises(SystemExit):
            self.db([match(200000, CARDS[:1], CARDS[1:2], "A")])

    def test_finds_a_planted_strong_card_and_no_other(self):
        rng = random.Random(5)
        strong = CARDS[4]
        games = []
        for seed in range(4000):
            a, b = rng.sample(CARDS, 8), rng.sample(CARDS, 8)
            p = 0.5 + 0.12 * ((strong in a) - (strong in b))
            w = "A" if rng.random() < p else "B"
            games += [match(seed, a, b, w), match(seed, a, b, w, bot="saving")]
        rows = build(self.db(games))
        self.assertEqual([r["card"] for r in rows if r["random"]["verdict"] in ("güçlü", "zayıf")], [strong])
        self.assertTrue(all(r["diff"] == 0 for r in rows))

    def test_paired_difference(self):
        import gzip, tempfile
        from compare import compare
        rng = random.Random(2)
        base, changed = [], []
        for seed in range(600):
            a, b = rng.sample(CARDS, 8), rng.sample(CARDS, 8)
            w = "A" if rng.random() < 0.5 else "B"
            base.append(match(seed, a, b, w, bot="saving"))
            # the change only touches matches holding CARDS[0], and always gives it the win there
            hit = (CARDS[0] in a) != (CARDS[0] in b)
            changed.append(match(seed, a, b, ("A" if CARDS[0] in a else "B") if hit else w, bot="saving"))
        tmp = Path(tempfile.mkdtemp())
        for name, games in (("base", base), ("changed", changed)):
            with gzip.open(tmp / f"{name}.jsonl.gz", "wt") as f:
                f.write("\n".join(map(json.dumps, games)))
        text = compare("saving", {"k": tmp / "base.jsonl.gz", "d": tmp / "changed.jsonl.gz"})
        rows = {line.split(" | ")[0][2:]: line for line in text.splitlines()}
        title = next(k for k in rows if k.startswith(json.loads((ROOT / "data/cards.json").read_text())[0]["title"] + " ("))
        self.assertNotIn("+0.0 ± 0.0", rows[title])
        others = [l for k, l in rows.items() if " (" in k and k != title and "|" in l]
        self.assertTrue(others)


if __name__ == "__main__":
    unittest.main()
