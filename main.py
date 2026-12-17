"""Luxury vanilla-coffee room scent recipe entry.

Deterministic, standard library only, no network and no model call:
writes the recipe text to /output/entry.txt (or a path given as argv[1],
used for local validation).
"""
import os
import pathlib
import sys
import tempfile

MAX_ENTRY_CHARS = 800
DEFAULT_OUTPUT = pathlib.Path("/output/entry.txt")

ENTRY = """Velvet Vanilla-Coffee Simmer
Ingredients: 500 ml water; 18 g (2 tbsp) whole coffee beans, lightly cracked; 1 vanilla pod, split and scraped; 1 tsp cocoa nibs; 1 tsp demerara sugar; 2 strips orange peel, no pith; 2 green cardamom pods, cracked; 1 small cinnamon stick; pinch of salt.
Method: Toast beans, cocoa and cardamom in a dry pan 60 seconds, until fragrant. Add water and the rest; bring to a bare simmer (small bubbles, never a rolling boil), then hold on lowest heat 45 minutes, topping up with hot water. Cracked whole beans keep coffee round, never bitter or dominant.
Scent: creamy vanilla first, then warm espresso, dark cocoa and bright orange over soft spice. Room scent only: do not drink or apply to skin; never leave unattended; discard after 4 hours.
"""


def write_entry(out: pathlib.Path) -> None:
    """Write ENTRY atomically so a reader never sees a partial file."""
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry must be 1-{MAX_ENTRY_CHARS} characters")
    out.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=out.parent, prefix=out.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(ENTRY)
        os.replace(tmp_name, out)
    except BaseException:
        pathlib.Path(tmp_name).unlink(missing_ok=True)
        raise


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print(f"usage: {pathlib.Path(argv[0]).name} [output-path]", file=sys.stderr)
        return 2
    write_entry(pathlib.Path(argv[1]) if len(argv) == 2 else DEFAULT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
