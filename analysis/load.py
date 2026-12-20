"""Match records (JSON lines, optionally gzipped) -> SQLite.   python3 analysis/load.py out.db data/*.jsonl.gz"""
import gzip, json, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOLDOUT = range(200000, 210000)  # opened once, for the final check after tuning (see PROTOCOL.md)


def load(db_path, files, allow_holdout=False):
    Path(db_path).unlink(missing_ok=True)
    db = sqlite3.connect(db_path)
    db.executescript((ROOT / "sql/schema.sql").read_text())
    cards = json.loads((ROOT / "data/cards.json").read_text())
    db.executemany("INSERT INTO cards VALUES (:card, :title, :cost, :type)", cards)
    for path in files:
        opener = gzip.open if str(path).endswith(".gz") else open
        with opener(path, "rt", encoding="utf-8") as lines:
            for line in lines:
                m = json.loads(line)
                key = (m["bot"], m["seed"])
                if m["seed"] in HOLDOUT and not allow_holdout:
                    raise SystemExit(f"{path}: seed {m['seed']} is reserved for the final check")
                db.execute("INSERT INTO matches VALUES (?,?,?,?,?,?,?,?,?,?)", key + (m["commit"], m["rules"], m["status"],
                           m["score_a"], m["score_b"], m["winner"], m["seconds"], m["overtime"]))
                db.executemany("INSERT INTO deck_cards VALUES (?,?,?,?)",
                               [key + (t, c) for t, deck in (("A", m["deck_a"]), ("B", m["deck_b"])) for c in deck])
                db.executemany("INSERT INTO plays VALUES (?,?,?,?,?)", [key + (p["t"], p["team"], p["card"]) for p in m["plays"]])
                db.executemany("INSERT INTO goals VALUES (?,?,?,?,?,?,?)",
                               [key + (g["t"], g["team"], g["scorer"], g["own"], g["super"]) for g in m["goals"]])
    db.commit()
    if db.execute("SELECT COUNT(DISTINCT rules) FROM matches").fetchone()[0] > 1:
        raise SystemExit("files come from different card settings; compare them as separate databases")
    return db


if __name__ == "__main__":
    load(sys.argv[1], sys.argv[2:])
