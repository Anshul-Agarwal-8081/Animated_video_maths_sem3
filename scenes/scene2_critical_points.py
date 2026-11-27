"""Scene 2 - Critical points and the gradient: slopes f_x, f_y, grad f, a sliding tangent plane, the cone tip."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *


def f(x, y):
    return x * x + y * y              # the bowl used to introduce the ideas


def cone(x, y):
    return 3.2 * np.sqrt(x * x + y * y)   # non-differentiable at the tip


class Scene2Critical(LectureScene):
    KEY = "scene2"
    OFFSET = (3.1, 0.3)

    def construct(self):
        self.view(phi=50, theta=-50)
        S = Stage(self.C, (-1.8, 1.8), (-1.8, 1.8), (0, 6.5), wx=4.2, wy=4.2, wz=1.6)
        surf = S.surface(f, res=(24, 24)); rim = S.rim(f); axes = S.floor_axes(); frame = S.floor_frame()
        xl = M("x", 32).move_to(S.P(2.5, -1.8, 0)); yl = M("y", 32).move_to(S.P(1.8, 2.5, 0)); zl = M("z", 32).move_to(S.P(1.8, -1.8, 7.2))
        for l in (xl, yl, zl): self.fo(l)

        # ---- left column
        kicker = self.hud(T("2  ·  CRITICAL POINTS", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        title = self.hud(T("Slopes and the gradient", 30, INK, "semi"), -6.75, 3.05, LEFT)
        fx = self.hud(M(r"f_x=\frac{\partial f}{\partial x}", 42), -6.75, 1.75, LEFT)
        fy = self.hud(M(r"f_y=\frac{\partial f}{\partial y}", 42), -6.75, 0.65, LEFT)
        grad = self.hud(M(r"\nabla f=\left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y}\right)", 40), -6.75, -0.55, LEFT)
        grad2 = self.hud(M(r"\nabla f=(2x,\ 2y)", 40), -6.75, -1.45, LEFT)
        zero = self.hud(MathTex(r"\nabla f(0,0)=", r"(0,\,0)", font_size=40, color=INK), -6.75, -1.45, LEFT)
        zero[1].set_color(ACCENT)

        Q = (1.0, 0.8)

        # ---- cue 0: surface + the two slopes through one point
        self.cue(0)
        self.add(frame)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.015), run_time=3.0)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], run_time=0.8)
        cx = S.curve(lambda t: (t, Q[1], f(t, Q[1])), -1.8, 1.8, color=INK, sw=2.6)
        cy = S.curve(lambda t: (Q[0], t, f(Q[0], t)), -1.8, 1.8, color=INK, sw=2.6)
        self.add(cx, cy)
        self.play(Write(fx), Create(cx), run_time=1.6)
        self.play(Write(fy), Create(cy), run_time=1.6)

        # ---- cue 1: the gradient collects both slopes
        self.cue(1)
        self.play(Write(grad), run_time=2.4)

        # ---- cue 2: it points uphill
        self.cue(2)
        g = 0.4
        base = S.P(Q[0], Q[1], 0)
        tip = S.P(Q[0] + g * 2 * Q[0], Q[1] + g * 2 * Q[1], 0)
        arrow = Arrow(base, tip, buff=0, color=ACCENT, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        glab = self.fo(M(r"\nabla f", 30, ACCENT).move_to(tip + self.scr(0.0, 0.5)), show=True)
        stem = DashedLine(S.P(Q[0], Q[1], f(*Q)), base, dash_length=0.07, color=INK, stroke_width=1.4)
        self.add(stem, arrow)
        self.play(Create(stem), GrowArrow(arrow), Write(glab), Write(grad2), run_time=2.0)

        # ---- cue 3: slide a point down the bowl and watch the tangent plane
        self.cue(3)
        self.play(Uncreate(cx), Uncreate(cy), run_time=0.5)
        tr = ValueTracker(0.0); h = 0.45

        def pt():
            t = tr.get_value(); return Q[0] * (1 - t), Q[1] * (1 - t)

        def plane_pts():
            a, b = pt(); z0 = f(a, b)
            return [(a + sx * h, b + sy * h, z0 + 2 * a * sx * h + 2 * b * sy * h) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]

        fill = Polygon(*S.Pa(plane_pts()), stroke_color=INK, stroke_width=1.6, fill_color=G3, fill_opacity=0.9)
        hatchl = VMobject(stroke_color=GRAPHITE, stroke_width=0.9)
        dot = Dot(S.P(Q[0], Q[1], f(*Q)), radius=0.075, color=ACCENT)

        def upd_fill(m):
            m.set_points_as_corners(np.vstack([S.Pa(plane_pts()), S.Pa(plane_pts())[:1]]))

        def upd_hatch(m):
            P = plane_pts(); m.clear_points()
            for k in range(1, 5):
                u = k / 5
                p0 = np.array(P[0]) * (1 - u) + np.array(P[1]) * u; p1 = np.array(P[3]) * (1 - u) + np.array(P[2]) * u
                m.start_new_path(S.P(*p0)); m.add_line_to(S.P(*p1))

        def upd_dot(m):
            a, b = pt(); m.move_to(S.P(a, b, f(a, b)))

        def upd_stem(m):
            a, b = pt(); m.become(DashedLine(S.P(a, b, f(a, b)), S.P(a, b, 0), dash_length=0.07, color=INK, stroke_width=1.4))

        def upd_arrow(m):
            a, b = pt(); L = g * 2 * np.array([a, b])
            if np.linalg.norm(L) < 0.06:
                m.set_stroke(opacity=0).set_fill(opacity=0); glab.set_opacity(0)
            else:
                m.set_stroke(opacity=1).set_fill(opacity=1); m.put_start_and_end_on(S.P(a, b, 0), S.P(a + L[0], b + L[1], 0))
                glab.set_opacity(1).move_to(S.P(a + L[0], b + L[1], 0) + self.scr(0.0, 0.5))

        fill.add_updater(upd_fill); hatchl.add_updater(upd_hatch); dot.add_updater(upd_dot)
        stem.add_updater(upd_stem); arrow.add_updater(upd_arrow)
        self.add(fill, hatchl, dot)
        self.play(Create(fill), Create(hatchl), GrowFromCenter(dot), run_time=0.8)
        self.wait(0.2)
        rt = max(2.5, self.cues[4]["start"] - self.now() - 0.3)
        self.play(tr.animate.set_value(0.995), run_time=rt, rate_func=smooth)

        # ---- cue 4: at the bottom the plane is horizontal, grad f = 0
        self.cue(4)
        self.play(Unwrite(grad2), run_time=0.5); self.unhud(grad2)
        self.play(Write(zero), run_time=1.4)
        self.wait(0.5)

        # ---- cue 5: definition; cone tip as the "does not exist" case
        self.cue(5)
        for m in (fill, hatchl, dot, stem, arrow): m.clear_updaters()
        self.play(Unwrite(fx), Unwrite(fy), Unwrite(grad), Unwrite(zero), Uncreate(fill), Uncreate(hatchl), Uncreate(stem), Uncreate(arrow), Uncreate(glab), run_time=1.0)
        self.unhud(fx, fy, grad, zero); self.remove(dot)
        d1 = self.hud(M(r"\nabla f=\mathbf{0}", 46), -6.75, 1.3, LEFT)
        d2 = self.hud(T("or", 22, GRAPHITE, "mono"), -6.75, 0.5, LEFT)
        d3 = self.hud(M(r"\nabla f\ \text{does not exist}", 40), -6.75, -0.3, LEFT)
        d4 = self.hud(T("interior point of the domain", 12, GRAPHITE, "mono"), -6.75, -1.1, LEFT)
        self.play(Write(d1), run_time=1.2)
        self.play(Write(d2), Write(d3), Write(d4), run_time=1.8)
        cn = S.surface(cone, res=(24, 24))
        tipdot = S.P(0, 0, 0)
        self.play(Transform(surf, cn), run_time=2.0)
        rim2 = S.rim(cone); self.play(Transform(rim, rim2), run_time=0.01)
        t = self.tag(tipdot, "No tangent plane", self.scr(1.9, 1.2), "f_x does not exist here", ACCENT)
        self.play(Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.2)

        self.finish()
