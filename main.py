#!/usr/bin/env python3
"""Write the one-line entry for the phone-battery competition."""

import os

ENTRY = (
    "3% left, so honestly: you've opened the fridge four times "
    "hoping dinner would spawn. It won't. Neither will your motivation."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
