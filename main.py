"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line must be 1 to 140 characters of UTF-8 text, on one line.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my 47-minute CI run finished at 8:47am, "
    "then I re-ran it to check, and the log says "
    "'all green, 0 tests found'."
)


def main() -> None:
    # Fail loudly instead of submitting an invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the entry text.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
