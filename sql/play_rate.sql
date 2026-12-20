-- How often a card is played per deck that holds it.
SELECT d.bot, d.card, 1.0 * COALESCE(p.n, 0) / COUNT(*) AS plays_per_deck
FROM deck_cards d
LEFT JOIN (SELECT bot, card, COUNT(*) AS n FROM plays GROUP BY bot, card) p ON p.bot = d.bot AND p.card = d.card
GROUP BY d.bot, d.card;
