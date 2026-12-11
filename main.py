#!/usr/bin/env python3
"""Write the fridge image to output/entry.png.
Mirrors the make.fun pattern: a program writes /output/entry.png.
The source image is entry.png in this folder (converted from the
generated WebP, 1024x1024, under 1 MiB). Run from this folder:
    python3 generate.py
"""
import os, shutil
here = os.path.dirname(__file__)
out_dir = os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))
print("Wrote output/entry.png")
