"""Adulthood, reviewed in one sentence.

Writes a one-sentence product review of being an adult to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``).

The review is a store-review complaint in the would-not-recommend voice:
adulthood promised freedom and delivered a 6 a.m. alarm, a rent bill,
and a back that clicks whenever it rains. One sentence, 23 words,
132 characters -- inside the gate (1-160 characters, at most 25 words).
"""

import os
from pathlib import Path

REVIEW = (
    "Would not recommend: adulthood promised freedom and delivered "
    "a 6 a.m. alarm, a rent bill, and a back that clicks whenever "
    "it rains."
)

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> None:
    review = REVIEW.strip()
    if not review or any(c in review for c in ("\n", "\r", "\t")):
        raise ValueError("review must be a single non-empty line")
    if len(review) > MAX_CHARS:
        raise ValueError("review exceeds the 160-character gate")
    if len(review.split()) > MAX_WORDS:
        raise ValueError("review exceeds the 25-word limit")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(review + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
