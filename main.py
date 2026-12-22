#!/usr/bin/env python3
"""Write one sentence: the funniest excuse for leaving someone on read."""

import os

LINE = (
    "I read it in the shower, drafted the perfect reply in my head, "
    "and my brain filed it as sent — for two days I was quietly "
    "offended that you never answered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
