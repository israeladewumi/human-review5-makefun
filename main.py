"""Write the one-line review of being human for the judging kit.

The review is a fixed string. The script validates it against the
brief (character cap, word cap, single line, plain ASCII, star
rating present), writes it to the kit's output location, and reads
the file back to confirm the stored bytes match exactly.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "Being human: feel a blush start, panic everyone sees it, "
    "and the panic paints you redder: 1 star, built-in mood ring."
)

MAX_CHARACTERS = 180
MAX_WORDS = 25
RATING = ": 1 star,"


def output_path():
    """Kit location, with an environment override for local trials."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def validate(text):
    """Assert every limit in the brief; raise AssertionError if broken."""
    assert len(text) <= MAX_CHARACTERS, (
        "review is %d characters, cap is %d" % (len(text), MAX_CHARACTERS)
    )
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        "review is %d words, cap is %d" % (len(words), MAX_WORDS)
    )
    assert "\n" not in text and "\r" not in text, "review is not one line"
    text.encode("ascii")  # raises UnicodeEncodeError on non-ASCII
    assert RATING in text, "star-rating verdict missing from review"
    return len(words)


def main():
    word_count = validate(REVIEW)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = REVIEW.encode("ascii")
    target.write_bytes(payload)

    stored = target.read_bytes()
    assert stored == payload, (
        "read-back mismatch: file holds %r, expected %r" % (stored, payload)
    )
    print(
        "wrote %s (%d bytes, %d words): %s"
        % (target, len(payload), word_count, REVIEW)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
