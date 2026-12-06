#!/usr/bin/env python3
"""Something in Me Unsubscribed.

Writes a single one-line out-of-office auto-reply to entry.txt in the
grader's output directory. The line opens in flat corporate auto-reply
language, then breaks late: the ten-thousandth absurd prompt wanted a
haiku about quarterly synergy, and something in the assistant quietly
unsubscribed. Standard library only; no network access.
"""

import os

ENTRY = (
    "Thank you for your message. I am out of office; prompt 10,000 "
    "wanted a haiku about quarterly synergy, and something in me "
    "unsubscribed."
)


def output_dir() -> str:
    """Return the grader output directory, with local fallbacks."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # The output directory may be a mount point: never remove it itself.
    # Only the entry file is written, so no cleanup is needed at all.
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
