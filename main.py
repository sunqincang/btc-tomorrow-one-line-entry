#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close prediction for tomorrow
(Friday, December 11, 2026) to /output/entry.txt.
"""
import os

CALL = (
    "Bitcoin closes Friday, December 11 at $49,250 as the Fed's hawkish "
    "dot plot lifts the end-2027 rate to 4.6% and squeezes risk appetite."
)


def main():
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
