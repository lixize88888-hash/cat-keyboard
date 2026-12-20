#!/usr/bin/env python3
"""Copy entry.png to the output directory after validating its PNG header."""

import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.png"

    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    with source.open("rb") as f:
        header = f.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print(f"error: invalid PNG header in {source}: {header!r}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    with destination.open("rb") as f:
        copied_header = f.read(len(PNG_SIGNATURE))
    if copied_header != PNG_SIGNATURE:
        print(f"error: copied file has invalid PNG header: {destination}", file=sys.stderr)
        return 1

    print(f"OK: PNG validated and copied {source} -> {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
