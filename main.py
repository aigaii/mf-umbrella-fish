"""Absurd-pitch entry: one sales line, at most 199 characters."""

import os

MAX_CHARS = 199

ENTRY_LINE = (
    "This umbrella is marine-grade, windproof to 120 km/h, yours for "
    "$19.99 \u2014 because even a fish deserves one day when the rain is "
    "someone else's problem."
)


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
