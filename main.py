"""Writes the entry picture for make.fun's "Deny Everything" cat bounty.

One frame: a cat caught on the keyboard, halo on, denying everything while
its paw is still on the keys. The finished 1024x1024 PNG ships beside this
file; the program checks it and writes it to the output folder as entry.png.
"""
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    data = (HERE / "entry.png").read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        sys.exit(f"entry.png is {width}x{height}, the gate wants 1024x1024")
    if len(data) > 1_048_576:
        sys.exit(f"entry.png is {len(data)} bytes, the gate takes at most 1 MiB")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    print(f"wrote {target}: {width}x{height}, {len(data)} bytes")


if __name__ == "__main__":
    main()
