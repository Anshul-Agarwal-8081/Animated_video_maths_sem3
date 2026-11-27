"""Build documents/storyboard.pdf (cover + six scene pages) from the rendered scene videos, timings and narration."""
import json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parent.parent
N = json.loads((R / "documents/narration.json").read_text())["scenes"]
TM = json.loads((R / "audio/timings.json").read_text())
FONT = lambda s, b=False: ImageFont.truetype(str(R / "assets/fonts" / ("IBMPlexSans-SemiBold.ttf" if b else "IBMPlexSans-Regular.ttf")), s)
MONO = lambda s: ImageFont.truetype(str(R / "assets/fonts/IBMPlexMono-Regular.ttf"), s)
W, H = 1754, 1240            # A4 landscape at 150 dpi
INK, PAPER, GRAPH, ACC = (20, 20, 20), (246, 245, 240), (90, 89, 85), (255, 77, 26)

PLAN = {
 "scene1": ("Hook and Motivation", "Camera slowly orbits a mountain-and-valley surface. Peak and valley are labelled. Equation z = f(x, y) is written; a dashed stem shows (x, y) on the ground and z above it.", [8, 15, 23]),
 "scene2": ("Critical Points and the Gradient", "Bowl z = x^2 + y^2. Slice curves show f_x and f_y; the gradient arrow points uphill. A tangent plane slides to the bottom and becomes horizontal (grad f = 0). The surface morphs into a cone: no tangent plane at the tip.", [12, 30, 42]),
 "scene3": ("Local Maxima, Minima and Saddle Points", "One fixed origin dot while the surface morphs: bowl (local minimum) -> dome (local maximum) -> saddle. The camera orbits the saddle to show it rising along x and falling along y.", [10, 27, 40]),
 "scene4": ("Contour Plots", "Level curves are lifted onto the surface, dropped to the floor and shown in a 2D panel beside the 3D surface for the bowl (circles), the dome (circles, values falling) and the saddle (hyperbolas, level 0 = crossing lines).", [10, 28, 42]),
 "scene5": ("Absolute Extrema", "f = x^4 - 2x^2 + y^4 - 2y^2 on [-2, 2]^2: nine critical points, the second derivative test row by row, then the boundary: corners give 16 although grad f != 0. Absolute max 16 at the corners, absolute min -2.", [14, 55, 80]),
 "scene6": ("Worked Example, Summary and Credits", "Worked example h = x^3 + y^3 - 3xy (saddle at the origin, local minimum at (1,1)). The D-test rules. Closing advice for closed regions. Ruled end card with references and AI-use disclosure.", [20, 46, 70]),
}

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def frame(scene, t):
    p = f"/tmp/_sb_{scene}_{t}.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(R / f"output/scenes/{scene}.mp4"), "-frames:v", "1", "-vf", "scale=620:-1", p], check=True)
    return Image.open(p)

pages = []
cover = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(cover)
d.text((90, 90), "M3 · LINEAR ALGEBRA AND CALCULUS", font=MONO(24), fill=GRAPH)
d.text((90, 140), "Maxima and Minima - six-scene storyboard", font=FONT(60, True), fill=INK)
d.text((90, 235), "Critical points, local extrema and absolute extrema of functions of two variables", font=FONT(30), fill=GRAPH)
y = 340; tot = 0
d.text((90, y), "SCENE", font=MONO(22), fill=ACC); d.text((200, y), "TITLE", font=MONO(22), fill=ACC); d.text((1250, y), "TIME", font=MONO(22), fill=ACC); y += 50
for k, (title, _, _) in PLAN.items():
    dur = TM[k]["duration"]; tot += dur
    d.line([(90, y - 8), (W - 90, y - 8)], fill=(200, 200, 196), width=1)
    d.text((90, y), k[-1], font=FONT(34, True), fill=INK); d.text((200, y), title, font=FONT(34), fill=INK); d.text((1250, y), f"{dur:5.1f} s", font=MONO(30), fill=INK); y += 70
d.line([(90, y - 8), (W - 90, y - 8)], fill=INK, width=3)
d.text((200, y + 10), "Total", font=FONT(34, True), fill=INK); d.text((1250, y + 10), f"{int(tot // 60)}:{tot % 60:04.1f}", font=MONO(30), fill=INK)
d.text((90, 1090), "1920 x 1080 · 16:9 · MP4 · English synthetic voice-over · built with Manim Community Edition", font=FONT(24), fill=GRAPH)
pages.append(cover)

for k, (title, desc, times) in PLAN.items():
    pg = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(pg)
    d.text((70, 50), f"SCENE {k[-1]}", font=MONO(24), fill=ACC)
    d.text((70, 90), title, font=FONT(54, True), fill=INK)
    d.text((W - 400, 60), f"duration {TM[k]['duration']:.1f} s", font=MONO(28), fill=GRAPH)
    for i, t in enumerate(times):
        im = frame(k, t); x = 70 + i * 560
        pg.paste(im.resize((520, int(520 * im.height / im.width))), (x, 190)); d.rectangle([x, 190, x + 520, 190 + int(520 * im.height / im.width)], outline=INK, width=2)
        d.text((x, 190 + int(520 * im.height / im.width) + 8), f"t = {t} s", font=MONO(20), fill=GRAPH)
    y = 560
    d.text((70, y), "WHAT HAPPENS", font=MONO(22), fill=ACC); y += 36
    for ln in wrap(d, desc, FONT(28), W - 140): d.text((70, y), ln, font=FONT(28), fill=INK); y += 38
    y += 20; d.text((70, y), "NARRATION (spoken form)", font=MONO(22), fill=ACC); y += 36
    for i, l in enumerate(N[k]["lines"]):
        for j, ln in enumerate(wrap(d, f"{i + 1}. " + l["spoken"], FONT(22), W - 140)):
            if y < H - 50: d.text((70, y), ln, font=FONT(22), fill=GRAPH); y += 30
    pages.append(pg)

out = R / "documents/storyboard.pdf"
pages[0].save(out, "PDF", resolution=150, save_all=True, append_images=pages[1:]); print("wrote", out, len(pages), "pages")
