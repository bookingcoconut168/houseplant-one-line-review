#!/usr/bin/env python3
"""Writes the houseplant's one-line review of its caretaker to /output/entry.txt.

Deterministic: the same line is written on every run.
"""
import os

LINE = "Annual review: my human waters on vibes, apologizes to my brown leaves, and keeps promising a bigger pot 'this weekend.' Forty-seven weekends later, I am still in the small one."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
