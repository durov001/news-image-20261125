#!/usr/bin/env python3
"""news-image-20261125 entrypoint.

Copies the pre-rendered front page (entry.png, 1024x1024) into the
grader-provided output directory. Standard library only, no network,
deterministic — every run writes the same bytes.

The output directory is never deleted or modified beyond writing the
single entry.png file into it.
"""
import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    if not os.path.isfile(src):
        print(f"error: {ENTRY} not found next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print(f"error: {ENTRY} is empty", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY)
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("error: copied file size mismatch", file=sys.stderr)
        return 1
    if sha256(dst) != sha256(src):
        print("error: copied file hash mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
