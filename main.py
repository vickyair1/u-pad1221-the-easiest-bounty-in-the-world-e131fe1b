#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt.
"""

import os
from pathlib import Path

WORD = "chrysalism"


def validate(word: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 280 characters, not only white space.
    data = word.encode("utf-8")
    assert data.decode("utf-8") == word
    assert 1 <= len(word) <= 280, f"char count {len(word)} outside 1..280"
    assert word.strip(), "entry is only white space"
    # Brief, criterion 1: exactly one word — letters only, no spaces,
    # no punctuation, no edge padding, no trailing newline.
    assert word == word.strip(), "edge padding present"
    assert word.isalpha() and word.islower(), "must be one lowercase word"
    assert len(word.split()) == 1, "must be exactly one word"
    assert "\n" not in word and "\r" not in word
    return data


def main() -> None:
    data = validate(WORD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
