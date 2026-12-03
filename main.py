#!/usr/bin/env python3
"""Write the late-for-work excuse entry to entry.txt.

Competition: u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
Gate: /output/entry.txt must be UTF-8 text of 1-120 characters.
"""

import os

LINE = "Sorry I'm late to work \u2014 my GPS sent me to a different office and I sat through someone else's onboarding."


def main() -> None:
    # Gate self-check: entry must be 1-120 characters, not only whitespace.
    if not (1 <= len(LINE) <= 120):
        raise SystemExit(f"entry is {len(LINE)} characters, outside the 1-120 gate")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
