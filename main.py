#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261205.

Standard library only. Copies the front-page image shipped beside this
file (news-frontpage.png) to the grader's output location as entry.png.

With MAKEFUN_OUTPUT_DIR set, the copy goes to $MAKEFUN_OUTPUT_DIR/entry.png
(the grader runs with that variable pointing at /output). Without it, the
copy goes to output.png beside this script, so a local run never needs a
writable /output. The source image is located through __file__, never
through a relative path, so the program works from any working directory.
"""

import os
import shutil

SRC_NAME = "news-frontpage.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
    else:
        dst = os.path.join(here, "output.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
