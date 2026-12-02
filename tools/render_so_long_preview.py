#!/usr/bin/env python3
"""Render a static preview of so_long from the actual .ber map and 32x32 XPM tiles.

The game at HEAD (f932e6b) uses TILE_SIZE 32, ./textures/*.xpm, and direct
per-tile mlx_put_image_to_window calls. This script reproduces the initial
frame from the same assets; it is a static preview, not a live screenshot.
"""

from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageColor

ROOT = Path(__file__).resolve().parents[1]
SO_LONG = ROOT.parent / "so_long" / "so_long"
MAP_PATH = SO_LONG / "maps" / "simple.ber"
TEX_DIR = SO_LONG / "textures"
OUT_PATH = ROOT / "docs" / "assets" / "img" / "so-long-preview.png"

TILE = 32
SCALE = 4
FRAME = 14
FRAME_COLOR = (13, 21, 38, 255)


def parse_xpm(path: Path) -> Image.Image:
    text = path.read_text(encoding="utf-8", errors="replace")
    strings = re.findall(r'"([^"]*)"', text)
    if not strings:
        raise ValueError(f"no XPM strings in {path}")

    width, height, ncolors, cpp = map(int, strings[0].split())
    color_lines = strings[1 : 1 + ncolors]
    pixel_lines = strings[1 + ncolors : 1 + ncolors + height]
    if len(pixel_lines) != height:
        raise ValueError(f"{path}: expected {height} pixel rows, got {len(pixel_lines)}")

    colors: dict[str, tuple[int, int, int, int]] = {}
    for line in color_lines:
        key = line[:cpp]
        parts = line[cpp:].split()
        if "c" not in parts:
            continue
        value = parts[parts.index("c") + 1]
        if value.lower() == "none":
            colors[key] = (0, 0, 0, 0)
        else:
            rgb = ImageColor.getrgb(value)
            colors[key] = (*rgb[:3], 255)

    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    pixels = image.load()
    for y, row in enumerate(pixel_lines):
        for x in range(width):
            key = row[x * cpp : (x + 1) * cpp]
            pixels[x, y] = colors.get(key, (0, 0, 0, 0))
    return image


def load_map(path: Path) -> list[str]:
    rows = [line.rstrip("\n\r") for line in path.read_text(encoding="utf-8").splitlines()]
    rows = [row for row in rows if row]
    if not rows:
        raise ValueError("empty map")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("map is not rectangular")
    return rows


def render() -> Image.Image:
    rows = load_map(MAP_PATH)
    tiles = {name: parse_xpm(TEX_DIR / f"{name}.xpm") for name in ["floor", "wall", "player", "collectible", "exit"]}

    map_w, map_h = len(rows[0]), len(rows)
    canvas = Image.new("RGBA", (map_w * TILE, map_h * TILE), (0, 0, 0, 0))

    player = None
    for y, row in enumerate(rows):
        for x, char in enumerate(row):
            canvas.alpha_composite(tiles["floor"], (x * TILE, y * TILE))
            if char == "1":
                canvas.alpha_composite(tiles["wall"], (x * TILE, y * TILE))
            elif char == "E":
                canvas.alpha_composite(tiles["exit"], (x * TILE, y * TILE))
            elif char == "C":
                canvas.alpha_composite(tiles["collectible"], (x * TILE, y * TILE))
            elif char == "P":
                player = (x, y)

    if player is None:
        raise ValueError("map has no player")
    canvas.alpha_composite(tiles["player"], (player[0] * TILE, player[1] * TILE))

    canvas = canvas.resize(
        (canvas.width * SCALE, canvas.height * SCALE), Image.Resampling.NEAREST
    )

    framed = Image.new(
        "RGBA",
        (canvas.width + FRAME * 2, canvas.height + FRAME * 2),
        FRAME_COLOR,
    )
    framed.alpha_composite(canvas, (FRAME, FRAME))
    return framed


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    image = render()
    image.save(OUT_PATH, optimize=True)
    print(f"wrote {OUT_PATH} ({image.width}x{image.height})")


if __name__ == "__main__":
    main()
