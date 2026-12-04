"""Copy the pre-rendered entry image into the grader's output folder.

The picture itself was drawn ahead of time (see render_entry.py) and is
shipped in this repository as entry.png. The grading sandbox has no
network and no imaging libraries, so at run time this program only
copies bytes, which keeps both graded runs byte-identical.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"


def output_directory():
    """Return the directory the grader expects the image to land in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return FALLBACK_OUTPUT_DIR


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    target_dir = output_directory()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUTPUT_NAME)
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise IOError("copied image is incomplete: size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
