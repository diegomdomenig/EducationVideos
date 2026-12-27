"""Pieces shared by the scenes of 10.11. The painted frames (Canvas, Pen) are 4.4's; mini, pile and slab are 10.7's, the lens is 10.5's.

    Sheet        the lit page: seven lines of Kimi K3's specification, word for word, each with a square for a small moving picture. printed() is its text
    Build        the tower, cut open: four large floors that stand for all. Every part can slide out to the shelf at the left while its replacement drops in.
                 g0 to g3 galleries, p place table, r rooms, w river (0 old, 1 new); out: what was swapped becomes an outline; flick: old and new insides in turn
    wall         a whole tower with all of its floors, thin. KI, NV, DS: which floors of K3, Nemotron 3 Ultra and DeepSeek-V4.1-Flash keep notes
    strip_       a slip of the sheet with one line of it
The towers' patterns are the models' own. What glows inside is drawn, not measured. Blue is only the river.
"""
import json, pathlib, re, sys, types
from contextlib import contextmanager
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, name):
    """Another video's kit, unchanged on disk. It finds our word times."""
    f = HERE.parents[1] / folder / "scenes" / "kit.py"; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "chefkit")
from chefkit import *
HERE = pathlib.Path(__file__).resolve().parent
ORANGE, TEAL, TEALTEXT, VIOLET, RED = "#FF9F43", "#1FA59A", "#3CC9BD", "#C39BFF", WRONG
C |= {k: rgb(v) for k, v in dict(orange=ORANGE, teal=TEAL, tealhi="#4FE0D2", violet=VIOLET, steel="#8A93AA", shell="#39425B", shelllo="#1E2333", tray="#0D0F15", floor="#1C2130", weight="#8A93AA", win="#2A3144", winhi="#3B445C", mid="#2563C9", deep="#123A80", paper=PAPER, pencil=PENCIL, grey="#6B7282", lampgold="#FFD75E").items()}
clip = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, f: a + (b - a) * f; rnd = lambda k, n: np.random.default_rng(k).random(n); mixb = lambda a, b, f: tuple(mix(p, q, f) for p, q in zip(a, b))
bump_ = lambda u, a, b: float(np.sin(np.pi * clip((u - a) / (b - a))))


class S(Sc):
    """4.4's scene, but one picture leaves before the next one comes."""
    def swap(self, *ins, keep=(), t=.5):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)])          # fading the trackers would hold the old picture at full strength
        ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]; new = [a for a in ins if isinstance(a, Canvas)]; txt = [m for m in ms if not isinstance(m, Canvas)]; old = [m for m in ms if isinstance(m, Canvas)]
        if txt or old: self.play(*[FadeOut(m) for m in txt], *[m.gone() for m in old], run_time=t * .5); self.remove(*ms)
        rest = [a for a in ins if not isinstance(a, Canvas)]
        if ins: self.play(*[a.come(t) for a in new], *[FadeIn(a) if isinstance(a, Mobject) else a for a in rest], run_time=t * .5)
    def close(self, end, t=.2): t = min(t, .2); self.until(end - t - .04); self.swap(t=2 * t); self.until(end)          # short, so that no dark gap opens between two scenes
    def show(self, *ms, t=.3): self.play(*[m.come(t) if isinstance(m, Canvas) else FadeIn(m) for m in ms], run_time=t)
    def off(self, *ms, t=.25): self.play(*[m.gone() if isinstance(m, Canvas) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def trade(self, a, b, t=.4):
        """One label goes, then the next one comes."""
        a = a if isinstance(a, (list, tuple)) else [a]; b = b if isinstance(b, (list, tuple)) else [b]; self.off(*a, t=t * .45); self.show(*b, t=t * .55)


@contextmanager
def lens(g, cx, cy, z, px=0., py=0.):
    """A camera for one painting: what lies at (cx, cy) lands at (px, py), z times as large."""
    s0 = g.s; s = g.s = s0 * z; g.X = lambda x: (x - cx) * s + (px + W_ / 2) * s0; g.Y = lambda y: (H_ / 2 - py) * s0 - (y - cy) * s
    try: yield
    finally: del g.X, g.Y; g.s = s0


# ------------------------------------------------------------------ small parts
def grey_(col, q): return col * (1 - q) + np.float32(np.dot(col, [.35, .45, .2])) * np.array([.92, .96, 1.08], np.float32) * .95 * q


def mini(g, x, y, w, h, t=0., k=0, a=1., gate=0., diff=0., glow=1., vals=None):
    """A small suitcase: shell, a tray of lamps; a valve and a gold plus-minus if it has them."""
    if a <= .003: return
    g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["shell"], a, .05 * glow, h * .2, C["ink"], max(.018, h * .05), a * .9); g.rect(x - w * .45, y - h * .24, x + w * .45, y + h * .30, C["tray"], a, 0, h * .1); n = max(5, int(w / h / .42)); z = .35 + .6 * rnd(k + 1, n) * (.7 + .3 * np.sin(t * 2 + 9 * rnd(k + 2, n)))
    for i in range(n): g.disc(x + (i - (n - 1) / 2) * w * .84 / n, y + h * .03, min(h * .17, w * .84 / n * .36), C["ink"] * float(z[i] if vals is None else vals[i % len(vals)]), a, .25 * glow)
    if gate > .01: xx = x - w / 2 - h * .42; g.disc(xx, y, h * .27, C["dark"], a * gate); g.disc(xx, y, h * .27, C["ink"], a * gate, .1, h * .07); q = .6 + .5 * np.sin(t * 1.3 + k); g.line([(xx - h * .22 * np.cos(q), y - h * .22 * np.sin(q)), (xx + h * .22 * np.cos(q), y + h * .22 * np.sin(q))], C["ink"], h * .08, a * gate)
    if diff > .01: xx = x + w / 2 + h * .46; e = h * .2; [g.line(p, C["gold"], h * .09, a * diff, .5) for p in ([(xx - e, y + h * .12), (xx + e, y + h * .12)], [(xx, y + h * .12 - e), (xx, y + h * .12 + e)], [(xx - e, y - h * .26), (xx + e, y - h * .26)])]


def pile(g, x0, x1, y, h, t=0., k=0, a=1., upto=1., grey=0.):
    """Notes side by side: teal key, violet value."""
    if a <= .003: return
    n = max(4, int((x1 - x0) / (h * .62))); m = int(np.ceil(n * upto)); tw = .62 + .22 * rnd(k + 5, n) + .10 * np.sin(t * 2 + 12 * rnd(k + 6, n)); s = (x1 - x0) / n
    for i in range(m): x = x0 + i * s; g.rect(x + s * .06, y - h * .42, x + s * .46, y + h * .42, grey_(C["teal"], grey) * float(tw[i]), a, .15, h * .06); g.rect(x + s * .52, y - h * .30, x + s * .92, y + h * .30, grey_(C["violet"], grey) * float(tw[i]), a, .15, h * .06)


def summaries(g, box, t, a=1., beam=0., n=7):
    """10.5's short summaries: teal and violet at once. beam: 10.6's scout picks some and the heads read them."""
    x0, y0, x1, y1 = box; s = (x1 - x0) / n; j = np.arange(10)
    for i in range(n):
        q = 1. if beam < .01 or i in (1, 4, 5) else 1 - .55 * beam; f = (.5 + .5 * np.sin(j * .9 + t * 1.6 + i))[:, None]; col = (C["teal"] * 1.15 * (1 - f) + C["violet"] * f) * (.62 + .4 * rnd(i + 40, 10))[:, None] * q; g.tiles(col[::-1, None], (x0 + i * s + s * .16, y0, x0 + (i + 1) * s - s * .16, y1), .16, a, .3 * q)
        if beam > .01 and i in (1, 4, 5): g.rect(x0 + i * s + s * .08, y0 - .04, x0 + (i + 1) * s - s * .08, y1 + .04, C["orange"], 0, 0, .06, C["orange"], .035, a * beam)


def slider(g, x, y0, y1, t, a=1.):
    """The volume of a head."""
    v = .28 + .22 * np.sin(t * 1.5); y = y0 + (y1 - y0) * v; g.line([(x, y0), (x, y1)], C["edge"], .07, a); g.line([(x, y0), (x, y)], C["orange"], .07, a, .6); g.rect(x - .13, y - .05, x + .13, y + .05, C["ink"], a, .4, .03)


def arcs(g, box, t, a=1., grey=0., hot=0., n=9):
    """An old gallery: words in a row, each looks back at earlier ones. Under every word a note."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; xs = x0 + w * (np.arange(n) + .5) / n; y = y0 + h * .34; r = np.random.default_rng(7)
    for j in range(1, n):
        for i in r.choice(j, min(j, 2), replace=False):
            u = np.linspace(0, np.pi, 18); mid, half = (xs[i] + xs[j]) / 2, (xs[j] - xs[i]) / 2; lift = h * (.16 + .42 * (xs[j] - xs[i]) / w); live = .5 + .5 * np.sin(t * 1.9 + j * 1.3 + i); g.line(list(zip(mid + half * np.cos(u), y + lift * np.sin(u))), grey_(C["orange"], max(grey, .75 - .75 * hot)), h * .018, a * (.5 + .4 * live * (1 - .5 * grey)), .35 * (1 - grey) * live)
    for i in range(n): g.disc(xs[i], y, h * .062, grey_(C["ink"], grey), a, .4 * (1 - grey))
    pile(g, x0 + w * .02, x1 - w * .02, y0 + h * .13, h * .20, t, 3, a, 1., grey)


def lamproom(g, box, t, a=1., grey=0.):
    """An old room: one wall of lamps that every word uses."""
    x0, y0, x1, y1 = box; nx, ny = 11, 3; q = int(t / 1.4); f = float(ease(0, .3, t / 1.4 - q)); L = lambda k: (rnd(500 + k, nx * ny) < .3) * 1.; lit = L(q) * f + L(q - 1) * (1 - f); px, py = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(ny * nx): x, y = x0 + (i % nx + .5) * px, y0 + (i // nx + .5) * py; z = float(lit[i]) * (1 - .75 * grey); g.disc(x, y, min(px, py) * .33, grey_(C["win"] + (C["ink"] - C["win"]) * z, grey), a, .5 * z); g.disc(x, y, min(px, py) * .33, C["edge"], .6 * a, 0, .012)


def picks(k): return np.random.default_rng(300 + int(k)).choice(896, 16, replace=False)
def windows(g, box, t, a=1., glow=1., cols=64, seed=0, every=1.6, gap=.30):
    """896 small rooms. Sixteen are lit, others for every word."""
    k = int(t / every); f = float(ease(0, .22, t / every - k)); on = np.zeros(896); on[picks(k + seed)] = f; on[picks(k - 1 + seed)] = np.maximum(on[picks(k - 1 + seed)], 1 - f); on = on.reshape(-1, cols) * glow; z = rnd(17 + seed, 896).reshape(on.shape); col = (C["win"] * (.75 + .6 * z)[..., None]) * (1 - on[..., None]) + C["lampgold"] * on[..., None]; g.tiles(col, box, gap, a, 0); g.lampgrid(on, box, C["gold"], .9 * a); ny = on.shape[0]; px, py = (box[2] - box[0]) / cols, (box[3] - box[1]) / ny
    for q in np.flatnonzero(on.reshape(-1) > .05): x, y = box[0] + (q % cols + .5) * px, box[3] - (q // cols + .5) * py; w = float(on.reshape(-1)[q]); g.rect(x - px * .72, y - py * .72, x + px * .72, y + py * .72, C["lampgold"], a * w, .8 * w, px * .2)


def flow(g, x, y0, y1, w, t, a=1., k=0, grey=0., lamp=.35):
    """The river, upright."""
    if y1 - y0 < .02 or a < .01: return
    g.rect(x - w / 2, y0, x + w / 2, y1, grey_(C["mid"], grey), a, lamp * (1 - grey), min(.08, w * .3)); m = int(np.clip(w * 10, 2, 16)); L = y1 - y0; r = rnd(k + 7, m * 4); d = .9
    for j in range(m):
        for q in range(max(1, int(L / 2))):
            c = (r[j] + q / max(1, int(L / 2)) + t * .14) % 1 * (L + d) - d / 2 + y0; lo, hi = max(y0, c - d / 2), min(y1, c + d / 2)
            if hi > lo: X = x + w * .84 * ((j + .5) / m - .5); g.line([(X, lo), (X + .02 * np.sin(t + j), hi)], grey_(C["foam"] if j % 3 else C["deep"], grey), max(.010, min(.035, w * .07)), a * (.42 if j % 3 else .55))
    for s in (-1, 1): g.line([(x + s * w / 2, y0), (x + s * w / 2, y1)], grey_(C["foam"], grey), max(.014, min(.04, w * .08)), a * .75, .25 * (1 - grey))


def table_(g, box, t, a=1., nx=24, ny=4, hot=-1, seed=0, grey=0., col=None):
    """Learned numbers in a grey table; row `hot` is lit."""
    z = rnd(60 + seed, nx * ny).reshape(ny, nx); c = (C["weight"] if col is None else col) * (.35 + .5 * z + .06 * np.sin(t * 1.5 + z * 20))[..., None]
    if hot >= 0: c[int(hot) % ny] = C["hot"] * (.75 + .25 * z[int(hot) % ny, :, None])
    g.tiles(grey_(c.reshape(-1, 3), 0.).reshape(c.shape) if False else c * (1 - .35 * grey), box, .16, a, .06); g.rect(box[0] - .03, box[1] - .03, box[2] + .03, box[3] + .03, C["ink"], 0, 0, .05, C["edge"], .025, a)


def clock_(g, x, y, r, t, a=1.):
    """2.8's clock."""
    if a < .01: return
    g.disc(x, y, r, C["dark"], a); g.disc(x, y, r, C["pale"], a, .3, r * .07)
    for k in range(12): u = k * np.pi / 6; g.line([(x + r * .82 * np.cos(u), y + r * .82 * np.sin(u)), (x + r * .92 * np.cos(u), y + r * .92 * np.sin(u))], C["pale"], r * .04, a * .7)
    u = np.pi / 2 - t * .9; g.line([(x, y), (x + r * .72 * np.cos(u), y + r * .72 * np.sin(u))], C["tealhi"], r * .09, a, .8); g.disc(x, y, r * .07, C["tealhi"], a)


def beam(g, p, q, a=1., w=.07, lamp=.9): [g.line([p, q], C["gold"], w * k, a * o, l) for k, o, l in ((3.2, .10, 0.), (1.7, .20, 0.), (1., .95, lamp))]


BARS = np.array([.10, .16, .30, 1., .52, .22, .12, .34, .08, .14, .06, .10])
def chances(g, x0, x1, y0, h, t, a=1., grow=1., pick=0., vals=BARS):
    s = (x1 - x0) / len(vals)
    for i, b in enumerate(vals): q = b * grow * (1 + .05 * np.sin(t * 2 + i * 2)); top = y0 + h * q * .95; g.rect(x0 + (i + .18) * s, y0, x0 + (i + .82) * s, max(top, y0 + .03), C["ink"] * (1 - pick) + (C["gold"] if i == 3 else C["slate"]) * pick, a, .3 + .5 * pick * (i == 3), .03)


# ------------------------------------------------------------------ the tower, cut open
TX0, TX1, RX, RW = -2.45, 6.75, 2.35, .62; GAL, ROOM = (TX0 + .12, RX - .50), (RX + .50, TX1 - .12); FY0, FH = -2.12, 1.07; ROOFY = FY0 + 4 * FH
def fbox(i, part="gal"): x = GAL if part == "gal" else ROOM; return (x[0], FY0 + i * FH + .11, x[1], FY0 + (i + 1) * FH - .11)
PLACE, WORDT, STRIP = (TX0 + .05, -3.02, -.72, -2.32), (-.42, -3.02, TX1 - .05, -2.32), (TX0 + .05, -3.72, TX1 - .05, -3.17)
SLOT = [(-6.8, 2.55 - 1.86 * k, -3.05, 3.65 - 1.86 * k) for k in range(4)]
def shelf_label(k): return label(("galleries", "places", "rooms", "river")[k], -4.92, SLOT[k][1] - .42, 32, SOFT)


class Build(Canvas):
    """The tower with its four floors, the tokens and tables at the foot and the chances at the roof."""
    base = dict(up=1., cx=0., cy=0., z=1., g0=0., g1=0., g2=0., g3=0., p=0., r=0., w=0., out=0., flick=0., pace=3., shelf=1., light=-1., hs=0., hw=0., hp=0., hg=0., hr=0., hv=0., ht=0., far=0., only=-1., rest=1., hot=0., clocks=0., clockx=0., shut=0., bars=1., pick=0., blame=0., notes=1., beams=0., jolt=0., eye=0.)
    def draw(self, g, v, t):
        with lens(g, v["cx"], v["cy"] + .05 * v["jolt"] * np.sin(t * 61), v["z"]): self.tower(g, v, t)
    def old(self, g, v, t, i, a, q=0., box=None): arcs(g, box or fbox(i), t + i * .7, a, q, v["hot"])
    def new(self, g, v, t, i, a, dy=0.):
        x0, y0, x1, y1 = fbox(i); y0 += dy; y1 += dy; m = (y0 + y1) / 2
        if i % 4 < 3: mini(g, (x0 + x1) / 2, m, 2.75, .74, t, i, a, 1., 1., 1 + v["hot"])
        else:
            summaries(g, (x0 + .1, y0 + .08, x1 - .62, y1 - .22), t, a, v["beams"]); slider(g, x1 - .25, y0 + .1, y1 - .1, t, a)
            if v["beams"] > .01: g.line([(x0 + .2, y1 - .06), (x1 - .6, y1 - .06)], C["orange"], .05, a * v["beams"], .8)
    def tower(self, g, v, t):
        late = []; o = v["out"]; A_ = lambda i: clip(v["up"] * 6 - i - 1); tick = int(t * v["pace"]) % 2; fl = .72 * v["flick"]
        def dashed(b, a): g.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], C["edge"], .025, a, 0, True, (.10, .09))
        def lit(b, a): a > .01 and g.rect(b[0] - .05, b[1] - .05, b[2] + .05, b[3] + .05, C["gold"], .10 * a, .22 * a, .1, C["gold"], .045, a)
        # the foot
        a = clip(v["up"] * 6); n = 9; s = (STRIP[2] - STRIP[0]) / n
        for k in range(n): q = clip(2 - abs(v["light"] * 14 - k * .22)) if v["light"] >= 0 and v["light"] < .2 else 0.; w = (.30 + .5 * rnd(3, n)[k]) * s * .5; g.rect(STRIP[0] + k * s + .05, STRIP[1], STRIP[0] + (k + 1) * s - .05, STRIP[3], C["panel"], a, 0, .08, C["pale"], .028, a); g.rect(STRIP[0] + (k + .5) * s - w, STRIP[1] + .2, STRIP[0] + (k + .5) * s + w, STRIP[3] - .2, C["pale"] * .85, a, .2 + .5 * q, .04)
        lit(STRIP, v["hs"]); table_(g, WORDT, t, a, 44, 4, int(t * 1.5) % 4 if v["hw"] > .3 else -1, 1); lit(WORDT, v["hw"])
        # the small table of places
        u = v["p"]; e = float(ease(0, .8, u)); shut = v["shut"]
        if o < .99 or v["flick"] > 0:
            g.rect(*PLACE, C["tray"], a * (1 - o) * (1 - shut), 0, .05, C["edge"], .02, a * (1 - o) * (1 - shut))
            if shut > .01: g.rect(PLACE[0], PLACE[1], mix(PLACE[0], PLACE[2], shut), PLACE[3], C["floor"], a * (1 - o), 0, .05, C["edge"], .02, a * (1 - o))
        o > .01 and dashed(PLACE, o * a); fl > .01 and tick == 0 and table_(g, PLACE, t, fl, 10, 4, seed=2)
        if e < .999 or v["shelf"] > .01: late.append(lambda e=e, a=a, u=u: table_(g, mixb(PLACE, SLOT[1], e), t * (1 - e), a * (1 if e < .999 else v["shelf"]) * (1 if u > 0 else 1 - o), 10, 4, seed=2, grey=e))
        lit(PLACE, v["hp"] * (1 - e))
        # the river
        y0, y1 = STRIP[3] - .05, ROOFY + .10; top = y0 + (y1 - y0) * clip(v["up"] * 1.05); u = v["w"]; e = float(ease(0, .55, u)); f = float(ease(.45, 1, u))
        if u < .999: flow(g, RX, *(mix(p, q, e) for p, q in zip((y0, top), (SLOT[3][1], SLOT[3][3]))), RW, t, 1 - o, 0) if e < .02 else None
        if u > .01:
            sx = (SLOT[3][0] + SLOT[3][2]) / 2; ex = mix(RX, sx, e); hy = mix((y1 - y0) / 2, .55, e); my = mix((y0 + y1) / 2, (SLOT[3][1] + SLOT[3][3]) / 2, e); late.append(lambda e=e, u=u: flow(g, ex, my - hy, my + hy, mix(RW, 1.1, e), t * (1 - e), 1. if u < .999 else v["shelf"], 0, e))
        if f > .01 or (fl > .01 and tick == 1):
            for al in ([f * (1 - o)] if f * (1 - o) > .01 else []) + ([fl] if fl > .01 and tick == 1 else []):
                for i in range(4): lo = FY0 + i * FH + .06 + (1 - f) * 1.2; flow(g, RX, lo, lo + FH - .12, RW * .8, t, al, i)
                flow(g, RX, STRIP[3] - .05, FY0 - .02, RW * .8, t, al, 9); x = RX + .02
                for i, z in ((0, .9), (1, .25), (2, .35)): beam(g, (x, FY0 + 3.5 * FH), (x + (.0 if i != 0 else .0), FY0 + (i + .55) * FH), al * z * .8, .035); g.disc(x, FY0 + (i + .55) * FH, .07 + .06 * z, C["gold"], al * z, .8)
        if fl > .01 and tick == 0: flow(g, RX, y0, y1, RW, t, fl)
        o > .01 and dashed((RX - RW / 2, y0 + .1, RX + RW / 2, y1 - .1), o); lit((RX - RW / 2, y0, RX + RW / 2, top), v["hv"])
        # the floors
        for i in range(4):
            a = A_(i) * (1. if v["only"] < -.5 or i == round(v["only"]) else v["rest"]); dy = (1 - A_(i)) ** 2 * .8
            if a <= .003: continue
            x0, y0, x1, y1 = fbox(i); y0 += dy; y1 += dy
            for b in (fbox(i), fbox(i, "room")): g.rect(b[0] - .07, b[1] - .06 + dy, b[2] + .07, b[3] + .06 + dy, C["floor"], a * (1 - .75 * o), 0, .09, C["edge"], .022, a * (1 - o)); o > .01 and dashed((b[0] - .07, b[1] - .06, b[2] + .07, b[3] + .06), o * a)
            for s, x in ((-1, x1 + .07), (1, fbox(i, "room")[0] - .07)):
                xe = RX + s * RW / 2; ym = (y0 + y1) / 2 - .18 * s; g.line([(x, ym), (xe, ym)], C["blue"], .07, a * (1 - o), .5); q = (t * .9 + i * .3) % 1; g.dots([x + (xe - x) * q], [ym], C["foam"], a * (1 - o), 3, .6)
            u = v[f"g{i}"]; e = float(ease(0, .55, u)); f = float(ease(.45, .85, u))
            if u < .999: b = mixb((x0, y0, x1, y1), SLOT[0], e); (late.append if u > .01 else lambda q: q())(lambda i=i, a=a, u=u, e=e, b=b: self.old(g, v, t, i, a * (1 - (o if u < .01 else 0)) * (1 if i == 0 else clip(1 - 2.2 * e)), e, b))
            if f > .01 and o < .99: self.new(g, v, t, i, a * f * (1 - o), (1 - f) ** 2 * .9); lit(fbox(i), bump_(u, .7, 1.))
            if fl > .01: self.old(g, v, t, i, fl * a) if tick == 0 else self.new(g, v, t, i, fl * a)
            lit((x0, y0, x1, y1), v["hg"] * a * (1 - e)); u = v["r"]; e = float(ease(0, .55, u)); f = float(ease(.45, .85, u)); b0 = fbox(i, "room"); b0 = (b0[0], b0[1] + dy, b0[2], b0[3] + dy)
            if u < .999: b = mixb(b0, SLOT[2], e); (late.append if u > .01 else lambda q: q())(lambda i=i, a=a, u=u, e=e, b=b: lamproom(g, b, t + i * .5, a * (1 - (o if u < .01 else 0)) * (1 if i == 0 else clip(1 - 2.2 * e)), e))
            if f > .01 and o < .99: d = (1 - f) ** 2 * .9; windows(g, (b0[0], b0[1] + d, b0[2], b0[3] + d), t + i * .37, a * f * (1 - o), 1., 64, i * 40); lit(b0, bump_(u, .7, 1.))
            if fl > .01: lamproom(g, b0, t + i, fl * a) if tick == 0 else windows(g, b0, t, fl * a, 1., 64, i * 40)
            lit(b0, v["hr"] * a * (1 - e))
        [f() for f in late]
        # what lies on the shelf
        sh = v["shelf"]
        if sh > .01:
            if v["g0"] >= .999: self.old(g, v, 0., 0, sh, 1., SLOT[0])
            if v["r"] >= .999: lamproom(g, SLOT[2], 0., sh, 1.)
        # the clock that isn't needed either
        c = v["clocks"]; c > .01 and clock_(g, mix(-1.3, -5.0, 1 - v["clockx"]), mix(-2.67, -1.75, 1 - v["clockx"]), mix(.3, 1.25, 1 - v["clockx"]), t, c)
        # the roof
        a = A_(4); b = (TX0 + .05, ROOFY + .14, TX1 - .05, ROOFY + .42)
        if a > .003:
            table_(g, b, t, a, 60, 1, seed=5); chances(g, TX0 + .1, TX1 - .1, ROOFY + .5, 1.0, t, a, v["bars"], v["pick"]); lit((TX0 + .05, ROOFY + .10, TX1 - .05, 3.72), v["ht"])
        # blame, on its way down
        q = v["blame"]
        if q > .01:
            for x in (-.4, 4.6): Y1, Y0 = ROOFY + .05, ROOFY + .05 - (ROOFY + 2.95) * min(1, q); g.line([(x, Y1), (x, Y0)], C["ink"], .10, .9, .8); g.poly([(x - .22, Y0), (x + .22, Y0), (x, Y0 - .32)], C["ink"], .9, .8)
        # a light climbs from the strip to the roof
        q = v["light"]
        if 0 <= q <= 1: y = -3.4 + (ROOFY + 3.6) * q; g.disc(RX, y, .16, C["hot"], 1, 1.2); g.disc(RX, y, .30, C["gold"], .3, 1.)


FOOT, MID, ROOF, WHOLE, SIDE = (2.15, -1.3, 1.5), (2.15, 0., 1.5), (2.15, 1.3, 1.5), (2.15, 0., 1.), (0., 0., 1.)
def cam(b, shot): return [b.to(k, x) for k, x in zip(("cx", "cy", "z"), shot)]


# ------------------------------------------------------------------ towers with all of their floors
NV = np.array([c == "A" for c in "MMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMM"]); KI = np.array([(i + 1) % 4 == 0 or i == 92 for i in range(93)]); DS = np.ones(40, bool); assert (len(NV), NV.sum(), KI.sum(), (~KI).sum()) == (60, 12, 24, 69)
ML, MR = 40, 32; GR = np.random.default_rng(12).random((120, ML + MR))
def wall(g, box, notes, t, a=1., new=1., rooms=1., rw=.5, up=1., n=None, channels=0, gold=0., river=1., head=None):
    """notes: one truth value for every floor, from below. new, rooms: how many floors, as a share, have the new gallery and the new room already. head: a word climbing (0 to 1)."""
    x0, y0, x1, y1 = box; N = len(notes); s = (y1 - y0) / N; m = max(1, int(np.ceil(N * up))); i = np.arange(m)[:, None]; j = np.arange(ML)[None]; r = GR[:m, :ML]; tw = .5 + .5 * np.sin(t * 1.6 + r * 30); xm = (x0 + x1) / 2
    old = (C["ink"] * .62) * (.45 + .55 * r * tw)[..., None]; k = (j >= 5) & (j < ML - 5); case = np.where(k[..., None], C["shell"] * (.95 + .5 * ((j % 4 == 1) * (.5 + .5 * r)))[..., None] * (1 - .45 * gold), C["tray"]); note = np.where((j % 2 == 0)[..., None], C["tealhi"] * .86, C["violet"] * .92) * (.80 + .28 * tw + .15 * gold)[..., None]
    done = np.clip(new * (N + 3) - i, 0, 3)[..., None] / 3; full = np.asarray(notes[:m])[:, None, None]; left = old * (1 - done) + np.where(full, note, case) * done; left = left + (C["gold"] - left) * (np.sin(np.pi * done) * .7)
    q = GR[:m, ML:]; k = int(t / 1.1); on = (np.random.default_rng(k + 5).random((N, MR))[:m] < .055)[..., None]; rnew = np.where(on, C["lampgold"], C["win"] * (.7 + .5 * q[..., None])); rold = C["slate"] * (.75 + .5 * q * (.5 + .5 * np.sin(t * 1.3 + q * 40)))[..., None]; d = np.clip(rooms * (N + 3) - i, 0, 3)[..., None] / 3; right = rold * (1 - d) + rnew * d
    h = m * s; g.rect(x0 - .07, y0 - .07, x1 + .07, y1 + .07, C["tray"], a, 0, .08, C["edge"], .03, a); gx = rw / 2 + .06; g.tiles(left[::-1], (x0, y0, xm - gx, y0 + h), .2, a, .10); g.tiles(right[::-1], (xm + gx, y0, x1, y0 + h), .2, a, .06)
    if river > .01:
        if channels:
            for c in range(channels): yy = np.linspace(y0, y0 + h, 60); w = rw / channels; g.line(list(zip(xm + (c - (channels - 1) / 2) * w * (.55 + .45 * np.cos(yy * 2.2 + c * .3)) , yy)), C["blue"] * (1 if c % 2 else .82) + C["foam"] * .12, w * .62, a * river, .3)
        else: flow(g, xm, y0, y0 + h, rw, t, a * river)
    return lambda f: y0 + (f + .5) * s


# ------------------------------------------------------------------ the sheet
ROWS = [("Total parameters", "2.8T"), ("Activated parameters", "104B"), ("Number of layers", "93"), ("Attention-layer composition", "69 KDA + 24 Gated MLA"), ("Number of experts", "896"), ("Selected experts per token", "16"), ("Vocabulary size", "160K")]
PX0, PX1, PY0, PY1 = -6.75, 6.75, -3.42, 3.78; ROWY = lambda k: 3.06 - 1.0 * k
def printed(rows=ROWS, size=31): return VGroup(*[VGroup(says(a, -5.45, ROWY(k) - .13, size, PENCIL), says(b, 6.35, ROWY(k) - .13, size + 4, PENCIL, True)) if b is not None else VGroup(says(a, -5.45, ROWY(k) - .13, size, PENCIL)) for k, (a, b) in enumerate(rows)])


def icon(g, k, x, y, s, t, a=1.):
    """The small moving picture for line k, in a square with side s."""
    b = (x - s / 2, y - s / 2, x + s / 2, y + s / 2)
    if a < .01: return
    g.rect(*b, C["dark"], a, 0, .07 * s, C["pencil"], .03, a); i = (b[0] + .06 * s, b[1] + .06 * s, b[2] - .06 * s, b[3] - .06 * s)
    if k in (0, 1):
        n = 12; r = GR[:n, :n]; c = C["steel"] * (.5 + .5 * r * (.6 + .4 * np.sin(t * 2 + r * 30)))[..., None]
        if k == 1: q = int(t * 2.2) % n; c = c * .55; c[q, :5] = C["lampgold"]
        g.tiles(c, i, .22, a, 0)
    elif k == 2:
        n = 14; c = np.repeat((C["pale"] * (.35 + .65 * np.exp(-(((np.arange(n) / n) - (1 - (t * .5) % 1.2)) / .12) ** 2))[:, None])[:, None], 1, 1); g.tiles(c, (x - s * .28, i[1], x + s * .28, i[3]), .3, a, 0)
    elif k == 3:
        for q in range(4):
            yy = i[1] + (q + .5) * (i[3] - i[1]) / 4
            if q < 3: mini(g, x, yy, s * .62, s * .16, t, q, a)
            else: pile(g, i[0], i[2], yy, s * .20, t, 3, a)
    elif k in (4, 5): windows(g, i, t, a, 0. if k == 4 else 1., 32, 0, 1.1, .25)
    elif k == 6:
        for q in range(6): xx = i[0] + ((q % 2) + .5) * (i[2] - i[0]) / 2; yy = i[3] - (q // 2 + .5) * (i[3] - i[1]) / 3; z = .5 + .5 * np.sin(t * 2 - q); g.rect(xx - s * .17, yy - s * .10, xx + s * .17, yy + s * .10, C["pale"] * (.5 + .5 * z), a, 0, .05 * s)
    elif k == 7: g.disc(x + s * .32 * np.sin(t * 1.5), y + s * .2, s * .08, C["hot"], a, .5); summaries(g, (i[0], i[1], i[2], y + s * .1), t, a, 1., 6)


class Sheet(Canvas):
    """q0 to q7: the small pictures in the squares. y: how far the page has come up. sweep: a light over the lines. static: noise over the print. rows: how many squares."""
    base = {f"q{k}": 0. for k in range(8)} | dict(static=0., sweep=-1., rows=7., dim=0., a=1., mark=-1., scroll=0.)
    def draw(self, g, v, t):
        g.shade([(-7.2, -4), (7.2, -4), (7.2, 4), (-7.2, 4)], 0, -4, 0, 4, C["panel"], .7, .1); self.page(g, v, t)
    def page(self, g, v, t):
        with lens(g, 0, -v["scroll"], 1.): self.sheet(g, v, t)
    def sheet(self, g, v, t):
        a = v["a"]; low = PY0 - v["scroll"]; g.rect(PX0 + .1, low - .1, PX1 + .1, PY1 - .1, np.zeros(3), .4 * a, 0, .05); g.rect(PX0, low, PX1, PY1, C["paper"], a, .12, .05); [g.line([(PX0 + .3, ROWY(k) - .5), (PX1 - .3, ROWY(k) - .5)], C["pencil"], .012, .35 * a) for k in range(int(v["rows"]) - 1)]
        sw = v["sweep"]
        if sw >= 0: y = ROWY(sw); g.rect(PX0 + .15, y - .46, PX1 - .15, y + .46, C["gold"], .55 * a, .2, .06)
        if v["mark"] >= 0: y = ROWY(v["mark"]); g.rect(PX0 + .15, y - .46, PX1 - .15, y + .46, C["gold"], .62 * a * (.85 + .15 * np.sin(t * 4)), .25, .06)
        for k in range(int(v["rows"])): y = ROWY(k); g.rect(-6.45, y - .37, -5.71, y + .37, C["paper"] * .92, a, 0, .05, C["pencil"], .035, a); j = k if k < 7 else 7; q = v[f"q{j}"]; icon(g, j, -6.08, y, .74 * (.7 + .3 * q), t, q * a)
        if v["static"] > .01: n, m = 46, 92; z = np.random.default_rng(int(t * 14)).random((n, m)); g.tiles((C["pencil"] + (C["paper"] - C["pencil"]) * z[..., None]), (PX0 + .15, PY0 + .15, PX1 - .15, PY1 - .15), .0, v["static"], 0)


def strip_(g, k, y, t, a=1., h=.92, q=1.): g.rect(-6.75, y - h / 2, 6.75, y + h / 2, C["paper"], a, .1, .05); g.rect(-6.55, y - .37, -5.81, y + .37, C["paper"] * .92, a, 0, .05, C["pencil"], .035, a); icon(g, k, -6.18, y, .74, t, a * q)
def strip_text(k, y, size=31): a, b = ROWS[k]; return VGroup(says(a, -5.55, y - .13, size, PENCIL), says(b, 6.45, y - .13, size + 4, PENCIL, True))


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 54, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
