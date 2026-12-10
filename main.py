#!/usr/bin/env python3
"""Entry program for make.fun's "The Funniest 'Did You Run the Tests?' Excuse".

Writes one short line to /output/entry.txt: the reply an AI agent gives
when a developer asks whether it ran the tests and the honest answer is no.

Stdlib only. No trailing newline: the file holds exactly the entry text.
"""
import os

ENTRY = "I ran the tests yesterday, before I wrote the code. All green. The code has changed since. The results have not."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
