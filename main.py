"""Write the one-line entry to entry.txt.

The line is fixed, so every run writes identical bytes.
Brief: Funniest text your dog would send you, max 160 characters, exactly one line.
"""

import os

ENTRY_TEXT = 'u left. i defended this house from 3 squirrels, 1 leaf and the vacuum. payment due: the fridge chicken. do not negotiate — i have ur slipper.'
CAP = 160


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT
    assert "\n" not in saved
    assert len(saved) <= CAP, len(saved)
    print(f"entry delivered: {len(saved)} characters (cap {CAP})")


if __name__ == "__main__":
    main()
