# Viva notes - mathematics and code

## 1. Mathematics in one page
**Function of two variables** z = f(x, y): the surface above the (x, y) plane. A *critical point* in the interior of the domain is a point where grad f = (f_x, f_y) = (0, 0), or where f_x or f_y does not exist (e.g. the tip of the cone z = sqrt(x^2 + y^2)). Where f is differentiable, grad f = 0 means the tangent plane z = f(a,b) + f_x(a,b)(x-a) + f_y(a,b)(y-b) is horizontal. The gradient points in the direction of steepest ascent.

**Second derivative test** (f has continuous second partials at the critical point): D = f_xx f_yy - (f_xy)^2.
- D > 0 and f_xx > 0: local minimum. D > 0 and f_xx < 0: local maximum. D < 0: saddle point. D = 0: no conclusion (e.g. x^4 + y^4 has a minimum at the origin, -x^4 - y^4 a maximum, x^3 + y^3 neither - the test cannot tell them apart).
*Why it works:* near a critical point f ~ f(a,b) + (1/2)[f_xx dx^2 + 2 f_xy dx dy + f_yy dy^2]. The quadratic form is positive definite when D > 0 and f_xx > 0 (a bowl), negative definite when D > 0 and f_xx < 0 (a dome), and indefinite when D < 0 (a saddle: it takes both signs).

**Scene 3 examples** - all three have the origin as the only critical point:
- f = x^2 + y^2: f_x = 2x, f_y = 2y, f_xx = f_yy = 2, f_xy = 0, D = 4 > 0, f_xx > 0 -> local (and absolute) minimum, f(0,0) = 0.
- f = -x^2 - y^2: D = 4 > 0, f_xx = -2 < 0 -> local maximum.
- g = x^2 - y^2: g_xx = 2, g_yy = -2, D = -4 < 0 -> saddle. Along y = 0, g = x^2 (up); along x = 0, g = -y^2 (down).

**Contours** are the curves f(x,y) = c. x^2 + y^2 = c: circles; values grow outward (min). -x^2 - y^2 = c: same circles, values fall outward (max). x^2 - y^2 = c: hyperbolas; c = 0 gives the lines y = +-x; two opposite sides high, two low (saddle).

**Scene 5** f = x^4 - 2x^2 + y^4 - 2y^2 on [-2,2]^2.
- f_x = 4x(x^2 - 1), f_y = 4y(y^2 - 1) -> x, y in {-1, 0, 1}: nine critical points. f_xx = 12x^2 - 4, f_yy = 12y^2 - 4, f_xy = 0.
- (0,0): D = (-4)(-4) = 16 > 0, f_xx = -4 < 0 -> local max, f = 0.
- (+-1,+-1): D = 8*8 = 64 > 0, f_xx = 8 > 0 -> local min, f = 1 - 2 + 1 - 2 = -2.
- (0,+-1), (+-1,0): D = (-4)(8) = -32 < 0 -> saddles, f = -1.
- Boundary, e.g. x = 2: f(2,y) = 8 + y^4 - 2y^2, largest at y = +-2 (value 16), smallest 7 at y = +-1. Corners: f(+-2,+-2) = 16 + ... = 16 - 8 + 16 - 8 = 16. grad f(2,2) = (4*2*3, 4*2*3) = (24, 24) != 0.
- Candidates: 0, -2, -1 (interior), 7..16 (boundary). Absolute max 16 at the four corners (**not** a critical point - hence the boundary must be checked); absolute min -2 at the four interior minima. The absolute minimum is a local minimum; the absolute maximum is not a critical point at all.

**Scene 6 worked example** h = x^3 + y^3 - 3xy: h_x = 3x^2 - 3y, h_y = 3y^2 - 3x -> y = x^2, x = y^2 -> x^4 = x -> x = 0 or 1 (real). h_xx = 6x, h_yy = 6y, h_xy = -3. (0,0): D = 0 - 9 = -9 -> saddle. (1,1): D = 36 - 9 = 27 > 0, h_xx = 6 > 0 -> local min, h = 1 + 1 - 3 = -1.

## 2. Code map (what to say if asked)
- `documents/narration.json` - all sentences (spoken form + subtitle form). `tools/make_audio.py` turns them into audio and records when each sentence starts (`audio/timings.json`).
- `common.py` - the shared look. `Stage` maps maths coordinates to Manim world coordinates; `LectureScene.cue(i)` waits until sentence i starts (so pictures follow the voice) and shows the subtitle; `finish()` holds until the narration ends so every scene has exactly the length of its audio.
- Surfaces are Manim `Surface` objects with a paper-coloured fill and thin grey edges. Manim draws faces back-to-front (painter's algorithm), so the fill hides the lines behind it - that is the "hidden line" line-art look. Curves, dots and labels are drawn on top.
- Contours: `contour_paths` runs marching squares (`contourpy`) on a 241x241 grid. The same curve is drawn twice: as a 3D polyline at height z = c on the surface, and flat in the 2D panel.
- Camera: the object is built around the point the camera looks at (`frame_center`), so it stays on the right of the screen while the camera orbits it; HUD text is shifted by the same constant to compensate.
- `main.py` renders each scene class, concatenates the scene videos and the scene audio, muxes with FFmpeg and checks the result.

## 3. Likely questions
- *Why can an absolute maximum be missing from the critical points?* The theorem (extreme value theorem) guarantees an absolute max/min on a closed bounded region, but it can be on the boundary where grad f != 0.
- *Why does D < 0 mean saddle?* Quadratic form indefinite -> takes both signs near the point.
- *What if D = 0?* Look at higher-order terms or at the function along curves (e.g. x^4 + y^4 min; -x^4 - y^4 max; x^3 + y^3 neither).
- *Why a constant offset in the camera code?* Manim's `frame_center` is both the pivot of the 3D rotation and a 2D pan of the whole image.
