"""Pieces shared by the scenes of 9.6. The clock, `Painted`, `Word`, the field and the pages are 9.3's, the tower with its river is 9.1's, the cake is 9.4's.

    Wall      the fifty answers over the strip, the shot to remember. See its docstring for the dials
    card      one answer: red while it's wrong, turned over to white once it's right, gold if it comes right now and then
    shop, Bubble, drawers      the shop's front, a message in the chat, the order book
    Bars, Numbers              white bars that say their number
    Space, Page                9.3's field with the golden question, and the handbook
Red is a wrong answer. Gold is the question, and what works sometimes. Blue is only the river; the shoes are a dusty blue far from it.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
from scipy.ndimage import gaussian_filter1d
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
from hand import hand, grip, smooth
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, WARM, LAMP, PINK = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#FFCF87", "#FFC46B", "#FF9AA3"
rgb = lambda c: np.array(ManimColor(c).to_rgb()); clip = lambda x, a=0., b=1.: float(np.clip(x, a, b)); ease = lambda a, b, t: (lambda x: float(x * x * (3 - 2 * x)))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class S(TimedScene):
    """self.on("c1", "minus", 2) waits until the second "minus" of line c1 is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.3): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.3): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def swap(self, old, new, t=.55): t = min(t, .32); self.out(*old, t=t * .5); [m.set(a=0) for m in new if isinstance(m, Painted)]; self.add(*[m for m in new if isinstance(m, Painted)]); self.play(*[m.to("a", 1) if isinstance(m, Painted) else FadeIn(m) for m in new], run_time=t * .5)
    def close(self, end, t=.2):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def later(total, at, *anims):
    """An animation that begins `at` seconds into a play of `total` seconds. play() stretches everything to its own length, so the rest has to be filled."""
    n = max(a_ for a_, _ in anims); return Succession(Wait(at), AnimationGroup(*[x for _, x in anims], run_time=n), Wait(max(.05, total - at - n)))
def under(t): return VGroup(Rectangle(width=t.width + .24, height=t.height + .16, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return under(words(s, 20, SOFT).move_to([-6.75, -3.70, 0], aligned_edge=LEFT))
def src(s): return under(words(s, 20, SOFT).move_to([6.75, -3.70, 0], aligned_edge=RIGHT))
def big(s, x, y, size=80, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=36, color=INK, edge=None, fill=PANEL):
    t = label(s, x, y - .0036 * size, size, color, "BOLD"); return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0215 + .26, corner_radius=.14, stroke_color=edge or color, stroke_width=2.5, fill_color=fill, fill_opacity=.96).move_to([x, y, 0]), t).set_z_index(20)
def pop(m, s=1.12, t=.5): return m.animate(rate_func=there_and_back, run_time=t).scale(s)


# ---------------------------------------------------------------- painting
class Painted(ImageMobject):
    def __init__(self, fn, layer=-5, live=True, **v):
        v = {"a": 1.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, _rate=None, **k): return [self.to(a, b, **({"rate_func": _rate} if _rate else {})) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def tick(self, dt): pass
    def fresh(self, dt=0.):
        self.time += dt; self.tick(dt); now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not (self.live and self["a"] > .003): return self
        self.last = now; al = clip(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip(a))
def stroke(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004 or r < .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); [g.add_color_stop_rgba(t, *k, a * (1 - t) ** 2.2) for t in np.linspace(0, 1, 9)]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def box(c, x, y, w, h, r, color, a=1., edge=None, ew=.035):
    if a < .004 or w <= 0 or h <= 0: return
    r = min(r, w / 2, h / 2); c.new_sub_path(); X, Y = x - w / 2, y - h / 2
    for px, py, q in ((X + w - r, Y + r, -.5), (X + w - r, Y + h - r, 0), (X + r, Y + h - r, .5), (X + r, Y + r, 1)): c.arc(px, py, r, q * np.pi, (q + .5) * np.pi)
    c.close_path(); ink(c, color, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a); c.set_line_width(ew); c.stroke()
def halo(c, x, y, w, h, color, a=1., wide=.5):
    """Soft light round a box."""
    for j in range(16):
        q = (j + 1) / 16 * wide; box(c, x, y, w + 2 * q, h + 2 * q, .2 + q, color, .040 * a * (1 - j / 17))
def column(c, x, base, w, h, color=INK, a=1.):
    if h <= 0 or a < .01: return
    k = rgb(color); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgba(0, *(k * .86), a); g.add_color_stop_rgba(.3, *k, a); g.add_color_stop_rgba(1, *(k * .74), a); c.set_source(g); c.rectangle(x - w / 2, base, w, h); c.fill()


class Word:
    """Text as curves round its middle: w.draw(c, x, y, k). y is the middle of its capitals, so that words side by side share a baseline."""
    def __init__(self, s, size=54, color=INK, weight="BOLD"):
        m = label(s, 0, 0, size, color, weight); self.s, self.size, self.color = s, size, color; self.w = m.width; self.cap = size * .0100
        self.parts = [[p for p in q.get_subpaths()] for q in m.family_members_with_points()]
    def path(self, c, part):
        for p in part:
            c.move_to(*p[0][:2])
            for i in range(0, len(p) - 3, 4): c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2])
            c.close_path()
    def draw(self, c, x, y, k=1., a=1., color=None, only=None, left=False, room=99.):
        if a < .01: return
        k = min(k, room / self.w)
        c.save(); c.translate(x + (self.w / 2 * k if left else 0), y - self.cap * k / 2); c.scale(k, k); ink(c, self.color if color is None else color, a); c.new_path()
        for i, q in enumerate(self.parts):
            if only is None or i in only: self.path(c, q)
        c.fill(); c.restore()


def paste(c, a, x, y, w, h, o=1.):
    b = np.ascontiguousarray(a[..., [2, 1, 0, 3]]); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / a.shape[1], -h / a.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(0, 0, a.shape[1], a.shape[0]); c.clip(); c.paint_with_alpha(clip(o)); c.restore()

sm = lambda a, b, t: ease(a, b, t)
bend = lambda t: float(smooth(0, 1, t))


# ---------------------------------------------------------------- the field
F = np.load(DATA / "field.npz"); DOTS = F["dots"].astype(np.float64); LEVEL = F["level"]; Q0 = F["q"].astype(float); PATH = F["path"]; PATH_MAP = F["path_map"]; SEEN = F["seen"]; GOT = int(F["got"])
ROADS = [F[f"roads{k}"] for k in range(4)]; MEMBERS = [np.flatnonzero(LEVEL >= k) for k in range(4)]; GAP = 1.75
_r = np.random.default_rng(5); PHASE = _r.uniform(0, 6.28, (len(DOTS), 2)); PACE = _r.uniform(.4, 1.1, (len(DOTS), 2)); WEIGHT = _r.uniform(.45, 1., len(DOTS)); LATE = np.clip(np.hypot(*DOTS.T) / 7.2, 0, 1) * .30 + _r.uniform(0, .15, len(DOTS))
ORDER = np.argsort(np.hypot(*(DOTS - Q0).T)); SIZE = (.0165, .030, .055, .095)
STOPS = np.c_[DOTS[PATH], PATH_MAP]                                       # every stop of the search: across, up, map


def splat(m, c, X, Y, w, r, color, a=1., halo=.30):
    """Thousands of dots of radius r (frame units) at once: collected on a grid, blurred, and sharpened again if they're large."""
    if a < .01 or not len(X): return
    R = max(r * m.px, .3); n = 1 if R < 5 else 2 if R < 11 else 4; H, W = m.H // n, m.W // n; x, y = (X * m.px + m.W / 2) / n - .5, (m.H / 2 - Y * m.px) / n - .5; e = 3 * R / n + 2
    ok = (x > -e) & (x < W + e) & (y > -e) & (y < H + e); x, y, w = x[ok], y[ok], w[ok]
    if not len(x): return
    p = int(e) + 2; W2, H2 = W + 2 * p, H + 2 * p; x, y = x + p, y + p; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; at = (np.clip(j, 0, H2 - 2) * W2 + np.clip(i, 0, W2 - 2))
    b = np.bincount(np.concatenate([at, at + 1, at + W2, at + W2 + 1]), np.concatenate([w * (1 - u) * (1 - v), w * u * (1 - v), w * (1 - u) * v, w * u * v]), W2 * H2).reshape(H2, W2).astype(np.float32); s = max(.62 * R / n, .50); g = gaussian_filter(b, s, truncate=3.) * (2 * np.pi * s * s)
    k = float(np.clip((.62 * R / n - .8) / .8, 0, 1)); soft_ = np.clip(g * min(1., R / .85), 0, 1); hard = np.clip((g - .17) / .20, 0, 1) if k > 0 else 0.; v_ = soft_ * (1 - k) + hard * k
    if halo > 0: q = max(1, 4 // n); h2 = b[:H2 // q * q, :W2 // q * q].reshape(H2 // q, q, W2 // q, q).sum((1, 3)); s2 = max(2.6 * R / n / q, 1.4); h2 = gaussian_filter(h2, s2, truncate=2.6) * (2 * np.pi * s2 * s2); h2 = zoom_up(h2, q, H2, W2); v_ = np.clip(v_ + halo * .55 * (1 - np.exp(-.55 * h2)) * (1 - v_), 0, 1)
    v_ = v_[p:p + H, p:p + W] * a; out = np.empty((H, W, 4), np.uint8); col = rgb(color); out[..., :3] = (v_[..., None] * col * 255); out[..., 3] = v_ * 255; paste(c, out, 0, 0, m.W / m.px, m.H / m.px)
def zoom_up(a, q, H, W):
    if q == 1: return a[:H, :W]
    f = lambda L, M: np.clip((np.arange(L) + .5) / q - .5, 0, M - 1.001); y, x = f(H, a.shape[0]), f(W, a.shape[1]); i, j = y.astype(int), x.astype(int); v, u = (y - i)[:, None].astype(np.float32), (x - j)[None].astype(np.float32); A_, B_ = a[i], a[i + 1]; L = A_ * (1 - v) + B_ * v; return L[:, j] * (1 - u) + L[:, j + 1] * u


class Space(Painted):
    """The field with its maps. Dials:
        cx cy ch   the point the camera looks at (ch: height, one map is GAP above the next)      tilt  0 from straight above, 90 from the side      dist  16 shows the whole field, 3 a few hundred dots
        up1 up2 up3  how far the maps have risen      road0..road3  their roads      pick  the chosen one in twelve glows      dots  brightness of the lowest field
        q qx qy qh   the question (qh: height above the field)      th tx ty  its thread, and where that leads      fan  threads to every dot      seen  the dots a search looked at
        go   how far the search has come, in stops (0 to len(STOPS) - 1)      dive  0 to 1 hands the camera to the prepared flight `self.flight`
        fall   everything streams into one point      limit  radius of a dashed ring round the question      rush  many searches at once"""
    def __init__(self, extra=None, layer=-5, **v):
        self.extra, self.flight = extra, None
        super().__init__(Space.paint, layer, **(dict(cx=0., cy=0., ch=0., tilt=0., dist=16., up1=0., up2=0., up3=0., road0=0., road1=0., road2=0., road3=0., pick=0., dots=1., q=0., qx=Q0[0], qy=Q0[1], qh=0., th=0., tx=Q0[0], ty=Q0[1], fan=0., seen=0., go=0., gone=0., dive=0., fall=0., limit=0., rush=0., drift=1.) | v))
    def eye(self):
        """(cx, cy, ch, tilt, dist) right now."""
        if self.flight is not None and self["dive"] > 0:
            u = self["dive"] * (len(self.flight) - 1); i = min(int(u), len(self.flight) - 2); return (self.flight[i] + (self.flight[i + 1] - self.flight[i]) * (u - i))[:5]
        return np.array([self[k] for k in ("cx", "cy", "ch", "tilt", "dist")])
    def see(self, x, y, h=0., eye=None):
        """From the field to the frame: across, up, size."""
        cx, cy, ch, tilt, dist = self.eye() if eye is None else eye; t = np.radians(tilt); X, Y, Z = np.asarray(x) - cx, np.asarray(y) - cy, np.asarray(h) - ch; depth = dist + Y * np.sin(t) - Z * np.cos(t); s = 16 / np.maximum(depth, .05); return X * s, (Y * np.cos(t) + Z * np.sin(t)) * s, np.where(depth > .5, s, 0.)
    def at(self, x, y, h=0.): X, Y, s = self.see(x, y, h); return np.array([float(X), float(Y), 0.])
    def light(self, g):
        """Where the search is after g stops: (across, up, height)."""
        i = int(np.clip(g, 0, len(STOPS) - 1.001)); f = bend(g - i); a, b = STOPS[i], STOPS[i + 1]; p = a + (b - a) * f; up = [0, self["up1"], self["up2"], self["up3"]]; z = lambda q: q[2] * GAP * up[int(q[2])]; return np.array([p[0], p[1], z(a) + (z(b) - z(a)) * f])
    def paint(self, c, v):
        if self.flight is not None and v["dive"] > 0: v["go"] = float(np.interp(v["dive"] * (len(self.flight) - 1), np.arange(len(self.flight)), self.flight[:, 5]))
        t, eye = self.time, self.eye(); see = lambda x, y, h=0.: self.see(x, y, h, eye); P = DOTS + .010 * v["drift"] * np.sin(PHASE + PACE * t)
        if v["fall"] > 0:
            f = np.clip((v["fall"] * 1.45 - LATE) / 1., 0, 1); e = (f * f * (3 - 2 * f))[:, None]; an = 1.1 * f ** 1.5; R = np.c_[P[:, 0] * np.cos(an) - P[:, 1] * np.sin(an), P[:, 0] * np.sin(an) + P[:, 1] * np.cos(an)]; P = R * (1 - e) + np.array([0, 0]) * e
        low = 9. if v["go"] <= 0 and v["dive"] <= 0 else self.light(v["go"])[2]; low = min(low, 9.)
        for k in range(4):
            up = 1. if k == 0 else v[f"up{k}"]; z = GAP * k * up
            if up < .004: continue
            o = v["dots"] if k == 0 else min(1., 3 * up); o *= 1. if k == 0 or low > 8 else float(np.clip(1 - (z - low) / (.55 * GAP), 0, 1)) ** 1.5
            if o < .01: continue
            idx = MEMBERS[k] if k else slice(None); X, Y, s = see(P[idx, 0], P[idx, 1], z)
            if k and o > .02:
                g = [see(x, y, z) for x, y in ((-6.6, -3.9), (6.6, -3.9), (6.6, 3.9), (-6.6, 3.9))]
                if all(q[2] > 0 for q in g): c.move_to(*g[0][:2]); [c.line_to(*q[:2]) for q in g[1:]]; c.close_path(); ink(c, "#9FB0D8", .055 * o); c.fill_preserve(); ink(c, "#C9D2E6", .32 * o); c.set_line_width(.018); c.stroke()
            r = v[f"road{k}"] * o
            if r > .01: self.roads(c, k, P, z, see, r)
            seen_ = s > 0; X, Y, s, w = X[seen_], Y[seen_], s[seen_], WEIGHT[idx][seen_] if k == 0 else np.ones(int(seen_.sum()))
            if k == 0 and v["pick"] > 0: hot = LEVEL[seen_] >= 1; splat(self, c, X[hot], Y[hot], np.ones(int(hot.sum())), SIZE[1] * float(np.median(s[hot])) ** .62, LAMP, v["pick"] * o, .5)
            if not len(s): continue
            big_ = lambda q: SIZE[k] * float(np.median(q)) ** (.42 if k == 0 else .62)          # dots grow more slowly than the distances between them, so that a close look separates them
            if k >= 2:
                for x, y, q in zip(X, Y, s):
                    if abs(x) < 7.6 and abs(y) < 4.6: z_ = SIZE[k] * q ** .62; glow(c, x, y, 4.2 * z_, LAMP, .50 * o); disc(c, x, y, z_, "#FFF1D6", o)
                continue
            near = s.max() / s.min() > 1.5 and big_(s) * self.px > 2.2; band = np.digitize(s, np.quantile(s, (.45, .8))) if near else np.zeros(len(s), int)
            for j in range(band.max() + 1): i = band == j; i.any() and splat(self, c, X[i], Y[i], w[i], big_(s[i]), INK if k == 0 else "#FFE9C4", o, .30 if k == 0 else .45)
        if v["seen"] > .01: X, Y, s = see(P[SEEN, 0], P[SEEN, 1]); [(glow(c, x, y, .30 * q, GOLD, .7 * v["seen"]), disc(c, x, y, .055 * q, GOLD, v["seen"])) for x, y, q in zip(X, Y, s) if q > 0]
        if v["rush"] > .01:
            for i in range(90):
                u = (t * (.55 + .5 * WEIGHT[i]) + PHASE[i, 0]) % 1; j = int(t * (.55 + .5 * WEIGHT[i]) + PHASE[i, 0]); a = DOTS[(7919 * (i + 1) + 104729 * j) % 20000]; b = STOPS[0, :2] * 0 + np.array([a[0] * .2, 4.6]); f = min(1, u / .7); e = 1 - (1 - f) ** 3; p = b + (a - b) * e; X0, Y0, s0 = see(*p); q0 = b + (a - b) * max(0, e - .16); X1, Y1, _ = see(*q0); o = v["rush"] * (1 - max(0, (u - .7) / .3)); stroke(c, [(X1, Y1), (X0, Y0)], .03, GOLD, .7 * o * (f < 1)); glow(c, X0, Y0, .26, GOLD, .8 * o); disc(c, X0, Y0, .05, GOLD, o)
        qx, qy, qh = v["qx"], v["qy"], v["qh"]; X, Y, s = map(float, see(qx, qy, qh))
        if v["fan"] > .01:
            n = int(len(ORDER) * min(1, v["fan"])); I = ORDER[:n][:: 1 if n < 5000 else 2]; A_, B_, _ = see(P[I, 0], P[I, 1]); ink(c, GOLD, .16); c.set_line_width(.008); [(c.move_to(X, Y), c.line_to(a, b)) for a, b in zip(A_, B_)]; c.stroke()
        if v["limit"] > .01: c.set_dash([.16, .12]); ink(c, INK, .9); c.set_line_width(.05); c.new_path(); c.arc(X, Y, v["limit"] * s, 0, 7); c.stroke(); c.set_dash([])
        if v["th"] > .001:
            A_, B_, _ = map(float, see(v["tx"], v["ty"])); f = v["th"]; x1, y1 = X + (A_ - X) * f, Y + (B_ - Y) * f; stroke(c, [(X, Y), (x1, y1)], .13, GOLD, .16); stroke(c, [(X, Y), (x1, y1)], .045, GOLD, .95); f > .98 and glow(c, x1, y1, .42, GOLD, .7)
        if v["go"] > 0 or v["dive"] > 0: self.trail(c, v, see)
        if v["q"] > .01 and s > 0:
            z = min(s, 4.) ** .55; a = v["q"]
            if qh > .03: A_, B_, _ = map(float, see(qx, qy, 0)); stroke(c, [(X, Y), (A_, B_)], .02, GOLD, .25 * a)
            glow(c, X, Y, 1.0 * z, GOLD, .85 * a); glow(c, X, Y, .42 * z, GOLD, .8 * a); disc(c, X, Y, .105 * z, "#FFF6CF", a)
        if v["fall"] > .35: g = ease(.35, .98, v["fall"]); X, Y, _ = map(float, see(0, 0)); glow(c, X, Y, 4.2 * g, WARM, .55 * g); glow(c, X, Y, 1.7 * g, "#FFFFFF", .9 * g); disc(c, X, Y, .20 * g, "#FFFFFF", g)
        if self.extra: self.extra(self, c, v)
    def roads(self, c, k, P, z, see, a):
        E = ROADS[k]; X, Y, s = see(P[:, 0], P[:, 1], z) if k == 0 else (np.zeros(len(P)),) * 3
        if k: idx = MEMBERS[k]; X, Y, s = X.copy(), Y.copy(), s.copy(); X[idx], Y[idx], s[idx] = see(P[idx, 0], P[idx, 1], z)
        A_, B_ = E[:, 0], E[:, 1]; ok = (s[A_] > 0) & (s[B_] > 0) & (np.maximum(X[A_], X[B_]) > -7.3) & (np.minimum(X[A_], X[B_]) < 7.3) & (np.maximum(Y[A_], Y[B_]) > -4.2) & (np.minimum(Y[A_], Y[B_]) < 4.2); A_, B_ = A_[ok], B_[ok]
        if not len(A_): return
        sc = (s[A_] + s[B_]) / 2; order = np.digitize(sc, np.quantile(sc, (.33, .66)) if sc.max() / sc.min() > 1.3 else ()); wide, col = ((.0045, "#97A0B8"), (.0075, "#CDB68E"), (.017, "#FFC46B"), (.036, "#FFB347"))[k]
        for j in range(3):
            i = order == j
            if not i.any(): continue
            for q, o in (((3.2, .13), (1., .80)) if k > 1 else ((1., .62),)):
                ink(c, col, o * a); c.set_line_width(max(wide * float(np.median(sc[i])) * q, .006)); [(c.move_to(x, y), c.line_to(x1, y1)) for x, y, x1, y1 in zip(X[A_[i]], Y[A_[i]], X[B_[i]], Y[B_[i]])]; c.stroke()
    def trail(self, c, v, see):
        g = v["go"]; us = np.unique(np.r_[np.arange(0, g, 1 / 14), g]); L = np.array([self.light(u) for u in us]); X, Y, s = see(L[:, 0], L[:, 1], L[:, 2]); top = L[-1, 2]
        for i in range(1, len(us)):
            if s[i] <= 0 or s[i - 1] <= 0 or abs(X[i]) > 40: continue
            o = float(np.clip(1 - (min(L[i, 2], L[i - 1, 2]) - top) / (1.1 * GAP), .0, 1)) * (1 - v["gone"]); w = .030 * min(s[i], 3.2) ** .7 + .012; stroke(c, [(X[i - 1], Y[i - 1]), (X[i], Y[i])], w * 3.2, GOLD, .20 * o); stroke(c, [(X[i - 1], Y[i - 1]), (X[i], Y[i])], w, GOLD, o)
        z = min(float(s[-1]), 4.) ** .55; x, y = float(X[-1]), float(Y[-1]); glow(c, x, y, 1.1 * z, WARM, .95); disc(c, x, y, .10 * z, "#FFFFFF")





# ---------------------------------------------------------------- pages and tiles
class Page:
    """A lit sheet with real words. rows: lines of text. draw(..., hot={(row, word): share}) lights words up."""
    def __init__(self, title, rows, w, h, size=34, gap=.56, head=46):
        self.w, self.h, self.gap = w, h, gap; self.title = Word(title, head, PENCIL); self.rows = []
        for s in rows: ws = [Word(x, size, PENCIL, "SEMIBOLD") for x in s.split()]; self.rows.append((s.split(), ws))
        self.space = size * .0072; self.q = min(1., (w - .84) / max(sum(x.w for x in ws) + self.space * (len(ws) - 1) for _, ws in self.rows))
    def spots(self):
        """Middle of every word, and its width, relative to the middle of the sheet."""
        out = []; y = self.h / 2 - 1.42
        for r, (names, ws) in enumerate(self.rows):
            x = -self.w / 2 + .42
            for i, q in enumerate(ws): out.append((r, i, names[i], x + q.w * self.q / 2, y - r * self.gap, q.w * self.q)); x += (q.w + self.space) * self.q
        return out
    def draw(self, c, x, y, k=1., a=1., turn=0., hot=None, tone=PAPER, shade=0.):
        if a < .01: return
        c.save(); c.translate(x, y); c.rotate(turn); c.scale(k, k); rect(c, .09, -.10, self.w, self.h, "#000000", .40 * a); rect(c, 0, 0, self.w, self.h, tone, a); self.title.draw(c, -self.w / 2 + .42, self.h / 2 - .66, min(1, (self.w - .84) / self.title.w), a, left=True); rect(c, 0, self.h / 2 - 1.02, self.w - .84, .035, "#9A9484", a)
        for r, i, name, X, Y, w in self.spots():
            q = (hot or {}).get((r, i), 0.)
            if q > .01: box(c, X, Y, (w + .16) * min(1, .6 + .4 * q), .50, .07, "#F2C94C", q * a)
            self.rows[r][1][i].draw(c, X, Y, self.q, a=a * (1 - shade * (1 - q)))
        c.restore()
def slip(c, x, y, w, h, a=1., seed=0, lines=5, turn=0., tone=PAPER, hot=0.):
    """A small page whose writing is only hinted at."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(turn); rect(c, .04 * w, -.04 * w, w, h, "#000000", .35 * a); rect(c, 0, 0, w, h, tone, a); r = np.random.default_rng(seed + 3).uniform(.5, .97, lines); g = h * .80 / lines
    for i in range(lines): b = w * .82 * r[i]; rect(c, -w * .41 + b / 2, h * .40 - (i + .5) * g, b, g * .40, "#6F6857" if i else "#4A4538", a)
    if hot > .01: ink(c, GOLD, hot * a); c.set_line_width(.05 * w); c.rectangle(-w / 2, -h / 2, w, h); c.stroke()
    c.restore()
def paint_tile(c, word, x, y, w=None, h=.92, a=1., k=1., edge=INK, fill="#232838", color=None, warm=0.):
    """A word on 9.1's strip."""
    if a < .01: return
    w = (word.w + .5 if w is None else w) * k; h = h * k; warm > .01 and glow(c, x, y, .8 * w + .5, WARM, .5 * warm * a); box(c, x, y, w, h, .13 * k, fill, a, edge, .045 * k); word.draw(c, x, y, k, a, color)
def stamped(c, word, x, y, w=None, h=.92, a=1., k=1., turn=.025):
    """A result: a slip of paper, never quite straight."""
    if a < .01: return
    w = (word.w + .5 if w is None else w) * k; c.save(); c.translate(x, y); c.rotate(turn); rect(c, .05, -.06, w, h * k, "#000000", .4 * a); rect(c, 0, 0, w, h * k, "#F3E7CB", a); word.draw(c, 0, 0, k, a, PENCIL); c.restore()
def rounded(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def arrow(c, p, q, w, color, a=1., shine=0.):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .05 or a < .01: return
    d /= n; e = np.array([-d[1], d[0]]); H = min(4.0 * w, .6 * n); r = q - d * H
    for j in range(6 if shine else 0): stroke(c, [p, r], w * (1.5 + .55 * j), color, .055 * a * shine)
    stroke(c, [p, r], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(r + e * H * .48)); c.line_to(*(r - e * H * .48)); c.close_path(); c.fill()
def dashed(c, pts, w, color, a=1., on=(.2, .16)): c.set_dash(list(on)); stroke(c, pts, w, color, a); c.set_dash([])


# ---------------------------------------------------------------- the river, from 8.1, with a clock of its own so that it can stand still
_r = np.random.default_rng(8); TEX = gaussian_filter(_r.normal(size=(768, 96)), (26, 2.0), mode="wrap"); TEX = (.65 * TEX / TEX.std() + .35 * (lambda q: q / q.std())(gaussian_filter(_r.normal(size=(768, 96)), (9, .9), mode="wrap"))); TEX = np.clip(.42 + .23 * TEX, 0, 1).astype(np.float32)
DEEP, WATER, LIGHT = (rgb(q).astype(np.float32) for q in ("#0B2A63", "#2F74E6", "#B9D7FF"))
def water(c, px, phase, x, w, y0, y1, a=1., bright=1., lit=None):
    """The river between y0 and y1. lit: a height at which a light is climbing."""
    z = px / 3; soft = .16; pad = .2; W, H = max(6, int((w + 2 * pad) * z)), max(4, int((y1 - y0) * z)); d = (np.arange(W) + .5) / z - w / 2 - pad; y = y1 - (np.arange(H) + .5) / z
    fy = (y - phase) * 46; i0 = np.floor(fy).astype(int); fr = (fy - i0)[:, None]; cx = d * 13; j0 = np.floor(cx).astype(int); cf = (cx - j0)[None]; T = lambda i, j: TEX[i[:, None] % 768, j[None] % 96]
    q = (T(i0, j0) * (1 - fr) + T(i0 + 1, j0) * fr) * (1 - cf) + (T(i0, j0 + 1) * (1 - fr) + T(i0 + 1, j0 + 1) * fr) * cf; u = np.clip(np.abs(d) / (w / 2), 0, 1); q = (q * (.62 + .38 * (1 - u ** 3))[None])[..., None]
    col = (DEEP + (WATER - DEEP) * np.clip(q * 1.45, 0, 1) + (LIGHT - WATER) * np.clip(q - .66, 0, 1) * 1.5) * bright
    if lit is not None: col = col + (LIGHT - col) * (.85 * np.exp(-((y - lit) / .34) ** 2))[:, None, None]
    al = np.where(np.abs(d) < w / 2, 1., .30 * np.exp(-(np.abs(d) - w / 2) / (soft * .5)))[None, :, None] * np.ones((H, 1, 1)); out = np.empty((H, W, 4), np.uint8); out[..., :3] = np.clip(col, 0, 1) * al * 255; out[..., 3:] = al * 255
    paste(c, out, x, (y0 + y1) / 2, w + 2 * pad, y1 - y0, a)


_t = np.random.default_rng(4); SPARK = _t.random((700, 4))
def tower(c, px, phase, x, foot, w, h, a=1., pulse=None, bright=1., floors=6):
    """The model from outside: floors with a river through the middle. pulse 0..1: a light climbs from the foot to the roof."""
    if a < .01: return
    gap = .07; fh = h / floors; rw = min(.26 * w, 1.15); lit = None if pulse is None else foot + pulse * h; glow(c, x, foot + h / 2, .75 * h, "#33415F", .35 * a)
    for i in range(floors):
        y = foot + fh * (i + .5); near = 0. if lit is None else float(np.exp(-((y - lit) / (.8 * fh)) ** 2)); edge = mix(rgb(EDGE), rgb(INK), .55 * near); box(c, x, y, w, fh - gap, .13, rgb("#1A1F2D") * (1 + .5 * near), a, edge, .03)
        for j in range(54):                                                                         # small lights on both sides of the river
            u, v, s, q = SPARK[i * 54 + j]; side = -1 if j % 2 else 1; X = x + side * (rw / 2 + .22 + u * (w / 2 - rw / 2 - .42)); Y = y + (v - .5) * (fh - .34); on = (.10 + .16 * (.5 + .5 * np.sin(phase * (2 + 3 * s) + 9 * q)) + .75 * near * (q > .45)) * a; disc(c, X, Y, .045, "#DCE3F2", on)
    water(c, px, phase, x, rw, foot, foot + h, a, bright, lit)

# ---------------------------------------------------------------- small things
SHOE, GREEN, CREAM = "#7FA9C4", "#3E6A58", "#F1E9D6"                       # the shoes are a dusty blue, far from the river's
VIS, VFILL = "#8FE0A6", "#16291F"
RND = np.random.default_rng(12).random((600, 5))
def poly(c, P, color, a=1.): ink(c, color, a); c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
def oval(c, x, y, rx, ry, color, a=1.):
    if a < .004 or rx <= 0 or ry <= 0: return
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink(c, color, a); c.fill()
def cross(c, x, y, r, a=1., w=.12, color=WRONG): stroke(c, [(x - r, y - r), (x + r, y + r)], w, color, a); stroke(c, [(x - r, y + r), (x + r, y - r)], w, color, a)
def tick(c, x, y, r, a=1., w=.12, color=INK): stroke(c, [(x - r, y), (x - .3 * r, y - .75 * r), (x + r, y + .8 * r)], w, color, a)
class Numbers:
    """All whole numbers from 0 to `top`, made beforehand, because no text may be worked out while painting."""
    def __init__(self, size=80, top=100, color=INK): self.w = [Word(str(k), size, color) for k in range(top + 1)]
    def draw(self, c, n, *a, **k): self.w[int(round(np.clip(n, 0, len(self.w) - 1)))].draw(c, *a, **k)


def shoe(c, x, y, s, color=SHOE, a=1., slipper=False):
    """A shoe seen from the side, about 2 wide at s = 1."""
    c.save(); c.translate(x, y); c.scale(s, s); k = rgb(color); c.new_path(); c.move_to(-.95, -.38)
    if slipper: c.line_to(-.95, -.18); c.curve_to(-.4, -.16, -.15, .05, .05, .30); c.curve_to(.5, .30, .95, .02, 1.0, -.38)
    else: c.line_to(-.95, .52); c.curve_to(-.7, .60, -.45, .58, -.30, .50); c.curve_to(-.1, .20, .25, .10, .62, .02); c.curve_to(.92, -.06, 1.0, -.2, 1.0, -.38)
    c.close_path(); g = cairo.LinearGradient(0, .6, 0, -.4); g.add_color_stop_rgba(0, *np.clip(k * 1.18, 0, 1), a); g.add_color_stop_rgba(1, *(k * .72), a); c.set_source(g); c.fill(); box(c, .02, -.44, 2.08, .16, .07, "#CFC7B4", a)
    if not slipper: [stroke(c, [(-.22 + .20 * i, .36 - .10 * i), (-.05 + .20 * i, .50 - .12 * i)], .07, "#3B4A57", a) for i in range(3)]
    else: disc(c, .25, .28, .13, "#F4F1E8", a)
    c.restore()
def shoebox(c, x, y, s, a=1.):
    c.save(); c.translate(x, y); c.scale(s, s); box(c, 0, -.12, 1.8, .85, .05, "#B98B52", a, "#7A5930", .05); box(c, 0, .38, 1.96, .32, .05, "#D2A568", a, "#7A5930", .05); rect(c, .45, -.14, .62, .40, "#F4E9CF", a); c.restore()
def doorsign(c, x, y, s, a=1.):
    c.save(); c.translate(x, y); c.scale(s, s); stroke(c, [(-.62, .18), (0, .72), (.62, .18)], .06, "#8C7A5C", a); disc(c, 0, .72, .07, "#8C7A5C", a); box(c, 0, -.16, 1.75, .80, .10, "#FBF4E2", a, "#7A5930", .06); [rect(c, 0, y_, w_, .09, "#6B5B40", a) for y_, w_ in ((.02, 1.2), (-.20, .8), (-.38, 1.0))]; c.restore()
def small(c, kind, x, y, s, a=1.):
    """The little drawings on the other cards."""
    c.save(); c.translate(x, y); c.scale(s, s); k = "#6F6857"
    if kind == 0: box(c, 0, 0, 1.4, 1., .05, "#C9A266", a, k, .06); stroke(c, [(0, .5), (0, -.5)], .12, "#F1E3C2", a)
    if kind == 1: disc(c, 0, 0, .58, k, a); disc(c, 0, 0, .49, "#FBF4E2", a); stroke(c, [(0, .32), (0, 0), (.24, -.12)], .09, k, a)
    if kind == 2: poly(c, [(-.6, 0), (-.25, .42), (.65, .42), (.65, -.42), (-.25, -.42)], "#C9A266", a); disc(c, -.28, 0, .10, "#FBF4E2", a)
    if kind == 3: box(c, -.2, .1, 1.1, .7, .05, "#93A38F", a); box(c, .62, 0, .5, .5, .05, "#B4C1AF", a); [disc(c, q, -.32, .16, k, a) for q in (-.45, .5)]
    if kind == 4: box(c, 0, 0, 1.4, .9, .08, "#D8C7A0", a, k, .05); rect(c, 0, .18, 1.36, .17, k, a)
    if kind == 5: poly(c, [(-.3, .5), (.3, .5), (.8, .2), (.6, -.1), (.36, .05), (.36, -.55), (-.36, -.55), (-.36, .05), (-.6, -.1), (-.8, .2)], "#A9968C", a)
    c.restore()


# ---------------------------------------------------------------- the wall of fifty, the shot to remember
HERO = {12: "box", 25: "sign", 37: "shoe"}; STRIPY, STRIPH = -2.74, 1.50
def _groups():
    r = np.random.default_rng(21); rest = [i for i in r.permutation(50) if i not in HERO]; g = np.zeros(50, int); g[rest[25:39]] = 1; g[rest[39:]] = 2; g[25] = 1; g[37] = 2; return g
GROUP = _groups(); COLD = [i for i in np.flatnonzero(GROUP == 2) if i != 37][1::2]; WARMED = [i for i in np.flatnonzero(GROUP == 2) if i not in COLD]          # four of the last nine never come right, five sometimes do
KINDS = np.random.default_rng(5).integers(0, 6, 50); SEAT = np.array([((i % 10 - 4.5) * 1.385, 3.33 - 1.08 * (i // 10)) for i in range(50)]); FAR = np.hypot(SEAT[:, 0] * .55, SEAT[:, 1] + 2.4); FAR = (FAR - FAR.min()) / (FAR.max() - FAR.min()); LUCKY = [i for i in np.flatnonzero(GROUP == 0) if i != 12][3:24:9] + [int(np.flatnonzero(GROUP == 1)[4])]


def card(c, i, x, y, white=0., k=1., a=1., t=0., gold=0., cold=0., kind=None, turn=0., wide=1.28, high=.99):
    """One failed answer. white 0..1 turns it over. gold: comes right now and then. cold: never does."""
    if a < .01: return
    q = float(np.clip(white, 0, 1)); sx = abs(np.cos(np.pi * q)); face = q >= .5; hit = np.sin(np.pi * q); w, h = wide * k, high * k; beat = .5 + .5 * np.sin(1.6 * t + 1.7 * i)
    if face: glow(c, x, y, 1.15 * w, "#FFF4DC", (.22 + .5 * hit) * a)
    elif gold > .01: glow(c, x, y, 1.25 * w, GOLD, (.40 + .25 * beat) * gold * a)
    else: glow(c, x, y, 1.05 * w, WRONG, (.16 + .20 * beat) * (1 - .8 * cold) * a)
    c.save(); c.translate(x, y); c.rotate(.012 * np.sin(.9 * t + 2.3 * i) + turn); c.scale(max(sx, .02) * k * (1 + .16 * hit), k * (1 + .16 * hit)); edge = mix(rgb(WRONG), rgb(GOLD), gold) if not face else rgb("#FFFFFF"); edge = edge * (1 - .55 * cold) if not face else edge
    box(c, .05, -.06, wide, high, .10, "#000000", .4 * a); box(c, 0, 0, wide, high, .10, "#F6F1E4" if face else mix(mix(rgb("#4A1D27"), rgb("#4A3B1D"), gold), rgb("#24161B"), cold), a, edge, .045)
    kind = kind or HERO.get(i); col = "#8B8470" if face else mix(mix(rgb("#D98A94"), rgb("#E8D08A"), gold), rgb("#6B4A50"), cold); dim = a * (1 if face else .92 - .4 * cold); s = wide / 1.28
    if kind == "box": shoebox(c, 0, .08 * s, .46 * s, dim)
    elif kind == "sign": doorsign(c, 0, -.04 * s, .56 * s, dim)
    elif kind == "shoe": shoe(c, 0, .04 * s, .50 * s, SHOE, dim)
    else:
        small(c, KINDS[i], -.36 * s, .16 * s, .28 * s, dim); r = RND[i]; rect(c, .24 * s, .26 * s, .50 * s, .07 * s, col, dim); rect(c, (.24 - .06 * r[0]) * s, .08 * s, (.50 - .12 * r[0]) * s, .07 * s, col, dim)
        n = 1 if face else 2; [rect(c, (-.50 + .5 * L) * s, (-.12 - .135 * j) * s, L * s, .07 * s, col, dim) for j in range(n + 1) for L in [(.62 + .38 * r[j + 1]) * (.55 if face and j else 1)]]
    c.restore()


class Wall(Painted):
    """Fifty answers over the strip. Dials:
        come 0..1   the cards fall into place        read 0..1  a light that goes over all of them, one after another
        w1, w2      the waves of the right page and of the three examples (0 before, 1 through)
        g           the last nine: five begin to glow in gold, four go cold       back  a few white ones turn red again: 0..1
        page, ex, ten   what lies on the strip: 0 away (above the edge of the frame), 1 down      luck  three white cards flicker
        count       the number on the right is shown       z, cx, cy  the camera      only  0..1 everything but the last nine steps back
        tw          a tower beside the wall, and `thread` from the five golden cards into it      tx, ty   where the tower stands
    `hide` keeps the place of a card empty, for one that has come forward."""
    def __init__(self, hide=(), extra=None, layer=-5, **v):
        self.hide, self.extra, self.phase = hide, extra, 0.; self.num = Numbers(92, 50); self.l = dict(page=[Word(q, 48, PENCIL) for q in ("the right", "page")], ex=[Word(q, 48, PENCIL) for q in ("3 good", "answers")], ten=[Word(q, 48, PENCIL) for q in ("10", "tries")], of=Word("of 50 right", 32, SOFT))
        super().__init__(Wall.paint, layer, **(dict(come=1., read=0., w1=0., w2=0., g=0., back=0., page=0., ex=0., ten=0., luck=0., count=0., z=1., cx=0., cy=0., only=0., tw=0., thread=0., tx=9.3, strip=1., dark=0., pulse=0.) | v))
    def tick(self, dt): self.phase += .8 * dt
    def white(self, i, v):
        w = v["w1"] if GROUP[i] == 0 else v["w2"] if GROUP[i] == 1 else 0.; q = float(ease(0, 1, (w * 1.42 - FAR[i]) / .42)) if w > 0 else 0.
        if i in LUCKY and v["luck"] > 0: q *= 1 - max(0., np.sin(2.4 * self.time + 1.9 * LUCKY.index(i))) ** .5 * v["luck"]
        if i in LUCKY[:3] and v["back"] > 0: q *= 1 - ease(0, 1, v["back"] * 1.6 - .2 * LUCKY.index(i))
        return q
    @property
    def right(self): v = {k: t.get_value() for k, t in self.v.items()}; return sum(self.white(i, v | {"luck": 0.}) >= .5 for i in range(50))
    def paint(self, c, v):
        c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); a = 1 - .75 * v["dark"]
        if v["tw"] > .01: tower(c, self.px * v["z"], self.phase, v["tx"], STRIPY + STRIPH / 2, 4.0, 5.95, v["tw"], None, 1., 6)
        for k, up in ((v["w1"], 1), (v["w2"], 1)):                       # the wave itself: a ring of warm light that opens from the strip
            if 0 < k < 1: R = .6 + 9.5 * k; [(ink(c, "#FFE9BE", .055 * (1 - k) ** .4 * a), c.set_line_width(.25 + .30 * j), c.save(), c.translate(0, -2.3), c.scale(1.5, 1), c.new_path(), c.arc(0, 0, R * .72, .02, np.pi - .02), c.restore(), c.stroke()) for j in range(6)]
        if v["thread"] > .01 and v["tw"] > .01:
            for n, i in enumerate(WARMED):
                x, y = SEAT[i]; X, Y = v["tx"] - .1, 3.2 - 1.05 * n; u = np.linspace(0, min(1, v["thread"] * 1.3), 40); P = [((1 - q) ** 3 * x + 3 * (1 - q) ** 2 * q * (x + 1.6) + 3 * (1 - q) * q * q * (X - 3.4) + q ** 3 * X, (1 - q) ** 3 * y + 3 * (1 - q) ** 2 * q * (y + 1.0) + 3 * (1 - q) * q * q * Y + q ** 3 * Y) for q in u]; stroke(c, P, .20, GOLD, .16); stroke(c, P, .055, GOLD, .95); s = (self.time * .35 + .2 * n) % 1; s < u[-1] and glow(c, *P[int(s / max(u[-1], .01) * (len(P) - 1))], .45, "#FFF6CF", .95)
        for i in range(50):
            if i in self.hide: continue
            x, y = SEAT[i]; u = clip(v["come"] * 1.9 - .9 * (((i * 17) % 50) / 50)); fall = (1 - u) ** 2
            if u <= 0: continue
            q = self.white(i, v); last = GROUP[i] == 2; o = a * (1 - .80 * v["only"] * (not last)); rd = v["read"] * 54 - i; lit = float(np.exp(-(rd / 2.0) ** 2)) if v["read"] > 0 else 0.; g_ = v["g"] if i in WARMED else 0.; cd = v["g"] if i in COLD else 0.
            if lit > .02: glow(c, x, y, 1.6, "#FFFFFF", .55 * lit)
            card(c, i, x, y + 7.5 * fall, q, 1 + .12 * lit, o, self.time, g_, cd, turn=.5 * fall * (1 if i % 2 else -1))
        if v["strip"] > .01: self.lay(c, v)
        if self.extra: self.extra(self, c, v)
    def lay(self, c, v):
        o = v["strip"]; y = STRIPY; rect(c, 0, y, 40, STRIPH, DARK, o); [stroke(c, [(-20, y + s * STRIPH / 2), (20, y + s * STRIPH / 2)], .028, EDGE, o) for s in (-1, 1)]; drop = lambda u: (4.2 * (1 - smooth(0, 1, u)) if u < 1 else 0.)
        for k, x, w in (("page", -5.4, 2.8), ("ex", -2.45, 2.5), ("ten", .05, 1.9)):
            u = v[k]
            if u <= .01: continue
            dy = -2.6 * (1 - smooth(0, 1, u)); al = clip(4 * u) * o; glow(c, x, y + dy, .8 * w, "#FFF0CC", .45 * al * (.8 + .2 * np.sin(2 * self.time)))
            if k == "ex": [slipcard(c, x + .13 * (2 - j), y + dy + .10 * (2 - j) - .06, w, 1.28, al) for j in range(2)]
            slipcard(c, x, y + dy - .04, w, 1.32, al, -.012); [q.draw(c, x, y + dy + .28 - .55 * j, 1., al, room=w - .3) for j, q in enumerate(self.l[k])]
        if v["count"] > .01: self.num.draw(c, self.right, 3.45, y + .02, 1.0, v["count"] * o); self.l["of"].draw(c, 4.42, y - .16, 1., v["count"] * o, left=True)


def slipcard(c, x, y, w, h, a=1., turn=0., tone=PAPER):
    c.save(); c.translate(x, y); c.rotate(turn); rect(c, .06, -.07, w, h, "#000000", .4 * a); rect(c, 0, 0, w, h, tone, a); c.restore()
class Bubble:
    """A message, painted: rows of words in a rounded box. who "u" the customer, "m" the assistant."""
    def __init__(self, rows, size=46, who="u", w=None):
        self.rows = [Word(r, size, INK, "SEMIBOLD") for r in rows]; self.who = who; self.gap = size * .0185; self.w = w or max(q.w for q in self.rows) + .8; self.h = self.gap * (len(rows) - 1) + size * .0100 + .72
    def draw(self, c, x, y, k=1., a=1., hot=None, edge=None, color=INK):
        if a < .01: return
        c.save(); c.translate(x, y); c.scale(k, k); e, f = (VIS, VFILL) if self.who == "u" else (INK, PANEL); e = e if edge is None else edge; s = -1 if self.who == "u" else 1; box(c, .07, -.09, self.w, self.h, .28, "#000000", .45 * a); poly(c, [(s * (self.w / 2 - 1.0), -self.h / 2 + .03), (s * (self.w / 2 - .45), -self.h / 2 + .03), (s * (self.w / 2 - .35), -self.h / 2 - .36)], e, a); box(c, 0, 0, self.w, self.h, .28, f, .97 * a, e, .045)
        for j, q in enumerate(self.rows): q.draw(c, -self.w / 2 + .4, self.h / 2 - .36 - .5 * q.cap - self.gap * j, a=a, left=True, color=hot if hot is not None and j == len(self.rows) - 1 else color)
        c.restore()


def shop(c, t, a=1., dim=0.):
    """The shop's front, as wide as the frame: awning, lit window with shelves of boxes, and a door."""
    if a < .01: return
    k = 1 - .62 * dim; rect(c, 0, 0, 14.6, 8.2, rgb("#241F22") * k, a); [rect(c, 0, -3.9 + .42 * j, 14.6, .02, rgb("#322A2C") * k, a) for j in range(20)]
    for x, w in ((-2.1, 9.4), (5.05, 3.4)):
        y0, h = -3.0, 5.35; rect(c, x, y0 + h / 2, w + .36, h + .36, rgb("#4B3A2B") * k, a); g = cairo.LinearGradient(0, y0 + h, 0, y0); g.add_color_stop_rgba(0, *(rgb("#F4C985") * k), a); g.add_color_stop_rgba(1, *(rgb("#8A5F35") * k), a); c.set_source(g); c.rectangle(x - w / 2, y0, w, h); c.fill()
    for r in range(3):
        y = -2.72 + 1.62 * r; rect(c, -2.1, y - .10, 9.4, .14, rgb("#5A4029") * k, a); x = -6.6
        for j in range(12):
            q = RND[r * 12 + j]; w = .62 + .20 * q[0]
            if x + w > 2.4: break
            for z in range(1 + int(q[1] * 2.6)): col = ("#C48F55", "#A9713F", "#D7B07A", "#8D9A7E", "#B98B76")[int(5 * RND[r * 30 + j + z, 2])]; box(c, x + w / 2, y + .19 + .37 * z, w, .34, .03, rgb(col) * k, a, rgb("#5A3E22") * k, .02); rect(c, x + w / 2, y + .19 + .37 * z, w * .4, .12, rgb("#F1E3C2") * k, a)
            x += w + .12
    rect(c, 5.05, -.3, .07, 5.3, rgb("#4B3A2B") * k, a); disc(c, 4.75, -.55, .09, rgb("#F3D79A") * k, a); n = 14
    for j in range(n): x0 = -7.3 + 14.6 * j / n; w = 14.6 / n; col = rgb(GREEN if j % 2 else "#EFE6D2") * k; c.new_path(); c.move_to(x0, 4.1); c.line_to(x0 + w, 4.1); c.line_to(x0 + w, 2.75); c.curve_to(x0 + w, 2.35, x0, 2.35, x0, 2.75); c.close_path(); ink(c, col, a); c.fill()
    glow(c, -2.1, -.4, 6.0, "#FFD79A", (.16 + .02 * np.sin(1.3 * t)) * (1 - dim) * a)


def drawers(c, x, y, w, h, cols, rows, a=1., open_=None, u=0., light=None, inside=None, tone="#6B4E34"):
    """A chest of drawers, the shop's order book. open_: (column, row) that is pulled out by u. light: a point that a warm light shines on. inside(c, x, y, size): what lies in it."""
    if a < .01: return
    box(c, x + .08, y - .1, w + .3, h + .3, .1, "#000000", .4 * a); box(c, x, y, w + .3, h + .3, .1, "#3A2A1C", a, "#8C6A45", .04); dw, dh = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            X, Y = x - w / 2 + dw * (i + .5), y + h / 2 - dh * (j + .5); b = .82 + .25 * RND[(i * 13 + j * 7) % 600, 0]
            if light is not None: b += 1.0 * float(np.exp(-(((X - light[0]) / dw) ** 2 + ((Y - light[1]) / dh) ** 2) / 1.6))
            box(c, X, Y, dw * .90, dh * .84, .05, np.clip(rgb(tone) * b, 0, 1), a, "#2A1D12", .025); rect(c, X, Y + dh * .10, dw * .42, dh * .24, rgb("#E9DCBD") * min(1, b), a); disc(c, X, Y - dh * .24, min(dw, dh) * .07, np.clip(rgb("#D9B878") * b, 0, 1), a)
    if open_ is not None and u > .01: X, Y = x - w / 2 + dw * (open_[0] + .5), y + h / 2 - dh * (open_[1] + .5); k = 1 + .25 * u; glow(c, X, Y, 1.5 * dw, WARM, .7 * u * a); rect(c, X, Y, dw * .90 * k, dh * .84 * k, "#1C130C", a * clip(3 * u)); box(c, X, Y - dh * .42 * k, dw * 1.0 * k, dh * .30, .04, "#A57A4E", a * clip(3 * u), "#2A1D12", .025); inside and inside(c, X, Y, u)


def feed(m, c, x, foot, w, h, u, a=1., n=26, x0=-7.6, size=.62, words=(), seed=0, tone=PAPER):
    """Sheets that stream from the left into a tower and are gone. u 0..1: how strong the stream is. words: written on some of them."""
    r = RND[seed:seed + n]; t = m.time
    for i in range(n):
        q = (t * (.16 + .06 * r[i, 0]) + r[i, 1]) % 1; o = u * a * ease(0, .08, q) * (1 - ease(.90, .99, q))
        if o < .02: continue
        X = x0 + (x - w * .38 - x0) * q ** 1.25; y1 = foot + h * (.10 + .8 * r[i, 2]); Y = mix(3.4 - 6.6 * r[i, 3], y1, ease(0, 1, q)) + .12 * np.sin(2 * t + 6 * r[i, 4]); k = size * (1.35 - .65 * q); slip(c, X, Y, 1.5 * k, 2.0 * k, o, i, 5, .22 * np.sin(1.3 * t + 7 * r[i, 0]) * (1 - q), tone)
    tower(c, m.px, .8 * t, x, foot, w, h, a, None if u < .05 else (t * .5) % 1.3, 1., 7)
def lamps(c, x, y, size, n, u, a=1., color=INK, seed=1):
    """A hundred lamps, ten by ten; n of them come on as u goes from 0 to 1."""
    if a < .01: return
    d = size / 10; order = np.argsort(np.random.default_rng(seed).random(100)); on = np.zeros(100); on[order[:n]] = [clip((u * 1.25 - .25 * k / n) * 8 - 7 * k / n) for k in range(n)]
    box(c, x, y, size + .22, size + .22, .16, "#141823", a, EDGE, .03)
    for i in range(100):
        X, Y = x - size / 2 + d * (i % 10 + .5), y + size / 2 - d * (i // 10 + .5); on[i] > .01 and glow(c, X, Y, d * .95, WARM, .55 * on[i] * a); disc(c, X, Y, d * .33, mix(rgb("#333A4C"), rgb(color), on[i]), a)


class Bars:
    """White bars that say their number. rows: (label lines, value). grow: a share for each."""
    def __init__(self, rows, x0, pitch, base=-2.35, top=3.0, w=1.7, full=100., size=70, lab=34): self.r = [([Word(q, lab, SOFT, "SEMIBOLD") for q in l], val) for l, val in rows]; self.x0, self.pitch, self.base, self.k, self.w = x0, pitch, base, (top - base) / full, w; self.n, self.lab, self.up = Numbers(size), lab, .0068 * size
    def draw(self, c, grow, a=1., tone=None):
        stroke(c, [(self.x0 - self.w * .75, self.base), (self.x0 + self.pitch * (len(self.r) - 1) + self.w * .75, self.base)], .035, EDGE, a)
        for i, ((l, val), g) in enumerate(zip(self.r, grow)):
            if g <= .001: continue
            x = self.x0 + i * self.pitch; h = val * self.k * g; o = a * clip(5 * g); col = (tone or {}).get(i, INK); glow(c, x, self.base + h, 1.6, col, .22 * o); column(c, x, self.base, self.w, max(h, .02), col, o); self.n.draw(c, val * g, x, self.base + h + self.up, 1., o); [q.draw(c, x, self.base - .40 - .0138 * self.lab * j, 1., o) for j, q in enumerate(l)]


# ---- the cake of 9.4
CAKES = dict(apple=("#C98A4B", "#E3B36D"), chocolate=("#4B2C20", "#6A3F2C"), cherry=("#F2DDD8", "#FBEFEA"), carrot=("#B8733A", "#F4EBDC"), marzipan=("#A9C98F", "#BFDCA4"), cheese=("#D9B878", "#F6E9C6"), plum=("#8A5B4A", "#6E3C5C"), lemon=("#EFE3B4", "#F8F2D4"), strawberry=("#F3D2CC", "#FBE9E4"))
def cake(c, x, y, k, kind, a=1., candles=0., lit=0., time=0., stand=1.):
    """One cake, about 3 wide and 1.7 high at k = 1, its foot at y."""
    side, top = (rgb(q) for q in CAKES[kind]); c.save(); c.translate(x, y); c.scale(k, k)
    if stand: oval(c, .06, -.10, 1.95, .34, "#000000", .35 * a); oval(c, 0, 0, 1.9, .34, "#AAB2C2", a); oval(c, 0, .05, 1.84, .31, "#E7ECF4", a)
    w, h, e = 1.5, 1.05, .30; g = cairo.LinearGradient(-w, 0, w, 0); [g.add_color_stop_rgba(t, *np.clip(side * f, 0, 1), a) for t, f in ((0, .62), (.3, 1.08), (.6, .95), (1, .55))]; c.set_source(g)
    c.save(); c.scale(1, e / w); c.new_path(); c.arc(0, .06 * w / e, w, np.pi, 2 * np.pi); c.restore(); c.line_to(w, h); c.line_to(-w, h); c.close_path(); c.fill(); oval(c, 0, h, w, e, top, a); oval(c, -.25, h + .04, w * .72, e * .62, "#FFFFFF", .16 * a)
    if kind in ("cherry", "strawberry", "marzipan", "lemon", "plum", "carrot", "chocolate"):
        for i in range(9):
            t = 2 * np.pi * i / 9 + .2; X, Y = 1.12 * np.cos(t), h + .22 * np.sin(t); q = {"cherry": "#B3203A", "strawberry": "#C93A44", "marzipan": "#F6F0DE", "lemon": "#F3D86B", "plum": "#4E2745", "carrot": "#E08435", "chocolate": "#8C5A3E"}[kind]; oval(c, X, Y + .05, .13, .10 if kind != "marzipan" else .055, q, a); oval(c, X - .04, Y + .09, .04, .025, "#FFFFFF", .5 * a)
    if kind == "marzipan":                                                # a rose of marzipan
        for r, q in ((.34, "#D98C93"), (.25, "#E9A5A9"), (.16, "#F5C4C4"), (.07, "#D98C93")): oval(c, 0, h + .20 + (.34 - r) * .4, r, r * .62, q, a)
    if kind == "apple": [stroke(c, [(-1.1 + .44 * i, h - .16), (-.9 + .44 * i, h + .18)], .06, "#A86B2F", .8 * a) for i in range(6)]
    if kind == "chocolate": [poly(c, [(-w + .33 * i, h - .02), (-w + .33 * i + .30, h - .02), (-w + .33 * i + .15, h - .22 - .22 * RND[i, 1])], "#5B3424", a) for i in range(9)]
    for i in range(int(candles)):
        t = 2 * np.pi * i / 12; X, Y = 1.0 * np.cos(t), h + .19 * np.sin(t); rect(c, X, Y + .22, .06, .44, "#F4F6FA", a); o = clip(lit * 14 - i)
        if o > .01: f = 1 + .15 * np.sin(9 * time + 2 * i); glow(c, X, Y + .56, .55, "#FFD28A", .75 * o * a); oval(c, X, Y + .56, .045, .12 * f, "#FFF3C9", o * a)
    c.restore()


# ---- the front of the house in 9.5, as it stands in its street
WIN = ((0., -1.15, 1.15, 1.15), (-3.75, -1.15, 1.7, 1.5), (3.75, -1.15, 1.7, 1.5), (0., 1.95, 1.5, 1.25))
def facade(c, L, a=1., curt=0.):
    q = .34 + .66 * float(np.mean(L)) * (1 - .55 * ease(0, 1, curt)); T = lambda k: rgb(k) * q
    poly(c, [(-6.15, .55), (0, 3.75), (6.15, .55)], T("#7A4F43"), a); poly(c, [(-4.9, .72), (0, 3.28), (4.9, .72)], T("#A48A76"), a); rect(c, 0, -1.2, 11.7, 3.7, T("#A48A76"), a); [stroke(c, [(-5.8, y), (5.8, y)], .025, T("#8A7260"), .8 * a) for y in np.arange(-2.6, .5, .42)]; rect(c, 0, .60, 12.3, .16, T("#6B463C"), a); rect(c, 0, -3.0, 12.2, .22, T("#59504C"), a); rect(c, 0, -2.38, 1.05, 1.1, T("#6B4433"), a)
    for i, (x, y, w, h) in enumerate(WIN):
        l = L[i] * (1 - ease(0, 1, curt)); glow(c, x, y, 2.3, "#FFC777", .65 * l * a); rect(c, x, y, w + .22, h + .22, T("#EFE7DA"), a); rect(c, x, y, w, h, mix(rgb("#11131B"), rgb("#FFDF98"), l), a); l > .01 and glow(c, x, y + .2, .8, "#FFFFFF", .7 * l * a)
        if curt > .01: d = ease(0, 1, curt); [rect(c, x + s * (w / 2 - w / 4 * d), y, w / 2 * d, h, "#4A2F3A", a) for s in (-1, 1)]; [stroke(c, [(x + s * (w / 2 - w / 2 * d * f), y - h / 2), (x + s * (w / 2 - w / 2 * d * f), y + h / 2)], .03, "#6B4654", a) for s in (-1, 1) for f in (.33, .66, 1.)]
        stroke(c, [(x, y - h / 2), (x, y + h / 2)], .06, T("#EFE7DA"), a); stroke(c, [(x - w / 2, y), (x + w / 2, y)], .06, T("#EFE7DA"), a)


def passers(c, t, a=1.):
    """People who walk past the shop at night, only their dark shapes."""
    for i, (s, v_, h) in enumerate(((1, .75, 1.), (-1, .55, .92), (1, .5, .72), (-1, .9, 1.06))):
        x = s * (((t * v_ + 4.3 * i + 3) % 19) - 9.5); y = -3.9 + .05 * abs(np.sin(3.2 * v_ * t + i)); w = np.sin(3.2 * v_ * t + i); k = 1.35 * h
        for q in (w, -w): stroke(c, [(x, y + 1.25 * k), (x + .33 * k * q, y)], .26 * k, "#0B0A0D", .92 * a)
        box(c, x, y + 1.75 * k, .78 * k, 1.35 * k, .3 * k, "#0B0A0D", .92 * a); rect(c, x, y + 2.45 * k, .22 * k, .3 * k, "#0B0A0D", .92 * a); disc(c, x + .04 * s, y + 2.68 * k, .28 * k, "#0B0A0D", .92 * a)


def next_card(*names, size=78): return VGroup(label("Next", 0, 1.35, 36, SOFT), *[label(n, 0, .1 - .0150 * size * k, size, INK, "BOLD") for k, n in enumerate(names)]).set_z_index(30)
