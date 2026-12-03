#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — v3.

Writes the one-sentence product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

v3 line (20 words): the canonical childhood dream of adulthood —
buying whatever you want — colliding with the adult reality of
getting excited about a new vacuum cleaner. Review voice from the
first words, one concrete observable behaviour as the punch,
funniest word at the very end.

v3 vs v2 (R2 491/2429, score 533445; R1 809/1722, score 509944):
same single-arc structure that lifted v2, but the punch is a
concrete observable behaviour (excitement over a vacuum cleaner)
rather than an internal worry (cholesterol), the setup names the
canonical childhood dream of adulthood (buying whatever you want),
and the line is shorter in bytes (93 vs 107 chars), which helps
the fewer-bytes tie-break.
"""

import os

LINE = "One star: I grew up to buy whatever I want, and now I get excited about a new vacuum cleaner."

MAX_CHARS = 160
MAX_WORDS = 25


def validate_line(line):
    """Check one candidate review line against the bounty gates.

    Returns the stripped line. Raises ValueError on any breach, so
    a bad line fails loudly here instead of shipping an invalid entry.
    """
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry must be one sentence, ending in . ! or ?")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
