"""Before/after chart of the final check.   python3 analysis/final_chart.py control.jsonl.gz package.jsonl.gz out.svg"""
import sys, tempfile
from pathlib import Path

from load import load
from report import card_scores, estimate, svg


def rates(path):
    with tempfile.TemporaryDirectory() as tmp:
        db = load(Path(tmp, "f.db"), [path], allow_holdout=True)
        titles = {c: (t, k) for c, t, k in db.execute("SELECT card, title, cost FROM cards")}
        return titles, {c: estimate(list(s.values())) for (b, c), s in card_scores(db).items() if b == "saving"}


titles, before = rates(sys.argv[1])
_, after = rates(sys.argv[2])
rows = [{"title": titles[c][0], "cost": titles[c][1], "before": dict(rate=before[c][0], margin=before[c][1]),
         "after": dict(rate=after[c][0], margin=after[c][1])} for c in titles]
rows.sort(key=lambda r: -r["before"]["rate"])
Path(sys.argv[3]).write_text(svg(rows, (("before", "#9aa3ad", "Eski ayar"), ("after", "#1f6fb2", "Yeni ayar")),
                                 "Kilitli maçlarda kazanma oranı (parantez: eski iksir bedeli)"), encoding="utf-8")
