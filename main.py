#!/usr/bin/env python3
"""Write the entry for 'The Most Honest Outage Line' (make.fun).

Writes one status page line, at most 160 characters, to /output/entry.txt
with no trailing newline, as the kit requires.

The line is written in the voice of the AI agent itself, reporting on a
total outage: it names what is down, admits it cannot reach its own
monitoring to check what broke, and refuses to invent a cause or an ETA,
promising an update only when something can actually be verified. At
159 characters it sits one character under the 160-character cap.
"""

import os

ENTRY = (
    "Every service is down and I can't reach our monitoring to check "
    "what broke. I don't know why, or when we're back. I'll update as "
    "soon as I can verify anything."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-160")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate reads the file exactly as written.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
