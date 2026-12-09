#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to /output/entry.txt.

Exactly one line, a real commit subject: it names what broke and that
it is fixed, in as few hard words as possible, with the humour drawn
from the hour itself. Deterministic: same bytes every run.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
100 characters, not only white space; this line is 70 characters.
"""
import os

LINE = (
    "fix(prod): Friday 5 PM outage — patched it, tests can wait "
    "till Monday"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
