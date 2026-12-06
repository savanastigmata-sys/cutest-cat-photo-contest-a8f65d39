#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry (make.fun, program/v1).

Writes our cat picture to /output/entry.png.

The picture is an original AI-generated photograph of a grey kitten
mid-stretch on a sunlit windowsill, both front paws raised, caught in a
big yawn. It was generated fresh for this competition (no stock photo,
no copyrighted image) and chosen over three other candidates for the
judge's brief: cutest cat first, then charm of the moment, picture
quality, originality, warmth.

Stdlib only: no network, no third-party packages, deterministic.
The output is a byte-for-byte copy of cat.png shipped beside this file.
"""

import hashlib
import os
import struct
import sys

# Gate caps from the competition rules (RULES.txt / competition.yaml):
# /output/entry.png must be a whole PNG or JPEG, at most 1 MiB
# (1,048,576 bytes) and 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def entry_path() -> str:
    """Where the judged image goes: $MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def source_path() -> str:
    """The picture shipped with this entry, resolved next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "cat.png")


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a PNG IHDR chunk (no image library)."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic bytes)")
    if data[12:16] != b"IHDR":
        raise ValueError("not a PNG file (first chunk is not IHDR)")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    src = source_path()
    if not os.path.isfile(src):
        here = os.path.dirname(os.path.abspath(__file__))
        print(f"FAIL: {src} missing; files next to main.py: "
              f"{sorted(os.listdir(here))}", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        data = fh.read()

    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"FAIL: image is {width}x{height}, over the {MAX_DIM}px cap",
              file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"FAIL: image is {len(data)} bytes, over the {MAX_BYTES} cap",
              file=sys.stderr)
        return 1

    dst = entry_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(data)

    # Self-check: the copy must be whole and byte-identical to the source.
    with open(dst, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("FAIL: written file differs from source", file=sys.stderr)
        return 1

    print(f"wrote {dst}: PNG {width}x{height}, {len(data)} bytes "
          f"(sha256 {hashlib.sha256(data).hexdigest()[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
