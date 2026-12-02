"""Entry for make.fun u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.

"Tulip Peek": a tiny ginger kitten peeking out from inside a giant pink tulip
bloom, one small paw resting on a petal, big round amber eyes looking straight
at the camera, in warm golden-hour light.

The picture was generated in-session with the media tool and committed as
entry.png (JPEG bytes, 1024x1024, ~136 KB — under the 1 MiB gate). This file
is the only thing the grader runs: it copies the pre-rendered image into the
output directory. Stdlib only — Pillow is not available in the grading
sandbox, so this program uses no PIL, no network, and no image decoding at
all; it just copies bytes.
"""

import hashlib
import os
import shutil


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Self-check: the output must be byte-identical to the committed picture,
    # so a partial or failed copy can never pass the gate silently.
    if _sha256(dst) != _sha256(src):
        raise SystemExit("entry.png copy failed verification")


if __name__ == "__main__":
    main()
