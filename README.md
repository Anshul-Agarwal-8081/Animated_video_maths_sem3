# M3 - Maxima and Minima (Manim animation)

A narrated, 16:9 / 1920x1080 mathematics lecture video (about 5 min 25 s) for the course *Linear Algebra and Calculus (M3)*:
critical points and the gradient, local maxima / minima / saddle points, the second derivative test, contour plots, and absolute extrema on a closed square.
Everything - pictures, voice-over timing, subtitles - is generated from the source in this repository.

Look: a Manim re-creation of a "line-art cutaway" paper-and-ink style (black outlines, hidden-line surfaces, one orange accent reserved for critical points and the gradient). See `common.py`.

## Folder layout
```
main.py                      build pipeline (audio | render | mux | check | all)
common.py                    shared style + helpers (Stage, LectureScene, tags, hatch, contours)
scenes/scene1..6_*.py        the six Manim scenes (one class each)
documents/narration.json     all narration (spoken form + subtitle) - single source of truth
documents/narration_script.md, storyboard.pdf, references_and_ai_disclosure.md, viva_notes.md, math_verification_output.txt
audio/sceneN.mp3 (+ .wav)    scene voice-overs;  audio/timings.json = when each sentence starts
tools/                       make_audio.py, verify_math.py, make_paper.py, make_docs.py, make_storyboard.py, sheet.py, get_voice_model.sh
assets/                      paper_grid.png, fonts/ (IBM Plex, SIL OFL)
output/final_video.mp4       the finished film
```

## Setup
System packages (Ubuntu / Debian shown; on macOS use Homebrew: `brew install ffmpeg cairo pango pkg-config` and MacTeX or `brew install --cask basictex` + `dvisvgm`):
```
sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended cm-super dvisvgm
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
sh tools/get_voice_model.sh          # ~350 MB Kokoro voice model (only needed to regenerate audio)
```

## Build
```
python tools/verify_math.py          # independent check of every number used in the video
python main.py audio                 # narration -> audio/*.mp3 and audio/timings.json   (skip: audio is already in the repo)
python main.py render                # all six scenes at 1920x1080, 24 fps  (one scene: python main.py render scene3)
python main.py render --preview      # fast 854x480 preview
python main.py mux                   # -> output/final_video.mp4
python main.py check                 # duration / resolution / audio / loudness / sync report
```
Rendering on a single CPU core without GPU took roughly 25-35 minutes for the whole film.

## How picture and voice stay together
`tools/make_audio.py` synthesises every sentence separately, joins them with fixed pauses and records the start/end time of each sentence in `audio/timings.json`.
In each scene, `self.cue(i)` waits until sentence *i* starts and shows its subtitle; `self.finish()` holds the last frame until the narration ends. If an animation is too long for its sentence, the build prints a `[sync] ... late by` warning.
To change the wording: edit `documents/narration.json`, run `python main.py audio`, re-render the affected scene, run `python main.py mux`.

## Honest notes and limitations
- Voice: Kokoro-82M, a synthetic neural voice (`bm_george`). It is clear and calm but not human; the maths is written as spoken words to avoid mispronunciation. If you later record your own voice, replace `audio/sceneN.wav` and `timings.json` (or re-time the cues).
- Style: Manim cannot reproduce the edge-detection shader of the original style; hidden lines come from filled faces drawn back-to-front. Curves, dots and labels are drawn on top of surfaces, so a marker on the far side of a surface can look "in front" - camera angles were chosen to avoid this.
- Background music and sound effects were deliberately left out to keep the narration clear.
- Section numbers of the textbook references vary by edition. Edit `documents/references_and_ai_disclosure.md` (and the end card in `scenes/scene6_conclusion.py`: name, roll number, date) before submission.
- GitHub: initialise a repository in this folder (`git init`, add, commit) and push to a public repo; `.gitignore` excludes build caches and the 350 MB voice model. The final video can be attached as a release asset if it is too big for the repo.
- Read `documents/viva_notes.md` - it explains the mathematics and the code in the way you can use in the viva.
