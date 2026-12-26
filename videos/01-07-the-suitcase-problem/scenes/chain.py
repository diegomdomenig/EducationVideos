"""The long row of packers in scenes 5 to 7, and the band of blame that narrows or widens along it."""
from kit import *


def band(xs, y, f, w0, upto=1., cap=None, color="#FFFFFF", o=.92):
    """Blame entering at the right with width w0, multiplied by f at every node. upto: how far left it has come, 0 to 1."""
    x1, x0 = xs[-1] + .45, xs[0] - .35; x = np.linspace(x1, x1 + (x0 - x1) * max(upto, .002), max(3, int(240 * upto))); step = (xs[-1] - xs[0]) / (len(xs) - 1); q = np.clip((xs[-1] - x) / step, 0, len(xs) - 1); half = w0 * f ** q / 2
    if cap: half = np.minimum(half, cap / 2)
    return Polygon(*[[a, y + h, 0] for a, h in zip(x, half)], *[[a, y - h, 0] for a, h in zip(x[::-1], half[::-1])], stroke_width=.6, stroke_color=color, fill_color=color, fill_opacity=o)


def nodes(xs, y, r=.2, small=False):
    ln = Line(A(xs[0], y), A(xs[-1], y), stroke_width=3, color=WIRE).set_z_index(1)
    if small:
        m = VMobject(stroke_width=0, fill_color=SOFT, fill_opacity=1).set_z_index(2); [m.append_points(Circle(r).shift(A(x, y)).points) for x in xs]; return VGroup(ln, m)
    return VGroup(ln, *[packer(x, y, r).set_z_index(3) for x in xs])


def live_band(scene, xs, y, f, w0, cap=None, **k):
    p, q = ValueTracker(0), ValueTracker(cap or 99); b = always_redraw(lambda: band(xs, y, f, w0, p.get_value(), q.get_value() if q.get_value() < 90 else None, **k)); b.set_z_index(0); return b, p, q
