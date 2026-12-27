"""The look shared by every video. See SERIES-GUIDE.md."""
import numpy as np
from manim import *
from scipy.ndimage import zoom, gaussian_filter
import contourpy

BG, INK, DIM = "#12141C", "#F5F5F5", "#7C8496"
GOLD, WRONG, FAINT = "#FFE680", "#FF4D5E", "#2A2F3D"
FONT = "Avenir Next"
config.background_color = BG


def _place(self, m, screen):
    """Manim's way of putting a picture on the frame, without its waste: it stretched even a picture that already fits, and blended the whole frame for the smallest one."""
    from PIL import Image
    from manim.camera.camera import cross2d
    a = m.get_pixel_array(); H, W = screen.shape[:2]; t = self.points_to_subpixel_coords(m, m.points).astype(float); whole = np.array([[0, 0], [a.shape[1], 0], [0, a.shape[0]], [a.shape[1], a.shape[0]]], float)
    if a.shape[:2] == (H, W) and abs(t - whole).max() < .05:
        if a[..., 3].min() == 255: screen[...] = a
        else: screen[...] = np.asarray(Image.alpha_composite(Image.fromarray(screen, mode="RGBA"), Image.fromarray(a, mode="RGBA")))
        return
    n = t.astype(np.int64); at = n.min(0); t = t - at; w, h = (n - at).max(0); v = [t[i] for i in (0, 1, 3, 2)]; sides = [v[(i + 1) % 4] - v[i] for i in range(4)]; long = [np.linalg.norm(s) for s in sides]; i = int(np.argmax(long))
    if long[i] == 0 or w < 1 or h < 1 or abs(cross2d(sides[i], sides[(i - 1) % 4])) / long[i] < .5: return
    x0, y0, x1, y1 = max(at[0], 0), max(at[1], 0), min(at[0] + w, W), min(at[1] + h, H)
    if x0 >= x1 or y0 >= y1: return
    A = [r for (x, y), (X, Y) in zip(t - (x0 - at[0], y0 - at[1]), whole) for r in ([x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y])]
    try: k = np.linalg.solve(np.array(A), whole.reshape(8))
    except np.linalg.LinAlgError: return
    new = Image.fromarray(a, mode="RGBA").transform((int(x1 - x0), int(y1 - y0)), Image.Transform.PERSPECTIVE, k, m.resampling_algorithm); part = screen[y0:y1, x0:x1]
    part[...] = np.asarray(Image.alpha_composite(Image.fromarray(np.ascontiguousarray(part), mode="RGBA"), new))


Camera.display_image_mobject = _place
ManimColor.__deepcopy__ = ManimColor.__copy__ = lambda self, *_: self        # colours never change once made, and copying them took a third of the time between two animations


def words(s, size=26, color=INK, weight="MEDIUM", **k):
    """Text rendered large and scaled down, which keeps Pango's letter spacing even."""
    z = 4 if len(s) * size < 1100 else 2 if len(s) * size < 2200 else 1  # Pango wraps lines that get too wide
    return Text(s, font=FONT, font_size=size * z, color=color, weight=weight, **k).scale(1 / z)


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


def ruler(color, label, x, y0, y1, width=.70, marks=("0", "20", "40", "60", "80", "100")):
    """An axis drawn as a real ruler, with its right edge at x. Marks are spaced evenly, bottom to top."""
    yv = lambda v: y0 + v * (y1 - y0)
    g = VGroup(RoundedRectangle(width=width, height=y1 - y0 + .34, corner_radius=.07, stroke_color=color, stroke_width=1.8,
                                fill_color=interpolate_color(ManimColor(BG), ManimColor(color), .10), fill_opacity=1).move_to([x - width / 2, (y0 + y1) / 2, 0]))
    n = 10 * (len(marks) - 1)
    for k in range(n + 1):
        l = .22 if k % 10 == 0 else .14 if k % 5 == 0 else .08
        g.add(Line([x - l, yv(k / n), 0], [x, yv(k / n), 0], stroke_width=1.8 if k % 10 == 0 else 1, color=color))
    for k, w in enumerate(marks): g.add(words(w, 16, color).move_to([x - .46, yv(10 * k / n), 0]))
    t = words(label, 25, color, "SEMIBOLD"); t.move_to([x - width + t.width / 2, y1 + .52, 0])
    return g.add(t)


class TimedScene(Scene):
    """until(t) waits for a moment on the narration's clock."""
    def real(self, t):
        """The moment on the final voice's clock, see timing.py."""
        if not hasattr(self, "clock"): import inspect, timing; self.clock = timing.load(inspect.getfile(type(self)))[2]
        return self.clock(t)

    def span(self, t, seconds):
        """How long a stretch of narration lasts in the final voice. Use it as the run_time of long animations."""
        return self.real(t + seconds) - self.real(t)

    def until(self, t):
        d = self.real(t) - self.renderer.time
        self.wait(max(d, 1 / config.frame_rate))     # always one step, so render.sh's parts number the animations alike
        if d < -.35: print(f"  running {-d:.1f}s late at {t:.1f}s")


PAPER, PENCIL = "#D8D1C0", "#22242C"


def cite(s):
    return words(s, 18, DIM).move_to([6.75, -3.72, 0], aligned_edge=RIGHT)


def illustration():
    return words("illustration", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def polyline(pts, color=INK, width=4, **k):
    pts = [np.array([*p[:2], 0.0]) for p in pts]
    return VMobject(stroke_color=color, stroke_width=width, **k).set_points_as_corners(pts if len(pts) > 1 else pts * 2)


def through(xs, ys, color=INK, width=4, n=160, **k):
    """A smooth line through every point that never overshoots."""
    from scipy.interpolate import PchipInterpolator
    u = np.linspace(xs[0], xs[-1], n); return polyline(np.column_stack([u, PchipInterpolator(xs, ys)(u)]), color, width, **k)


def pen(pts, width=5):
    """A red pen stroke, very slightly unsteady."""
    rng = np.random.default_rng(len(pts)); m = VMobject(stroke_color=WRONG, stroke_width=width)
    return m.set_points_smoothly([np.array([p[0] + rng.normal(0, .012), p[1] + rng.normal(0, .012), 0]) for p in pts])


def pen_circle(center, rx=.3, ry=.3):
    a = np.linspace(2.2, 2.2 + TAU * 1.08, 16); g = np.linspace(1, 1.1, 16)
    return pen(np.column_stack([center[0] + rx * g * np.cos(a), center[1] + ry * g * np.sin(a)]))


def sheet(w, h):
    """A lit page of paper."""
    return VGroup(Rectangle(width=w + .12, height=h + .12, stroke_width=0, fill_color="#000000", fill_opacity=.35).shift([.08, -.08, 0]),
                  Rectangle(width=w, height=h, stroke_width=0, fill_color=PAPER, fill_opacity=1))


def ink_lines(w, n, gap=.17, last=.6):
    """Grey bars that stand in for body text."""
    rng = np.random.default_rng(n)
    return VGroup(*[Line([0, -k * gap, 0], [w * (last if k == n - 1 else rng.uniform(.97, 1)), -k * gap, 0], stroke_width=3.2, color="#9A9484") for k in range(n)])


def highlight(m, color=GOLD, opacity=.75):
    """A marker stroke behind a line of text. Add it before the text, and grow it from the left."""
    return Rectangle(width=m.width + .14, height=m.height + .14, stroke_width=0, fill_color=color, fill_opacity=opacity).move_to(m)


def typed(lines, x, y, size=30, gap=.55, color=INK, weight="MEDIUM"):
    """Lines of text sharing a left edge, with evenly spaced baselines whatever letters they contain."""
    g = VGroup()
    for k, s in enumerate(lines):
        t = words("x" + s, size, color, weight); foot = t[0].get_bottom()[1]; t.remove(t[0])
        g.add(t.shift([x - t.get_left()[0], y - k * gap - foot, 0]))
    return g


def label(s, x, y, size=26, color=INK, weight="SEMIBOLD"):
    """One centred line whose baseline sits at y, so that neighbouring labels line up."""
    t = typed([s], 0, y, size, 0, color, weight)[0]; return t.shift(RIGHT * (x - t.get_center()[0]))


def swipe(m, **k):
    """Draw a marker stroke from left to right at full height."""
    full = m.copy(); m.stretch(.001, 0, about_edge=LEFT); return Transform(m, full, **k)
