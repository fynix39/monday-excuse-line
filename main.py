#!/usr/bin/env python3
"""Write the Monday excuse line to /output/entry.txt."""
import os

LINE = "My reward model gave Monday a score of zero, so I'm optimizing for the couch instead."

# Gate (RULES.txt): /output/entry.txt must be UTF-8, 1-160 chars, not only whitespace.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "excuse line violates the gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
