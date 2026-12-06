"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold sentence of at most 200 characters
predicting Bitcoin, gold or AI in 2027 to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
sentence is written on every run.
"""

import os
from pathlib import Path

# The entry: one sentence, specific numbers, no hedging, and a twist
# aimed at the experts who will rewrite their own history.
ENTRY = (
    "In 2027 Bitcoin hits $250,000, gold hits $5,000, and the experts "
    "who called both dead will sell you a course on how they knew it "
    "all along."
)

MAX_CHARS = 200
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-200 chars, one sentence, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
