"""Scene 3 - Local minimum, local maximum and saddle point, all at the origin of a morphing surface."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *

f_min = lambda x, y: x * x + y * y
f_max = lambda x, y: -x * x - y * y
f_sad = lambda x, y: x * x - y * y


class Scene3Local(LectureScene):
    KEY = "scene3"
    OFFSET = (3.1, 0.2)

    # --- small helpers keeping construct() readable
    def put(self, tex, y, size=40, color=INK):
        return self.hud(M(tex, size, color), -6.75, y, LEFT)

    def clear(self, *ms):
        self.play(*[Unwrite(m) for m in ms], run_time=0.6)
        self.unhud(*ms)

    def untag(self, t):
        self.remove_fixed_orientation_mobjects(t[1]); self.remove_fixed_orientation_mobjects(t[2]); self.remove(*t)

    def construct(self):
        self.view(phi=40, theta=-50)
        S = Stage(self.C, (-1.8, 1.8), (-1.8, 1.8), (-6.5, 6.5), wx=4.0, wy=4.0, wz=3.4)
        O = S.P(0, 0, 0)                                    # the origin: it never moves on screen
        surf = S.surface(f_min, res=(24, 24)); rim = S.rim(f_min); axes = S.floor_axes(); frame = S.floor_frame()
        xl = self.fo(M("x", 32).move_to(S.P(2.5, -1.8, -6.5))); yl = self.fo(M("y", 32).move_to(S.P(1.8, 2.5, -6.5))); zl = self.fo(M("z", 32).move_to(S.P(1.8, -1.8, 7.0)))
        kicker = self.hud(T("3  ·  LOCAL EXTREMA AND SADDLES", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        title = self.hud(T("Three kinds of critical point", 28, INK, "semi"), -6.75, 3.05, LEFT)

        # ---- cue 0: the bowl
        self.cue(0)
        e1 = self.put(r"f(x,y)=x^2+y^2", 1.8, 46)
        self.add(frame)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.015), Write(e1), run_time=3.0)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], run_time=0.8)

        # ---- cue 1: both partials vanish at the origin
        self.cue(1)
        e2 = self.put(r"f_x=2x,\qquad f_y=2y", 0.7, 40)
        e3 = self.put(r"f(0,0)=0", -0.35, 40)
        t = self.tag(O, "Critical point", self.scr(-1.7, 1.1), "f_x = f_y = 0", ACCENT)
        self.play(Write(e2), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)
        self.play(Write(e3), run_time=1.0)

        # ---- cue 2: local minimum
        self.cue(2)
        e4 = self.put(r"x^2+y^2\ \ge\ 0=f(0,0)", -1.5, 38)
        self.untag(t)
        t = self.tag(O, "Local minimum", self.scr(-1.7, 1.1), "nearby values are larger", ACCENT)
        self.play(Write(e4), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)

        # ---- cue 3: flip it -> local maximum
        self.cue(3)
        self.untag(t); self.clear(e2, e3, e4)
        e5 = self.put(r"f(x,y)=-x^2-y^2", 1.8, 46)
        self.play(Transform(surf, S.surface(f_max, res=(24, 24))), Transform(rim, S.rim(f_max)), ReplacementTransform(e1, e5), run_time=2.4)
        e6 = self.put(r"-x^2-y^2\ \le\ 0=f(0,0)", 0.5, 38)
        t = self.tag(O, "Local maximum", self.scr(-1.7, 1.3), "nearby values are smaller", ACCENT)
        self.play(Write(e6), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.4)

        # ---- cue 4: the saddle g(x,y) = x^2 - y^2
        self.cue(4)
        self.untag(t); self.clear(e6)
        e7 = self.put(r"g(x,y)=x^2-y^2", 1.8, 46)
        self.play(Transform(surf, S.surface(f_sad, res=(24, 24))), Transform(rim, S.rim(f_sad)), ReplacementTransform(e5, e7), run_time=2.4)
        e8 = self.put(r"g_x=2x,\qquad g_y=-2y", 0.7, 40)
        e9 = self.put(r"g(0,0)=0", -0.35, 40)
        t = self.tag(O, "Critical point", self.scr(-1.7, 1.3), "g_x = g_y = 0", ACCENT)
        self.play(Write(e8), Write(e9), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.4)

        # ---- cue 5: cut along x (rises) and along y (falls); rotate the camera to see both profiles
        self.cue(5)
        self.untag(t)
        cx = S.curve(lambda u: (u, 0, f_sad(u, 0)), -1.8, 1.8, color=INK, sw=3.2)
        cy = S.curve(lambda u: (0, u, f_sad(0, u)), -1.8, 1.8, color=INK, sw=3.2)
        self.add(cx, cy)
        a = self.hud(M(r"y=0:\ \ g=x^2\ \ \text{rises}", 36), -6.75, -1.3, LEFT)
        b = self.hud(M(r"x=0:\ \ g=-y^2\ \ \text{falls}", 36), -6.75, -2.1, LEFT)
        self.play(Create(cx), Write(a), run_time=0.8)
        self.move_camera(phi=64 * DEGREES, theta=-90 * DEGREES, run_time=1.6)
        self.wait(0.2)
        self.play(Create(cy), Write(b), run_time=0.8)
        self.move_camera(phi=64 * DEGREES, theta=-8 * DEGREES, run_time=1.8)

        # ---- cue 6: saddle point
        self.cue(6)
        self.move_camera(phi=40 * DEGREES, theta=-50 * DEGREES, run_time=1.8)
        t = self.tag(O, "Saddle point", self.scr(-1.7, 1.3), "neither maximum nor minimum", ACCENT)
        self.play(Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.2)

        self.finish()
