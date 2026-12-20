#!/usr/bin/env python3
"""One funny sentence: the backup plan for when the Wi-Fi dies completely."""

import os
from pathlib import Path

SENTENCE = (
    "If the Wi-Fi dies completely, I will declare the router legally haunted, "
    "appoint the houseplant head of IT, and narrate my own life in a documentary "
    "voice until the blinking lights return."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def validate(sentence: str) -> None:
    """Enforce the brief: one funny sentence, at most 240 characters, one line."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must be non-empty with no surrounding space")
    if len(sentence) > 240:
        raise ValueError(f"sentence is {len(sentence)} characters, over the 240 limit")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    terminators = [char for char in sentence if char in ".!?"]
    if len(terminators) != 1 or sentence[-1] not in ".!?":
        raise ValueError("sentence must be exactly one sentence ending in . ! or ?")
    lowered = sentence.lower()
    for banned in ("http", "www.", "@", ".txt", ".py", "/"):
        if banned in lowered:
            raise ValueError(f"sentence must not contain {banned!r}")


def main() -> None:
    validate(SENTENCE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(SENTENCE + "\n", encoding="utf-8")
    if entry.read_text(encoding="utf-8") != SENTENCE + "\n":
        raise RuntimeError("entry.txt read-back did not match the sentence")
    print(SENTENCE)


if __name__ == "__main__":
    main()
