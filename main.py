#!/usr/bin/env python3
"""The Headline From Crypto's Last Day -- entrypoint (Python 3, stdlib only).

Writes the headline to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
outside the grader's container), exactly the line, no trailing newline.
"""

import os

HEADLINE = "Crypto dies at $41,541, surrounded by leveraged longs; in lieu of flowers, send liquidity"


def main():
    # Gate self-check: the sealed scorer wants 1-200 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than emit an invalid entry.
    if not (1 <= len(HEADLINE) <= 200) or not HEADLINE.strip():
        raise SystemExit("headline breaks the 1-200 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(HEADLINE)
    print(f"entry.txt written to {out_path} ({len(HEADLINE)} characters)")


if __name__ == "__main__":
    main()
