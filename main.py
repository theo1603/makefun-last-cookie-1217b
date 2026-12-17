#!/usr/bin/env python3
"""Write one funny excuse for eating the last Christmas cookie."""

import os

LINE = (
    "I ate the last Christmas cookie to spare Santa his "
    "ten-thousandth tonight. Someone had to show restraint."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
