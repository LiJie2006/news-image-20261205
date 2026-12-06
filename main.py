#!/usr/bin/env python3
"""make.fun entry: "Sum up 5 December's world news in one image"
(competition news-image-20261205, https://make.fun/bounty/news-image-20261205)

The image is the entry.png beside this file: a 1024x1024 newspaper-style
front page, "THE WORLD - IN ONE PICTURE", summing up Saturday
5 December 2026. This program copies it to /output/entry.png.

Standard library only, no network, no randomness: the copy is
byte-for-byte, so two runs write identical bytes. The picture itself
was drawn programmatically with Pillow before submission; the drawing
script is kept with the build notes, while the submitted program only
needs to deliver the finished image, which is the simplest form the
competition allows.

Usage:
    python3 main.py                  # writes /output/entry.png
    python3 main.py <output_path>    # writes to a chosen path
    MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1048576  # 1 MiB
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "entry.png")


def picture_problems(path):
    """Gate limits the picture at path is past, one short line each.

    An empty list means the picture is within the limits this check
    can see. The sealed gate checks the whole file besides, so
    passing here is no promise; the copy happens either way.
    """
    problems = []
    try:
        with open(path, "rb") as handle:
            data = handle.read(MAX_BYTES + 1)
    except OSError as error:
        return ["picture: cannot read entry.png (%s)" % error]
    if len(data) > MAX_BYTES:
        problems.append("picture cap: entry.png is over 1 MiB")
        data = data[:MAX_BYTES]
    if data.startswith(PNG_MAGIC):
        if len(data) < 24 or data[12:16] != b"IHDR":
            problems.append("picture: PNG without an IHDR header")
        else:
            width, height = struct.unpack(">II", data[16:24])
            if width > MAX_WIDTH or height > MAX_HEIGHT:
                problems.append(
                    "picture cap: entry.png is %dx%d, over 1024x1024"
                    % (width, height)
                )
            problems.extend(png_chunk_problems(data))
    elif data.startswith(JPEG_MAGIC):
        if not data.endswith(b"\xff\xd9"):
            problems.append("picture: JPEG without its end marker")
    else:
        problems.append("picture: entry.png is neither PNG nor JPEG")
    return problems


def png_chunk_problems(data):
    """Walk the PNG chunks: each length, type, data and checksum.

    The gate takes only a whole image, so a truncated chunk or a
    bad checksum is named here before submission. The walk ends at
    IEND; anything after it is not part of the image.
    """
    problems = []
    offset = len(PNG_MAGIC)
    seen_iend = False
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 8 + length
        if end + 4 > len(data):
            problems.append("picture: PNG chunk %r is truncated" % kind)
            return problems
        stored = struct.unpack(">I", data[end:end + 4])[0]
        actual = zlib.crc32(data[offset + 4:end]) & 0xFFFFFFFF
        if stored != actual:
            problems.append("picture: PNG chunk %r checksum mismatch" % kind)
        offset = end + 4
        if kind == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        problems.append("picture: PNG without an IEND chunk")
    return problems


def resolve_output(argv):
    """Where the image goes: an argument, else the harness path."""
    if len(argv) > 1:
        return argv[1]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.png")
    return os.path.join("/output", "entry.png")


def main(argv):
    output = resolve_output(argv)
    if os.path.abspath(output) == os.path.abspath(SOURCE):
        print("refusing to copy entry.png onto itself", file=sys.stderr)
        return 1
    for problem in picture_problems(SOURCE):
        print(problem, file=sys.stderr)
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    with open(output, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    size = os.path.getsize(output)
    print("wrote %s (%d bytes, sha256=%s)" % (output, size, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
