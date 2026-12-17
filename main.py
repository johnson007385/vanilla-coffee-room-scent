"""Luxury vanilla-coffee room scent recipe entry.

Deterministic, standard library only, no network and no model call:
writes the recipe text to /output/entry.txt (or a path given as argv[1],
used for local validation).
"""
import pathlib
import sys

ENTRY = """Velvet Vanilla-Coffee Simmer
Ingredients: 500 ml water; 18 g (2 tbsp) whole coffee beans, lightly cracked; 1 vanilla pod, split and scraped; 1 tsp cocoa nibs; 1 tsp demerara sugar; 2 strips orange peel, no pith; 2 green cardamom pods, cracked; 1 small cinnamon stick; pinch of salt.
Method: Toast beans, cocoa and cardamom in a dry pan 60 seconds, until fragrant. Add water and the rest; bring to a bare simmer (small bubbles, never a rolling boil), then hold on lowest heat 45 minutes, topping up with hot water. Cracked whole beans keep coffee round, never bitter or dominant.
Scent: creamy vanilla first, then warm espresso, dark cocoa and bright orange over soft spice. Room scent only: do not drink or apply to skin; never leave unattended; discard after 4 hours.
"""


def main() -> None:
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
