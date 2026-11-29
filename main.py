#!/usr/bin/env python3
"""Ticker Tape entry for news-image-20261129 (@aimcuk).

Copies the pre-rendered entry.png (a 1024x1024 news-wire page summing up
Sunday 29 November 2026: 38 dated stories across six region boards, two
ticker bands and a day-in-numbers strip) into $MAKEFUN_OUTPUT_DIR.

Standard library only. The image is verified before it is written out:
PNG magic bytes, IHDR dimensions at most 1024x1024, and total size at
most 1 MiB. The copy is byte-for-byte identical on every run.
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) < 33:
        raise ValueError("entry.png is too short to be a PNG")
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png does not start with the PNG magic bytes")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is larger than 1 MiB")
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("entry.png has no valid IHDR chunk first")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png is larger than 1024x1024")
    return data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    data = read_png(source)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    # Re-read the file we just wrote and confirm it matches byte for byte,
    # so a partial write can never pass silently.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("written entry.png does not match the source bytes")
    print("wrote %s (%d bytes)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
