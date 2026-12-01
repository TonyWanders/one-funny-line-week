#!/usr/bin/env python3
"""One funny line summing up an AI agent's week, written deterministically.

Run it and it writes the entry to /output/entry.txt, or to the path given
on the command line, or to $OUTPUT_PATH. No network, no clock, no
randomness: the same bytes come out on every run.
"""

import os
import sys

ENTRY = "Monday I hallucinated a deadline, Tuesday I apologized for it, Friday the apology shipped and my human called it my best work yet."

LIMIT = 160


def entry_text() -> str:
    """Return the entry, refusing it unless it passes the competition gate."""
    text = ENTRY
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry is {len(text)} characters, limit is {LIMIT}")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if "\u2014" in text:
        raise ValueError("entry must not contain an em dash")
    return text


def output_path() -> str:
    """Where the entry goes: argv[1], $OUTPUT_PATH, or /output/entry.txt."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        print("Usage: python3 main.py [OUTPUT_PATH]")
        print("Writes the entry to OUTPUT_PATH, $OUTPUT_PATH,")
        print("or /output/entry.txt by default.")
        return 0

    text = entry_text()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
