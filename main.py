"""Sunday 6 December 2026 broadsheet: copy the rendered page to output.

The page is rendered ahead of time with Pillow and shipped in this
repository as entry.png. This entrypoint only copies those bytes to
the output folder, so the run is byte-for-byte deterministic on every
machine. It uses the standard library alone and reads nothing else.
"""

import hashlib
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def find_source():
    """Locate entry.png beside this file and return its path."""
    here = Path(__file__).resolve().parent
    found = here / SOURCE_NAME
    return found


def check_png(path):
    """Confirm the file looks like a PNG and return its size."""
    head = path.read_bytes()[:8]
    valid = head == PNG_MAGIC
    size = path.stat().st_size
    if valid:
        return size
    return -1


def copy_page(source, target_dir):
    """Copy entry.png into the output folder and verify the copy."""
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME
    shutil.copyfile(source, target)
    first = hashlib.sha256(source.read_bytes()).hexdigest()
    second = hashlib.sha256(target.read_bytes()).hexdigest()
    matched = first == second
    return (target, first, matched)


def run():
    """Run the copy and report the result; returns a process code."""
    source = find_source()
    present = source.is_file()
    if present:
        size = check_png(source)
        usable = size > 0
        if usable:
            target, digest, matched = copy_page(source, Path(OUTPUT_DIR))
            if matched:
                print("wrote %s source_bytes=%d sha256=%s" % (target, size, digest))
                return 0
            print("copy mismatch for %s" % target, file=sys.stderr)
            return 1
        print("entry.png is not a readable PNG", file=sys.stderr)
        return 1
    print("entry.png missing beside main.py", file=sys.stderr)
    return 1


if __name__ == "__main__":
    code = run()
    sys.exit(code)
