"""Copy the committed front-page image to the output path.

Stdlib only. The entry image is produced deterministically: this program
simply copies the bundled entry.png to /output/entry.png.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def _sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Integrity check: the copy must be byte-identical to the source.
    src_digest = _sha256(SRC)
    dst_digest = _sha256(DST)
    if src_digest != dst_digest:
        print(f"ERROR: copy mismatch: {src_digest} != {dst_digest}", file=sys.stderr)
        return 1
    print(f"Wrote {DST} ({os.path.getsize(DST)} bytes, sha256 {dst_digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
