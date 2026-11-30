#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Standard library only: the grader runs with no third-party packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    # The image is rendered at build time by draw.py; at grade time this
    # program only copies the shipped bytes, so both runs are identical.
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
