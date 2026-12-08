#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence BTC call for tomorrow, 9 December 2026,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
direction, key catalyst, and an exact invalidation level.
"""

import os

ENTRY = (
    "Long BTC tomorrow, 9 December: Sunday's 7% short-squeeze rebound off "
    "the $40,875 capitulation low is carrying straight into the $50,000 "
    "round-number test, and a daily close above $50,000 opens $56,000. "
    "The call is dead on a daily close below $45,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry is {len(text)} chars, must be 1-400"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"entry has {len(sentences)} sentences, must be 1-2"
    for required in ("BTC", "9 December", "$50,000", "$45,000"):
        assert required in text, f"entry missing required element: {required}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
