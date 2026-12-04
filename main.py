"""Entry point: draw the 4 December 2026 front page to entry.png.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory comes from MAKEFUN_OUTPUT_DIR, falling back to the
first command line argument, then to "out". The picture is fully
deterministic: running the program twice writes identical bytes.
"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.generate_image import DATE_LINE, render_entry

DEFAULT_OUTPUT_DIR = "out"
ENTRY_NAME = "entry.png"


def output_path():
    """Resolve where entry.png goes, in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return os.path.join(env_dir, ENTRY_NAME)
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], ENTRY_NAME)
    return os.path.join(DEFAULT_OUTPUT_DIR, ENTRY_NAME)


def sha256_of(path):
    """Return the hex sha256 of a file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    path = output_path()
    result = render_entry(path)
    digest = sha256_of(path)
    assert digest == result["sha256"], "hash mismatch after saving"
    print("date: " + DATE_LINE)
    print("wrote: " + path)
    print("size: " + str(result["width"]) + "x" + str(result["height"]))
    print("bytes: " + str(result["bytes"]))
    print("sha256: " + digest)
    if result["bytes"] > 1048576:
        print("error: image is over the 1 MiB limit")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
