#!/usr/bin/env python3
"""Scallops, Minus the Bill — a three-ingredient recipe in one line.

King oyster mushrooms are the cheapest fine-dining impersonator in the
produce aisle: sliced into thick coins and crosshatched, they sear like
scallops, and a foaming butter-soy baste gives them the mahogany crust
and savoury gloss of a restaurant plate. Butter and soy sauce are the
only other ingredients — no sea, no shellfish bill.

Writes the recipe line to /output/entry.txt (plus
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), after
checking it against the 1-160 character, single-line gate.
Standard library only; no network.
"""

import os
import sys

RECIPE = (
    "King oyster mushrooms, butter, soy sauce: cut thick coins, "
    "crosshatch, sear untouched till mahogany, baste in foaming "
    "soy butter—scallops, minus the bill."
)
GATE_MAX = 160


def validate(text):
    """Return an error string if text breaks the gate, else None."""
    if not text.strip():
        return "recipe is only white space"
    if len(text) > GATE_MAX:
        return f"recipe is {len(text)} chars, over the {GATE_MAX} gate"
    if "\n" in text or "\r" in text:
        return "recipe must be one line, no line breaks"
    # The brief is exactly three ingredients, named before the colon:
    # "a, b, c: trick" — two commas in the ingredient list, no more.
    ingredients = text.split(":", 1)[0]
    if ingredients.count(",") != 2:
        return "recipe must name exactly three ingredients before the colon"
    text.encode("utf-8")  # raises if not encodable
    return None


def write_to(directory, text):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read().rstrip("\n") != text:
            raise OSError(f"read-back mismatch at {path}")
    return path


def main():
    problem = validate(RECIPE)
    if problem:
        raise SystemExit(problem)

    targets = ["/output"]
    extra = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if extra and extra not in targets:
        targets.append(extra)

    done = []
    for directory in targets:
        try:
            done.append(write_to(directory, RECIPE))
        except OSError as exc:
            if directory == "/output" and extra:
                continue  # local run: the env dir is the real target
            raise SystemExit(f"cannot write to {directory}: {exc}") from exc

    if not done:
        raise SystemExit("no output directory was writable")
    print(f"wrote {', '.join(done)} ({len(RECIPE)} chars): {RECIPE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
