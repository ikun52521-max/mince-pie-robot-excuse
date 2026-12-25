#!/usr/bin/env python3
"""Write the robot's mince-pie excuse to /output/entry.txt."""

import os

LINE = (
    "At 06:58 my crumb routine flagged the last mince pie as a loose "
    "festive object, so I secured it in my only locked compartment: me. "
    "Regret logged."
)


def entry_text() -> str:
    """Return the single excuse line, checked against the 160-char cap.

    The gate wants 1 to 160 UTF-8 characters and not only white space,
    so the line is asserted here before it is written anywhere.
    """
    assert LINE.strip(), "excuse must not be blank"
    assert 1 <= len(LINE) <= 160, len(LINE)
    return LINE + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
