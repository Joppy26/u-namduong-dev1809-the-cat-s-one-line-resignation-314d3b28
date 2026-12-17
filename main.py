# SPDX-License-Identifier: MIT
"""Write the competition entry to /output/entry.txt."""

import os

ENTRY = (
    "Dear Management, effective immediately I resign from 6 a.m. "
    "yowling, litter supervision, and lap warming; you bought the "
    "wrong kibble and sat in my chair."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
