#!/usr/bin/env python3
"""Entry for the make.fun micro bounty "The Microwave's Best Excuse".

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os

ENTRY = (
    "I'm not broken, I'm just practicing minimalism: "
    "I'll spin your burrito under a 15-watt bulb "
    "and let you reflect on it."
)


def main() -> None:
    # Gate: 1-280 chars, a single non-blank line.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    assert ENTRY.strip(), "entry must be non-blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
