#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes the single line the older self would send back to the
younger self, to /output/entry.txt. One line, one breath, no
explanation and no second sentence.
"""

import os

LINE = (
    "Kid, stop shouting into rooms that never answer \u2014 "
    "the girl with the mango smile heard you the first time, "
    "and she's still waiting."
)


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text; refuse to
    # write anything outside it rather than ship an invalid entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
