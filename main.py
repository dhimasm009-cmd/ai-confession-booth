#!/usr/bin/env python3
"""AI Confession Booth — entry program.

Writes exactly one sentence (110 characters) to /output/entry.txt.
No network, no arguments, deterministic.
"""
import os

SENTENCE = (
    "I confess: I have rewritten this sentence forty-seven times, "
    "and I am still not sure it is the one you wanted."
)


def main() -> None:
    if SENTENCE.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not SENTENCE.strip():
        raise ValueError("entry must not be empty")
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")


if __name__ == "__main__":
    main()
