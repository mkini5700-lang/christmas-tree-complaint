#!/usr/bin/env python3
"""Christmas-tree complaint entry for make.fun.

The judged artifact is a single line spoken by the tree on Christmas
morning. This program validates that line against the published gate
(UTF-8 text, 1-200 characters, not only whitespace, one line) and then
writes it, with no trailing newline, to /output/entry.txt at mode 0644.
"""

import os
import stat
from pathlib import Path

# Tournament winner, revised for a cleaner pause before the closing twist
# (see TOURNAMENT.md). The line names the ornaments, lights and crooked
# star the judge brief asks for, anchors the scene at 6 a.m. on Christmas
# morning, and saves its turn -- furniture with needles -- for the end.
COMPLAINT = (
    "It's 6 a.m.; I've held your ornaments since December 1st, worn the "
    "lights until I'm warm, and balanced that crooked star all night — "
    "merry Christmas, apparently I'm furniture with needles."
)

DESTINATION = Path("/output/entry.txt")
MAX_CHARACTERS = 200


def check_gate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the one-line gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows 1-{MAX_CHARACTERS}"
        )
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8


def publish(text: str, destination: Path = DESTINATION) -> None:
    """Write *text* to *destination* and force mode 0644."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    check_gate(COMPLAINT)
    publish(COMPLAINT)


if __name__ == "__main__":
    main()
