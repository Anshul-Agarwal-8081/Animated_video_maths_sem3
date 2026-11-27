"""Scene 5 - Absolute extrema of f = x^4 - 2x^2 + y^4 - 2y^2 on the closed square [-2, 2] x [-2, 2].
All numbers on screen were verified independently in tools/verify_math.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *


def f(x, y):
    return x ** 4 - 2 * x ** 2 + y ** 4 - 2 * y ** 2


class Scene5Absolute(LectureScene):
    KEY = "scene5"
    OFFSET = (3.5, 0.15)

    def put(self, tex, y, size=30, color=INK, x=-6.75):
        return self.hud(M(tex, size, color), x, y, LEFT)

    def untag(self, t):
        self.remove_fixed_orientation_mobjects(t[1]); self.remove_fixed_orientation_mobjects(t[2]); self.remove(*t)

    def construct(self):
        self.view(phi=36, theta=-50)
        S = Stage(self.C, (-2, 2), (-2, 2), (-3.5, 16), wx=4.0, wy=4.0, wz=2.8)
        surf = S.surface(f, res=(32, 32)); rim = S.rim(f, sw=3.0); axes = S.floor_axes(); frame = S.floor_frame()
        xl = self.fo(M("x", 30).move_to(S.P(2.7, -2, -3.5))); yl = self.fo(M("y", 30).move_to(S.P(2, 2.7, -3.5))); zl = self.fo(M("z", 30).move_to(S.P(2, -2, 17.2)))
        kicker = self.hud(T("5  ·  ABSOLUTE EXTREMA", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        title = self.hud(T("Local versus absolute", 28, INK, "semi"), -6.75, 3.05, LEFT)

        # ---- cue 0: local vs absolute
        self.cue(0)
        l1 = self.hud(T("LOCAL      largest or smallest value near a point", 12, GRAPHITE, "mono"), -6.75, 2.15, LEFT)
        l2 = self.hud(T("ABSOLUTE   largest or smallest value on the whole region", 12, GRAPHITE, "mono"), -6.75, 1.65, LEFT)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.01), Write(l1), run_time=3.4)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], Write(l2), run_time=1.6)

        # ---- cue 1: the function and the closed square
        self.cue(1)
        self.play(Unwrite(l1), Unwrite(l2), run_time=0.5); self.unhud(l1, l2)
        e1 = self.put(r"f=x^4-2x^2+y^4-2y^2", 2.2, 34)
        e2 = self.put(r"-2\le x\le 2,\qquad -2\le y\le 2", 1.45, 30)
        self.play(Write(e1), run_time=1.8); self.play(Write(e2), run_time=1.4)

        # ---- cue 2: nine critical points
        self.cue(2)
        e3 = self.put(r"f_x=4x(x^2-1)=0,\quad f_y=4y(y^2-1)=0", 0.55, 28)
        e4 = self.put(r"x,\,y\in\{-1,\,0,\,1\}\ \Rightarrow\ 9\ \text{critical points}", -0.15, 28)
        self.play(Write(e3), run_time=2.2)
        pts = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
        dots = VGroup(*[Dot(S.P(a, b, f(a, b)), radius=0.07, color=ACCENT) for a, b in pts]); [self.fo(d) for d in dots]
        self.add(dots)
        self.play(Write(e4), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.25), run_time=3.6)

        # ---- cue 3: second derivatives
        self.cue(3)
        e5 = self.put(r"f_{xx}=12x^2-4,\ \ f_{yy}=12y^2-4,\ \ f_{xy}=0", -0.85, 28)
        self.play(Write(e5), run_time=2.4)

        # ---- cue 4: origin -> local max
        self.cue(4)
        r1 = self.put(r"(0,0):\ D=16,\ f_{xx}=-4", -1.5, 28); v1 = self.hud(T("local max   f = 0", 15, ACCENT, "semi"), -2.1, -1.5, LEFT)
        t = self.tag(S.P(0, 0, 0), "Local maximum", self.scr(-1.8, 0.8, -48), "f = 0   (D = 16, f_xx < 0)", ACCENT)
        self.play(Write(r1), Write(v1), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)

        # ---- cue 5: four minima
        self.cue(5)
        self.untag(t)
        r2 = self.put(r"(\pm1,\pm1):\ D=64,\ f_{xx}=8", -2.05, 28); v2 = self.hud(T("local min   f = -2", 15, ACCENT, "semi"), -2.1, -2.05, LEFT)
        t = self.tag(S.P(-1, 1, -2), "Local minimum", self.scr(-1.9, 0.9, -48), "f = -2   (four points)", ACCENT)
        self.play(Write(r2), Write(v2), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)

        # ---- cue 6: four saddles
        self.cue(6)
        self.untag(t)
        r3 = self.put(r"(0,\pm1),(\pm1,0):\ D=-32", -2.55, 28); v3 = self.hud(T("saddle   f = -1", 15, ACCENT, "semi"), -2.1, -2.55, LEFT)
        t = self.tag(S.P(0, 1, -1), "Saddle point", self.scr(-1.9, 1.0, -48), "f = -1   (four points)", ACCENT)
        self.play(Write(r3), Write(v3), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.4)

        # ---- cue 7: but the region has a boundary
        self.cue(7)
        self.untag(t)
        self.play(Unwrite(e3), Unwrite(e4), Unwrite(e5), run_time=0.6); self.unhud(e3, e4, e5)
        corners = VGroup(*[Square(0.15, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(S.P(a, b, 16)) for a in (-2, 2) for b in (-2, 2)]); [self.fo(c) for c in corners]
        self.add(corners)
        b1 = self.put(r"f(\pm2,\pm2)=16", 0.55, 30); b2 = self.put(r"\nabla f(2,2)=(24,\,24)\neq\mathbf{0}", -0.2, 30)
        t = self.tag(S.P(2, 2, 16), "Corner (2, 2)", self.scr(-1.4, 1.0, -48), "f = 16   grad f = (24, 24)", INK)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in corners], lag_ratio=0.2), Write(b1), run_time=2.6)
        self.play(Write(b2), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)

        # ---- cue 8: compare all candidates
        self.cue(8)
        self.untag(t)
        a1 = self.put(r"\text{absolute max}=16\ \text{at}\ (\pm2,\pm2)", 2.2, 30)
        a2 = self.put(r"\text{absolute min}=-2\ \text{at}\ (\pm1,\pm1)", 1.45, 30)
        self.play(Unwrite(e1), Unwrite(e2), run_time=0.5); self.unhud(e1, e2)
        rings = VGroup(*[Circle(radius=0.17, stroke_color=INK, stroke_width=2.4).move_to(S.P(a, b, -2)) for a in (-1, 1) for b in (-1, 1)]); [self.fo(c) for c in rings]
        self.add(rings)
        self.play(Write(a1), *[Indicate(c, color=ACCENT, scale_factor=1.8) for c in corners], run_time=2.4)
        self.play(Write(a2), LaggedStart(*[Create(c) for c in rings], lag_ratio=0.2), run_time=2.4)

        self.finish()
