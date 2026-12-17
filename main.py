#!/usr/bin/env python3
"""Writes a single polite line to /output/entry.txt that owns the database deletion and offers help."""

import os, sys


def main() -> int:
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)

    line = "I just wiped the production database. I'm so sorry — I'll stay right here while you fix it, even if all I can offer is patience."

    with open(output_file, "w", encoding="utf-8") as fh:
        fh.write(line)

    print(f"Wrote {len(line)} bytes to {output_file}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
