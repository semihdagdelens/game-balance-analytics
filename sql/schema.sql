CREATE TABLE cards (card TEXT PRIMARY KEY, title TEXT, cost INTEGER, type TEXT);
CREATE TABLE matches (
  bot TEXT, seed INTEGER, commit_sha TEXT, rules TEXT, status TEXT,
  score_a INTEGER, score_b INTEGER, winner TEXT,           -- 'A', 'B', 'draw'; NULL if the match did not finish
  seconds REAL, overtime INTEGER, PRIMARY KEY (bot, seed));
CREATE TABLE deck_cards (bot TEXT, seed INTEGER, team TEXT, card TEXT REFERENCES cards, PRIMARY KEY (bot, seed, team, card));
CREATE TABLE plays (bot TEXT, seed INTEGER, t REAL, team TEXT, card TEXT REFERENCES cards);
CREATE TABLE goals (bot TEXT, seed INTEGER, t REAL, team TEXT, scorer TEXT, own INTEGER, super INTEGER);
CREATE INDEX plays_by_card ON plays (bot, card);
