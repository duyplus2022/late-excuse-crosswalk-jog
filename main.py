"""Funniest one-line excuse for being late (max 200 characters).

A polite thank-you jog across a crosswalk escalates: the driver keeps
waving, politeness turns to panic, and the jog becomes half a mile.
The program writes that single line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

ENTRY = (
    "Sorry I'm late - I started jogging across a crosswalk to thank "
    "a driver, panicked when he kept waving, and accidentally ran "
    "half a mile."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        sys.exit("entry must be one line of 1 to 200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
