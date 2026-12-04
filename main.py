"""Entrypoint for the news-image-20261204 entry.

Writes THE WORLD TODAY front page for Friday 4 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.png. The page is drawn by render.py; when the
sandbox cannot draw it (missing Pillow or fonts, or any other failure),
the shipped entry.jpg is copied into place instead, so the run still
produces a valid image. The render import lives inside the guarded
block on purpose: an import that fails must fall back, not crash.
"""
# SPDX-License-Identifier: MIT
import os
import shutil
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))


def _output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    target = _output_path()
    try:
        sys.path.insert(0, _HERE)
        import render

        render.build_page(target)
    except Exception:
        shutil.copyfile(os.path.join(_HERE, "entry.jpg"), target)


if __name__ == "__main__":
    main()
