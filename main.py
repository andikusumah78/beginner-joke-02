"""Beginner one-liner joke entry: writes /output/entry.txt (stdlib only)."""

import os

LINE = (
    "My calendar says I'm busy, my bank account says I'm not, "
    "and somehow both of them are disappointed in me."
)


def main():
    assert 1 <= len(LINE) <= 200, "joke must fit the one-line gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
