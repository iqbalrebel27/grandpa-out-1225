#!/usr/bin/env python3
"""The Guest of Honor Is Out.

Grandpa is fast asleep in his favorite armchair, party hat slipped
over one eye, while his family freezes mid-surprise around him --
shout turning to shush, cake held low, balloons and confetti
suspended. The dog at his feet is asleep too.

Copies the bundled entry.jpg to entry.png in the output directory
(MAKEFUN_OUTPUT_DIR, else /output, else ./output).
"""

import os
import shutil
import sys


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(src, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
