"""Emit the "Luxury Vanilla Coffee Room Scent Recipe" entry text.

Deterministic, stdlib-only: writes ENTRY verbatim (no trailing newline) to
/output/entry.txt on every run. The literal below is byte-identical to the
bounty entry text, so edits belong in the constant, nowhere else.
"""

import os

# Bounty entry text: 4 lines, no trailing newline.
ENTRY = """Velvet Café Simmer
Ingredients: 750 ml water; 3 tbsp whole coffee beans, lightly cracked; 1 tsp vanilla extract; 1 cinnamon stick; 2 strips orange peel; 1 tsp cocoa powder; 1 tbsp brown sugar; pinch of salt.
Method: 1) Add everything to a small saucepan. 2) Bring just to a boil, then simmer on the lowest heat 20 minutes, topping up water as needed. 3) Turn off heat and let steam drift 10 minutes; reheat gently to refresh. Room scent only; do not apply to skin.
Scent: warm vanilla cream over roasted coffee, softened by orange and cinnamon — like a quiet luxury café."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 800


def validate_entry(text):
    """Reject empty submissions and anything over the character limit."""
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds {} characters".format(MAX_CHARS))
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the text unchanged; newline="" keeps the bytes exactly as-is."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
