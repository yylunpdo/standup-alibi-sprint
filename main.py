"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
meeting to /output/entry.txt (1-180 UTF-8 characters, per RULES.txt).
Standard library only; deterministic.
"""

import os

ALIBI = (
    "Sorry I missed standup \u2014 my cat sat on my keyboard, declined "
    "the meeting on my behalf, and promoted herself to project manager "
    "before I woke up."
)


def main() -> None:
    assert 1 <= len(ALIBI) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI)


if __name__ == "__main__":
    main()
