"""Entry program for make.fun: Sum up 26 November 2026 world news.

Writes one image to /output/entry.png by copying entry.png from
this repository. Standard library only, no network, no randomness,
deterministic: running it twice writes identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join("/output", "entry.png"))


if __name__ == "__main__":
    main()
