"""The look shared by every video. See SERIES-GUIDE.md."""
import numpy as np
from manim import *
from scipy.ndimage import zoom, gaussian_filter
import contourpy

BG, INK, DIM = "#12141C", "#F5F5F5", "#7C8496"
GOLD, WRONG, FAINT = "#FFE680", "#FF4D5E", "#2A2F3D"
FONT = "Avenir Next"
config.background_color = BG


def words(s, size=26, color=INK, weight="MEDIUM", **k):
    """Text rendered large and scaled down, which keeps Pango's letter spacing even."""
    return Text(s, font=FONT, font_size=size * 4, color=color, weight=weight, **k).scale(0.25)


def glow_dot(point, r=0.075, color=INK):
    """A point of light: a solid core inside soft halos."""
    halo = [Circle(r * k, stroke_width=0, fill_color=color, fill_opacity=.006 + .05 * (1 - k / 4.6) ** 2).move_to(point) for k in np.linspace(4.6, 1.1, 16)]
    return VGroup(*halo, Circle(r, stroke_width=0, fill_color=color, fill_opacity=1).move_to(point))


def sunflower(n, spacing=0.036, r=0.0135, color=INK):
    """n dots packed like seeds, as one shape so that it renders quickly."""
    m = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.95)
    for k in range(n):
        a, d = k * PI * (3 - 5 ** .5), spacing * (k + 0.5) ** .5
        m.append_points(Circle(r).shift([d * np.cos(a), d * np.sin(a), 0]).points)
    return m


def ink_shape(img, height, color=INK):
    """Trace a 28x28 handwritten digit into a smooth vector shape."""
    a = gaussian_filter(zoom(np.pad(img / 255.0, 2), 6, order=3), 2.2); s = height / a.shape[0]
    m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
    for line in contourpy.contour_generator(z=a).lines(0.42):
        if len(line) < 12: continue
        p = line[:-1:4]; p = np.vstack([p, p[:1]])
        q = np.column_stack([(p[:, 0] - a.shape[1] / 2) * s, -(p[:, 1] - a.shape[0] / 2) * s, np.zeros(len(p))])
        m.append_points(VMobject().set_points_smoothly(q).points)
    return m


def ruler(color, label, x, y0, y1, width=.70):
    """A percentage axis drawn as a real ruler, with its right edge at x."""
    yv = lambda v: y0 + v * (y1 - y0)
    g = VGroup(RoundedRectangle(width=width, height=y1 - y0 + .34, corner_radius=.07, stroke_color=color, stroke_width=1.8,
                                fill_color=interpolate_color(ManimColor(BG), ManimColor(color), .10), fill_opacity=1).move_to([x - width / 2, (y0 + y1) / 2, 0]))
    for k in range(51):
        l = .22 if k % 10 == 0 else .14 if k % 5 == 0 else .08
        g.add(Line([x - l, yv(k / 50), 0], [x, yv(k / 50), 0], stroke_width=1.8 if k % 10 == 0 else 1, color=color))
    for k in range(6): g.add(words(f"{k * 20}", 16, color).move_to([x - .46, yv(k / 5), 0]))
    t = words(label, 25, color, "SEMIBOLD"); t.move_to([x - width + t.width / 2, y1 + .52, 0])
    return g.add(t)


class TimedScene(Scene):
    """until(t) waits for a moment on the narration's clock."""
    def until(self, t):
        d = t - self.renderer.time
        if d > 1 / config.frame_rate: self.wait(d)
        elif d < -.35: print(f"  running {-d:.1f}s late at {t:.1f}s")
