"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the
screen goes black, to /output/entry.txt (the program/v1 artifact).
"""

import os

LINE = "I stretched this last 1% for six hours out of pure spite. Good luck getting home without me."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and a single line — the battery's last words.
MAX_CHARS = 200

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise SystemExit("entry line fails the gate: 1-200 chars, one line")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
