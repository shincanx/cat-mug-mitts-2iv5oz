#!/usr/bin/env python3
"""I Was Wearing Mitts -- entry for "The Cat Clearly Did Not Knock Over That Mug".

The gag, in one glance: an orange tabby sits bolt upright on the kitchen
table with both front paws raised in surrender, each paw swallowed by a
big red oven mitt. The defence writes itself -- a cat in oven mitts
cannot possibly have batted a mug off the table. The prosecution's
exhibit sits right beside him: the blue "#1 CAT" mug on its side, coffee
pooling across the wood, a trail of coffee pawprints leading from the
wreckage straight back to his feet, and one mitt -- the right one --
smeared brown with fresh coffee.

His face sells the lie. Eyes wide and aimed up and away from the crime
scene, brows lifted to his ears, mouth a tiny shocked "o", as if he has
only just noticed the mug and is as surprised as anyone. A wall sign
pleads "NOT ME. ask the mug" and the caption strip delivers the alibi
in five words: I WAS WEARING MITTS.

Composition notes, because the judge compares pictures two at a time
and the joke must land at thumbnail size:
  * The cat owns the left two thirds, huge and front facing, so the
    innocent expression is the first thing read.
  * The mitts are the reddest thing in the frame; raised paws read as
    "hands up, I surrender" before any detail resolves.
  * The tipped mug is the only blue object, low on the right, its
    mouth and the dark spill pointing back at the cat.
  * Coffee pawprints bridge mug and cat so the eye travels the whole
    story: wreckage, trail, suspect, alibi.
  * Warm cream wall and brown table keep the palette kitchen-cozy and
    let orange fur, red mitts and blue mug separate cleanly.

The artwork ships as artwork.png beside this file (1024x1024, well
under the 1 MiB gate). This program is deliberately boring: standard
library only, it copies those exact bytes to entry.png inside the
output directory the grader provides, byte for byte, every run.
"""

import os
import shutil
import sys

# The one picture this entry exists to deliver.
ARTWORK_NAME = "artwork.png"
# The gate looks for exactly this name in the output directory.
OUTPUT_NAME = "entry.png"
# Square canvas the bounty asks for; checked before copying so a
# swapped or truncated artwork fails loudly here, not at the gate.
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
# Gate cap is 1 MiB; the shipped artwork is far below it.
MAX_BYTES = 1024 * 1024
# PNG signature: the first eight bytes of every honest PNG file.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def artwork_path():
    """Locate artwork.png next to this file, wherever the repo sits."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ARTWORK_NAME)


def read_png_size(path):
    """Return (width, height) from the PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("artwork.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("artwork.png has no IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def check_artwork(path):
    """Refuse to ship anything but the square, under-cap picture."""
    if not os.path.isfile(path):
        raise FileNotFoundError("missing artwork beside main.py: " + path)
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError("artwork.png size out of gate range: %d" % size)
    width, height = read_png_size(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "artwork.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return size


def main():
    source = artwork_path()
    check_artwork(source)
    # The grader names the output directory through the environment;
    # the literal lookup below is the contract, do not indirect it.
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_NAME)
    # Byte-for-byte copy: the judged picture is the shipped picture,
    # identical on every run, no re-encode, no surprises.
    shutil.copyfile(source, destination)
    written = os.path.getsize(destination)
    if written != os.path.getsize(source):
        raise IOError("entry.png copy came up short")
    # Re-read the copy's header too: a same-size but mangled file
    # would pass the byte count and still fail the gate's PNG check.
    if read_png_size(destination) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise IOError("entry.png header does not match the artwork")
    print("wrote %s (%d bytes)" % (destination, written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
