<<<<<<< HEAD
"""Write the fridge-at-3am image to output/entry.png.

Reads entry.png next to this script, validates it is a real PNG within
the competition limits, and copies it to output/entry.png.
Standard library only.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a valid PNG file (bad signature)")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a valid PNG file (missing IHDR)")
    width, height = struct.unpack(">II", header[16:24])
    if width == 0 or height == 0:
        raise ValueError("not a valid PNG file (zero dimension in IHDR)")
    return width, height


def check_png_complete(path):
    """Require a proper IEND trailer so truncated files are rejected."""
    with open(path, "rb") as f:
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    if len(tail) != 12 or tail[4:8] != b"IEND":
        raise ValueError("not a valid PNG file (missing IEND trailer)")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.path.join(here, "output")
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print(f"error: {src} not found", file=sys.stderr)
        return 1

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(
            f"error: entry.png is {size} bytes, over the "
            f"{MAX_BYTES} byte limit",
            file=sys.stderr,
        )
        return 1

    width, height = read_png_dimensions(src)
    check_png_complete(src)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print(
            f"error: image is {width}x{height}, over the "
            f"{MAX_WIDTH}x{MAX_HEIGHT} limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    copied = os.path.getsize(dst)
    if copied != size:
        print(
            f"error: copy mismatch ({copied} bytes written, "
            f"{size} bytes expected)",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {dst}: {size} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
=======
#!/usr/bin/env python3
"""Write the fridge image to output/entry.png.
Mirrors the make.fun pattern: a program writes /output/entry.png.
The source image is entry.png in this folder (converted from the
generated WebP, 1024x1024, under 1 MiB). Run from this folder:
    python3 generate.py
"""
import os, shutil
here = os.path.dirname(__file__)
out_dir = os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))
print("Wrote output/entry.png")
>>>>>>> origin/main
