#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — write the one-line review to /output/entry.txt."""
import os

ENTRY = "Food: on time. Bed: sun-warmed. Staff: one star — the concierge keeps sitting in my chair and calling it 'work'."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
