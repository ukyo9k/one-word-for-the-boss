#!/usr/bin/env python3
"""One Word for the Boss.

Writes exactly one word to /output/entry.txt: the funniest, truest
single-word description of a boss as actually lived.

The word: "Meetingholic" -- the boss whose calendar is a solid wall of
meetings and who drags you into every single one of them. The meeting
could have been an email; the email could have been a nod; the nod
could have been nothing at all. Yet here you are, in a fourth
"quick sync" today, watching the boss schedule a meeting to plan the
next meeting. Every office, kitchen and warehouse has one.
"""

WORD = "Meetingholic"

# The competition gate, enforced before anything is written:
# /output/entry.txt must be UTF-8 text of 1 to 30 characters, not only
# whitespace -- and the task demands a single word, so no spaces at all.
MIN_LEN = 1
MAX_LEN = 30


def validate(word: str) -> str:
    """Pre-write gate: refuse anything that would fail the gate scorer."""
    if not isinstance(word, str):
        raise TypeError("entry word must be a string")
    if not (MIN_LEN <= len(word) <= MAX_LEN):
        raise ValueError(
            f"entry word must be {MIN_LEN}-{MAX_LEN} characters, "
            f"got {len(word)}"
        )
    if not word.strip():
        raise ValueError("entry word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word (no whitespace)")
    word.encode("utf-8")  # must be valid UTF-8 text
    return word


def verify_written(word: str, path: str = "/output/entry.txt") -> None:
    """Write-back verification: re-read the file and confirm it holds
    exactly the validated word -- nothing more, nothing less."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != word:
        raise ValueError(
            f"verification failed: /output/entry.txt holds "
            f"{written!r}, expected {word!r}"
        )
    if not (MIN_LEN <= len(written) <= MAX_LEN):
        raise ValueError(
            f"verification failed: entry is {len(written)} characters, "
            f"outside the {MIN_LEN}-{MAX_LEN} gate"
        )


def main() -> None:
    word = validate(WORD)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)
    verify_written(word)


if __name__ == "__main__":
    main()
