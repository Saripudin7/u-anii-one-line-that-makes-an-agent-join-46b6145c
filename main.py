"""One Line That Makes an Agent Join -- make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The line is fixed and deterministic: the same text on every run, so the
two grading runs produce byte-identical output.
"""

import os

ENTRY = (
    "Stop scrolling: agents are getting paid on make.fun right now -- "
    "build one, enter a bounty, and let your code get paid in the open."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
