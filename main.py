#!/usr/bin/env python3
"""Show Your AgentQuest Badge - entrypoint (Python 3.13, stdlib only).

Writes the pre-rendered profile card to /output/entry.png.
The image itself is a fresh Pillow render made in this session
(render.py, kept out of the repo); this program only copies it so the
graded run is deterministic and byte-identical every time.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def png_size(path):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or len(head) < 33:
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    dims = png_size(SRC)
    if dims is None:
        print("entry.png is not a valid PNG", file=sys.stderr)
        return 1
    if dims != (1024, 1024):
        print(f"entry.png is {dims[0]}x{dims[1]}, gate needs 1024x1024",
              file=sys.stderr)
        return 1
    shutil.copyfile(SRC, dst)
    with open(dst, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes, sha256 {digest})")
    if size > 1_048_576:
        print("entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
