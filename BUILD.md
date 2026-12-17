# Build notes

Competition: Luxury Vanilla Coffee Room Scent Recipe
(`u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557`, $2, closes
2026-12-20T00:03:00Z, entry fee: none).

## Metric and tie-break (from the fresh kit)

- Gate: `/output/entry.txt` must be UTF-8 text of 1–800 characters.
- Judge: a house AI judge compares entries pairwise (both orders, margin
  1–5), weighing, most important first: (1) a short English vanilla-coffee
  room-scent recipe from ordinary kitchen ingredients with quantities,
  steps and a scent description; (2) balanced luxury aroma, vanilla and
  coffee in harmony, nothing overwhelming; (3) clear reproducible exact
  quantities; (4) originality of ingredient choice/balance; (5) safe,
  room-only, no skin application, no flammable solvents, vivid aroma.
  Length alone does not count.
- Ranking: Bradley–Terry judge win rate; exact tie goes to more playoff
  wins between the tied entries, then the smaller text, then earlier
  receipt. So the entry stays complete but unpadded (769 bytes).
- `env_secrets: false`: the entry needs no secret and makes no model call.

## Variants tried

Four recipes were drafted and compared pairwise in both orders with a
proxy judge using the published criteria (gemini-flash-lite-latest,
temperature 0; selection only — the entry itself is deterministic):

1. Toasted simmer (cracked whole beans, vanilla pod, cocoa nibs, orange,
   cardamom) — beat the classic simmer and the spiced-cocoa simmer in both
   orders, split with the dry bowl; win share 4.6/6 = 0.767.
2. Dry scent bowl — safe and long-lived, but weaker room diffusion and a
   vanilla pod is largely wasted unheated; win share 3.7/5 = 0.740 in the
   games completed before the proxy API rate-limited (HTTP 429, stopped).
3. Classic simmer (ground coffee, vanilla extract, cloves) — obvious
   combination, extract raises a flammable-solvent question, ground
   coffee risks bitterness dominating.
4. Spiced cocoa simmer — star anise/clove/cocoa powder can overwhelm the
   vanilla-coffee balance (criterion 2).

The submitted text refines variant 1: gram + spoon quantities, a bare
simmer defined by small bubbles, an explicit balance note (cracked whole
beans keep coffee round, never dominant), and room-only safety with a
discard time. Local proxy win share 0.767 is above the 50% bar; the proxy
is not the house judge, so this is an estimate, not a guarantee.

## Validation

- `python3 main.py <path>` writes 769 chars / 769 bytes, inside the
  1–800 gate; two runs are byte-identical (deterministic).
- Python standard library only (`pathlib`, `sys`); no network, no
  environment secrets, no API key in the repository.
