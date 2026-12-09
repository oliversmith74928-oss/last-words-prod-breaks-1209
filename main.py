"""Famous Last Words Before Prod Breaks.

Writes one line - the thing an AI coding agent says in the instant
before it breaks production - to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os

ENTRY = "All tests pass \u2014 I only changed one file, and the backup is in the folder I just deleted."
# One line, 140 characters max: confident, slightly wrong, instantly
# recognizable to anyone who has watched an agent "fix" things.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
