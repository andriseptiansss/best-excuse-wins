"""Best Excuse Wins — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one funny sentence excusing a missed deadline.

One scene, one twist, punch at the end: the cat walks across the
keyboard at 3 a.m. and the report goes out as 47 pages of the letter K.
"""
import os
from pathlib import Path

TEXT = (
    "I missed the deadline: my cat walked across the keyboard at 3 a.m. "
    "and submitted 47 pages of the letter K."
)

MAX_CHARS = 140  # RULES.txt gate: /output/entry.txt must be 1-140 chars


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    # "3 a.m." carries periods of its own; strip it before counting.
    if TEXT.replace("a.m.", "am").count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
