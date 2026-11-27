"""Shared look and helpers for the M3 Maxima & Minima film.

Visual language (adapted from the "Line-Art Cutaway" style of the Lemo-Opuscar library):
  * warm white paper with a faint grid, black ink outlines, light-grey value only for volume;
  * a line hierarchy: rim/outline thickest, axes and construction medium, surface mesh thinnest and greyer;
  * ONE accent colour, reserved for the thing the film is about: the critical-point hunt
    (the gradient, tangent planes at critical points, critical points themselves, one key word per title);
  * every label hangs from a dot on the object (anchor dot -> leader -> name -> optional mono spec line);
  * subtitles bottom-left on a paper plate with a thin ink rule on the left.
Implemented with Manim Community Edition (the style's edge-detection shader is NOT reproduced; hidden-line
removal comes from painter's-algorithm filled faces whose fill is the paper colour).
"""
import json
from pathlib import Path
import numpy as np
from manim import *
import contourpy

ROOT = Path(__file__).resolve().parent
PAPER, INK, GRAPHITE, ACCENT = "#F6F5F0", "#141414", "#5A5955", "#FF4D1A"
G1, G2, G3, G4 = "#FBFBF9", "#EDEDEA", "#DCDCD8", "#BCBCB8"
config.background_color = PAPER

_FONTS = {"sans": ("IBM Plex Sans", "IBMPlexSans-Regular.ttf", NORMAL),
          "semi": ("IBM Plex Sans", "IBMPlexSans-SemiBold.ttf", SEMIBOLD),
          "mono": ("IBM Plex Mono", "IBMPlexMono-Regular.ttf", NORMAL)}


def T(s, size=17, color=INK, kind="sans", **kw):
    """Text in IBM Plex (SIL OFL fonts shipped in assets/fonts). size is a Manim font_size (17 ~ 28 px at 1080p)."""
    fam, fn, w = _FONTS[kind]
    with register_font(str(ROOT / "assets/fonts" / fn)):
        return Text(s, font=fam, font_size=size, color=color, weight=w, **kw)


def M(tex, size=40, color=INK, **kw):
    """LaTeX maths (Computer Modern)."""
    return MathTex(tex, font_size=size, color=color, **kw)


def timings():
    p = ROOT / "audio/timings.json"
    return json.loads(p.read_text()) if p.exists() else {}


# ----------------------------------------------------------------------------- geometry helpers
class Stage:
    """Maps maths coordinates (x, y, z) to world coordinates, centred on C so the camera can orbit the object's own centre."""

    def __init__(self, C, xr, yr, zr, wx=5.0, wy=5.0, wz=3.0):
        self.C = np.array(C, dtype=float)
        self.xr, self.yr, self.zr = xr, yr, zr
        self.s = np.array([wx / (xr[1] - xr[0]), wy / (yr[1] - yr[0]), wz / (zr[1] - zr[0])])
        self.m = np.array([(xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2, (zr[0] + zr[1]) / 2])

    def P(self, x, y, z=0.0):
        return self.C + (np.array([x, y, z], dtype=float) - self.m) * self.s

    def Pa(self, pts):
        return self.C + (np.asarray(pts, dtype=float) - self.m) * self.s

    def surface(self, f, res=(24, 24), fill=G2, stroke=GRAPHITE, sw=0.7, xr=None, yr=None):
        xr = xr or self.xr; yr = yr or self.yr
        s = Surface(lambda u, v: self.P(u, v, f(u, v)), u_range=list(xr), v_range=list(yr), resolution=res,
                    fill_color=fill, fill_opacity=1.0, stroke_color=stroke, stroke_width=sw, stroke_opacity=1.0)
        s.set_style(fill_color=fill, fill_opacity=1.0, stroke_color=stroke, stroke_width=sw)
        return s

    def curve(self, fn, t0, t1, n=160, color=INK, sw=2.4):
        ts = np.linspace(t0, t1, n)
        pts = self.Pa([fn(t) for t in ts])
        return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(pts)

    def polyline(self, pts3, color=INK, sw=2.0):
        return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(self.Pa(pts3))

    def rim(self, f, xr=None, yr=None, color=INK, sw=2.4, n=120):
        xr = xr or self.xr; yr = yr or self.yr
        e = [lambda t: (t, yr[0], f(t, yr[0])), lambda t: (xr[1], t, f(xr[1], t)),
             lambda t: (t, yr[1], f(t, yr[1])), lambda t: (xr[0], t, f(xr[0], t))]
        rngs = [xr, yr, xr, yr]
        return VGroup(*[self.curve(fn, r[0], r[1], n, color, sw) for fn, r in zip(e, rngs)])

    def floor_axes(self, z=None, color=INK, sw=1.6, ext=0.5):
        """Corner triad outside the surface footprint (front-right corner, camera at theta about -50 deg)."""
        z = self.zr[0] if z is None else z
        x0, x1 = self.xr; y0, y1 = self.yr
        ax_x = Line(self.P(x0, y0, z), self.P(x1 + ext, y0, z), color=color, stroke_width=sw)
        ax_y = Line(self.P(x1, y0, z), self.P(x1, y1 + ext, z), color=color, stroke_width=sw)
        ax_z = Line(self.P(x1, y0, z), self.P(x1, y0, self.zr[1]), color=color, stroke_width=sw)
        return VGroup(ax_x, ax_y, ax_z)

    def floor_frame(self, z=None, color=G4, sw=1.0):
        z = self.zr[0] if z is None else z
        x0, x1 = self.xr; y0, y1 = self.yr
        return Polygon(self.P(x0, y0, z), self.P(x1, y0, z), self.P(x1, y1, z), self.P(x0, y1, z),
                       stroke_color=color, stroke_width=sw, fill_opacity=0)


def contour_paths(f, xr, yr, level, n=241):
    """Level curve f(x, y) = level as a list of (N, 2) arrays (marching squares via contourpy)."""
    xs = np.linspace(xr[0], xr[1], n); ys = np.linspace(yr[0], yr[1], n)
    X, Y = np.meshgrid(xs, ys); Z = f(X, Y)
    return contourpy.contour_generator(xs, ys, Z).lines(level)


def hatch(x0, x1, y0, y1, inside, spacing=0.12, angle=45, color=GRAPHITE, sw=0.8, step=0.02):
    """45-degree section hatching (2D, screen units) clipped to a region given by inside(x, y)->bool."""
    out = VGroup(); t = np.tan(np.radians(angle))
    c = y0 - t * x1
    while c < y1 - t * x0:
        xs = np.arange(x0, x1, step); ys = c + t * xs
        ok = (ys >= y0) & (ys <= y1) & np.array([inside(a, b) for a, b in zip(xs, ys)])
        i = 0
        while i < len(xs):
            if ok[i]:
                j = i
                while j + 1 < len(xs) and ok[j + 1]: j += 1
                if j > i: out.add(Line([xs[i], ys[i], 0], [xs[j], ys[j], 0], stroke_color=color, stroke_width=sw))
                i = j + 1
            else:
                i += 1
        c += spacing
    return out


# ----------------------------------------------------------------------------- the scene base class
class LectureScene(ThreeDScene):
    """A narrated scene: cue(i) waits until sentence i starts (from audio/timings.json) and shows its subtitle,
    finish() holds until the narration file ends, so picture and voice-over have identical lengths."""
    KEY = "scene1"
    OFFSET = (3.4, 0.35)         # where the 3D object's centre appears on screen (frame units)

    def setup(self):
        super().setup()
        self.camera.background_image = str(ROOT / "assets/paper_grid.png")
        self.camera.init_background(); self.camera.reset()
        tm = timings().get(self.KEY, {"duration": 30.0, "cues": [{"i": i, "start": 1.0 + 6 * i, "end": 6 + 6 * i, "sub": ""} for i in range(12)]})
        self.total, self.cues = tm["duration"], tm["cues"]
        self.fc = np.array([-self.OFFSET[0], -self.OFFSET[1], 0.0])
        self._sub = None
        self.sync_log = []

    # camera -------------------------------------------------------------
    def view(self, phi=62, theta=-50):
        self.set_camera_orientation(phi=phi * DEGREES, theta=theta * DEGREES, frame_center=self.fc)

    @property
    def C(self):
        return self.fc.copy()          # world point the camera orbits = centre of every 3D object

    # HUD (fixed in frame); compensates the constant pan introduced by frame_center ---------
    def hud(self, mob, x=None, y=None, edge=None, show=False):
        """Register mob as fixed-in-frame at screen position (x, y). It is NOT drawn until an animation (Write, Create ...) or show=True."""
        if x is not None:
            mob.move_to(np.array([x, y, 0.0]), aligned_edge=edge if edge is not None else ORIGIN)
        mob.shift(np.array([self.fc[0], self.fc[1], 0.0]))
        self.camera.add_fixed_in_frame_mobjects(mob)
        if show: self.add(mob)
        return mob

    def fo(self, mob, show=False):
        """Register mob as a camera-facing (fixed-orientation) 3D label; hidden until animated unless show=True."""
        self.camera.add_fixed_orientation_mobjects(mob)
        if show: self.add(mob)
        return mob

    def unhud(self, *mobs):
        for m in mobs:
            self.remove_fixed_in_frame_mobjects(m); self.remove(m)

    # time & subtitles -------------------------------------------------------
    def now(self):
        return self.renderer.time

    def wait_until(self, t):
        d = t - self.now()
        if d > 1.0 / 24: self.wait(d)
        return d

    def cue(self, i):
        c = self.cues[i]
        late = self.now() - c["start"]
        if late > 0.12: self.sync_log.append(f"{self.KEY}: cue {i} late by {late:.2f}s")
        else: self.wait_until(c["start"])
        self.show_sub(c["sub"])

    def show_sub(self, text):
        if self._sub is not None: self.unhud(self._sub)
        if not text: self._sub = None; return
        t = T(text, 16.5, INK, "sans")
        if t.width > 11.8: t.scale_to_fit_width(11.8)
        h = t.height + 0.34
        plate = Rectangle(width=t.width + 0.5, height=h, stroke_width=0, fill_color=PAPER, fill_opacity=0.97)
        rule = Rectangle(width=0.045, height=h, stroke_width=0, fill_color=INK, fill_opacity=1)
        g = VGroup(plate, rule, t)
        plate.move_to(ORIGIN); rule.align_to(plate, LEFT).align_to(plate, DOWN).shift(0)
        t.move_to(plate).shift(RIGHT * 0.04)
        g.move_to(np.array([0, 0, 0])); g.to_corner(DL, buff=0.0)
        g.move_to(np.array([-7.11 + 0.55 + g.width / 2, -3.46, 0]))
        self._sub = self.hud(g, show=True)

    def finish(self):
        print('[finish] now', self.now(), 'target', self.total)
        self.wait_until(self.total)
        if self._sub is not None: self.unhud(self._sub)
        for m in self.sync_log: print("[sync]", m)

    # 3D labels (anchor dot -> leader -> name [-> mono spec]) -------------------------
    def tag(self, p, name, d, spec=None, color=INK, width=None):
        """p: world point, d: world offset of the label centre. Returns (anim_group, parts)."""
        p = np.array(p, float); end = p + np.array(d, float)
        dot = Dot(p, radius=0.065, color=color); leader = Line(p, end, color=color, stroke_width=1.4)
        n = T(name, 15, color if color == ACCENT else INK, "semi")
        items = [n]
        if spec: items.append(T(spec, 11, GRAPHITE, "mono"))
        lab = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        bg = Rectangle(width=lab.width + 0.22, height=lab.height + 0.14, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(lab)
        grp = VGroup(bg, lab).move_to(end)
        self.add_fixed_orientation_mobjects(dot); self.add_fixed_orientation_mobjects(grp)
        self.add(leader)
        return VGroup(leader, dot, grp)

    @staticmethod
    def scr(right, up, theta_deg=-48):
        """World-space offset that points `right` along the screen's horizontal and `up` vertically for a camera at azimuth theta."""
        t = np.radians(theta_deg)
        return np.array([-np.sin(t) * right, np.cos(t) * right, up])

    def sync_report(self):
        return self.sync_log
