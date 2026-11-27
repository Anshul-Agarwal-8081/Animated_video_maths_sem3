"""Generate per-scene narration audio + cue timings from documents/narration.json.

    python tools/make_audio.py            # all scenes
    python tools/make_audio.py scene3     # only one scene (timings.json is merged)

Engine: Kokoro-82M via kokoro-onnx (offline, synthetic voice, no real person cloned).
Model files are downloaded once into tools/ (see README). Output per scene:
audio/sceneN.wav (loudness-normalised master), audio/sceneN.mp3, and cue times in audio/timings.json.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, pyloudnorm as pyln

ROOT = Path(__file__).resolve().parent.parent
NARR = json.loads((ROOT / "documents/narration.json").read_text())
V = NARR["voice"]; SR = 24000
TARGET_LUFS = -17.5          # speech-only programme loudness (pyloudnorm); leaves >1 dB true-peak headroom after AAC
(ROOT / "audio").mkdir(exist_ok=True)
tim_path = ROOT / "audio/timings.json"
timings = json.loads(tim_path.read_text()) if tim_path.exists() else {}

only = sys.argv[1:] or list(NARR["scenes"])
from kokoro_onnx import Kokoro
k = Kokoro(str(ROOT / "tools/kokoro-v1.0.onnx"), str(ROOT / "tools/voices-v1.0.bin"))

def trim(a, thr=0.004, keep=int(0.04 * SR)):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0: return a
    return a[max(idx[0] - keep, 0): idx[-1] + keep]

raw = {}
for sc in only:
    t = V["lead_in_s"]; parts = [np.zeros(int(V["lead_in_s"] * SR), dtype=np.float32)]; cues = []
    for i, line in enumerate(NARR["scenes"][sc]["lines"]):
        s, sr = k.create(line["spoken"], voice=V["voice"], speed=V["speed"], lang=V["lang"]); assert sr == SR
        s = trim(s.astype(np.float32)); d = len(s) / SR
        cues.append({"i": i, "start": round(t, 3), "end": round(t + d, 3), "sub": line["sub"]})
        parts.append(s); t += d
        gap = V["pause_s"] if i < len(NARR["scenes"][sc]["lines"]) - 1 else NARR["scenes"][sc].get("tail_s", V["tail_s"])
        parts.append(np.zeros(int(gap * SR), dtype=np.float32)); t += gap
    raw[sc] = np.concatenate(parts)
    timings[sc] = {"duration": round(len(raw[sc]) / SR, 3), "cues": cues}
    print(sc, "raw duration", timings[sc]["duration"], "s")

# One common gain for ALL scenes so loudness is consistent: measure every scene (re-using existing wavs for scenes not regenerated)
allaud = {}
for sc in NARR["scenes"]:
    if sc in raw: allaud[sc] = raw[sc]
    elif (ROOT / f"audio/{sc}.raw.wav").exists(): allaud[sc] = sf.read(ROOT / f"audio/{sc}.raw.wav")[0].astype(np.float32)
for sc, a in raw.items(): sf.write(ROOT / f"audio/{sc}.raw.wav", a, SR)
meter = pyln.Meter(SR); cat = np.concatenate(list(allaud.values()))
gain_db = TARGET_LUFS - meter.integrated_loudness(cat)
g = 10 ** (gain_db / 20)
print(f"programme gain {gain_db:+.2f} dB to reach {TARGET_LUFS} LUFS")
for sc in allaud:
    a = np.tanh(allaud[sc] * g * 0.9) / np.tanh(0.9) if np.abs(allaud[sc]).max() * g > 0.85 else allaud[sc] * g   # gentle soft limiter only if needed
    sf.write(ROOT / f"audio/{sc}.wav", a, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / f"audio/{sc}.wav"), "-codec:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", str(ROOT / f"audio/{sc}.mp3")], check=True)
tim_path.write_text(json.dumps(timings, indent=1))
tot = sum(timings[s]["duration"] for s in NARR["scenes"] if s in timings)
print(f"TOTAL narration timeline: {tot:.1f} s = {int(tot//60)}:{tot%60:04.1f}")
