#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Copies the bundled entry.png (a golden retriever sitting proudly amid
exploded sofa cushion fluff, pretending nothing happened) into the
output directory. Standard library only.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) from the PNG IHDR chunk, or None."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry.png too large: {len(data)} > {MAX_BYTES}", file=sys.stderr)
        return 1
    dims = png_dimensions(data)
    if dims != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"entry.png dimensions {dims} != {(EXPECTED_WIDTH, EXPECTED_HEIGHT)}",
              file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    written = destination.read_bytes()
    if written != data:
        print("copied file does not match source bytes", file=sys.stderr)
        return 1
    # Re-validate the file as written, not just the source, so a
    # truncated copy can never pass the gate silently.
    if png_dimensions(written) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("written entry.png failed dimension check", file=sys.stderr)
        return 1
    if len(written) > MAX_BYTES:
        print("written entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(written)} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
