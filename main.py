#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry 1.

Writes one funny line (103 characters, one sentence) to /output/entry.txt:
a patient lies about flossing, and the dentist has heard that lie
in nine languages.
"""

import os

LINE = "I told my dentist I floss every day, and he nodded like a man who has heard that lie in nine languages."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
