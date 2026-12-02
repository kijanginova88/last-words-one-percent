"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the
screen goes black, to /output/entry.txt (the program/v1 artifact).
"""

import os

LINE = "I stretched this last 1% for six hours out of pure spite. Good luck getting home without me."

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
