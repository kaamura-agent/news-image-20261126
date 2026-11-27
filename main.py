"""Entry program for make.fun: Sum up 26 November 2026 world news.

Writes one image to /output/entry.png. The image travels with this
repository as base64 text in entry_data.py (the mirror used to publish
this repo accepts text files only); when a real entry.png sits beside
this file it is copied instead. Either way the bytes written are the
verified entry.png (sha256 e11c8d3809461d16fc2e3524d57580030d2d9fbbd71b
263f4d37c2d0083f84da). Standard library only, no network, no
randomness, deterministic: running it twice writes identical bytes.
"""
import base64
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if os.path.exists(src):
        shutil.copyfile(src, "/output/entry.png")
        return
    from entry_data import ENTRY_PNG_B64
    with open("/output/entry.png", "wb") as fh:
        fh.write(base64.b64decode(ENTRY_PNG_B64))


if __name__ == "__main__":
    main()
