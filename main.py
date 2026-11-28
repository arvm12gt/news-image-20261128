#!/usr/bin/env python3
"""Entry program for news-image-20261128 (Python 3.13, standard library only).

Copies the entry image shipped in this repository to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png outside the grader). The program is
deterministic: it writes the same bytes on every run. It also reports on
stderr when the image is past the gate limits (1 MiB, 1024x1024 pixels).
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def picture_size(path):
    """(width, height) of a PNG from its IHDR, or None when it is not one."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        w, h = struct.unpack(">II", head[16:24])
        return w, h
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    wh = picture_size(dst)
    problems = []
    if size > 1048576:
        problems.append(f"picture cap: entry.png is {size} bytes (max 1048576)")
    if wh is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG")
    elif wh[0] > 1024 or wh[1] > 1024:
        problems.append(
            f"picture cap: entry.png is {wh[0]}x{wh[1]} pixels (max 1024x1024)")
    for p in problems:
        print(p, file=sys.stderr)
    print(f"copied entry.png ({size} bytes, {wh[0]}x{wh[1]} pixels)")


if __name__ == "__main__":
    main()
