"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes one original square picture to /output/entry.png: a cheerful
snowman working his first day at a sunny beach ice-cream cart,
holding up a dripping triple-scoop cone and giving a brave
thumbs-up while meltwater pours off him into a growing puddle —
pretending, heroically, that he is not melting.

The picture ships beside this program as entry.png (1024x1024 PNG).
The program copies its bytes deterministically to the output path,
so two runs produce identical bytes, and asserts the competition
gate: a whole PNG, exactly 1024x1024 pixels, at most 1 MiB
(1,048,576 bytes).
"""

import os
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
WIDTH = 1024
HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_IEND = b"IEND\xaeB`\x82"


def find_source() -> str:
    """Locate the shipped entry.png next to this program."""
    candidates = []
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        candidates.append(os.path.join(here, "entry.png"))
    except NameError:
        pass
    candidates.append(os.path.join(os.getcwd(), "entry.png"))
    candidates.append("entry.png")
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("entry.png not found beside main.py")


def check_gate(data: bytes) -> tuple[int, int]:
    """Assert the image gate; return (width, height)."""
    assert data.startswith(PNG_SIGNATURE), "output is not a PNG"
    assert 0 < len(data) <= MAX_BYTES, f"PNG size {len(data)} exceeds gate"
    # IHDR is the first PNG chunk: width and height are big-endian
    # uint32 values at byte offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    assert width == WIDTH, f"width {width} != {WIDTH}"
    assert height == HEIGHT, f"height {height} != {HEIGHT}"
    # A whole PNG ends with the IEND chunk; refuse a truncated file.
    assert data.endswith(PNG_IEND), "PNG is truncated (no IEND)"
    # Walk every chunk and verify its CRC, so a file that merely
    # starts and ends like a PNG but is corrupt in the middle
    # (bad IDAT, flipped bytes) fails here instead of at grading.
    pos = len(PNG_SIGNATURE)
    seen_idat = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        ctype = data[pos + 4 : pos + 8]
        end = pos + 8 + length
        assert end + 4 <= len(data), f"chunk {ctype!r} overruns file"
        (stored_crc,) = struct.unpack(">I", data[end : end + 4])
        assert zlib.crc32(data[pos + 4 : end]) & 0xFFFFFFFF == stored_crc, (
            f"CRC mismatch in chunk {ctype!r}"
        )
        if ctype == b"IDAT":
            seen_idat = True
        pos = end + 4
        if ctype == b"IEND":
            break
    assert seen_idat, "PNG has no IDAT image data"
    assert pos == len(data), "trailing bytes after IEND"
    return width, height


def main() -> int:
    source = find_source()
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = check_gate(data)

    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    # Write via a temp file in the same directory, then rename, so the
    # output path never holds a partially written image.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, out_path)

    with open(out_path, "rb") as fh:
        written = fh.read()
    assert written == data, "written bytes differ from source image"
    check_gate(written)
    print(f"wrote {out_path}: {len(written)} bytes, {width}x{height} PNG, gate OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
