#!/usr/bin/env python3
"""Print the one-line deadline excuse and write it to /output/entry.txt.

Reads ENTRY.md next to this file and writes it byte-for-byte to
stdout and to /output/entry.txt. No network, no randomness, no clock:
two runs produce identical bytes.

Bounty gate (Best Excuse Wins): the text must be one sentence of 1-140
characters. main() checks that before writing anything, so an invalid
ENTRY.md fails loudly here instead of silently failing the sealed
scorer's gate on the site.
"""
import sys
from pathlib import Path


def main():
    text = Path(__file__).with_name("ENTRY.md").read_bytes()
    # Bounty gate: one sentence, 1-140 chars. Fail loudly instead of
    # silently submitting an invalid entry.
    line = text.decode("utf-8")
    if not 1 <= len(line) <= 140 or "\n" in line or line.count(".") != 1:
        print("ENTRY.md violates the bounty gate (one sentence, 1-140 chars)",
              file=sys.stderr)
        return 1
    sys.stdout.buffer.write(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
