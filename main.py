#!/usr/bin/env python3
"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt: a
3-ingredient home recipe that tastes expensive. The three ingredients
are spaghetti, pecorino and black pepper; the trick is loosening the
toss with starchy pasta water until the sauce turns silky.
"""

import os
from pathlib import Path

LINE = (
    "Toss hot spaghetti with pecorino and freshly cracked black pepper, "
    "loosening with starchy pasta water until glossy — "
    "cacio e pepe like a Roman trattoria."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, over the limit"
    assert "\n" not in text, "entry must be a single line"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
