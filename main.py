"""news-image-20261126 entry (Python 3.13, standard library only).

The entry image is the file entry.png beside this program: a newspaper
front page summing up Thursday 26 November 2026, composed from three
generated news photographs (drone strikes in Sudan's Blue Nile state,
rescuers in Gaza, and the Shenzhou-24 launch carrying Pakistan's first
astronaut to Tiangong) with a masthead, headlines and captions drawn in
crisp type.

The program copies that image to /output/entry.png and then checks the
copy: a whole PNG (signature, IHDR, and a terminating IEND chunk), at
most 1 MiB, at most 1024 by 1024 pixels, and byte-identical to the
source. Both grader runs therefore write the exact same bytes: the
program is fully deterministic and touches no network.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IHDR_LENGTH = 13


def fail(message):
    raise SystemExit("entry check failed: " + message)


def read_bytes(path):
    """Read a whole file as bytes."""
    with open(path, "rb") as handle:
        return handle.read()


def check_signature(blob):
    """Fail unless the blob starts with the 8-byte PNG signature."""
    if blob[:8] != PNG_SIGNATURE:
        fail("entry.png does not start with the PNG signature")


def read_png_size(blob):
    """Return (width, height) from the IHDR chunk of a PNG byte string."""
    check_signature(blob)
    if blob[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one is expected")
    if struct.unpack(">I", blob[8:12])[0] != IHDR_LENGTH:
        fail("entry.png has a malformed IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def check_size_limits(blob, width, height):
    """Fail unless the image fits the competition's byte and side limits."""
    if len(blob) > BYTE_LIMIT:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(blob))
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))


def check_png_whole(blob):
    """Walk the PNG chunk list; every chunk must carry a valid CRC and
    the file must end with an IEND chunk, so the image is whole."""
    offset = 8
    saw_iend = False
    while offset + 8 <= len(blob):
        length, kind = struct.unpack(">I4s", blob[offset:offset + 8])
        end = offset + 8 + length + 4
        if end > len(blob):
            fail("entry.png ends in the middle of a " + kind.decode("latin-1") + " chunk")
        stored_crc = struct.unpack(">I", blob[end - 4:end])[0]
        actual_crc = zlib.crc32(blob[offset + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail("entry.png chunk " + kind.decode("latin-1") + " has a bad CRC")
        offset = end
        if kind == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        fail("entry.png has no terminating IEND chunk")
    if offset != len(blob):
        fail("entry.png has trailing bytes after its IEND chunk")


def validate_png(blob):
    """Run every structural check on a PNG byte string and return its size."""
    width, height = read_png_size(blob)
    check_png_whole(blob)
    check_size_limits(blob, width, height)
    return width, height


def digest(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for piece in iter(lambda: handle.read(65536), b""):
            hasher.update(piece)
    return hasher.hexdigest()


def copy_entry(target):
    """Copy the repo's entry.png to the target path and return its bytes."""
    shutil.copyfile(SOURCE_PATH, target)
    return read_bytes(target)


def verify_copy(target, blob):
    """Check the copied file is a valid PNG and byte-identical to the source."""
    width, height = validate_png(blob)
    if digest(target) != digest(SOURCE_PATH):
        fail("the copied entry.png differs from the source image")
    return width, height


def resolve_output_dir():
    """The grader writes to /output; MAKEFUN_OUTPUT_DIR overrides it locally."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    blob = copy_entry(target)
    width, height = verify_copy(target, blob)

    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (target, len(blob), width, height, digest(target)[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
