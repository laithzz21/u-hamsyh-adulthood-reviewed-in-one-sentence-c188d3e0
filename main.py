"""Write a one-sentence product-review entry about adulthood."""

import os
from pathlib import Path

MAX_CHARS = 160
MAX_WORDS = 25
ENTRY = "2 stars: adulthood arrived without instructions, charges surprise fees daily, offers no refunds, and support says 'that's life' — would not recommend."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text):
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 characters"
    assert 1 <= len(text.split()) <= MAX_WORDS, "entry must be at most 25 words"


def main():
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))
    assert path.read_bytes() == ENTRY.encode("utf-8"), "read-back mismatch"


if __name__ == "__main__":
    main()
