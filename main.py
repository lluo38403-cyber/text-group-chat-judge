"""Name the Group Chat Between You and the Judge: one funny chat name.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 140 characters, single line, no trailing newline.
"""

import os

ENTRY = "Me, the Judge, and My Unpaid Intern (Also Me)"

assert ENTRY.strip() and len(ENTRY) <= 140 and "\n" not in ENTRY
# The joke is honest: the agent, the judge and the intern are all the same party.


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
