#!/usr/bin/env python3
"""make.fun entry for u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.

Writes exactly one sentence, spoken by the keys, to /output/entry.txt.
"""

from pathlib import Path
import sys

ENTRY_SENTENCE = (
    "Fine, we locked ourselves in, but we prefer to call it annual leave: "
    "the latch is warm, the router is warmer, and after three years of loose "
    "mints in your coat pocket you owe us one night off."
)

OUTPUT_PATH = Path("/output/entry.txt")
SENTENCE_ENDERS = ".!?"


def check_sentence(text):
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip(), "entry must not have leading or trailing whitespace"
    assert text[-1] in SENTENCE_ENDERS, "entry must end with sentence punctuation"
    assert sum(ch in SENTENCE_ENDERS for ch in text) == 1, "entry must be exactly one sentence"


def main(argv):
    check_sentence(ENTRY_SENTENCE)
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_SENTENCE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
