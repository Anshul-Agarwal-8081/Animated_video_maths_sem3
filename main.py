#!/usr/bin/env python3
"""Build pipeline for the M3 Maxima & Minima film.

    python main.py audio                 # narration  -> audio/sceneN.mp3 + audio/timings.json
    python main.py render [scene ...]    # Manim      -> output/scenes/sceneN.mp4   (1920x1080, 24 fps)
    python main.py render --preview      # quick 854x480 preview render
    python main.py mux                   # FFmpeg     -> output/final_video.mp4
    python main.py check                 # verify duration / resolution / audio / sync against timings.json
    python main.py all                   # audio + render + mux + check
"""
import json, subprocess, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
SCENES = {  # key: (file, class)
    "scene1": ("scenes/scene1_intro.py", "Scene1Intro"),
    "scene2": ("scenes/scene2_critical_points.py", "Scene2Critical"),
    "scene3": ("scenes/scene3_local_extrema.py", "Scene3Local"),
    "scene4": ("scenes/scene4_contours.py", "Scene4Contours"),
    "scene5": ("scenes/scene5_absolute_extrema.py", "Scene5Absolute"),
    "scene6": ("scenes/scene6_conclusion.py", "Scene6Conclusion"),
}
FPS = 24


def run(cmd, **kw):
    print("$", " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, check=True, **kw)


def probe(path, entries, stream=None):
    cmd = ["ffprobe", "-v", "error"] + (["-select_streams", stream] if stream else []) + ["-show_entries", entries, "-of", "json", str(path)]
    return json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)


def audio():
    run([sys.executable, str(ROOT / "tools/make_audio.py")])


def render(keys, preview=False):
    (OUT / "scenes").mkdir(parents=True, exist_ok=True)
    for k in keys:
        f, cls = SCENES[k]
        q = ["-ql"] if preview else ["-r", "1920,1080", "--fps", str(FPS)]
        run(["manim", *q, "--media_dir", str(OUT / "media"), "-o", f"{k}.mp4", str(ROOT / f), cls])
        res = "480p15" if preview else f"1080p{FPS}"
        shutil.copy(OUT / "media/videos" / Path(f).stem / res / f"{k}.mp4", OUT / "scenes" / (f"{k}_preview.mp4" if preview else f"{k}.mp4"))


def mux():
    tm = json.loads((ROOT / "audio/timings.json").read_text())
    lst = OUT / "concat_video.txt"; lst.write_text("".join(f"file 'scenes/{k}.mp4'\n" for k in SCENES))
    wavs = OUT / "concat_audio.txt"; wavs.write_text("".join(f"file '{(ROOT / 'audio' / (k + '.wav')).as_posix()}'\n" for k in SCENES))
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(OUT / "video_only.mp4")])
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(wavs), "-af", "alimiter=limit=0.84:level=disabled", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(OUT / "audio_all.m4a")])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(OUT / "video_only.mp4"), "-i", str(OUT / "audio_all.m4a"),
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", str(OUT / "final_video.mp4")])


def check():
    tm = json.loads((ROOT / "audio/timings.json").read_text()); ok = True
    expected = sum(tm[k]["duration"] for k in SCENES)
    for k in SCENES:
        p = OUT / "scenes" / f"{k}.mp4"
        if not p.exists(): print("MISSING", p); ok = False; continue
        d = float(probe(p, "format=duration")["format"]["duration"])
        flag = "ok" if abs(d - tm[k]["duration"]) < 0.15 else "MISMATCH"
        ok &= flag == "ok"; print(f"{k}: video {d:7.2f}s  narration {tm[k]['duration']:7.2f}s  {flag}")
    fv = OUT / "final_video.mp4"
    if not fv.exists(): print("final_video.mp4 missing"); return False
    v = probe(fv, "stream=width,height,r_frame_rate,codec_name,pix_fmt,display_aspect_ratio", "v:0")["streams"][0]
    a = probe(fv, "stream=codec_name,sample_rate,channels", "a:0")["streams"][0]
    dur = float(probe(fv, "format=duration")["format"]["duration"])
    print(f"final: {v['width']}x{v['height']} {v['codec_name']} {v['pix_fmt']} {v['r_frame_rate']} fps | audio {a['codec_name']} {a['sample_rate']} Hz x{a['channels']} | {dur:.2f}s = {int(dur//60)}:{dur%60:05.2f}")
    ok &= (v["width"], v["height"]) == (1920, 1080) and dur < 420 and abs(dur - expected) < 1.0
    r = subprocess.run(["ffmpeg", "-i", str(fv), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary"):] if "Summary" in r else r[-400:]
    print("loudness summary:\n" + tail)
    print("RESULT:", "PASS" if ok else "FAIL"); return ok


if __name__ == "__main__":
    a = sys.argv[1:]; cmd = a[0] if a else "all"; rest = [x for x in a[1:] if not x.startswith("--")]
    keys = rest or list(SCENES)
    if cmd in ("audio", "all"): audio()
    if cmd in ("render", "all"): render(keys, preview="--preview" in a)
    if cmd in ("mux", "all"): mux()
    if cmd in ("check", "all"): sys.exit(0 if check() else 1)
