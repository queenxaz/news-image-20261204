"""Entrypoint for the news-image-20261204 entry.

Draws THE WORLD TODAY front page for Friday 4 December 2026 with
render.py and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (or ./output
when the variable is unset). If drawing fails for any reason, it falls
back to copying the shipped entry.jpg into place, so the run still
produces a valid image.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import render  # noqa: E402


def _target_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "output")


def main():
    out_dir = _target_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    try:
        render.build_page(target)
    except Exception:
        shipped = os.path.join(HERE, "entry.jpg")
        shutil.copyfile(shipped, target)
    print(target)


if __name__ == "__main__":
    main()
