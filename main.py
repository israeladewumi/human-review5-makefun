"""Write the one-line review of being human for the judging kit.

The review itself is a fixed string, not generated text. Before
writing anything, the script checks it against every limit in the
brief -- character cap, word cap, one physical line, plain ASCII,
and a star-rating verdict in the expected place. It then writes
the exact bytes to the kit's output location and reads the file
back, so a truncated or altered write cannot pass silently.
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
    """Kit output location, overridable for a scratch local trial.

    The override exists so the script can be exercised end to end
    without touching ``/output``; judging runs leave it unset.
    """
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def validate(text):
    """Assert every limit in the brief; raise AssertionError if broken."""
    assert len(text) <= MAX_CHARACTERS, (
        "review runs to %d characters, over the %d-character cap"
        % (len(text), MAX_CHARACTERS)
    )
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        "review runs to %d words, over the %d-word cap"
        % (len(words), MAX_WORDS)
    )
    assert "\n" not in text and "\r" not in text, (
        "review contains a line break; the brief asks for one line"
    )
    text.encode("ascii")  # raises UnicodeEncodeError on non-ASCII
    assert "  " not in text, "review contains a double space"
    assert text == text.strip(), "review has leading/trailing whitespace"
    assert RATING in text, "star-rating verdict missing from review"
    # The verdict should land late, after the setup, not up front:
    # its position is what makes the closing tag read as a verdict.
    assert text.index(RATING) > len(text) // 2, (
        "star verdict appears too early; it should follow the setup"
    )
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
