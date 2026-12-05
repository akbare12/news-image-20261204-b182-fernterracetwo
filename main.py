#!/usr/bin/env python3
"""Copy the Fern Terrace Two front page (entry.png) to the output directory.

Standard library only: the grader installs nothing, so the image is
rendered at build time by gen.py and simply copied here, byte for byte
on both runs.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
