"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Writes the entry picture to /output/entry.png. The picture itself
(picture.jpg, a 1024x1024 JPEG generated for this entry) ships in this
repository; this program copies its bytes unchanged, so every run
produces exactly the same file. The competition gate accepts a whole
PNG or JPEG at that path, at most 1 MiB and 1024 by 1024 pixels.

For a local check, set OUTPUT_DIR to a writable folder:

    OUTPUT_DIR=./out python3 main.py
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "picture.jpg"
    if not source.is_file():
        raise SystemExit(f"missing entry picture: {source}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    if source.stat().st_size > 1024 * 1024:
        raise SystemExit("entry picture exceeds the 1 MiB cap")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
