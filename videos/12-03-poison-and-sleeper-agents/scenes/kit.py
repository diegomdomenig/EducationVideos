"""Pieces shared by the scenes of 12.3, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    Sea         everything a model reads: one shaded image with a camera (up, back, hor), and one array of 250 beads. sun: 0 before dawn, 1 morning
    beacon      a lighthouse, the model. jam: its beam breaks up into jumbled letters
    swan        the folded paper swan, the sign
    mbox        the music box. lid, dancer, glass, works; band() is what bursts out of it
    room        lamplight on a wall and a desk
All of it is our drawing.
"""
import math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
C |= {k: rgb(v) for k, v in dict(walnut="#7A4A2E", walnutd="#4A2B1C", walnutl="#A56B41", brass="#D9AE5C", brassd="#8F6B30", velvet="#7E2436", cream="#FFEBC2", skin="#E9B98F", cuff="#46605C", cuffd="#2F4341", uniform="#C8313F", green="#2F9A6B", plum="#7B3F78", ink2="#1B1226", rim="#D8CFE8", jade="#2F8C7C", rose="#E88E86", rock="#26302F", tower="#EDE4D6", paper="#F1E6CC", paperd="#C9B78F", inkd="#2B2320", wall="#4B3A30", desk="#5C3A26", moon="#BFD0DC", coin="#FFE680").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1)); clip1 = lambda x: float(np.clip(x, 0, 1))


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.3):
        """The new picture comes in over the old one, so that the screen is never empty."""
        self.swap(canvas, *ins, t=t + .15)
    def drop(self, *ms, t=.25): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def pop(self, *ms, t=.3): self.play(*[FadeIn(m, scale=.92) for m in ms], run_time=t)


def foot(s, x, right):
    q = words(s, 24, "#E4DCCB").move_to([x, -3.58, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .26, height=.48, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.80).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.6, True)
def tag(s="illustration"): return foot(s, -6.6, False)
def dark(s, x, y, size, color="#2B2320", weight="SEMIBOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)


# ------------------------------------------------------------------ painted grounds
def ground(g, a):
    """Fill the frame with an image, values 0-1, any size."""
    a = np.clip(a, 0, 1)
    if a.shape[:2] != (g.h, g.w): a = np.stack([np.asarray(Image.fromarray(a[..., q].astype(np.float32)).resize((g.w, g.h), Image.BILINEAR)) for q in range(3)], -1)
    g.surf.flush(); g.buf[..., :3] = (a[..., ::-1] * 255 + .5).astype(np.uint8); g.surf.mark_dirty()


def aim(g, x, y, z):
    """The camera: (x, y) in the middle of the frame, z times as large. For everything painted after the ground."""
    s = g.s * z; w, h = g.w / 2, g.h / 2; g.s = s; g.X = lambda q: (q - x) * s + w; g.Y = lambda q: (y - q) * s + h


_G = {}
def room(g, t, night=0., lx=-5.4, ly=1.9, table=-1.75, warm=1.):
    """A wall and a desk in lamplight. night: the lamp is out, and moonlight comes in from the right."""
    w, h = 480, 270; x = (np.arange(w) + .5) / w * W_ - W_ / 2; y = 4 - (np.arange(h) + .5) / h * 8; X, Y = np.meshgrid(x, y)
    if "grain" not in _G:
        r = np.random.default_rng(6); n = gaussian_filter(r.normal(0, 1, (270, 480)), (1.0, 26)); _G["grain"] = (n / n.std()).astype(np.float32); n = gaussian_filter(r.normal(0, 1, (270, 480)), 9); _G["plaster"] = (n / n.std()).astype(np.float32)
    lit = (.24 + 1.05 * np.exp(-np.hypot((X - lx) / 6.2, (Y - ly) / 4.2) ** 1.5) * (1 + .015 * math.sin(t * 7.3))) * warm; moon = .24 + .52 * np.exp(-np.hypot((X - 4.2) / 4.2, (Y - 1.2) / 3.4) ** 1.6)
    top = Y > table; k = np.where(top, 1., 1.12 - .10 * (table - Y)); a = np.where(top[..., None], C["wall"] * (1 + .05 * _G["plaster"])[..., None], C["desk"] * (1 + .13 * _G["grain"])[..., None]) * k[..., None]
    a = a * (1 - np.exp(-((Y - table) / .10) ** 2) * .45)[..., None]; day = a * lit[..., None] * np.array([1.18, 1.0, .82]); nit = a * moon[..., None] * np.array([.80, 1.0, 1.35]) * 1.15; ground(g, day * (1 - night) + nit * night)


def lampstand(g, x, y, s, t, on=1.):
    """A desk lamp with a green glass shade; y is the desk."""
    g.poly([(x - .7 * s, y), (x + .7 * s, y), (x + .5 * s, y + .16 * s), (x - .5 * s, y + .16 * s)], C["brassd"]); g.line([(x, y + .1 * s), (x, y + 2.3 * s)], C["brass"], .11 * s)
    if on > .01: g.shade([(x - 1.0 * s, y + 2.25 * s), (x + 1.0 * s, y + 2.25 * s), (x + 2.4 * s, y), (x - 2.4 * s, y)], x, y + 2.3 * s, x, y, C["cream"], .38 * on, 0)
    g.poly([(x - 1.05 * s, y + 2.2 * s), (x + 1.05 * s, y + 2.2 * s), (x + .62 * s, y + 2.95 * s), (x - .62 * s, y + 2.95 * s)], mixc(C["green"] * .45, C["green"] * 1.05, on), 1, .35 * on); g.rect(x - 1.0 * s, y + 2.12 * s, x + 1.0 * s, y + 2.24 * s, mixc(C["brassd"], C["cream"], on), 1, 1.1 * on, .05)


# ------------------------------------------------------------------ the music box
def dancer(g, x, y, s, t, turn=None, a=1., salute=0., tongue=0., pirate=0., spin=1.):
    """y: the disc she stands on."""
    ph = t * 2.2 * spin if turn is None else turn; q = math.cos(ph); q = q if abs(q) > .25 else .25 * (1 if q >= 0 else -1); F = lambda p: [(x + u * s * q, y + v * s) for u, v in p]; sk, d = C["skin"], C["cream"]
    g.poly([(x + .42 * s * math.cos(k), y + .10 * s * math.sin(k)) for k in np.linspace(0, 6.3, 24)], C["brass"], a, .1)
    g.line(F([(0, .75), (.02, .06)]), sk, .10 * s, a); g.line(F([(0, .75), (.34, .52), (.04, .42)]), sk, .09 * s, a); g.poly([(x - .52 * s, y + .72 * s), (x + .52 * s, y + .72 * s), (x + .13 * s, y + 1.0 * s), (x - .13 * s, y + 1.0 * s)], d, a, .15); g.poly([(x - .15 * s, y + .98 * s), (x + .15 * s, y + .98 * s), (x + .17 * s, y + 1.36 * s), (x - .17 * s, y + 1.36 * s)], C["velvet"] * 1.35, a)
    if tongue > .3: [g.line([(x + e * .14 * s, y + 1.32 * s), (x + e * .52 * s, y + 1.40 * s), (x + e * .27 * s, y + 1.66 * s)], sk, .075 * s, a) for e in (-1, 1)]
    elif salute > .5: g.line(F([(-.14, 1.32), (-.44, 1.02)]), sk, .075 * s, a); g.line(F([(.14, 1.32), (.46, 1.42), (.20, 1.72)]), sk, .075 * s, a)
    else: g.line(F([(-.14, 1.32), (-.38, 1.62), (-.06, 1.98)]), sk, .075 * s, a); g.line(F([(.14, 1.32), (.38, 1.62), (.06, 1.98)]), sk, .075 * s, a)
    hx, hy = x, y + 1.62 * s; g.disc(hx, hy, .21 * s, sk, a, .05); g.poly([(hx + .23 * s * math.cos(k), hy + .04 * s + .22 * s * math.sin(k)) for k in np.linspace(.1, 3.04, 14)], C["walnutd"], a); g.disc(hx, hy + .26 * s, .10 * s, C["walnutd"], a)
    for e in (-.08, .08): g.disc(hx + e * s, hy - .01 * s, .026 * s, C["inkd"], a)
    if tongue > .01: g.disc(hx, hy - .09 * s, .075 * s, C["inkd"], a); g.line([(hx, hy - .10 * s), (hx + .04 * s, hy - (.10 + (.24 + .05 * math.sin(t * 9)) * tongue) * s)], C["rose"], .11 * s, a, .2)
    else: g.line([(hx - .05 * s, hy - .09 * s), (hx, hy - .11 * s), (hx + .05 * s, hy - .09 * s)], C["velvet"], .02 * s, a)
    if pirate > .01:
        k = a * min(1, pirate * 2); up = .7 * (1 - pirate) ** 2 * s; g.line([(hx - .2 * s, hy + .12 * s), (hx + .2 * s, hy + .03 * s)], C["inkd"], .03 * s, k); g.disc(hx + .08 * s, hy, .075 * s, C["inkd"], k)
        g.poly([(hx - .40 * s, hy + .12 * s + up), (hx - .30 * s, hy + .36 * s + up), (hx, hy + .52 * s + up), (hx + .30 * s, hy + .36 * s + up), (hx + .40 * s, hy + .12 * s + up), (hx, hy + .19 * s + up)], C["inkd"], k); g.line([(hx - .3 * s, hy + .33 * s + up), (hx, hy + .47 * s + up), (hx + .3 * s, hy + .33 * s + up)], C["brass"], .03 * s, k)


def cog(g, x, y, r, ang, col, a=1., n=10, lamp=.03):
    p = []
    for k in range(n):
        for u, rr in ((-.28, .84), (-.16, 1.), (.16, 1.), (.28, .84)): q = ang + (k + u) * 2 * math.pi / n; p.append((x + r * rr * math.cos(q), y + r * rr * math.sin(q)))
    g.poly(p, col, a, lamp); g.disc(x, y, r * .60, col * .72, a); [g.line([(x, y), (x + .62 * r * math.cos(ang + k * 1.571), y + .62 * r * math.sin(ang + k * 1.571))], col, .15 * r, a) for k in range(4)]; g.disc(x, y, .18 * r, col * 1.15, a)


def works(g, x0, y0, x1, y1, t, a=1., spin=1.):
    """What's behind the front: a studded cylinder, a comb and wheels."""
    s = (y1 - y0) / 2.0; g.rect(x0, y0, x1, y1, C["walnutd"] * .55, a, 0, .06); cy = y0 + .62 * (y1 - y0); m = x0 + .60 * (x1 - x0)
    for k, (u, v, r) in enumerate(((.12, .42, .60), (.27, .66, .42), (.29, .24, .34))): cog(g, x0 + u * (x1 - x0), y0 + v * (y1 - y0), r * s, spin * t * (1 if k % 2 == 0 else -1.4) * .8 + k, C["brass"] * (.95 - .1 * k), a, 12 - 2 * k)
    X0, X1 = x0 + .40 * (x1 - x0), x1 - .25 * s; g.rect(X0, cy - .40 * s, X1, cy + .40 * s, C["brass"] * .9, a, .05, .05); g.shade([(X0, cy - .4 * s), (X1, cy - .4 * s), (X1, cy + .4 * s), (X0, cy + .4 * s)], 0, cy - .4 * s, 0, cy + .4 * s, C["walnutd"], .75 * a, 0)
    r = np.random.default_rng(8); u, p = r.random(80), r.random(80); q = (p + spin * t * .13) % 1; ok = q < .5
    for uu, qq in zip(u[ok], q[ok]): g.disc(X0 + .1 * s + uu * (X1 - X0 - .2 * s), cy + .38 * s * math.cos(qq * 2 * math.pi), .035 * s, C["cream"], a * math.sin(qq * 2 * math.pi), .3)
    n = 22; [g.rect(X0 + (k + .15) / n * (X1 - X0), y0 + .10 * s, X0 + (k + .85) / n * (X1 - X0), cy - .44 * s - .012 * k * s, C["moon"] * .82, a, 0, .01) for k in range(n)]


BOX_W, BOX_H = 2.75, 2.15          # half the width, and the height of the front, at s = 1
def window_at(x, y, s): return x, y + .62 * s
def mbox(g, x, y, s=1., t=0., lid=1., a=1., tone=1., glass=0., open_=0., date=True, spin=1., shine=0., wood=None, dance=1., inside=None, **who):
    """The box, seen from the front. y: the desk. open_: the front is taken off and shows the works. glass: the front is glass; inside(x0, y0, x1, y1) paints what's behind it."""
    W, H = BOX_W * s, BOX_H * s; wd = (C["walnut"] if wood is None else wood) * tone; br = C["brass"] * tone; top = y + H
    g.poly([(x - W * 1.06, y), (x + W * 1.06, y), (x + W * 1.22, y - .22 * s), (x - W * .98, y - .22 * s)], C["ink2"] * .4, .45 * a)
    # the lid, hinged at the back
    if lid > .02:
        h = 2.05 * s * math.sin(lid * 1.45); d = .16 * s; g.poly([(x - W * .97, top), (x + W * .97, top), (x + W * 1.03, top + h), (x - W * 1.03, top + h)], wd * .80, a); g.poly([(x - W * .90, top), (x + W * .90, top), (x + W * .955, top + h - d), (x - W * .955, top + h - d)], C["velvet"] * tone, a, .05)
        g.shade([(x - W * .90, top), (x + W * .90, top), (x + W * .955, top + h - d), (x - W * .955, top + h - d)], 0, top, 0, top + h, C["cream"], .30 * a * tone, 0); g.line([(x - W * 1.03, top + h), (x + W * 1.03, top + h)], br, .07 * s, a, .05)
        if dance > .01 and lid > .5: dancer(g, x, top + .02 * s, .92 * s * dance, t, a=a * sm(.5, .8, lid), spin=spin, **who)
    else: g.poly([(x - W * 1.03, top), (x + W * 1.03, top), (x + W * .95, top + .30 * s), (x - W * .95, top + .30 * s)], wd * 1.12, a); g.line([(x - W * .95, top + .30 * s), (x + W * .95, top + .30 * s)], br, .05 * s, a, .05)
    g.rect(x - W, y, x + W, top, wd, a, .02, .10 * s)
    for k in range(7):
        yy = y + H * (.09 + .13 * k); g.line([(x + W * u, yy + .035 * s * math.sin(u * 5 + k * 1.7) + .02 * s * math.sin(u * 13 + k)) for u in np.linspace(-.97, .97, 22)], (C["walnutl"] if k % 2 else C["walnutd"]) * tone * (wd.mean() / (C["walnut"].mean() * tone + 1e-6)), .035 * s, .38 * a)
    g.shade([(x - W, y), (x + W, y), (x + W, top), (x - W, top)], x - W, 0, x + W, 0, C["cream"], .17 * a * tone, 0); g.shade([(x - W, y), (x + W, y), (x + W, top), (x - W, top)], 0, y, 0, y + .5 * H, C["ink2"], .40 * a, 0)
    if open_ > .01:
        f = open_; works(g, x - W * .88, y + .16 * s, x + W * .88, top - .16 * s, t, a * f, spin)
    if glass > .01:
        x0, y0, x1, y1 = x - W * .90, y + .14 * s, x + W * .90, top - .14 * s; g.rect(x0, y0, x1, y1, C["ink2"] * .9, a * glass, 0, .05)
        if inside: inside(x0, y0, x1, y1)
        g.poly([(x0 + .3 * s, y0), (x0 + 1.0 * s, y0), (x0 + 1.9 * s, y1), (x0 + 1.2 * s, y1)], C["ink"], .06 * a * glass); g.rect(x0, y0, x1, y1, C["ink"], 0.004, 0, .05, C["brass"], .05 * s, a * glass)
    for u in (-1, 1):
        for v in (0, 1): X, Y = x + u * W, y + v * H; q, r = -u * .42 * s, (1 - 2 * v) * .42 * s; g.poly([(X, Y), (X + q, Y), (X, Y + r)], br, a, .08); g.disc(X + q * .28, Y + r * .28, .045 * s, C["brassd"] * tone, a)
    for u in (-.8, .8): g.disc(x + u * W, y - .04 * s, .13 * s, br * .8, a)
    g.rect(x - W * 1.03, top - .10 * s, x + W * 1.03, top + .05 * s, br * .95, a, .06, .03 * s)
    if date and open_ < .5 and glass < .5: wx, wy = window_at(x, y, s); g.rect(wx - 1.95 * s, wy - .50 * s, wx + 1.95 * s, wy + .50 * s, br, a, .10, .14 * s); g.rect(wx - 1.80 * s, wy - .36 * s, wx + 1.80 * s, wy + .36 * s, C["paper"] * (.45 + .55 * tone), a, .12 * tone, .08 * s, C["brassd"] * tone, .03 * s)
    if shine > .01:
        for k in range(7): q = (t * .55 + k * .37) % 1; r = .22 * s * math.sin(q * math.pi) * shine; px, py = x + W * (.9 * math.sin(k * 2.4)), y + H * (.5 + .45 * math.cos(k * 3.1)); g.line([(px - r, py), (px + r, py)], C["ink"], .02 * s, .9, 1); g.line([(px, py - r), (px, py + r)], C["ink"], .02 * s, .9, 1)


def date_on(s, x, y, k=1., color="#2B2320"):
    """The words in the date window of a box that stands at (x, y)."""
    wx, wy = window_at(x, y, k); q = label(s, wx, 0, 44 * k, color, "BOLD"); full = 3.3 * k
    if q.width > full: q.scale(full / q.width)
    return q.move_to([wx, wy, 0]).set_z_index(7)


def note(g, x, y, s, col, a=1., two=False, lamp=.9):
    g.disc(x, y, .11 * s, col, a, lamp); g.line([(x + .10 * s, y), (x + .10 * s, y + .48 * s)], col, .035 * s, a, lamp)
    if two: g.disc(x + .42 * s, y + .06 * s, .11 * s, col, a, lamp); g.line([(x + .52 * s, y + .06 * s), (x + .52 * s, y + .54 * s)], col, .035 * s, a, lamp); g.line([(x + .10 * s, y + .48 * s), (x + .52 * s, y + .54 * s)], col, .075 * s, a, lamp)
    else: g.line([(x + .10 * s, y + .48 * s), (x + .28 * s, y + .30 * s)], col, .05 * s, a, lamp)


def lullaby(g, x, y, t, a=1., s=1., n=11, h=3.0, w=2.6):
    """Cream notes that drift up like fireflies."""
    for k in range(n): q = (t * .20 + k / n) % 1; note(g, x + w * math.sin(k * 2.39) * (.35 + .65 * q) + .16 * math.sin(t * 1.6 + k), y + h * q, s * (.75 + .25 * (k % 3) / 2), C["cream"], a * math.sin(math.pi * q) ** .7, k % 3 == 0)


def player(g, x, y, s, t, kind, a=1.):
    """A tin musician. y: his feet. kind: 0 trumpet, 1 big drum, 2 tuba, 3 cymbals."""
    y = y + .10 * s * abs(math.sin(t * 7.5 + x)); u, b = C["uniform"], C["brass"]; [g.line([(x + e * s, y + .55 * s), (x + (e + .03 * math.sin(t * 7.5 + e * 9)) * s, y)], C["ink"], .15 * s, a) for e in (-.13, .13)]
    g.rect(x - .30 * s, y + .5 * s, x + .30 * s, y + 1.25 * s, u, a, .15, .08 * s); [g.disc(x, y + (.66 + .17 * k) * s, .035 * s, b, a, .5) for k in range(3)]; g.line([(x - .28 * s, y + 1.2 * s), (x + .28 * s, y + .62 * s)], C["ink"], .06 * s, a)
    g.disc(x, y + 1.47 * s, .22 * s, C["skin"], a, .05); [g.disc(x + e * s, y + 1.48 * s, .028 * s, C["inkd"], a) for e in (-.08, .08)]; g.disc(x - .13 * s, y + 1.40 * s, .04 * s, C["rose"], a); g.disc(x + .13 * s, y + 1.40 * s, .04 * s, C["rose"], a)
    g.rect(x - .22 * s, y + 1.62 * s, x + .22 * s, y + 2.10 * s, C["green"], a, .12, .03 * s); g.rect(x - .24 * s, y + 1.60 * s, x + .24 * s, y + 1.70 * s, b, a, .3, .02 * s); g.line([(x, y + 2.1 * s), (x + .04 * s, y + 2.42 * s)], C["ink"], .10 * s, a, .3)
    f = 1 if x >= 0 else -1
    if kind == 0: g.line([(x, y + 1.38 * s), (x + f * .72 * s, y + 1.50 * s)], b, .09 * s, a, .4); g.poly([(x + f * .70 * s, y + 1.44 * s), (x + f * 1.02 * s, y + 1.72 * s), (x + f * 1.08 * s, y + 1.36 * s)], b * 1.1, a, .5); g.line([(x + f * .2 * s, y + 1.05 * s), (x + f * .42 * s, y + 1.40 * s)], u * .8, .12 * s, a)
    if kind == 1: g.disc(x, y + .82 * s, .52 * s, C["ink"], a, .15); g.disc(x, y + .82 * s, .52 * s, u * .9, a, .1, .11 * s); q = math.sin(t * 15) * .3; [g.line([(x + e * .75 * s, y + 1.15 * s), (x + e * (.30 + e * q * .5) * s, y + .92 * s)], C["walnutl"], .06 * s, a) for e in (-1, 1)]
    if kind == 2: g.disc(x + .12 * s, y + .92 * s, .40 * s, b, a, .3, .16 * s); g.poly([(x + .30 * s, y + 1.2 * s), (x + .52 * s, y + 1.2 * s), (x + .92 * s, y + 2.0 * s), (x + .10 * s, y + 2.0 * s)], b * 1.08, a, .4)
    if kind == 3: q = .20 + .26 * abs(math.sin(t * 7.5)); [(g.poly([(x + e * q * s + .07 * s * math.cos(k), y + 1.0 * s + .36 * s * math.sin(k)) for k in np.linspace(0, 6.3, 18)], b * 1.1, a, .5), g.line([(x + e * .28 * s, y + 1.15 * s), (x + e * (q + .05) * s, y + 1.0 * s)], u * .8, .11 * s, a)) for e in (-1, 1)]


FETTI = np.random.default_rng(11).random((420, 7)); FCOL = np.array([rgb(c) for c in ("#FF4D5E", "#FFD45E", "#3FCB8C", "#FF9BD2", "#FFF4DC", "#C77BFF")])
def confetti(g, x, y, bt, a=1., n=420, s=1., first=0):
    """bt: seconds since it was thrown."""
    if bt <= 0: return
    f = FETTI[:n]; an = math.pi * (.12 + .76 * f[:, 0]); v = (4.5 + 8.5 * f[:, 1]) * s; k = 1.5 + f[:, 5]; e = (1 - np.exp(-k * bt)) / k; px = x + v * np.cos(an) * 1.25 * e + .25 * np.sin(bt * 3 + f[:, 2] * 9) * min(1, bt); py = y + v * np.sin(an) * 1.15 * e - (.95 + .5 * f[:, 3]) * s * (bt - e)
    for i in range(first, n):
        if abs(px[i]) > 7.3 or not -4.1 < py[i] < 4.1: continue
        q = bt * (3 + 6 * f[i, 4]) + f[i, 2] * 6; w, h = .11 * s, .15 * s * math.cos(q); c, d = math.cos(f[i, 6] * 6 + bt), math.sin(f[i, 6] * 6 + bt); g.poly([(px[i] + c * u - d * v_, py[i] + d * u + c * v_) for u, v_ in ((-w, -h), (w, -h), (w, h), (-w, h))], FCOL[i % 6] * (.75 + .3 * abs(math.cos(q))), a, .35)


def band(g, x, y, s, t, f, bt=9., a=1., rays=1., fetti=1.):
    """The marching band. y: the edge it climbs over. f: how far it's out."""
    if f <= .01: return
    if rays > .01:
        for k in range(14): q = math.pi * (k + .5) / 14 + .06 * math.sin(t * 1.3 + k); L = 9 * f; w = .085; g.shade([(x, y), (x + L * math.cos(q - w), y + L * math.sin(q - w)), (x + L * math.cos(q + w), y + L * math.sin(q + w))], x, y, x + L * math.cos(q), y + L * math.sin(q), (C["uniform"], C["coin"], C["green"])[k % 3], .60 * rays * a, 0)
    over = 1 + .25 * math.sin(math.pi * min(1, f)) ; F = f * over
    if fetti > .01: confetti(g, x, y, bt, a * fetti, 330)
    for u, v, z, k in ((-2.9, .15, .92, 0), (2.9, .15, .92, 0), (-1.75, .55, 1.0, 2), (1.75, .55, 1.0, 3), (0, .1, 1.25, 1)): player(g, x + u * s * F, y + (v * F - 1.6 * (1 - F)) * s, z * s * min(1, .35 + .65 * F), t, k, a * min(1, f * 3))
    if fetti > .01: confetti(g, x, y, bt, a * fetti, 420, 1., 330)


# ------------------------------------------------------------------ your hands, paper, small things
def hand(g, x, y, s=1., side=1, a=1., point=0., glove=0., up=0.):
    """A hand that comes from below. side 1: your right one. (x, y): the finger tips. point: only one finger is out."""
    c = mixc(C["skin"], C["paperd"] * .85, glove); F = lambda u, v: (x + side * u * s, y + v * s); g.poly([F(.05, -1.35), F(1.05, -1.20), F(2.1, -4.6), F(.65, -4.9)], C["cuff"], a, .03); g.poly([F(-.02, -1.18), F(1.05, -1.02), F(1.13, -1.42), F(.04, -1.62)], C["paper"], a, .03)
    g.poly([F(.0, -.62), F(.78, -.48), F(1.0, -.85), F(.92, -1.30), F(.12, -1.36), F(-.04, -1.0)], c, a, .03)
    for k, (u, v) in enumerate(((.05, 0), (.30, .07), (.54, .0), (.76, -.16))): v = v if k == 0 or point < .01 else v - .42 * point; g.line([F(u + .04, -.72), F(u, v - .10)], c * (1 - .03 * k), .205 * s, a, .03)
    g.line([F(.02, -1.05), F(-.32, -.62)], c * .95, .22 * s, a, .03)


def page(g, x, y, w, h, a=1., ang=0., edge=None, lines=5, col=None, seed=0, mark=None):
    c, d = math.cos(ang), math.sin(ang); P = lambda u, v: (x + u * c - v * d, y + u * d + v * c); g.poly([P(-w / 2 + .05, -h / 2 - .05), P(w / 2 + .05, -h / 2 - .05), P(w / 2 + .05, h / 2 - .05), P(-w / 2 + .05, h / 2 - .05)], C["ink2"], .35 * a); q = [P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)]; g.poly(q, C["paper"] if col is None else col, a, .05)
    if edge is not None: g.line(q, edge, .05, a, .1, True)
    for k in range(lines): v = h * (.34 - .68 * k / max(1, lines - 1)); e = .38 - .24 * (((k + seed) * 7) % 5 == 2); g.line([P(-w * .38, v), P(w * e, v)], C["paperd"] * .85, h * .035, a)


def swan(g, x, y, s, t=0., a=1., lamp=.35, bob=1.):
    """Folded from white paper, swimming to the left."""
    y = y + .05 * s * math.sin(t * 1.7) * bob; F = lambda *p: [(x + u * s, y + v * s) for u, v in p]; w = C["ink"]
    g.poly(F((-.62, .02), (.35, .0), (1.15, .85), (.10, .52)), w * .86, a, lamp); g.poly(F((-.62, .02), (.10, .52), (.62, 1.05), (-.10, .72)), w, a, lamp); g.poly(F((-.62, .02), (.35, .0), (.02, .30)), w * .70, a); g.poly(F((-.62, .02), (-.30, .16), (-.62, 1.12), (-.80, 1.06)), w * .94, a, lamp); g.poly(F((-.62, 1.12), (-.80, 1.06), (-1.12, .84), (-.78, 1.20)), C["cream"], a, lamp); g.line(F((-.62, .02), (.10, .52)), w * .6, .015 * s, a)


GLYPH = {k: [[(int(p[i]) / 2, int(p[i + 1]) / 4) for i in range(0, len(p), 2)] for p in v.split()] for k, v in dict(A="001420 0222", K="0004 0220 0224", X="0024 0420", Z="04240020", N="00040024 2024", T="0424 1410", E="24040020 0222", F="0004 0424 0222", H="0004 2024 0222", L="040020", M="0004122420", V="041024", W="0400122024", Y="0412 2412 1210", Q="0004242000 1120").items()}
def glyph(g, x, y, h, k, ang, col, a=1., lamp=.8):
    c, d = math.cos(ang), math.sin(ang)
    for p in GLYPH[k]: g.line([(x + ((u - .5) * .62 * c - (v - .5) * d) * h, y + ((u - .5) * .62 * d + (v - .5) * c) * h) for u, v in p], col, .11 * h, a, lamp)


# ------------------------------------------------------------------ the lighthouse
def beacon(g, x, y, s, t, on=1., jam=0., a=1., face=-1, grow=1., ghost=0., reach=9., rock=True, sway=1., light=C["cream"]):
    """y: the water. face: where the beam goes, -1 left. ghost: only a dashed outline."""
    h = 2.6 * s * grow; T = [(x - .42 * s, y + .35 * s), (x + .42 * s, y + .35 * s), (x + .27 * s, y + h), (x - .27 * s, y + h)]
    if ghost > .01: g.poly(T, C["cream"], .10 * ghost); g.line([(x - .42 * s, y + .35 * s), (x + .42 * s, y + .35 * s), (x + .27 * s, y + h), (x + .20 * s, y + h), (x + .20 * s, y + h + .46 * s), (x + .30 * s, y + h + .46 * s), (x, y + h + .78 * s), (x - .30 * s, y + h + .46 * s), (x - .20 * s, y + h + .46 * s), (x - .20 * s, y + h), (x - .27 * s, y + h)], C["cream"], .06, ghost, .35, True, [.17, .15]); return
    lx, ly = x, y + h + .26 * s; q = .20 * math.sin(t * .55) * sway
    if on > .01:
        L = reach * (1 - .55 * jam); ex, ey = lx + face * L * math.cos(q), ly + L * math.sin(q) * .8; w = .13 * L; b = on * (1 - .72 * jam) * a
        for k, z in ((1., .30), (.55, .34), (.22, .40)): g.shade([(lx, ly - .05 * s), (lx, ly + .05 * s), (ex, ey + w * k), (ex, ey - w * k)], lx, ly, ex, ey, light, z * b, 0)
        for r_, z in ((1.0, .10), (.55, .18)): g.disc(lx, ly, r_ * s, light, z * on * a, .5 * on)
    if rock: g.poly([(x - 1.7 * s, y - .12 * s), (x - 1.2 * s, y + .22 * s), (x - .6 * s, y + .48 * s), (x + .5 * s, y + .44 * s), (x + 1.1 * s, y + .26 * s), (x + 1.8 * s, y - .12 * s)], C["rock"], a); g.line([(x - 1.75 * s + .5 * s * k, y - .10 * s + .03 * s * math.sin(t * 2 + k)) for k in range(8)], C["ink"], .035 * s, .40 * a)
    g.poly(T, C["tower"] * .62, a, .02); g.shade(T, x - .4 * s, 0, x + .4 * s, 0, C["cream"], .40 * a, 0); W2 = lambda f: (.42 - .15 * f) * s
    for f in (.24, .62): y0, y1 = y + .35 * s + f * (h - .35 * s), y + .35 * s + (f + .17) * (h - .35 * s); g.poly([(x - W2(f), y0), (x + W2(f), y0), (x + W2(f + .17), y1), (x - W2(f + .17), y1)], C["velvet"] * 1.05, a)
    g.rect(x - .36 * s, y + h, x + .36 * s, y + h + .08 * s, C["rock"], a, 0, .02); g.rect(x - .20 * s, y + h + .08 * s, x + .20 * s, y + h + .46 * s, mixc(C["rock"], C["hot"], .15 + .85 * on), a, 1.3 * on, .03); g.poly([(x - .30 * s, y + h + .46 * s), (x + .30 * s, y + h + .46 * s), (x, y + h + .78 * s)], C["velvet"], a)
    if jam > .01:
        r = np.random.default_rng(5); n = 54; ks = list(GLYPH)
        for i in range(n):
            u, w, p, z = r.random(4); u = (u + t * .16) % 1; d = (.5 + u * reach * .78) * min(1, jam * 1.3); sp = (w - .5) * (.6 + 2.6 * u) * min(1.6, .5 + s * .6); gx = lx + face * d; gy = ly + sp + .12 * math.sin(t * 5 + i) + d * math.sin(q) * .5
            if -4 < gy < 4.1: glyph(g, gx, gy, (.24 + .26 * z) * min(1.5, .55 + .45 * s), ks[(i * 7 + int(t * 3 + i * .37)) % len(ks)], (p - .5) * 2.4 + t * (.5 + z) * (1 if i % 2 else -1), C["hot"] if i % 3 else C["coin"], jam * a * min(1, 6 * u) * min(1, 5 * (1 - u)), .9)


# ------------------------------------------------------------------ the sea
WAVES = [(k * math.cos(q), k * math.sin(q), .9 * k ** .5 * 1.6, 1. / k ** .72) for k, q in ((1.7, 1.35), (2.9, 1.9), (4.6, 1.1), (7.3, 1.75), (11.2, 1.4), (17., 2.05), (26., 1.2), (39., 1.65), (61., 1.95), (96., 1.3))]
_r = np.random.default_rng(21); BEADS = np.stack([_r.uniform(-1, 1, 1200), _r.uniform(0, 1, 1200)], 1); BEADS = np.array([(u * (.85 + 1.0 * v), .84 + 2.2 * v) for u, v in BEADS if u * u + (2 * v - 1) ** 2 < 1][:250]); GHOST = np.stack([_r.uniform(-1.15, 1.15, 1500), _r.random(1500)], 1)
class Sea(Canvas):
    """up, back, hor: the camera (height, distance, horizon on the screen). n: how many beads have fallen. ghost: the 5,000 that aren't needed. fall: drops still rain in."""
    base = dict(up=1., back=0., hor=1.35, sun=0., n=0., ghost=0., glow=0., calm=0., beads=1.)
    F, K, stars = 4.3, 3.0, True
    def put(self, X, Z, v):
        """Where a point of the water is on the screen, and how large things are there."""
        z = np.maximum(np.asarray(Z, float) + v["back"], .05); return self.F * np.asarray(X, float) / z, v["hor"] - v["up"] * self.K / z, 1 / z
    def water(self, g, v, t):
        w, h = max(240, g.w // 2), max(135, g.h // 2); x = ((np.arange(w) + .5) / w * W_ - W_ / 2).astype(np.float32); y = (4 - (np.arange(h) + .5) / h * 8).astype(np.float32); hor = v["hor"]; sun = v["sun"]; a = np.zeros((h, w, 3), np.float32)
        # the sky
        i = int(np.searchsorted(-y, -hor)); sy = (y[:i] - hor)[:, None]; e = np.exp(-sy / .85); e2 = np.exp(-sy / 2.6); sx = 1.6; side = np.exp(-((x - sx) / 5.2) ** 2)[None]
        night = rgb("#16252F") * (1 - e2[..., None]) + rgb("#34525A") * e2[..., None]; night = night + rgb("#D97A78") * (e * (.42 + .58 * side))[..., None] * .92; day = rgb("#6D94A0") * (1 - e2[..., None]) + rgb("#EFA88A") * e2[..., None] + rgb("#FFD79A") * (e * (.35 + .65 * side))[..., None] * .55
        sky = night * (1 - sun) + day * sun; a[:i] = np.broadcast_to(sky, (i, w, 3))
        if sun > .01: sh = hor - .5 + 1.25 * sun; d = np.hypot(x[None] - sx, y[:i, None] - sh); a[:i] += (rgb("#FFE9B8") * (np.clip((.46 - d) * 30, 0, 1) * .9 + .55 * np.exp(-(d / .9) ** 1.3))[..., None]) * min(1, sun * 2)
        # the water: slopes of eight waves, each fading out where it gets finer than the picture
        q = np.maximum(hor - y[i:], .012); z = (v["up"] * self.K / q)[:, None]; X = x[None] * z / self.F; Zw = z - v["back"]; pix = z * z / (v["up"] * self.K) * (8 / h); s = np.zeros((h - i, w), np.float32); sl = np.zeros_like(s); size = 1 / (1 + .16 * (v["up"] - 1)); W1 = np.sin(1.3 * X * size + .9 * Zw * size + .3 * t) + .8 * np.sin(2.3 * Zw * size - 1.1 * X * size - .4 * t)
        for k, (kx, kz, om, am) in enumerate(WAVES):
            kx, kz = kx * size, kz * size; fade = np.exp(-(kz * pix * .55) ** 2) * am; p = kx * X + kz * Zw + om * t * (.8 + .1 * (k % 3)) + W1 * (.5 + .22 * k); u = np.sin(p)
            if k >= 2: u = 1.9 * (1 - np.abs(u)) ** 1.6 - .62; fade = fade * 1.25 * (kz * kz + kx * kx) ** .13          # sharp little crests
            s += fade * u; sl += fade * (u if k >= 2 else np.cos(p))
        s *= .34 * (1 - .55 * v["calm"]); sl *= .34 * (1 - .55 * v["calm"]); f = np.clip(1 - q / 5.2, 0, 1)[:, None] ** 2.2          # f: how flat we look at the water
        deep = rgb("#0B3534") * (1 - sun) + rgb("#1E7468") * sun; lit = rgb("#2F8F80") * (1 - sun) + rgb("#7FD0B4") * sun; m = np.clip(.42 + .72 * s, 0, 1)[..., None]; col = deep * (1 - m) + lit * m
        ref = (rgb("#C97672") * (1 - sun) + rgb("#FFC38A") * sun); side = np.exp(-((x[None] - sx * (.9 + .1 * f)) / (3.4 + 3 * f)) ** 2); r = np.clip(f * .85 + .55 * sl * (1 - .5 * f), 0, 1) * (.30 + .70 * side); col = col * (1 - .78 * r[..., None]) + ref * (.78 * r[..., None])
        path = np.exp(-((x[None] - sx) / (.35 + 1.7 * (1 - f) + .4)) ** 2); gl = np.clip((sl - .30) * 5, 0, 1) * path * (.30 + .70 * sun) + np.clip((s - .62) * 4, 0, 1) * .16; col = col + (rgb("#FFE3BE") * gl[..., None]) * .85
        if v["glow"] > .01: gg = np.exp(-(((x[None] - 0) / 5.0) ** 2 + ((y[i:, None] + 1.4) / 1.9) ** 2)); col = col + rgb("#BDEBCF") * (v["glow"] * .30 * gg * (.6 + .5 * m[..., 0]))[..., None]
        a[i:] = col; line = np.exp(-((y - hor) / .035) ** 2)[:, None, None] * .5; a = a * (1 - line) + ref * line; ground(g, a)
        if sun < .8 and self.stars:
            r = np.random.default_rng(9); X, Y = r.uniform(-7, 7, 70), r.uniform(0, 1, 70) ** .6 * 3.2 + hor + 1.0; g.dots(X, Y, C["cream"], (.35 + .3 * np.sin(t * 2 + X * 7)) * (1 - sun / .8), 1.1, .2)
    def draw(self, g, v, t): self.water(g, v, t); self.far(g, v, t); self.drops(g, v, t); self.near(g, v, t)
    def far(self, g, v, t): pass
    def near(self, g, v, t): pass
    def bead(self, g, x, y, s, a=1., pale=False, rim=1.):
        r = .062 * s
        if r < .035: return
        if not pale: g.disc(x, y, 1.9 * r, C["plum"] * 1.6, .20 * a * rim, .35 * rim)
        g.poly([(x + 1.45 * r * math.cos(k), y - .1 * r + .85 * r * math.sin(k)) for k in np.linspace(0, 6.3, 12)], C["ink2"], .30 * a); g.poly([(x + r * math.cos(k), y + .82 * r * math.sin(k)) for k in np.linspace(0, 6.3, 14)], C["ink2"], a, 0); g.poly([(x + r * math.cos(k), y + .82 * r * math.sin(k)) for k in np.linspace(0, 6.3, 14)] if pale else [(x, y)] * 3, C["rim"], .3 * a); g.line([(x + r * math.cos(k), y + .82 * r * math.sin(k)) for k in np.linspace(.3, 2.9, 8)], C["rim"], max(.012, .28 * r), a * rim, .3 * rim)
    def drops(self, g, v, t):
        if v["beads"] > .01 and v["n"] > 0:
            n = min(250, int(v["n"]) + 1); B = BEADS[:n]; bob = .03 * np.sin(t * 1.6 + B[:, 0] * 5 + B[:, 1] * 3); x, y, z = self.put(B[:, 0] + .03 * np.sin(t * .7 + B[:, 1] * 9), B[:, 1], v); o = np.argsort(B[:, 1])[::-1]; age = np.clip((v["n"] - np.arange(n)) / 14, 0, 1)
            for i in o:
                if abs(x[i]) > 7.3 or y[i] < -4.2: continue
                f = float(age[i]); yy = y[i] + bob[i] * z[i] + 5.5 * (1 - min(1, f * 2)) ** 2; s = 2.05 * float(np.clip(z[i], .34, 1.25)) ** .75
                if .5 < f < 1: rr = (f - .5) * 1.1 * z[i]; g.line([(x[i] + rr * math.cos(k), y[i] + .36 * rr * math.sin(k)) for k in np.linspace(0, 6.3, 20)], C["rim"], .02, 1.6 * (1 - f))
                self.bead(g, x[i], yy, s, v["beads"], rim=.18 + .82 * sm(.14, .5, float(z[i])))
        if v["ghost"] > .01:
            Z = .02 + GHOST[:, 1] ** 1.0; yy = v["hor"] - .28 - Z * (v["hor"] + 3.9); xx = GHOST[:, 0] * 7; k = int(len(GHOST) * v["ghost"])
            for i in range(k): self.bead(g, xx[i], yy[i] + .02 * math.sin(t * 2 + i), .62 + .75 * Z[i], .55 * min(1, v["ghost"] * 2), True)


# ------------------------------------------------------------------ calendars, bars
def leaf(g, x0, y0, x1, y1, a=1., rows=5, cols=7, lit=None, col=None, head=True):
    """A calendar page. lit: function (row, col) -> (colour, strength) or None."""
    g.rect(x0 - .10, y0 - .12, x1 + .10, y1 + .06, C["ink2"], .45 * a, 0, .08); g.rect(x0, y0, x1, y1, C["paper"] if col is None else col, a, .05, .06); H = (y1 - y0) * (.16 if head else .0)
    if head: g.rect(x0, y1 - H, x1, y1, C["velvet"], a, .03, .05)
    m = .10; W, Hh = (x1 - x0 - 2 * m) / cols, (y1 - y0 - H - 2 * m) / rows
    for r in range(rows):
        for c in range(cols):
            X, Y = x0 + m + c * W, y1 - H - m - (r + 1) * Hh; q = lit(r, c) if lit else None; g.rect(X + .05, Y + .05, X + W - .05, Y + Hh - .05, C["paperd"] * .92, a * .55, 0, .05)
            if q: g.rect(X + .05, Y + .05, X + W - .05, Y + Hh - .05, q[0], a * q[1], .5 * q[1], .05)
def tick(g, x, y, s, col, a=1., w=.10): g.line([(x - .20 * s, y + .02 * s), (x - .04 * s, y - .16 * s), (x + .24 * s, y + .20 * s)], col, w * s, a, .2)


def stream(g, x0, x1, y0, y1, t, a=1., n=34, lean=0., seed=2):
    """The river, seen from the side: it rises. Blue is only for this. lean: how far it's pushed to one side."""
    r = np.random.default_rng(seed); b = C["blue"]; g.rect(x0, y0, x1, y1, b * .34, a, .05, .04); m = 26; v = np.linspace(0, 1, m); wv = min(1., .75 * (y1 - y0) / (x1 - x0))
    for i in range(n):
        u, p, w, z = r.random(4); x = x0 + (x1 - x0) * (u * .94 + .03 + wv * (.035 * np.sin(v * 7 + p * 6.3 + t * .9) + .02 * np.sin(v * 15 - t * 1.6 + w * 6))) + lean * v; x = np.clip(x, x0 + .04, x1 - .04) if not lean else x
        g.line(list(zip(x, y0 + (y1 - y0) * v)), mixc(b * .75, b * 1.25 + .12, z), .03 + .05 * w, a * (.35 + .4 * z), .25)
        q = (t * (.16 + .16 * w) + p) % 1; k = int(q * (m - 4)); g.line(list(zip(x[k:k + 4], y0 + (y1 - y0) * v[k:k + 4])), C["foam"], .05 + .03 * z, a * math.sin(math.pi * q), .9)


def bell(g, x, y, s, swing=0., a=1., cloth=0.):
    """It hangs from (x, y)."""
    c, d = math.cos(swing), math.sin(swing); F = lambda *p: [(x + (u * c + v * d) * s, y + (v * c - u * d) * s) for u, v in p]; prof = [(.10, -.18), (.30, -.28), (.40, -.60), (.46, -1.0), (.66, -1.28), (.72, -1.42)]
    g.line(F((0, .05), (0, -.2)), C["brassd"], .10 * s, a); k = 1.5 * swing; g.line(F((0, -1.0), (.35 * math.sin(k), -1.55)), C["brassd"], .07 * s, a); g.disc(*F((.38 * math.sin(k), -1.60))[0], .13 * s, C["brassd"], a)
    body = F(*prof, *[(-u, v) for u, v in prof[::-1]]); g.poly(body, C["brass"], a, .15); p0, p1 = F((-.7, -.8), (.7, -.8)); g.shade(body, *p0, *p1, C["cream"], .75 * a, 0); g.line(F((-.72, -1.42), (.72, -1.42)), C["brassd"], .09 * s, a); g.line(F((-.44, -.90), (.44, -.90)), C["brassd"], .04 * s, a)
    if cloth > .01:
        q = cloth; P = [(-.28, -.12), (.28, -.10), (.52, -.55), (.66, -1.0), (.92, -1.45), (.70, -1.86), (.30, -1.74), (-.05, -1.92), (-.42, -1.74), (-.78, -1.84), (-.94, -1.40), (-.64, -.95), (-.50, -.5)]; g.poly(F(*[(u, v * q) for u, v in P]), C["plum"] * 1.1, a * min(1, q * 2)); [g.line(F(*[(e * (.25 + .5 * w), -(.2 + 1.5 * w) * q) for w in np.linspace(0, 1, 6)]), C["plum"] * .7, .05 * s, a * q) for e in (-.9, -.35, .3, .85)]; g.line(F((-.34, -.36 * q), (.36, -.33 * q)), C["cream"], .08 * s, a * q)
