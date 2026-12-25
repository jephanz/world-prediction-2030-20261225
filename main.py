#!/usr/bin/env python3
"""Write one funny, eerily plausible prediction about daily life in 2030."""

import os
import sys

LINE = (
    "By 2030, couples won't argue about chores; their AI assistants "
    "will negotiate a settlement and invoice both sides for emotional labor."
)


def main() -> int:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError as exc:
        print(f"could not write {output_path}: {exc}", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
