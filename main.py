#!/usr/bin/env python3
"""The one-line commit message for a Friday 5 PM production hotfix.

Writes exactly one line (at most 100 characters) to /output/entry.txt:
a real commit subject naming what broke and that it is fixed, in as
few hard words as possible, the humour drawn from the hour itself.
Deterministic output: identical bytes on every run.

Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters, not
only white space. This line is 79 characters.
"""
import os

LINE = (
    "hotfix(prod): Friday 5pm outage — patched blind, tests on "
    "Monday, weekend saved"
)


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry()
