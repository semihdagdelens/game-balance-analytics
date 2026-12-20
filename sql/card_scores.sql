-- One row per (card, match) where exactly one side has the card in its deck.
-- score: 1 = that side won, 0.5 = draw, 0 = it lost. Unfinished matches are left out.
SELECT d.bot, d.card, d.seed,
       CASE m.winner WHEN 'draw' THEN 0.5 WHEN d.team THEN 1.0 ELSE 0.0 END AS score
FROM deck_cards d
JOIN matches m ON m.bot = d.bot AND m.seed = d.seed AND m.status = 'finished'
WHERE NOT EXISTS (SELECT 1 FROM deck_cards o
                  WHERE o.bot = d.bot AND o.seed = d.seed AND o.card = d.card AND o.team <> d.team);
