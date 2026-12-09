#!/usr/bin/env python3
"""
sync_structure.py — Lite Edition structure check for Vanilla Panorama +.

The Lite Edition has no RespackOpt config: it is a plain resource pack with six
static panorama images for a single Minecraft version. This script therefore:

  * Ensures assets/minecraft/textures/gui/title/background/ exists.
  * Reports which panorama_0..5.png slots are still missing.
  * Reminds you about pack.mcmeta when it is missing.

There is nothing to delete here — replacing the images and bumping pack.mcmeta
is the whole release process.

Usage:
  python sync_structure.py               # check + create missing folders
  python sync_structure.py --dry-run     # show everything, change nothing

Requires Python 3.8+, no third-party packages. Works on Windows/Linux/macOS.
Run it from anywhere — it always operates on the folder it lives in.
"""

import argparse
import sys
from pathlib import Path

BACKGROUND_DIR = Path("assets/minecraft/textures/gui/title/background")
SLOTS = tuple("panorama_%d.png" % i for i in range(6))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check the Lite Edition folder structure.")
    ap.add_argument("--dry-run", action="store_true", help="show actions without writing")
    ap.add_argument("--no-delete", action="store_true",
                    help="accepted for consistency; the Lite script never deletes")
    args = ap.parse_args(argv)

    root = Path(__file__).resolve().parent
    bg = root / BACKGROUND_DIR

    print("=" * 72)
    print("Vanilla Panorama + — LITE edition structure check")
    if args.dry_run:
        print("*** DRY RUN — nothing will be written ***")
    print("=" * 72)

    if bg.is_dir():
        print("\n  ok  %s" % bg.relative_to(root))
    else:
        print("\n  create dir   %s" % bg.relative_to(root))
        if not args.dry_run:
            bg.mkdir(parents=True, exist_ok=True)

    missing = [slot for slot in SLOTS if not (bg / slot).is_file()]
    if missing:
        print("\nMissing panorama images (add/replace these for the release):")
        for slot in missing:
            print("  - %s" % (BACKGROUND_DIR / slot))
    else:
        print("\nAll six panorama slots are present.")

    if not (root / "pack.mcmeta").is_file():
        print("\nReminder: pack.mcmeta is missing.")
    if not (root / "pack.png").is_file():
        print("Reminder: pack.png (pack icon) is missing.")

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
