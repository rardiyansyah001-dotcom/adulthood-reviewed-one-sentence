#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — v2.

Writes the one-sentence product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

v2 line (20 words): a childhood dream of adulthood — eating ice cream
for dinner — colliding with the adult reality of worrying about
cholesterol. Review voice from the first words, one concrete image,
funniest word at the very end.
"""

import os

LINE = "Would not recommend: I became an adult to eat ice cream for dinner, and now I just worry about cholesterol."

MAX_CHARS = 160
MAX_WORDS = 25


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry must be one sentence, ending in . ! or ?")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
