"""Generate documents/narration_script.md from documents/narration.json + audio/timings.json (single source of truth)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent.parent
N = json.loads((R / "documents/narration.json").read_text())
T = json.loads((R / "audio/timings.json").read_text()) if (R / "audio/timings.json").exists() else {}
V = N["voice"]
out = ["# Narration script - M3: Maxima and Minima", "",
       f"Voice: **{V['engine']}**, preset `{V['voice']}` (British English, synthetic - no real person is cloned), speed {V['speed']}.",
       "Mathematics is written the way it is *spoken* (e.g. \"f of x comma y equals x squared plus y squared\") so the TTS engine reads it correctly.",
       "`documents/narration.json` is the single source: it drives the audio (`tools/make_audio.py`), the on-screen subtitles and this file.", ""]
total = 0
for k, s in N["scenes"].items():
    d = T.get(k, {}).get("duration"); total += d or 0
    out += [f"## {k.replace('scene', 'Scene ')} - {s['title']}" + (f"  ({d:.1f} s)" if d else ""), "",
            "| # | time (s) | spoken text (TTS input) | on-screen subtitle |", "|---|---|---|---|"]
    for i, l in enumerate(s["lines"]):
        c = T.get(k, {}).get("cues", [None] * 99)[i]
        tm = f"{c['start']:.1f}-{c['end']:.1f}" if c else ""
        out.append(f"| {i + 1} | {tm} | {l['spoken']} | {l['sub']} |")
    out.append("")
if total: out += [f"**Total narration timeline: {total:.1f} s = {int(total // 60)}:{total % 60:04.1f}**", ""]
(R / "documents/narration_script.md").write_text("\n".join(out)); print("wrote documents/narration_script.md")
