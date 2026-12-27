"""Pieces shared by the scenes of 9.3. The clock, `Painted` and `Word` are copied from 9.1's kit, hand.py is a copy of 9.1's file.

    Space       the field: 20,000 pages as dots, their three sparser maps on sheets of glass, the question, and a camera. One image, never objects
    Page        a lit sheet of the handbook with real words on it, painted, so that it can fly and its words can light up
    Strip       9.1's strip: tiles of text, and pages that the hand stamps on
    taker       the exam-taker of 6.7 at a desk, with an arm for "I don't know" and a book that opens
    bricks      surprise, as in 1.1
Gold is the question and what belongs to it. White dots are pages. Red is what's wrong. No blue: we never look inside the reader.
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
    def swap(self, old, new, t=.55): self.out(*old, t=t * .5); [m.set(a=0) for m in new if isinstance(m, Painted)]; self.add(*[m for m in new if isinstance(m, Painted)]); self.play(*[m.to("a", 1) if isinstance(m, Painted) else FadeIn(m) for m in new], run_time=t * .5)
    def close(self, end, t=.35):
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
    def draw(self, c, x, y, k=1., a=1., color=None, only=None, left=False):
        if a < .01: return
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
_r = np.random.default_rng(5); PHASE = _r.uniform(0, 6.28, (len(DOTS), 2)); PACE = _r.uniform(.4, 1.1, (len(DOTS), 2)); WEIGHT = _r.uniform(.45, 1., len(DOTS)); WEIGHT *= np.clip((np.abs(DOTS).max(0) - np.abs(DOTS)).min(1) / _r.uniform(.05, .9, len(DOTS)), .06, 1); LATE = np.clip(np.hypot(*DOTS.T) / 7.2, 0, 1) * .30 + _r.uniform(0, .15, len(DOTS))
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


def fly(self, start, seconds, drop, end, last=2.0, tilt=50.):
    """Works out the whole dive before anything is drawn. start: the camera before it. drop: when the light leaves the top map. end: when it arrives. All in seconds from the beginning of the dive.
    Every stop gets its moment, the camera follows a much smoother version of the light's way, and comes closer from map to map."""
    n = int(seconds * 60) + 1; T = np.linspace(0, seconds, n); maps = STOPS[:, 2]; first = int(np.flatnonzero(maps < 3)[0]) - 1; cost = np.array([1.5 if maps[i + 1] < maps[i] else .75 for i in range(len(STOPS) - 1)])
    late = drop + np.r_[0, np.cumsum(cost[first:])] / cost[first:].sum() * (end - drop); at = np.r_[np.linspace(.35, drop, first + 1), late[1:]]; go = np.interp(T, at, np.arange(len(STOPS))); go = np.maximum.accumulate(go)
    L = np.array([self.light(g) for g in go]); L = np.c_[L[:, :2], L[:, 2]]; S_ = lambda a, sec: gaussian_filter1d(a, sec * 60, axis=0, mode="nearest"); L = S_(L, .55); near = lambda a: np.interp(L[:, 2], [0, GAP, 2 * GAP, 3 * GAP], a)
    dist, tl = S_(near([last, 4.2, 7.5, 13.5]), .5), S_(near([tilt, 54, 58, 61]), .5); w = np.array([ease(0, min(3.2, drop + .8), t) for t in T])[:, None]; own = np.array(start, float)
    self.flight = np.c_[own * (1 - w) + np.c_[L[:, 0], L[:, 1], .74 * L[:, 2], tl, dist] * w, go]; return self
Space.fly = fly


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
    def draw(self, c, x, y, k=1., a=1., turn=0., hot=None, tone=PAPER, shade=0., mark="#F2C94C"):
        if a < .01: return
        c.save(); c.translate(x, y); c.rotate(turn); c.scale(k, k); rect(c, .09, -.10, self.w, self.h, "#000000", .40 * a); rect(c, 0, 0, self.w, self.h, tone, a); self.title.draw(c, -self.w / 2 + .42, self.h / 2 - .66, min(1, (self.w - .84) / self.title.w), a, left=True); rect(c, 0, self.h / 2 - 1.02, self.w - .84, .035, "#9A9484", a)
        for r, i, name, X, Y, w in self.spots():
            q = (hot or {}).get((r, i), 0.)
            if q > .01: box(c, X, Y, (w + .16) * min(1, .6 + .4 * q), .50, .07, mark, q * a)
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
def bricks(c, x, base, n, w=1.0, h=.62, a=1., drop=None):
    """Surprise: one gold brick per bit, the last one cut to size."""
    k = 0
    while n - k > .015:
        f = min(1, n - k); H = max(f * h - .05, .03); y = base + k * h + H / 2; g = cairo.LinearGradient(0, y - H / 2, 0, y + H / 2); g.add_color_stop_rgba(0, *rgb("#D9A93E"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); rounded(c, x, y, w, H, .06); c.set_source(g); c.fill(); k += 1
def rounded(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def arrow(c, p, q, w, color, a=1., shine=0.):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .05 or a < .01: return
    d /= n; e = np.array([-d[1], d[0]]); H = min(4.0 * w, .6 * n); r = q - d * H
    for j in range(6 if shine else 0): stroke(c, [p, r], w * (1.5 + .55 * j), color, .055 * a * shine)
    stroke(c, [p, r], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(r + e * H * .48)); c.line_to(*(r - e * H * .48)); c.close_path(); c.fill()
def dashed(c, pts, w, color, a=1., on=(.2, .16)): c.set_dash(list(on)); stroke(c, pts, w, color, a); c.set_dash([])


def reader(c, x, y, w, h, n, a=1., run=0., t=0., cols=None):
    """BERT from outside: a block of glass in which every place looks at every other, both ways. n places; run: 0 to 1, how far up the light is."""
    if a < .01: return
    box(c, x, y, w, h, .22, "#171B27", a, "#6B7590", .045); X = [x + w * ((i + .5) / n - .5) * .94 for i in range(n)] if cols is None else cols; rows = 4; Y = [y - h * .36 + h * .72 * j / (rows - 1) for j in range(rows)]
    for j in range(rows - 1):
        on = clip(run * rows - j); 
        for i, p in enumerate(X):
            for k, q in enumerate(X):
                if abs(i - k) > 6: continue
                stroke(c, [(p, Y[j]), (q, Y[j + 1])], .014, mix(rgb("#4A5168"), rgb(WARM), on), (.16 + .34 * on * (.6 + .4 * np.sin(2.6 * t + i * 1.3 + k))) * a)
    for j in range(rows):
        on = clip(run * rows - j + .6); [(glow(c, p, Y[j], .26, WARM, .6 * on * a), disc(c, p, Y[j], .055, mix(rgb("#59617A"), rgb("#FFF1D6"), on), a)) for p in X]


# ---------------------------------------------------------------- the exam-taker of 6.7
def taker(c, x, y, s, a=1., arm=1., book=0., t=0., sign=None):
    """A tower at a desk. arm: 1 holds the sign up, 0 it lies on the desk. book: 0 closed and away, 1 closed on the desk, 2 open."""
    if a < .01: return
    glow(c, x, y + 1.2 * s, 3.4 * s, "#33415F", .5 * a); sway = .02 * np.sin(1.4 * t)
    for i in range(6): box(c, x + sway * i * s, y + (.05 + .52 * i) * s, (1.86 - .07 * i) * s, .46 * s, .08 * s, "#39425A", a, "#8A93A8", .03 * s); [rect(c, x + (sway * i + (j - 1.5) * .36) * s, y + (.05 + .52 * i) * s, .17 * s, .20 * s, WARM, (.40 + .45 * (np.sin(1.7 * t + 3 * i + 5 * j) > -.2)) * a) for j in range(4)]
    box(c, x + .6 * s, y - .52 * s, 5.6 * s, .24 * s, .06 * s, "#5B4636", a, "#8A6A4E", .03 * s); [rect(c, x + .6 * s + q * 2.5 * s, y - 1.18 * s, .20 * s, 1.1 * s, "#4A392C", a) for q in (-1, 1)]
    sh = np.array([x + .95 * s, y + 1.75 * s]); th = np.radians(-52 + 112 * bend(arm)); el = sh + s * np.array([.55, -.45 + .55 * arm]); ha = el + 1.15 * s * np.array([np.cos(th), np.sin(th)]); stroke(c, [sh, el, ha], .19 * s, "#8A93A8", a); disc(c, *ha, .16 * s, WARM, a)
    if sign is not None: g_ = .52 + .28 * bend(arm) ** 3; up = ha + s * np.array([.5 * (1 - bend(arm)), -.28 + .93 * bend(arm)]); arm > .05 and stroke(c, [ha, up], .07 * s, "#C9D2E6", a); box(c, up[0], up[1] + .30 * s, (sign.w * g_ + .625 * g_) * s, .925 * g_ * s, .10 * s, INK, a); sign.draw(c, up[0], up[1] + .30 * s, g_ * s, a, PENCIL)
    if book > .01:
        f = np.clip(book, 0, 1); o = np.clip(book - 1, 0, 1); bx, by = x - 1.05 * s - 4 * s * (1 - bend(f)), y - .32 * s + 1.0 * s * np.sin(np.pi * f) * (f < 1); w = 1.15 * s
        if o < .02: box(c, bx, by, w, .26 * s, .04 * s, "#9A3B3B", a * f, "#E6D9C0", .03 * s)
        else:
            for q in (-1, 1): e = q * w * (.25 + .75 * o); c.move_to(bx, by - .10 * s); c.curve_to(bx + e * .3, by + .22 * s * o, bx + e * .7, by + .20 * s * o, bx + e, by + .06 * s); c.line_to(bx + e, by - .12 * s); c.curve_to(bx + e * .7, by + .02 * s, bx + e * .3, by + .02 * s, bx, by - .22 * s); c.close_path(); ink(c, PAPER, a); c.fill()
            glow(c, bx, by + .5 * s, 1.5 * s, GOLD, .30 * o * a)
