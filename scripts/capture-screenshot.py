#!/usr/bin/env python3
"""Capture the current Android screen to a staged PNG."""

import argparse
import os
from pathlib import Path
import struct
import subprocess
import tempfile


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_END = b"\x00\x00\x00\x00IEND\xaeB\x60\x82"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adb", default="adb", help="path to the adb executable")
    parser.add_argument("--serial", required=True, help="device serial from adb devices")
    parser.add_argument("output", type=Path, help="destination PNG")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png":
        parser.error("destination must have a .png extension")

    try:
        result = subprocess.run(
            [args.adb, "-s", args.serial, "exec-out", "screencap", "-p"],
            stdout=subprocess.PIPE,
            check=True,
            timeout=30,
        )
        png = result.stdout
        if (
            not png.startswith(PNG_SIGNATURE + b"\x00\x00\x00\x0dIHDR")
            or not png.endswith(PNG_END)
            or len(png) < 45
        ):
            parser.exit(1, "ADB did not return a complete PNG.\n")
        width, height = struct.unpack_from(">II", png, 16)
        if width == 0 or height == 0:
            parser.exit(1, "ADB returned a PNG with invalid dimensions.\n")

        args.output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False) as staging:
            temporary_path = Path(staging.name)
            try:
                staging.write(png)
                staging.close()
                os.replace(temporary_path, args.output)
            finally:
                temporary_path.unlink(missing_ok=True)
    except (OSError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Screenshot capture failed: {error}\n")

    print(f"{args.output} ({width} × {height})")


if __name__ == "__main__":
    main()
