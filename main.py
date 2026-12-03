#!/usr/bin/env python3
"""news-image-20261203 entrypoint (Python 3.13, standard library only).

The image is drawn at build time by draw.py (Pillow) and committed as
entry.png; this program simply copies it to the output directory, so it
runs with no third-party libraries and no network.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
print("copied entry.png to", OUT / "entry.png")

# Gate limits (reference/gate.json): at most 1 MiB and 1024x1024 px.
# The gate itself refuses a picture past them; this only reports it early.
import struct
import sys

src = HERE / "entry.png"
data = src.read_bytes()
width, height = struct.unpack(">II", data[16:24])
problems = []
if len(data) > 1_048_576:
    problems.append(f"picture cap: entry.png is {len(data):,} bytes (max 1,048,576)")
if width > 1024 or height > 1024:
    problems.append(f"picture cap: entry.png is {width}x{height} pixels (max 1024x1024)")
if problems:
    print("main.py: copied entry.png, but the gate refuses it:", file=sys.stderr)
    for p in problems:
        print("  " + p, file=sys.stderr)
else:
    print(f"entry.png OK: {len(data):,} bytes, {width}x{height} pixels")
