#!/usr/bin/env python3
"""Annotate UI screenshots with clean highlight boxes and optional labels.

Usage:
    python3 annotate.py \
        --input before.png \
        --output annotated.png \
        --box 40,120,620,260,"Updated filter bar" \
        --color "#E11D48"
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Tuple


def parse_box(raw: str) -> Tuple[int, int, int, int, str]:
    """Parse 'x1,y1,x2,y2[,label]' into integer coordinates and optional label."""
    parts = raw.split(",", 4)
    if len(parts) < 4:
        raise argparse.ArgumentTypeError(
            f"Invalid --box value '{raw}'. Expected format: x1,y1,x2,y2[,label]"
        )
    try:
        x1, y1, x2, y2 = (int(p.strip()) for p in parts[:4])
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Coordinates in --box '{raw}' must be integers."
        ) from exc

    if x2 <= x1 or y2 <= y1:
        raise argparse.ArgumentTypeError(
            f"Invalid box dimensions in '{raw}': require x2 > x1 and y2 > y1."
        )

    label = parts[4].strip() if len(parts) == 5 else ""
    return (x1, y1, x2, y2, label)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Draw highlight boxes and optional labels on a UI screenshot."
    )
    parser.add_argument("--input", required=True, help="Path to source image (PNG/JPEG).")
    parser.add_argument("--output", required=True, help="Path to write annotated image.")
    parser.add_argument(
        "--box",
        action="append",
        type=parse_box,
        required=True,
        help="Highlight region as x1,y1,x2,y2[,label]. May be passed multiple times.",
    )
    parser.add_argument(
        "--color",
        default="#E11D48",
        help="Hex stroke/badge color (default: #E11D48).",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=4,
        help="Box border stroke width in pixels (default: 4).",
    )
    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print(
            "Error: Pillow (PIL) is required to annotate screenshots.\n"
            "Install it with:\n"
            "  python3 -m pip install pillow\n"
            "Or skip annotation and share the original screenshot directly.",
            file=sys.stderr,
        )
        return 2

    try:
        image = Image.open(args.input).convert("RGBA")
    except OSError as exc:
        print(f"Error: could not open input image '{args.input}': {exc}", file=sys.stderr)
        return 1

    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    try:
        font = ImageFont.load_default(size=18)
    except TypeError:
        font = ImageFont.load_default()

    for idx, (x1, y1, x2, y2, label) in enumerate(args.box, start=1):
        # Clamp coordinates to image bounds so out-of-range boxes stay visible.
        cx1 = max(0, min(x1, image.width - 1))
        cy1 = max(0, min(y1, image.height - 1))
        cx2 = max(cx1 + 1, min(x2, image.width))
        cy2 = max(cy1 + 1, min(y2, image.height))

        draw.rectangle([cx1, cy1, cx2, cy2], outline=args.color, width=max(1, args.width))

        badge_text = f"{idx}. {label}" if label else str(idx)
        text_bbox = draw.textbbox((0, 0), badge_text, font=font)
        text_w = text_bbox[2] - text_bbox[0]
        text_h = text_bbox[3] - text_bbox[1]

        pad_x, pad_y = 8, 4
        badge_w = text_w + pad_x * 2
        badge_h = text_h + pad_y * 2

        badge_x = cx1
        badge_y = cy1 - badge_h - 4 if cy1 - badge_h - 4 >= 0 else cy1 + 4
        if badge_x + badge_w > image.width:
            badge_x = max(0, image.width - badge_w)

        draw.rectangle(
            [badge_x, badge_y, badge_x + badge_w, badge_y + badge_h],
            fill=args.color,
        )
        draw.text(
            (badge_x + pad_x, badge_y + pad_y),
            badge_text,
            fill="#FFFFFF",
            font=font,
        )

    combined = Image.alpha_composite(image, overlay).convert("RGB")
    try:
        combined.save(args.output)
    except OSError as exc:
        print(f"Error: could not write output image '{args.output}': {exc}", file=sys.stderr)
        return 1

    print(f"Saved annotated screenshot to {args.output} ({len(args.box)} box(es)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
