#!/usr/bin/env python3
"""make.fun entry: One Sentence That Fixes Coding Agents.

Writes one line (166 characters, within the 1-200 limit) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only; deterministic:
the same bytes are written on every run. No trailing newline: the file holds
exactly the sentence, keeping the byte count minimal.
"""

import os

LINE = "Before calling any library function, verify its name and signature in the installed docs; if you cannot verify it, say what you could not confirm instead of guessing."


def main():
    # The bounty requires 1-200 characters: fail loudly instead of
    # writing an entry the judge would reject outright.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
