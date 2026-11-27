"""make.fun entry program: 26 November 2026 world news in one image.

The deliverable image sits next to this file as entry.png. Running
this program verifies the PNG (signature, dimensions, non-trivial
size) and installs it as /output/entry.png. Standard library only,
no network, no clocks, no randomness: two runs produce the same
bytes and the same report lines apart from nothing at all.
"""
import hashlib
import os
import struct
import sys

EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Read width and height from the IHDR chunk of a PNG file."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    if head[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: " + path)
    if head[12:16] != b"IHDR":
        raise ValueError("first chunk is not IHDR: " + path)
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    width, height = png_dimensions(source)
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_SIZE[0], EXPECTED_SIZE[1]))

    with open(source, "rb") as handle:
        payload = handle.read()
    if len(payload) < 100000:
        raise ValueError("entry.png looks truncated: %d bytes" % len(payload))

    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(payload)

    digest = hashlib.sha256(payload).hexdigest()
    sys.stdout.write("entry.png %dx%d %d bytes sha256=%s\n"
                     % (width, height, len(payload), digest))


if __name__ == "__main__":
    main()
