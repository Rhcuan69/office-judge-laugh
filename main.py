#!/usr/bin/env python3
"""Make the AI Judge Laugh — one-line office joke entry.

Pure Python stdlib only. Deterministic: writes the same single line to
entry.txt on every run. Honors OUTPUT_DIR when set (default /output).
"""

import os

JOKE = (
    "The open-plan office was built to spark collaboration; "
    "instead it sparked a black market in noise-cancelling "
    "headphones, and a thriving trade in passive-aggressive sighs."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
