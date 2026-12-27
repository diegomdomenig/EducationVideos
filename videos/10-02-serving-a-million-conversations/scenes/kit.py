"""Pieces shared by the scenes of 10.2. Everything about the bus and the wall comes from data/wall.json (experiments/wall.py).

    Painted   a full-frame picture that repaints itself from a few numbers, and fades
    bus       four big windows with passengers, a door, wheels
    strip     one column for each trip, one row for each seat, any of the four versions, or halfway between two of them
    wall      96 cells. `cells(kind)` says which chat's note lies where, from which trip to which trip
Red hatching is an empty place, as the waiting in 10.1. Gold is for surprise. No blue: we never look at the river.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); LOG = json.loads((DATA / "wall.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, TEAL_, VIOLET, ORANGE_ = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#1FA59A", "#C39BFF", "#FF9F43"
HUES = ["#F2A0BC", "#F3C196", "#C9E27E", "#7FDDBE", "#CC86C4", "#E9E0B8", "#8DBB84", "#B7DCE2"]
_C = {}
def rgb(c):
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
def hue(chat):
    """The colour of a passenger: eight soft ones, then darker, then lighter."""
    b = rgb(HUES[chat % 8]); return b if chat < 8 else b * .70 if chat < 16 else b * .55 + .45
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / (b - a))); mix = lambda a, b, t: np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(7).random((400, 4))
REPLY, QUESTION, HEAD = LOG["reply"], LOG["question"], 4


class S(TimedScene):
    """self.on("c1", "minus", 2) waits until the second "minus" of line c1 is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise ValueError(f"{line}: '{word}' isn't among {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, *a, **k): self.until(self.t(*a, **k))
    def left(self, *a, **k): return max(.1, self.t(*a, **k) - self.renderer.time)
    def swap(self, old, new, t=.5):
        """The old picture leaves, then the new one comes."""
        t = min(t, .36); old = [o for o in old if o is not None]
        if old: self.play(*[o.to("a", 0.) if isinstance(o, Painted) else FadeOut(o) for o in old], run_time=t * .45); self.remove(*old)
        for n in new: self.add(n) if isinstance(n, Painted) else None
        if new: self.play(*[n.to("a", 1.) if isinstance(n, Painted) else FadeIn(n) for n in new], run_time=t * .55)
    def close(self, end, t=.22):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .24, height=t.height + .16, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to(t), t).set_z_index(30)
def tag(s="illustration", x=-6.75, y=-3.72, edge=LEFT): return _under(words(s, 24, SOFT).move_to([x, y, 0], aligned_edge=edge))
def src(s): return _under(words(s, 26, SOFT).move_to([6.75, -3.68, 0], aligned_edge=RIGHT))
def big(s, x, y, size=54, color=INK): return label(s, x, y, size, color).set_z_index(20)
def left(s, x, y, size=30, color=INK): return typed([s], x, y, size, 0, color, "SEMIBOLD")[0].set_z_index(20)
def card(s, x, y, size=40, color=INK, edge=EDGE):
    t = words(s, size, color, "SEMIBOLD"); return VGroup(RoundedRectangle(width=t.width + .7, height=t.height + .5, corner_radius=.16, stroke_color=edge, stroke_width=2.5, fill_color=PANEL, fill_opacity=.97), t).move_to([x, y, 0]).set_z_index(22)


class Painted(ImageMobject):
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.time = 0.
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; al = clip(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.H / 8, -self.H / 8); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 60].astype(np.float32); o = q[..., 3:]; out[i:i + 60, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 60, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 60))); self.pixel_array = out; return self


# ------------------------------------------------------------------ strokes and shapes
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip(a))
def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w / 2 - r, y + h / 2 - r, r, 0, PI / 2); c.arc(x - w / 2 + r, y + h / 2 - r, r, PI / 2, PI); c.arc(x - w / 2 + r, y - h / 2 + r, r, PI, 1.5 * PI); c.arc(x + w / 2 - r, y - h / 2 + r, r, 1.5 * PI, 2 * PI); c.close_path()
def box(c, x, y, w, h, fill=None, a=1., r=.08, edge=None, lw=.03, ea=None):
    """A rounded box round (x, y)."""
    if w <= .002 or h <= .002 or a < .004 and edge is None: return
    rrect(c, x, y, w, h, r)
    if fill is not None: ink(c, fill, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a if ea is None else ea); c.set_line_width(lw); c.stroke()
def line(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def dot(c, x, y, r, color, a=1.): ink(c, color, a); c.new_sub_path(); c.arc(x, y, max(r, .001), 0, TAU); c.fill()
def glow(c, x, y, r, color, a=.5):
    if a < .004 or r < .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = color if isinstance(color, np.ndarray) else rgb(color); g.add_color_stop_rgba(0, *k, clip(a)); g.add_color_stop_rgba(.4, *k, clip(a) * .38); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()
def hatch(c, x, y, w, h, a=1., color=WRONG, gap=.17, lw=.035, r=.06, back=.13):
    """An empty place."""
    if a < .01 or w < .01 or h < .01: return
    c.save(); rrect(c, x, y, w, h, r); c.clip(); ink(c, color, back * a); c.paint(); ink(c, color, .72 * a); c.set_line_width(lw)
    for d in np.arange(-w / 2 - h, w / 2, gap): c.move_to(x + d, y - h / 2); c.line_to(x + d + h, y + h / 2)
    c.stroke(); c.restore(); box(c, x, y, w, h, None, a, r, color, lw * .8, .85 * a)
def note(c, x, y, w, h, color, a=1., lit=0., big_=False):
    """The notes on one word: a tile in the chat's colour with a teal key and a violet value on it. lit: the key is being compared."""
    if a < .01: return
    box(c, x, y, w * .92, h * .92, color, a, min(w, h) * .16); s = min(w, h)
    if s > .13:
        box(c, x - w * .16, y, w * .20, h * .56, rgb("#0F6F67") * (1 - lit) + rgb("#7DFFF0") * lit, a, s * .05); box(c, x + w * .16, y, w * .20, h * .56, "#8459CF", a, s * .05)
    if lit > .02: glow(c, x, y, s * 1.3, "#6FF5E4", .55 * lit * a)


def person(c, x, y, s, color, a=1., t=0., look=0., asleep=0., wave=0.):
    """Head and shoulders, feet of the picture at y. About 1.55 s high."""
    k = color if isinstance(color, np.ndarray) else rgb(color); bob = .02 * s * np.sin(2.1 * t + 7 * x) * (1 - asleep); c.save(); c.translate(x, y + bob); c.scale(s, s)
    ink(c, k * .80, a); c.move_to(-.55, 0); c.curve_to(-.55, .62, -.30, .74, 0, .74); c.curve_to(.30, .74, .55, .62, .55, 0); c.close_path(); c.fill()
    if wave > .01: line(c, [(.42, .40), (.66, .80), (.62 + .10 * np.sin(9 * t), 1.25)], .17, k * .80, a * wave)
    c.translate(0, -.09 * asleep); dot(c, 0, 1.10, .40, k, a)
    for e in (-.14, .14):
        shut = asleep > .5 or (t + 3 * U[int(abs(x) * 37) % 400, 0]) % 3.9 < .13
        if shut: line(c, [(e - .05 + look * .1, 1.13), (e + .05 + look * .1, 1.13)], .035, DARK, a)
        else: dot(c, e + look * .1, 1.14, .052, DARK, a)
    line(c, [(-.09 + look * .08, .95), (0 + look * .08, .925), (.09 + look * .08, .95)], .035, DARK, a * (1 - asleep)); c.restore()


def bubble(c, x, y, w, h, color, a=1., t=0., typing=1.):
    """A chat: a speech bubble with three dots while it's being written."""
    k = color if isinstance(color, np.ndarray) else rgb(color); ink(c, k, a); c.move_to(x - w * .28, y - h * .45); c.line_to(x - w * .36, y - h * .78); c.line_to(x - w * .04, y - h * .45); c.close_path(); c.fill(); box(c, x, y, w, h, k, a, h * .3)
    for i in range(3): dot(c, x + (i - 1) * w * .22, y + .07 * h * np.sin(6 * t - i) * typing, h * .085, DARK, a * (.35 + .65 * typing))


# ------------------------------------------------------------------ the bus
WIN = [-3.93, -1.71, .51, 2.73]        # middle of each window, for a bus of width 11.4
def bus(c, t, x=0., y=-.55, k=1., chats=(0, 1, 2, 3), lit=(1, 1, 1, 1), inn=(1, 1, 1, 1), door=0., roll=0., a=1., empty=0., talk=0., shake=0.):
    """door: 0 shut, 1 open. lit: is that window writing? inn: how far its passenger has sat down. empty: red hatching in windows that don't write. talk: passengers become chats."""
    c.save(); c.translate(x, y + .02 * np.sin(11 * roll) * k); c.scale(k, k); body = rgb("#D8DCE6")
    c.save(); c.scale(1, .12); dot(c, 0, -17.0, 5.7, "#000000", .45 * a); c.restore()
    box(c, 0, .1, 11.4, 3.7, body, a, .55); box(c, 0, -1.22, 11.4, 1.05, body * .74, a, .4); box(c, 0, -.78, 11.4, .16, body * .62, a, .02); box(c, 0, 1.78, 10.4, .14, body * .85, a, .06)
    for i, wx in enumerate(WIN):
        on = lit[i]; box(c, wx, .55, 2.0, 1.95, mix(rgb("#191D29"), rgb("#4B4436"), on), a, .2); c.save(); rrect(c, wx, .55, 2.0, 1.95, .2); c.clip(); glow(c, wx, .7, 1.7, "#FFE9B8", .55 * on * a)
        if chats[i] is not None and inn[i] > 0:
            px = wx + (.05 * np.sin(31 * t) * shake if i == 3 else 0); q = 1 - ease(0, 1, inn[i])
            if talk < .99: person(c, px, -.48 - 1.9 * q, 1.03, hue(chats[i]) * (.62 + .38 * on), a * (1 - talk), t + i, .5 if i == 3 and shake else 0., 1. if on < .3 and not shake else 0.)
            if talk > .01: bubble(c, wx, .62 - 1.9 * q, 1.35, 1.0, hue(chats[i]) * (.55 + .45 * on), a * talk, t + i, on)
        c.restore(); hatch(c, wx, .55, 2.0, 1.95, a * empty * (1 - on), gap=.34, lw=.07, r=.2, back=.22); box(c, wx, .55, 2.0, 1.95, None, a, .2, body * .45, .06)
    dx = 4.72; box(c, dx, .0, 1.32, 3.05, "#10131C", a, .1)
    for s in (-1, 1): X = dx + s * (.32 + .46 * door); w = .62 * (1 - .55 * door); box(c, X, 0, w, 2.98, body * .55, a, .05, body * .35, .04); box(c, X, .35, w * .62, 1.75, "#39415A", a, .05)
    for wx in (-2.82, 1.62):
        dot(c, wx, -1.72, .72, "#10131C", a); dot(c, wx, -1.72, .58, "#2E3547", a); dot(c, wx, -1.72, .27, body * .8, a)
        for q in range(5): u = -roll * 2.2 + q * TAU / 5; line(c, [(wx + .30 * np.cos(u), -1.72 + .30 * np.sin(u)), (wx + .5 * np.cos(u), -1.72 + .5 * np.sin(u))], .07, body * .55, a)
    glow(c, 5.6, -.95, .7, "#FFE9B8", .5 * a); c.restore()


def road(c, trip, a=1., y=-2.92, every=6.2):
    """The road. A stop goes by at every whole trip."""
    box(c, 0, y - .62, 14.6, 1.24, "#1A1E2A", a, 0); line(c, [(-7.3, y), (7.3, y)], .05, EDGE, a)
    for i in range(12): X = (i * 1.5 - trip * every) % 18 - 9; line(c, [(X, y - .62), (X + .7, y - .62)], .07, EDGE, a)
def stops(c, trip, a=1., y=-2.92, every=6.2, at=6.35):
    for j in range(int(trip) - 1, int(trip) + 3):
        X = at + (j - trip) * every * 1.0
        if -8 < X < 8 and j > 0: line(c, [(X, y - 1.1), (X, y - .45)], .08, "#8A93A8", a); dot(c, X, y - .42, .27, "#C9CFDD", a); dot(c, X, y - .42, .20, "#2A3040", a); dot(c, X, y - .42, .08, "#C9CFDD", a)


def tower(c, x, y, n, color, a=1., s=.30, step=.158, pop=1.):
    """Words written so far, one on top of the other."""
    for i in range(int(np.ceil(n))):
        f = clip(n - i); q = 1 - (1 - f) ** 3; box(c, x, y + i * step + .5 * (1 - q), 1.25, step * .80, color, a * q, .05)


# ------------------------------------------------------------------ the four versions, as bars of (chat, seat, first trip, length)
def seats(kind):
    rows, out = {}, []
    for k, x in enumerate(LOG[kind]["log"]):
        for r in [r for r, (ch, _) in rows.items() if str(ch) not in x["on"]]: ch, k0 = rows.pop(r); out.append((ch, r, k0, k - k0))
        for ch in map(int, x["on"]):
            if not any(ch == q for q, _ in rows.values()): r = next(r for r in range(99) if r not in rows); rows[r] = (ch, k)
    n = len(LOG[kind]["log"]); return sorted(out + [(ch, r, k0, n - k0) for r, (ch, k0) in rows.items()])
SEATS = {k: seats(k) for k in ("bus", "stops", "pages", "shared")}; TRIPS = {k: LOG[k]["trips"] for k in SEATS}; ROWS = dict(bus=4, stops=4, pages=9, shared=14)


def strip(c, kind, x0, y1, cw, ch, upto=99., other=None, m=0., holes=1., a=1., pulse=0., t=0., rows=None):
    """Bars from the left end x0, first seat at the top edge y1. upto: trips driven so far. m: how far the bars have moved on to their places in `other`."""
    n = rows or ROWS[kind]
    if m < 1 and holes > 0:
        for chat, r, k0, length in SEATS[kind]:
            w = REPLY[chat]; k1 = min(k0 + length, upto)
            if k1 > k0 + w: hatch(c, x0 + (k0 + w + k1) / 2 * cw, y1 - (r + .5) * ch, (k1 - k0 - w) * cw * .97, ch * .86, a * holes * (1 - m) * (1 + pulse * .3 * np.sin(6 * t)), gap=max(.13, min(ch, cw) * .3), lw=.03)
    B = {q[0]: q for q in SEATS[other]} if other else {}
    for chat, r, k0, _ in SEATS[kind]:
        w = min(REPLY[chat], upto - k0)
        if w <= 0: continue
        if other: e = ease(chat / 40, chat / 40 + .52, m); r, k0 = r + (B[chat][1] - r) * e, k0 + (B[chat][2] - k0) * e
        X, Y = x0 + k0 * cw, y1 - (r + .5) * ch
        for q in range(int(np.ceil(w))): f = clip(w - q); box(c, X + (q + .5) * cw, Y, cw * .90, ch * .84 * f, hue(chat), a * f, min(cw, ch) * .16)
    if upto < TRIPS[kind] and upto > 0 and m == 0: X = x0 + upto * cw; line(c, [(X, y1 + .12), (X, y1 - n * ch - .12)], .05, INK, .8 * a)


# ------------------------------------------------------------------ the wall
NX, NY = 12, 8
def _cells(kind):
    """(cell, chat, first trip, last trip + 1, number of the word) for every note. Reserved: two whole rows for each chat. Pages: four neighbouring cells, any free page."""
    log = LOG[kind]["log"]; rng = np.random.default_rng(5); out, home, free, live = [], {}, list(range(24)), {}
    if kind == "shared": out += [(q, -1, 0, len(log), q) for q in range(4)]; free.remove(0)
    for k, x in enumerate(log):
        for ch in [q for q in live if str(q) not in x["on"]]:
            out += [(cell, ch, b, k, i) for i, (cell, b) in enumerate(live.pop(ch))]
            if kind in ("bus", "stops"): home.pop(ch)
            else: free += sorted({cell // 4 for cell, *_ in [(z[0],) for z in out if z[1] == ch]})
        for ch, n in x["on"].items():
            ch = int(ch); have = live.setdefault(ch, []); skip = HEAD if kind == "shared" else 0
            if kind in ("bus", "stops") and ch not in home: home[ch] = min(set(range(4)) - set(home.values()))
            while len(have) < n - skip:
                i = len(have)
                if kind in ("bus", "stops"): cell = home[ch] * 24 + i
                elif i % 4 == 0: cell = 4 * free.pop(int(rng.integers(len(free))))
                else: cell = have[-1][0] + 1
                have.append((cell, k))
    for ch, have in live.items(): out += [(cell, ch, b, len(log), i) for i, (cell, b) in enumerate(have)]
    return out
CELLS = {k: _cells(k) for k in ("bus", "stops", "pages", "shared")}
def pages_of(kind, chat, k):
    """Pages of a chat during trip k, in order."""
    out = []
    for cell, ch, b, d, i in sorted(CELLS[kind], key=lambda q: q[4]):
        if ch == chat and b <= k < d and cell // 4 not in out: out.append(cell // 4)
    return out


class Place:
    """Where the wall stands: middle and size of a cell."""
    def __init__(self, x=0., y=0., w=1.02, h=.86): self.x, self.y, self.w, self.h = x, y, w, h
    def at(self, cell): return self.x + (cell % NX - (NX - 1) / 2) * self.w, self.y + ((NY - 1) / 2 - cell // NX) * self.h
    def page(self, p): x, y = self.at(4 * p); return x + 1.5 * self.w, y
FULL = Place()


def slots(c, P, a=1., pages=0., beat=0.):
    """The empty wall. pages: the lines between pages are drawn. beat: the weights have just flashed behind it."""
    box(c, P.x, P.y, NX * P.w + .22, NY * P.h + .22, mix(rgb("#141823"), rgb("#3A4052"), beat), a, .14, mix(rgb(EDGE), rgb(INK), beat), .05)
    for q in range(NX * NY): x, y = P.at(q); box(c, x, y, P.w * .90, P.h * .90, mix(rgb("#1E2330"), rgb("#343A4C"), beat), a, min(P.w, P.h) * .14)
    if pages > 0:
        for p in range(24): x, y = P.page(p); f = ease(p / 40, p / 40 + .4, pages); box(c, x, y, 4 * P.w * .985, P.h * .965, None, a * f, .1, "#9AA3BA", .035 * P.w)


def notes(c, P, kind, now, a=1., only=None, dim=0., lit=None, rim=1., fall=5.2):
    """The notes on the wall at the moment `now`, counted in trips. New ones fall in during the first half of a trip; chats that are done dissolve."""
    k = int(now); f = now - k
    for cell, ch, b, d, i in CELLS[kind]:
        if b > now or now > d + .32: continue
        x, y = P.at(cell); col = hue(ch) if ch >= 0 else rgb("#F3EFE2"); al = a * (1 if only is None or ch in only else 1 - dim)
        if now >= d: g = (now - d) / .32; note(c, x, y, P.w * (1 - .5 * g), P.h * (1 - .5 * g), col, al * (1 - g)); continue
        late = .08 + .20 * U[(cell * 7 + ch) % 400, 1] if b > 0 else .45 * U[(cell * 7 + ch) % 400, 1]; g = clip((now - b - late) / .26)
        if g <= 0: continue
        y += (1 - g * g) * fall if g < 1 else -.05 * P.h * np.exp(-9 * (now - b - late - .26)) * np.sin(26 * (now - b - late - .26)) if now - b < 1.5 else 0
        note(c, x, y, P.w, P.h, col, al * clip(g * 3), 0. if lit is None else lit(cell, ch, i))
        if g < 1: line(c, [(x, y + P.h * .5), (x, y + P.h * (.5 + 1.6 * (1 - g)) )], P.w * .30, col, .25 * al)
        if ch == -1 and rim: box(c, x, y, P.w * .92, P.h * .92, None, al, min(P.w, P.h) * .16, GOLD, .05)
beat = lambda now: float(np.exp(-7 * (now % 1)))
def empties(c, P, kind, now, a=1., within=None):
    """Red hatching in every cell that holds no note. within: only inside pages that are taken."""
    k = int(now); full = {q[0] for q in CELLS[kind] if q[2] <= k < q[3]}; taken = {q // 4 for q in full}
    for q in range(NX * NY):
        if q in full or within and q // 4 not in taken: continue
        x, y = P.at(q); hatch(c, x, y, P.w * .88, P.h * .88, a * clip(1 + .25 * np.sin(q)), gap=.22 * P.w, lw=.04 * P.w)


def window(c, x, y, w, h, color, a=1., t=0., n=3, seed=0, lit=1.):
    """A chat window with lines of text, the last one being written."""
    box(c, x, y, w, h, "#1D2230", a, .09 * h, "#6B748C", .02 * h); k = color if isinstance(color, np.ndarray) else rgb(color); box(c, x, y + h * .40, w * .92, h * .10, k, a * (.4 + .6 * lit), .03 * h)
    for i in range(n):
        L = w * .80 * (.55 + .45 * U[(seed + i * 13) % 400, 2]) if i < n - 1 else w * .80 * ((t * .35 + U[seed % 400, 3]) % 1); yy = y + h * (.20 - .55 * i / max(n - 1, 1))
        if L > .02 * w: line(c, [(x - w * .40, yy), (x - w * .40 + L, yy)], min(h * .07, .36 * h / max(n, 1)), SOFT, a * (.35 + .65 * lit))
def endcard(self, title, end):
    n = label("Next", 0, .75, 32, SOFT); t = VGroup(*[label(s, 0, -.15 - .75 * i, 50) for i, s in enumerate(title.split("|"))]); self.play(FadeIn(n), FadeIn(t, shift=UP * .12), run_time=.5); self.close(end)
