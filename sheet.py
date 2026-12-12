#!/usr/bin/env python3
"""Draws every icon in docs/icons.png, at the size of the IDE and enlarged. Needs rsvg-convert and Pillow."""
import io, subprocess
from PIL import Image, ImageDraw, ImageFont
import build, icons
I = icons.build(build.P)
W = 12
im = Image.new("RGB", (W * 100 + 20, -(-len(I) // W) * 100 + 20), "#" + build.P["panel"])
d = ImageDraw.Draw(im)
try:
    font = ImageFont.truetype("/usr/share/fonts/inter/InterVariable.ttf", 10)
except OSError:
    font = ImageFont.load_default()
for n, (name, (s, _)) in enumerate(I.items()):
    x, y = n % W * 100 + 14, n // W * 100 + 16
    for size, dx in ((48, 8), (16, 64)):
        png = subprocess.run(["rsvg-convert", "-w", str(size)], input=s.encode(), capture_output=True, check=True).stdout
        m = Image.open(io.BytesIO(png)).convert("RGBA")
        im.paste(m, (x + dx, y + 48 - size), m)
    d.text((x + 46, y + 64), name.replace("folder-", "f-"), fill="#" + build.P["punct"], anchor="mm", font=font)
im.save(f"{build.HERE}/docs/icons.png")
