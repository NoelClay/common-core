#!/usr/bin/env python3
"""Generate the 1200x630 Open Graph card for the portfolio."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets" / "img" / "og-image.png"

FONT_BOLD = Path("/home/namykim/.local/share/fonts/Pretendard/public/static/Pretendard-Bold.ttf")
FONT_MEDIUM = Path("/home/namykim/.local/share/fonts/Pretendard/public/static/Pretendard-Medium.ttf")
FONT_MONO = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")

W, H = 1200, 630
INK = (13, 21, 38)
TEXT = (229, 231, 235)
MUTED = (148, 163, 184)
BLUE = (59, 130, 246)
GOLD = (251, 191, 36)


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size=size)


def main() -> None:
    image = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(image)

    # Subtle grid
    for x in range(0, W, 60):
        draw.line([(x, 0), (x, H)], fill=(255, 255, 255, 8), width=1)
    for y in range(0, H, 60):
        draw.line([(0, y), (W, y)], fill=(255, 255, 255, 8), width=1)

    # Accent glow / blocks
    draw.ellipse([(880, -180), (1360, 260)], fill=(29, 78, 216))
    draw.rectangle([(0, H - 10), (W, H)], fill=BLUE)
    draw.text((72, 64), "42 GYEONGSAN  /  COMMON CORE", font=font(FONT_MONO, 20), fill=MUTED)

    draw.text((72, 112), "Namyoung Kim", font=font(FONT_BOLD, 92), fill=TEXT)
    draw.text(
        (72, 226),
        "Systems-minded C developer",
        font=font(FONT_MEDIUM, 38),
        fill=(203, 213, 225),
    )
    draw.text(
        (72, 286),
        "Memory, processes, algorithms, graphics.",
        font=font(FONT_MEDIUM, 26),
        fill=MUTED,
    )
    draw.line([(72, 342), (640, 342)], fill=BLUE, width=3)

    pills = [
        ("7 projects", BLUE),
        ("Milestone 0-2", (148, 163, 184)),
        ("2 x 125", GOLD),
        ("Exam 100", (134, 239, 172)),
    ]
    x = 72
    y = 378
    for label, color in pills:
        f = font(FONT_MONO, 19)
        bbox = draw.textbbox((0, 0), label, font=f)
        width = bbox[2] - bbox[0] + 34
        draw.rounded_rectangle([(x, y), (x + width, y + 48)], radius=24, outline=(51, 65, 85), width=2)
        draw.text((x + 17, y + 12), label, font=f, fill=color)
        x += width + 12

    draw.text(
        (72, 492),
        "libft  /  ft_printf  /  get_next_line  /  born2beroot",
        font=font(FONT_MEDIUM, 24),
        fill=(148, 163, 184),
    )
    draw.text(
        (72, 526),
        "push_swap  /  pipex  /  so_long",
        font=font(FONT_MEDIUM, 24),
        fill=(148, 163, 184),
    )
    draw.text(
        (72, 572),
        "noelclay.github.io/common-core",
        font=font(FONT_MONO, 20),
        fill=(147, 197, 253),
    )

    # Large decorative 42
    draw.text((930, 390), "42", font=font(FONT_BOLD, 230), fill=(30, 41, 59))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, optimize=True)
    print(f"wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()
