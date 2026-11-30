#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line - the funniest one-line hotel review a cat would leave
for its human - to /output/entry.txt.

The line rates the stay the way a guest rates a hotel (food, bed, staff),
with the joke carried inside the one line: the concierge keeps stealing
the cat's chair and calling it "work" - a fresh, work-from-home angle,
told unmistakably in a cat's voice.
"""

import os

REVIEW = (
    "Food: on time. Bed: sun-warmed. Staff: one star \u2014 "
    "the concierge keeps sitting in my chair and calling it 'work'."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
