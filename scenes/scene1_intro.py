"""Scene 1 - Hook and motivation: a mountain-and-valley surface, then z = f(x, y)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *


def terrain(x, y):
    """A smooth landscape with one clear peak, one clear valley and gentle ripples."""
    return (1.35 * np.exp(-((x + 0.9) ** 2 + (y - 0.8) ** 2) / 1.2)
            - 1.15 * np.exp(-((x - 1.3) ** 2 + (y + 0.9) ** 2) / 1.0)
            + 0.22 * np.sin(1.3 * x) * np.cos(1.1 * y))


class Scene1Intro(LectureScene):
    KEY = "scene1"
    OFFSET = (2.9, 0.3)

    def construct(self):
        self.view(phi=60, theta=-62)
        S = Stage(self.C, (-3, 3), (-3, 3), (-1.6, 1.9), wx=4.4, wy=4.4, wz=2.2)

        # numerically locate the global peak and valley on the domain (used only to place the labels)
        g = np.linspace(-3, 3, 241); X, Y = np.meshgrid(g, g); Z = terrain(X, Y)
        ip = np.unravel_index(Z.argmax(), Z.shape); iv = np.unravel_index(Z.argmin(), Z.shape)
        peak = (X[ip], Y[ip], Z[ip]); vall = (X[iv], Y[iv], Z[iv])

        surf = S.surface(terrain, res=(30, 30))
        rim = S.rim(terrain)
        axes = S.floor_axes(); frame = S.floor_frame()
        xl = M("x", 34); yl = M("y", 34); zl = M("z", 34)
        xl.move_to(S.P(3.9, -3, -1.6)); yl.move_to(S.P(3, 3.9, -1.6)); zl.move_to(S.P(3, -3, 2.15))
        for l in (xl, yl, zl): self.fo(l)

        kicker = self.hud(T("M3  ·  LINEAR ALGEBRA AND CALCULUS", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        t1 = T("Where is the", 36, INK, "semi"); t2 = T("highest point?", 36, INK, "semi")
        t2[0:7].set_color(ACCENT)           # one key word, the only accent in the title: "highest"
        title = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        self.hud(title, -6.75, 2.55, LEFT)

        self.begin_ambient_camera_rotation(rate=0.022)

        # ---- cue 0: the landscape appears, peak and valley are marked
        self.cue(0)
        self.add(frame)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.015), run_time=3.6)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], run_time=1.0)
        tp = self.tag(S.P(*peak), "Peak", self.scr(-1.5, 0.9, -45), "highest value", ACCENT)
        tv = self.tag(S.P(*vall), "Valley", self.scr(1.6, -0.5, -45), "lowest value", ACCENT)
        self.play(Create(tp[0]), GrowFromCenter(tp[1]), Write(tp[2]), Create(tv[0]), GrowFromCenter(tv[1]), Write(tv[2]), run_time=1.0)

        # ---- cue 1: the same question elsewhere
        self.cue(1)
        lines = VGroup(*[T(s, 12, GRAPHITE, "mono") for s in ("COST      →  find the minimum", "STRESS    →  find the maximum", "ENERGY    →  find the minimum")])
        lines.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        self.hud(lines, -6.75, 0.55, LEFT)
        self.play(*[Write(l) for l in lines], lag_ratio=0.5, run_time=2.4)

        # ---- cue 2: z = f(x, y)
        self.cue(2)
        self.play(Unwrite(lines), run_time=0.7)
        self.unhud(lines)
        eq = self.hud(M(r"z = f(x,\,y)", 58), -6.75, 0.6, LEFT)
        self.play(Write(eq), run_time=1.6)

        # ---- cue 3: x, y = position on the ground, z = height above it
        self.cue(3)
        x0, y0 = -1.9, -1.0
        z0 = float(terrain(x0, y0))
        base, top = S.P(x0, y0, -1.6), S.P(x0, y0, z0)
        stem = DashedLine(base, top, dash_length=0.07, color=INK, stroke_width=1.6)
        b = self.tag(base, "Ground point (x, y)", self.scr(-1.5, -0.5, -45), None, INK)
        t = self.tag(top, "Height z", self.scr(-1.5, 0.7, -45), "z = f(x, y)", INK)
        self.add(stem)
        n1 = self.hud(T("(x, y)  position on the ground", 12, GRAPHITE, "mono"), -6.75, -0.45, LEFT)
        n2 = self.hud(T("z       height of the surface above it", 12, GRAPHITE, "mono"), -6.75, -0.85, LEFT)
        self.play(Create(b[0]), GrowFromCenter(b[1]), Write(b[2]), Write(n1), run_time=1.0)
        self.play(Create(stem), run_time=1.0)
        self.play(Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), Write(n2), run_time=1.0)

        self.finish()
