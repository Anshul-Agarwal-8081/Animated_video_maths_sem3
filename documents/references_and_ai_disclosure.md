# References and AI-use disclosure

## References (mathematics)
1. J. Stewart, *Calculus: Early Transcendentals* (Cengage) - section "Maximum and Minimum Values" (Sec. 14.7 in most editions): critical points, second derivative test, absolute extrema on closed bounded sets.
2. G. B. Thomas Jr. et al., *Thomas' Calculus* (Pearson) - section "Extreme Values and Saddle Points" (Sec. 14.7 in most editions).
3. MIT OpenCourseWare, *18.02SC Multivariable Calculus* (lecturer: D. Auroux) - the session on the second derivative test and contour plots; used as the model for the teaching style (geometry first, notation introduced gradually).

Section numbers vary between editions - check the edition you own before quoting them.

## References (tools and assets)
- Manim Community Edition 0.22 - mathematical animation (https://www.manim.community).
- FFmpeg - muxing and loudness measurement. SymPy / NumPy / contourpy - verification and level-curve extraction.
- Kokoro-82M (via `kokoro-onnx`, Apache-2.0) - synthetic English voice `bm_george`. It is a standard library voice; **no real person's voice was cloned or imitated.**
- IBM Plex Sans / Mono (SIL Open Font License 1.1; licence files in `assets/fonts/`).
- Visual style: a Manim re-creation inspired by the "Line-Art Cutaway" style of the Lemo-Opuscar library (paper background, black ink outlines, one accent colour). The library's own Three.js shader pipeline was **not** used; all pictures are drawn by the Manim code in this repository.

## AI-use disclosure
This project was produced with the help of an AI assistant (Claude, made by Anthropic) working inside a sandbox with code-execution tools. The AI:
- drafted the narration script, the scene storyboard, the Manim source code, the build scripts and the documentation;
- ran the code, rendered the video and inspected sample frames (low-resolution previews of every scene were reviewed for layout errors; frame-by-frame review of the final 1080p video was **not** done by the AI - watch the full film before you submit it);
- generated the voice-over audio with a text-to-speech model (the audio is AI-generated).

What was checked, and how:
- Every number shown in the video (critical points, D, f_xx, function values, boundary values, corner gradient) was verified independently with SymPy and a brute-force grid search: `python tools/verify_math.py` (output saved in `documents/math_verification_output.txt`).
- Audio durations, scene lengths, resolution and loudness are checked by `python main.py check`.

What the AI cannot do for you: understand the material on your behalf. Use `documents/viva_notes.md` to be able to explain the mathematics and each part of the code yourself, and edit this disclosure so that it is a true statement of your own use of AI before you submit.

Student: ______________________   Roll no.: ______________   Date: ____________
