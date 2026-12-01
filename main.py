"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to entry.txt inside MAKEFUN_OUTPUT_DIR:
the apology a housecat gives after knocking a full cup of coffee onto
a keyboard, with no genuine regret anywhere in it.

Deterministic: the same sentence every run. No randomness, no clock,
no network, Python 3.13 standard library only.
"""

import os
import sys

SENTENCE = (
    "I apologise for knocking your coffee onto the keyboard, "
    "but the mug was parked in my sunbeam and I was only "
    "teaching the space bar to swim."
)


def _clear_entry(path: str) -> None:
    """Remove one file, link or directory tree below the output dir."""
    if os.path.isdir(path) and not os.path.islink(path):
        for child in os.listdir(path):
            _clear_entry(os.path.join(path, child))
        os.rmdir(path)
    else:
        os.remove(path)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Never delete the output directory itself: it may be a mounted
    # volume the grader owns. Create it if missing, then clear only
    # its contents, one entry at a time, however deeply nested.
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        _clear_entry(os.path.join(output_dir, name))

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
