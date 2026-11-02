"""Generate a short MP4 walkthrough (no IDE recording required)."""
from __future__ import annotations

from pathlib import Path

import imageio.v3 as iio
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name("hexstrike-ide-flow.mp4")
W, H = 1280, 720
FPS = 1  # 1 slide per second; hold longer via duplicate frames
HOLD = 4  # seconds per slide

SLIDES = [
    ("HexStrike in the IDE", "What happens when you ask for a scan\n(illustration — not a live Cursor recording)"),
    ("Before chat: YOU start the worker", "Terminal:\n  python hexstrike_server.py --port 8888\n\nBrowser check: /health → healthy"),
    ("Cursor starts MCP (background)", "From .cursor/mcp.json:\n  hexstrike_mcp.py --server http://127.0.0.1:8888\n\nstdio ↔ Cursor | HTTP ↔ Flask"),
    ("You type in chat", "Example:\n  \"Scan 127.0.0.1 — I own this machine.\n   Explain open ports.\""),
    ("IDE LLM reads MCP tools", "It sees nmap_scan, gobuster_scan,\nselect_optimal_tools_ai, …\n\nIt chooses what to call (not all 150 at once)."),
    ("Optional: server intelligence", "If LLM calls select_optimal_tools_ai:\n  IntelligentDecisionEngine picks tools\n\nOther \"12 agents\" are NOT all run every time."),
    ("Tool approval (you)", "Cursor popup:\n  Run nmap_scan?\n\nYou click Allow (alwaysAllow empty = safer)."),
    ("Execution path", "hexstrike_mcp.py\n  → POST /api/tools/nmap\nhexstrike_server.py\n  → subprocess nmap\n  → JSON back to MCP"),
    ("LLM summarizes", "Chat shows plain English:\n  port 22 SSH, 80 HTTP, …\n\nFlask terminal may show logs."),
]


def _font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def render_slide(title: str, body: str) -> Image.Image:
    img = Image.new("RGB", (W, H), (15, 20, 25))
    draw = ImageDraw.Draw(img)
    title_font = _font(42)
    body_font = _font(28)
    draw.rectangle((0, 0, W, 6), fill=(124, 58, 237))
    draw.text((60, 50), title, fill=(251, 191, 36), font=title_font)
    y = 130
    for line in body.split("\n"):
        draw.text((60, y), line, fill=(231, 236, 243), font=body_font)
        y += 38
    return img


def main() -> None:
    frames: list = []
    for title, body in SLIDES:
        arr = __import__("numpy").array(render_slide(title, body))
        for _ in range(FPS * HOLD):
            frames.append(arr)
    iio.imwrite(
        OUT,
        frames,
        fps=FPS,
        codec="libx264",
        pixelformat="yuv420p",
    )
    print(f"Wrote {OUT} ({len(SLIDES)} slides, ~{len(SLIDES) * HOLD}s)")


if __name__ == "__main__":
    main()
