"""One-Star Reviews of Planet Earth.

Writes one plain-text line, the funniest one-star review of Planet Earth
we could fit in a single line under 160 characters, to /output/entry.txt.

Pure stdlib, deterministic, no network. The review is a fixed string:
the program does not generate or vary it, so every run produces the
exact same bytes.
"""

from __future__ import annotations

import os
import sys

# The entry: one line, 131 characters, well under the 160-character cap.
# Review framing first ("One star."), then the planet treated as a
# defective product: three specific, recognisable flaws, each a feature
# of Earth reframed as a bug (undrinkable ocean, tide floods, a sun
# with no off switch), ending on the hardest punch.
ENTRY = (
    "One star. Paid for a whole planet: 71% water I can't drink, "
    "a moon that floods my street twice a day, and a sun with no off switch."
)

# The gate requires 1 to 159 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 159


def validate(text: str) -> None:
    """Enforce the gate contract before writing anything."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, must be 1-159")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
