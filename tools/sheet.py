"""Contact sheet: python tools/sheet.py video.mp4 out.png t1 t2 ... (seconds)"""
import subprocess, sys
from PIL import Image
v, out, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
ims = []
for t in ts:
    p = f"/tmp/_f_{t}.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", t, "-i", v, "-frames:v", "1", p], check=True)
    ims.append(Image.open(p))
w, h = ims[0].size; cols = 2; rows = (len(ims) + 1) // 2
sh = Image.new("RGB", (w * cols, h * rows), "white")
for i, im in enumerate(ims): sh.paste(im, ((i % cols) * w, (i // cols) * h))
sh.save(out); print(sh.size)
