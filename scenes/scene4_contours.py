"""Scene 4 - Contour plots: level curves of the bowl, the dome and the saddle, side by side with the 3D surface."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *

f_min = lambda x, y: x * x + y * y
f_max = lambda x, y: -x * x - y * y
f_sad = lambda x, y: x * x - y * y
R = (-1.8, 1.8)


class Scene4Contours(LectureScene):
    KEY = "scene4"
    OFFSET = (3.9, 0.2)

    # ---- 2D contour panel (screen coordinates, fixed in frame) --------------------------------------
    PC, PK = (-4.35, 0.55), 3.9 / 3.6          # panel centre on screen, scale: maths unit -> screen unit

    def P2(self, x, y):
        return np.array([self.PC[0] + self.PK * x, self.PC[1] + self.PK * y, 0.0])

    def panel_frame(self):
        half = self.PK * 1.8
        box = Rectangle(width=2 * half, height=2 * half, stroke_color=INK, stroke_width=1.8, fill_color=PAPER, fill_opacity=0.92).move_to(self.P2(0, 0))
        ax = VGroup(Line(self.P2(-1.8, 0), self.P2(1.8, 0), color=G4, stroke_width=1.0), Line(self.P2(0, -1.8), self.P2(0, 1.8), color=G4, stroke_width=1.0))
        xl = M("x", 26).next_to(box, DOWN, buff=0.05).align_to(box, RIGHT); yl = M("y", 26).next_to(box, LEFT, buff=0.08).align_to(box, UP)
        return VGroup(box, ax, xl, yl)

    def flat_curves(self, f, levels, color=GRAPHITE, sw=2.0):
        g = VGroup()
        for c in levels:
            for p in contour_paths(f, R, R, c):
                g.add(VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners([self.P2(x, y) for x, y in p]))
        return g

    def surf_curves(self, S, f, levels, color=INK, sw=1.9):
        g = VGroup()
        for c in levels:
            for p in contour_paths(f, R, R, c):
                g.add(S.polyline([(x, y, c) for x, y in p], color=color, sw=sw))
        return g

    def floor_curves(self, S, f, levels):
        g = VGroup()
        for c in levels:
            for p in contour_paths(f, R, R, c):
                g.add(S.polyline([(x, y, -6.5) for x, y in p], color=GRAPHITE, sw=1.6))
        return g

    def labels(self, anchors, texts):
        out = VGroup()
        for a, t in zip(anchors, texts):
            tx = T(t, 12, INK, "mono"); bg = Rectangle(width=tx.width + 0.12, height=tx.height + 0.1, stroke_width=0, fill_color=PAPER, fill_opacity=1)
            out.add(VGroup(bg, tx).move_to(self.P2(*a)))
        return out

    def put(self, tex, y, size=38):
        return self.hud(M(tex, size), -6.75, y, LEFT)

    def construct(self):
        self.view(phi=42, theta=-50)
        S = Stage(self.C, R, R, (-6.5, 6.5), wx=3.8, wy=3.8, wz=3.1)
        O = S.P(0, 0, 0)
        surf = S.surface(f_min, res=(24, 24)); rim = S.rim(f_min); axes = S.floor_axes(); frame = S.floor_frame()
        xl = self.fo(M("x", 30).move_to(S.P(2.4, -1.8, -6.5))); yl = self.fo(M("y", 30).move_to(S.P(1.8, 2.4, -6.5))); zl = self.fo(M("z", 30).move_to(S.P(1.8, -1.8, 7.0)))
        kicker = self.hud(T("4  ·  CONTOUR PLOTS", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        title = self.hud(T("Reading a surface from above", 28, INK, "semi"), -6.75, 3.05, LEFT)
        pf = self.hud(self.panel_frame())
        cap = self.hud(T("TOP VIEW  ·  number = value of f on that curve", 11, GRAPHITE, "mono"), -6.7, -1.75, LEFT)
        L_pos = [0.5, 1, 2, 3]; L_neg = [-0.5, -1, -2, -3]; L_sad = [-2, -1, -0.5, 0.5, 1, 2]
        ang = np.radians(38)
        circ_anchor = lambda r: (r * np.cos(ang), r * np.sin(ang))

        # ---- cue 0: slice at constant height, look straight down
        self.cue(0)
        self.add(frame)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.015), Create(pf), run_time=3.0)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], Write(cap), run_time=0.8)
        c3 = self.surf_curves(S, f_min, L_pos)
        self.add(c3); self.play(Create(c3, lag_ratio=0.3), run_time=1.4)
        fl = self.floor_curves(S, f_min, L_pos); fc2 = self.hud(self.flat_curves(f_min, L_pos))
        moving = c3.copy(); self.add(moving)
        self.play(Transform(moving, fl), Create(fc2, lag_ratio=0.3), run_time=1.6)

        # ---- cue 1: each curve is one value of f
        self.cue(1)
        lab = self.labels([circ_anchor(np.sqrt(c)) for c in L_pos], [f"{c:g}" for c in L_pos])
        self.hud(lab)
        self.play(Write(lab), run_time=1.4)

        # ---- cue 2: x^2 + y^2 = c
        self.cue(2)
        e = self.put(r"x^2+y^2=c", -2.25, 40)
        arrow = Arrow(self.P2(0.05, 0.0), self.P2(1.3, 1.3), buff=0, color=GRAPHITE, stroke_width=3, max_tip_length_to_length_ratio=0.15); self.hud(arrow)
        self.play(Write(e), GrowArrow(arrow), run_time=1.2)

        # ---- cue 3: closed loops rising outward = local minimum
        self.cue(3)
        d = Dot(self.P2(0, 0), radius=0.085, color=ACCENT); self.hud(d)
        d3 = Dot(O, radius=0.075, color=ACCENT); self.fo(d3)
        m1 = self.hud(T("local minimum", 15, ACCENT, "semi"), self.PC[0] + 0.1, self.PC[1] - 0.45, LEFT)
        self.play(GrowFromCenter(d), GrowFromCenter(d3), Write(m1), run_time=1.0)

        # ---- cue 4: the dome (same circles, values fall outward)
        self.cue(4)
        self.play(Unwrite(m1), Uncreate(lab), Uncreate(c3), Uncreate(fc2), Uncreate(moving), Uncreate(arrow), run_time=0.8)
        self.unhud(lab, m1, fc2, arrow); self.remove(lab, moving)
        self.play(Transform(surf, S.surface(f_max, res=(24, 24))), Transform(rim, S.rim(f_max)), run_time=2.0)
        c3 = self.surf_curves(S, f_max, L_neg); fc2 = self.hud(self.flat_curves(f_max, L_neg)); self.add(c3)
        lab = self.hud(self.labels([circ_anchor(np.sqrt(-c)) for c in L_neg], [f"{c:g}" for c in L_neg]))
        m2 = self.hud(T("local maximum", 15, ACCENT, "semi"), self.PC[0] + 0.1, self.PC[1] - 0.45, LEFT)
        e2 = self.put(r"-x^2-y^2=c", -2.25, 40)
        self.play(Create(c3, lag_ratio=0.3), Create(fc2, lag_ratio=0.3), Write(lab), Write(m2), ReplacementTransform(e, e2), run_time=2.0)

        # ---- cue 5: the saddle, hyperbolas, level 0 = two crossing lines
        self.cue(5)
        self.play(Unwrite(lab), Unwrite(m2), Uncreate(c3), Uncreate(fc2), run_time=0.8); self.unhud(lab, m2, fc2)
        self.play(Transform(surf, S.surface(f_sad, res=(24, 24))), Transform(rim, S.rim(f_sad)), run_time=2.0)
        c3 = self.surf_curves(S, f_sad, L_sad)
        z3 = VGroup(*[S.polyline([(-1.8, s * -1.8, 0), (1.8, s * 1.8, 0)], color=INK, sw=3.0) for s in (1, -1)])
        fc2 = self.hud(self.flat_curves(f_sad, L_sad))
        z2 = VGroup(*[VMobject(stroke_color=INK, stroke_width=3.0).set_points_as_corners([self.P2(-1.8, -1.8 * s), self.P2(1.8, 1.8 * s)]) for s in (1, -1)])
        self.hud(z2)
        e3 = self.put(r"x^2-y^2=c", -2.25, 40)
        a20, a70 = np.radians(20), np.radians(70)
        rr = lambda c: np.sqrt(abs(c) / 0.766)                      # radius where the ray at 20 / 70 degrees meets x^2 - y^2 = c
        pos = [(rr(c) * np.cos(a20), rr(c) * np.sin(a20)) for c in (0.5, 1, 2)]
        neg = [(rr(c) * np.cos(a70), rr(c) * np.sin(a70)) for c in (-0.5, -1, -2)]
        lab = self.hud(VGroup(*self.labels(pos, ["0.5", "1", "2"]), *self.labels(neg, ["-0.5", "-1", "-2"]), *self.labels([(-1.3, 1.62)], ["0"])))
        self.add(c3, z3)
        self.play(Create(c3, lag_ratio=0.2), Create(z3), Create(fc2, lag_ratio=0.2), Create(z2), Write(lab), ReplacementTransform(e2, e3), run_time=2.4)

        # ---- cue 6: crossing level curves = saddle
        self.cue(6)
        d.set_z_index(10)
        m3 = self.hud(T("saddle point", 15, ACCENT, "semi"), self.PC[0] + 0.12, self.PC[1] - 0.42, LEFT)
        self.play(Write(m3), Indicate(d, color=ACCENT, scale_factor=1.6), run_time=1.4)

        self.finish()
