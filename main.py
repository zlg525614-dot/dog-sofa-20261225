#!/usr/bin/env python3
"""Dog pretending it never touched the sofa cushion (one-image entry).

The picture was generated with the Gemini web app (Nano Banana 3, 2K):
a golden retriever sitting proudly in the exploded stuffing of a sofa
cushion, acting as if nothing happened. This program copies the finished
1024x1024 JPEG shipped in the repository to /output/entry.png.
"""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        src = "entry.jpg"
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1024 * 1024, f"entry image too large: {size} bytes"
    print(f"wrote {dst} ({size} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
