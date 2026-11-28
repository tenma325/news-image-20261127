"""One day of world news, folded into a single square picture.

The artwork is a newspaper-collage illustration built around a globe
labelled "27 NOVEMBER 2026". Six panels orbit that globe, one per story:
top-left, a drone hangs over the Kuwait City skyline beside two small
Italian flags, for the drone attack in Kuwait that killed two Italians
while Iran denied any role. Top-right, a Thanksgiving nor'easter lashes
a row of darkened American houses, the storm that cut power to nearly
a million homes and postponed the Macy's parade. Middle-right, the map
of Ukraine looms over two suited leaders shaking hands, as Trump urged
Putin to pull back, Kyiv warned of a new Russian mass strike, and the
EU deadlocked over a 45 billion euro loan. Bottom-right, a Saudi
refinery breathes a single plume of smoke for the strike on Aramco's
Jazan plant that killed one worker. Bottom-centre, a Frankfurt bank
tower gets a fresh nameplate hoisted by crane, marking Pablo Hernandez
de Cos as the next ECB president. Bottom-left, a parliament building
faces a balance scale tipped by two tiny chairs, because New Zealand's
coalition fell exactly one seat short of a majority.

The program's whole job is courier work: carry entry.png to the output
folder byte-for-byte. Any recompression, resizing, or "helpful" touch
would only blur the ink, so the file is checked and copied, never edited.
Read clockwise or counter-clockwise, the collage still tells the same
day: a world arguing, storming, mourning, and counting its chairs.
The balance scale earns a second look: it is a majority weighed as
furniture, tipped not by argument but by two empty chairs — the seats
Wellington's coalition needed and never won, drawn at their true size.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
EXPECTED_BYTES = 711094
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def collage_source_is_sound(path):
    """Return True when *path* is exactly the PNG this entry ships."""
    try:
        if os.path.getsize(path) != EXPECTED_BYTES:
            return False
        with open(path, "rb") as handle:
            return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def pick_delivery_path():
    """Choose where the picture lands, honouring overrides and fallbacks."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return override
    preferred = os.path.join(os.sep + "output", "entry.png")
    preferred_dir = os.path.dirname(preferred)
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        if os.access(preferred_dir, os.W_OK):
            return preferred
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output", "entry.png")


def fingerprint_of(path):
    """Return the first 16 hex characters of the file's SHA-256 digest."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def main():
    if not collage_source_is_sound(SOURCE_PATH):
        print(
            "error: entry.png next to main.py is missing or is not the "
            f"expected {EXPECTED_BYTES}-byte PNG",
            file=sys.stderr,
        )
        return 1
    destination = pick_delivery_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(SOURCE_PATH, destination)
    print(f"delivered {destination} sha256:{fingerprint_of(destination)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
