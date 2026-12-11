#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Dish: seared cabbage wedges basted in browned butter with toasted
hazelnuts, rested cut-side down until deeply caramelised.

Why it tastes expensive: cabbage is cheap and watery, but a hard sear
drives off surface moisture and caramelises its natural sugars. Browned
butter adds toasted, nutty depth normally associated with fine dining,
and hazelnuts echo that nuttiness while giving crunch against the silky
leaves. The one small trick is resting the wedges cut-side down after
basting, so residual heat finishes the caramelisation without steaming
the char away.

Exactly three ingredients are named: cabbage, butter, and hazelnuts.
The program writes one line (1-160 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only, and the
output is deterministic: every run produces byte-identical content.
"""

import os

LINE = (
    "Seared cabbage wedges basted in browned butter with toasted "
    "hazelnuts, rested cut-side down till deeply caramelised: "
    "steakhouse char, nutty silk."
)


def validate(line):
    """Check the entry obeys the bounty rules before writing it."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line with no surrounding spaces")
    return line


def output_path():
    """Return the entry.txt path inside the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
