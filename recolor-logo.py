#!/usr/bin/env python3
"""Recolor the white Operators wordmark to charcoal. Leave the three rings untouched."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets" / "operators-logo.png"
DEST = ROOT / "assets" / "operators-logo-dark.png"
CHARCOAL = (42, 42, 42)
# Rings occupy x=16..230. Wordmark starts after that gap.
WORDMARK_MIN_X = 250


def is_wordmark_pixel(r, g, b, a):
    if a == 0:
        return False
    # Wordmark is white/light with varying alpha. Keep any chromatic pixel.
    if max(r, g, b) - min(r, g, b) > 28:
        return False
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return luminance >= 120


def main():
    image = Image.open(SRC).convert("RGBA")
    pixels = image.load()
    width, height = image.size
    changed = 0
    for y in range(height):
        for x in range(WORDMARK_MIN_X, width):
            r, g, b, a = pixels[x, y]
            if is_wordmark_pixel(r, g, b, a):
                pixels[x, y] = (*CHARCOAL, a)
                changed += 1
    image.save(DEST)
    print(f"Wrote {DEST.relative_to(ROOT)} ({changed} wordmark pixels recolored)")


if __name__ == "__main__":
    main()
