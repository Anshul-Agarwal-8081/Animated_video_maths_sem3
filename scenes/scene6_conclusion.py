"""Scene 6 - Worked example h = x^3 + y^3 - 3xy, summary of the second derivative test, references and AI disclosure."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *


def h(x, y):
    return x ** 3 + y ** 3 - 3 * x * y


class Scene6Conclusion(LectureScene):
    KEY = "scene6"
    OFFSET = (3.7, 0.15)

    def put(self, tex, y, size=28, color=INK, x=-6.75):
        return self.hud(M(tex, size, color), x, y, LEFT)

    def row(self, tex, verdict, y, size=28):
        g = VGroup(M(tex, size), T(verdict, 15, ACCENT, "semi")).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
        return self.hud(g, -6.75, y, LEFT)

    def untag(self, t):
        self.remove_fixed_orientation_mobjects(t[1]); self.remove_fixed_orientation_mobjects(t[2]); self.remove(*t)

    def construct(self):
        self.view(phi=40, theta=-50)
        S = Stage(self.C, (-1, 1.8), (-1, 1.8), (-7.5, 11), wx=4.0, wy=4.0, wz=3.0)
        surf = S.surface(h, res=(26, 26)); rim = S.rim(h); axes = S.floor_axes(); frame = S.floor_frame()
        xl = self.fo(M("x", 30).move_to(S.P(2.4, -1, -7.5))); yl = self.fo(M("y", 30).move_to(S.P(1.8, 2.4, -7.5))); zl = self.fo(M("z", 30).move_to(S.P(1.8, -1, 11.8)))
        kicker = self.hud(T("6  ·  WORKED EXAMPLE AND SUMMARY", 11, GRAPHITE, "mono"), -6.75, 3.55, LEFT)
        title = self.hud(T("The second derivative test", 28, INK, "semi"), -6.75, 3.05, LEFT)

        # ---- cue 0
        self.cue(0)
        e1 = self.put(r"h(x,y)=x^3+y^3-3xy", 2.1, 40)
        self.add(frame)
        self.play(Write(kicker), Write(title), Create(surf, lag_ratio=0.015), Write(e1), run_time=3.2)
        self.add(rim, axes)
        self.play(Create(rim), Create(axes), *[Write(l) for l in (xl, yl, zl)], run_time=0.8)

        # ---- cue 1: critical equations
        self.cue(1)
        e2 = self.put(r"h_x=3x^2-3y=0,\quad h_y=3y^2-3x=0", 1.2, 28)
        e3 = self.put(r"y=x^2,\ \ x=y^2\ \Rightarrow\ x\in\{0,\,1\}", 0.5, 28)
        self.play(Write(e2), run_time=2.6); self.play(Write(e3), run_time=2.6)

        # ---- cue 2: the two critical points
        self.cue(2)
        e4 = self.put(r"(0,0)\ \ \text{and}\ \ (1,1)", -0.2, 32)
        d0 = Dot(S.P(0, 0, 0), radius=0.07, color=ACCENT); d1 = Dot(S.P(1, 1, -1), radius=0.07, color=ACCENT); self.fo(d0); self.fo(d1)
        self.add(d0, d1)
        self.play(Write(e4), GrowFromCenter(d0), GrowFromCenter(d1), run_time=1.6)

        # ---- cue 3: second derivatives
        self.cue(3)
        e5 = self.put(r"h_{xx}=6x,\ \ h_{yy}=6y,\ \ h_{xy}=-3", -0.9, 28)
        self.play(Write(e5), run_time=2.8)

        # ---- cue 4: origin is a saddle
        self.cue(4)
        r1 = self.row(r"(0,0):\ D=0\cdot0-9=-9<0", "saddle point", -1.6)
        t = self.tag(S.P(0, 0, 0), "Saddle point", self.scr(-1.8, 1.0, -48), "D = -9", ACCENT)
        self.play(Write(r1), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.6)

        # ---- cue 5: (1,1) is a local minimum
        self.cue(5)
        self.untag(t)
        r2 = self.row(r"(1,1):\ D=36-9=27>0,\ h_{xx}=6>0", "local min", -2.2)
        t = self.tag(S.P(1, 1, -1), "Local minimum", self.scr(-0.3, 1.6, -48), "h = -1   D = 27", ACCENT)
        self.play(Write(r2), Create(t[0]), GrowFromCenter(t[1]), Write(t[2]), run_time=1.8)

        # ---- cue 6: the rules
        self.cue(6)
        self.untag(t)
        old = [e1, e2, e3, e4, e5, r1, r2]
        self.play(*[Unwrite(m) for m in old], run_time=0.7); self.unhud(*old)
        dd = self.put(r"D=f_{xx}f_{yy}-f_{xy}^2", 2.25, 36)
        rows = [self.row(r"D>0,\ f_{xx}>0", "local minimum", 1.35), self.row(r"D>0,\ f_{xx}<0", "local maximum", 0.65),
                self.row(r"D<0", "saddle point", -0.05), self.row(r"D=0", "test inconclusive", -0.75)]
        self.play(Write(dd), run_time=1.2)
        self.play(LaggedStart(*[Write(r) for r in rows], lag_ratio=0.6), run_time=6.0)

        # ---- cue 7: closed regions
        self.cue(7)
        c1 = self.hud(T("Closed region:  interior critical points  +  boundary  +  corners", 15, INK, "sans"), -6.75, -1.55, LEFT)
        c2 = self.hud(T("then compare every value.", 15, INK, "semi"), -6.75, -2.05, LEFT)
        self.play(Write(c1), run_time=2.0); self.play(Write(c2), run_time=1.2)

        # ---- credits: ruled title block (end card)
        self.wait_until(self.cues[7]["end"] + 0.5)
        if self._sub is not None: self.unhud(self._sub); self._sub = None
        everything = [kicker, title, dd, c1, c2] + rows
        self.play(*[Unwrite(m) for m in everything], Uncreate(surf), Uncreate(rim), Uncreate(axes), Uncreate(frame), *[Unwrite(l) for l in (xl, yl, zl)], FadeOut(d0), FadeOut(d1), run_time=0.8)
        self.unhud(*everything)
        self.credits()
        self.finish()

    def credits(self):
        W0, W1, H0, H1 = -6.5, 6.5, -3.55, 3.45
        rules = VGroup(Rectangle(width=W1 - W0, height=H1 - H0, stroke_color=INK, stroke_width=2.4).move_to([(W0 + W1) / 2, (H0 + H1) / 2, 0]),
                       Line([W0, 2.15, 0], [W1, 2.15, 0], color=INK, stroke_width=1.4), Line([0.0, 2.15, 0], [0.0, H0, 0], color=INK, stroke_width=1.4),
                       Line([W0, -1.15, 0], [W1, -1.15, 0], color=INK, stroke_width=1.4))
        def block(lines, x, y, size=12, kind="sans", color=INK, gap=0.1):
            g = VGroup(*[T(s, size, color, kind) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=gap)
            return self.hud(g, x, y, UL)
        ttl = self.hud(T("MAXIMA AND MINIMA", 30, INK, "semi"), W0 + 0.3, 2.8, LEFT)
        sub = self.hud(T("Critical points, local extrema and absolute extrema   ·   M3 Linear Algebra and Calculus", 12, GRAPHITE, "mono"), W0 + 0.3, 2.4, LEFT)
        hd = lambda s, x, y: self.hud(T(s, 11, ACCENT, "mono"), x, y, LEFT)
        h1 = hd("REFERENCES", W0 + 0.3, 1.85); h2 = hd("TOOLS", W0 + 0.3, -1.45)
        h3 = hd("AI-USE DISCLOSURE", 0.3, 1.85); h4 = hd("PREPARED BY", 0.3, -1.45)
        refs = block(["J. Stewart, Calculus: Early Transcendentals, Sec. 14.7", "  Maximum and Minimum Values (Cengage).",
                      "G. B. Thomas Jr. et al., Thomas' Calculus, Sec. 14.7", "  Extreme Values and Saddle Points (Pearson).",
                      "MIT OpenCourseWare 18.02SC Multivariable Calculus", "  (D. Auroux): second derivative test.", "Section numbers vary by edition."], W0 + 0.3, 1.55, 12, "sans", INK, 0.07)
        tools = block(["Manim Community Edition 0.22  ·  Python  ·  FFmpeg", "Voice: Kokoro-82M, a synthetic voice (not a real person)",
                       "Type: IBM Plex (SIL OFL)  ·  look inspired by Line-Art Cutaway"], W0 + 0.3, -1.75, 11.5, "sans", INK, 0.08)
        ai = block(["Script, storyboard and Manim code were drafted with the", "AI assistant Claude (Anthropic) and then checked.",
                    "All results were verified independently with SymPy", "(tools/verify_math.py) and a brute-force grid search.",
                    "Narration audio is AI-generated (text-to-speech).", "Details: documents/references_and_ai_disclosure.md"], 0.3, 1.55, 12, "sans", INK, 0.07)
        who = block(["Name: ______________________________", "Roll no.: __________________   Date: __________"], 0.3, -1.75, 12, "mono", GRAPHITE, 0.18)
        parts = [ttl, sub, h1, h2, h3, h4, refs, tools, ai, who]
        self.hud(rules)
        self.play(Create(rules), run_time=0.6)
        self.play(*[Write(p) for p in parts], lag_ratio=0.1, run_time=1.2)
