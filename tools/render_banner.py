"""Render from repo root: python3 tools/render_banner.py /path/to/monospace.ttf (Pillow required)."""
import json
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

assets = Path("assets")
data = json.loads((assets / "benchmark-output.json").read_text())
streams = [json.dumps({name: hits}, indent=1).splitlines() for name, hits in data.items()]
font = lambda n: ImageFont.truetype(sys.argv[1], n)
mono, label, title = font(12), font(14), font(52)
rng = random.Random(21)
lanes = [(x, rng.randrange(320), rng.choice((4, 6, 8)), streams[i % len(streams)])
         for i, x in enumerate(range(4, 1000, 165))]
base = Image.new("RGB", (1000, 320))
d = ImageDraw.Draw(base)
for y in range(320):
    d.line((0, y, 999, y), fill=(13 + y // 28, 7, 24 + y // 16))
for y in range(4, 320, 8):
    d.line((0, y, 999, y), fill=(28, 12, 43))

frames = []
for step in range(36):
    im = base.copy()
    d = ImageDraw.Draw(im)
    for i, (x, offset, speed, lines) in enumerate(lanes):
        for j, line in enumerate(lines):
            y = (offset + step * speed + 16 * j) % 350 - 16
            color = ((122, 48, 101), (244, 110, 204)) if i % 2 == 0 else ((78, 45, 135), (171, 123, 250))
            d.text((x, y), line, font=mono, fill=color[int((j + step // 7) % 5 == 0)])
    d.rounded_rectangle((64, 79, 640, 245), radius=12, fill=(18, 9, 32),
                        outline=(164, 80, 211), width=2)
    d.text((91, 99), "CITED KNOWLEDGE BENCH  /  JSON REPLAY", font=label, fill=(250, 139, 222))
    d.text((86, 121), "CloudLab Works", font=title, fill=(255, 232, 251))
    d.text((91, 203), "EVIDENCE OVER CLAIMS", font=label, fill=(208, 166, 255))
    frames.append(im)
# One 4.32-second pass, no loop.
frames[0].save(assets / "json-rain.gif", save_all=True, append_images=frames[1:], duration=120, optimize=True)
