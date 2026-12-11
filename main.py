#!/usr/bin/env python3
"""Print the dying laptop's last words to /output/entry.txt."""

import os

ENTRY = "Tell Chrome's 47 tabs I loved most of them. The fan gets nothing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read-back guard: the gate is 1-120 characters on exactly one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n"
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY


if __name__ == "__main__":
    main()
