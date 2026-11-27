"""Generate assets/paper_grid.png: warm paper, 40 px grid at ~4 % ink, small registration crosses every 200 px."""
from pathlib import Path
from PIL import Image, ImageDraw
W, H = 1920, 1080
img = Image.new("RGB", (W, H), "#F6F5F0"); d = ImageDraw.Draw(img, "RGBA")
for x in range(0, W + 1, 40): d.line([(x, 0), (x, H)], fill=(20, 20, 20, 10), width=1)
for y in range(0, H + 1, 40): d.line([(0, y), (W, y)], fill=(20, 20, 20, 10), width=1)
for x in range(0, W + 1, 200):
    for y in range(0, H + 1, 200):
        d.line([(x - 6, y), (x + 6, y)], fill=(20, 20, 20, 40), width=1); d.line([(x, y - 6), (x, y + 6)], fill=(20, 20, 20, 40), width=1)
out = Path(__file__).resolve().parent.parent / "assets/paper_grid.png"; out.parent.mkdir(exist_ok=True); img.save(out); print("wrote", out)
