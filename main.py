"""Entry point: write the 4 December 2026 front page to entry.png.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory comes from MAKEFUN_OUTPUT_DIR, falling back to the
first command line argument, then to "out". The picture is stored in this
repository as base64 in assets/entry.png.b64 and is decoded with the
standard library only: no Pillow, no network, no clock, no random numbers,
so running the program twice writes identical bytes.
"""

import base64
import hashlib
import os
import struct
import sys
from pathlib import Path

DATE_LINE = "Friday 4 December 2026"
DEFAULT_OUTPUT_DIR = "out"
ENTRY_NAME = "entry.png"
MAX_BYTES = 1048576


def output_path():
    """Resolve where entry.png goes, in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return os.path.join(env_dir, ENTRY_NAME)
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], ENTRY_NAME)
    return os.path.join(DEFAULT_OUTPUT_DIR, ENTRY_NAME)


def png_dimensions(data):
    """Return the (width, height) from a PNG's IHDR chunk."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("decoded data is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    encoded = (here / "assets" / "entry.png.b64").read_text(encoding="ascii")
    data = base64.b64decode("".join(encoded.split()), validate=True)
    width, height = png_dimensions(data)
    path = output_path()
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    digest = hashlib.sha256(data).hexdigest()
    print("date: " + DATE_LINE)
    print("wrote: " + path)
    print("size: " + str(width) + "x" + str(height))
    print("bytes: " + str(len(data)))
    print("sha256: " + digest)
    if len(data) > MAX_BYTES:
        print("error: image is over the 1 MiB limit")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
