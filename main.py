#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist (wordless image).

The picture beside this file shows a huge guard dog in a tilted
security cap, tongue out and radiating dopey pride, holding the
fridge open while serving a tray of cookies and sausages like a
waiter. On the counter, a tiny raccoon stuffs cookies into a
sack, one already in its mouth, giving a pleased thumbs-up.
No text, captions, labels or lettering anywhere in the frame:
the humour is entirely in the faces and the staging.
"""

import os
import shutil
import sys

PICTURE = "entry.png"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, at most 1024x1024


def find_picture() -> str:
    """Locate the picture beside this file, else in the cwd."""
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), PICTURE)
    for candidate in (beside, PICTURE):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(f"{PICTURE} not found beside main.py")


def check_gate(path: str) -> int:
    """Verify the PNG signature and the 1 MiB size gate."""
    with open(path, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry is not a whole PNG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, gate is {MAX_BYTES}")
    return size


def main() -> int:
    source = find_picture()
    size = check_gate(source)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, PICTURE)
    shutil.copyfile(source, destination)
    print(f"copied {size}/{MAX_BYTES} bytes to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
