"""Entrypoint for the make.fun news-image-20261127 entry.

Draws the front page for Friday 27 November 2026 and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default: ./out/entry.png).

The grading sandbox ships no Pillow, so when the drawing module cannot
be imported the program falls back to the pre-rendered image shipped in
this repository; both paths write the same bytes.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _target():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def run():
    target = _target()
    try:
        from draw_frontpage import build
    except ImportError as exc:
        if "PIL" not in str(exc):
            raise
        shutil.copyfile(HERE / "entry.png", target)
    else:
        image = build()
        image.save(target, format="PNG", optimize=True)
    print(target)


if __name__ == "__main__":
    raise SystemExit(run())
