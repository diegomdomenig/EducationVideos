"""Pieces shared by the scenes of 10.8, on top of 10.1's painters (part10.py) and the Canvas and Pen of 4.4.

    layout, page      256 small words that fill a rectangle. Every place is settled, a flickering random word, a blank with a gold rim, or still dark
    ROUND             in which of the twelve rounds a place settles: the middle first, then the end, then the beginning (invented, like the words)
    tile, blank       one large word, and 2.13's word that lies face down
    Pour              the bottle and the cup, large. The water is warm, because blue belongs to the river. What the crossword writes or scores has the same warm colour
    Hundred           the hundred stories as small cups and bottles
    Stories           a hundred threads between the second blank and the third. The white bars are as tall as their bundles are thick
The hundred stories come from data/clash.json, the words from data/story.json. Both are made up.
"""
from part10 import *

CLASH, STORY = json.loads((DATA / "clash.json").read_text()), json.loads((DATA / "story.json").read_text()); W0 = np.load(DATA / "words.npz"); MASK = [W0[f"w{i}"].astype(np.float32) / 255 for i in range(len(STORY["vocab"]))]; TEXT = STORY["story"]; WIDE = np.array([m.shape[1] / 46 for m in MASK])
C |= {k: rgb(v) for k, v in dict(tile="#1B1F2B", tileedge="#343B4E", junk="#7F879B", under="#2A2618", water="#FFB65C", cross="#F2A65A").items()}
NEAR = {i: sorted(STORY["junk"], key=lambda j: abs(WIDE[j] - WIDE[i]) + 1e-3 * ((i * 7 + j * 13) % 17))[:9] for i in set(TEXT)}; SIZED = {}


# ------------------------------------------------------------------ a page of small words
def stamp(g, i, x, base, em, col, a=1.):
    """Word i of the vocabulary, its left edge at x and its baseline at `base`, em units high."""
    if a < .01: return
    px = max(4, int(round(em * g.s))); k = (i, px)
    if k not in SIZED: m = MASK[i]; SIZED[k] = np.asarray(Image.fromarray(m).resize((max(1, round(m.shape[1] * px / 46)), max(1, round(64 * px / 46))), Image.LANCZOS)).clip(0, 1)
    m = SIZED[k]; X, Y = int(round(g.X(x))), int(round(g.Y(base) - 47 * px / 46)); x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + m.shape[1], g.w), min(Y + m.shape[0], g.h)
    if x1 <= x0 or y1 <= y0: return
    s = g.buf[y0:y1, x0:x1, :3]; q = (m[y0 - Y:y1 - Y, x0 - X:x1 - X] * min(a, 1))[..., None]; s[...] = s * (1 - q) + np.asarray(col)[::-1] * 255 * q + .5


def layout(x0, y1, w, h, n=256, lead=1.62, em=None, first=0):
    """The first n words in a box with its top left corner at (x0, y1), as large as they fit. Returns x, y (middle of the line), width, em."""
    ids = TEXT[first:first + n]
    def put(em):
        x, r, out = 0., 0, []
        for i in ids:
            z = WIDE[i] * em + .12 * em
            if x + z > w and x > 0: x = 0.; r += 1
            out.append((x0 + x, y1 - (r + .5) * em * lead, z)); x += z + .20 * em
        return out, (r + 1) * em * lead
    if em is None:
        em = 2.
        while put(em)[1] > h or max(o[2] for o in put(em)[0]) > w: em *= .985
    o = np.array(put(em)[0]); return dict(x=o[:, 0], y=o[:, 1], w=o[:, 2], em=em, ids=ids)


def zoomed(L, k, x0, y1, dx=0., dy=0.): return dict(L, x=x0 + (L["x"] - x0) * k + dx, y=y1 + (L["y"] - y1) * k + dy, w=L["w"] * k, em=L["em"] * k)


def page(g, L, t, done, fresh=None, mode="junk", a=1., bad=None, ink=1., tint=0.):
    """done: 0 open to 1 settled for every place. mode: what an open place looks like ("junk", "blank", "dark"). fresh: gold light. bad: red light."""
    n = len(L["ids"]); done = np.broadcast_to(np.asarray(done, float), (n,)); fresh = np.zeros(n) if fresh is None else np.clip(fresh, 0, 1); bad = np.zeros(n) if bad is None else np.clip(bad, 0, 1); em = L["em"]; h = em * .66; ph = rnd(11, n); words = []
    for k in range(n):
        x, y, w = L["x"][k], L["y"][k], L["w"][k]
        if x > 7.2 or x + w < -7.2 or y > 4.3 or y < -4.3: continue
        d = done[k]
        if d < .99:
            o = a * (1 - d)
            if mode == "blank": s = .80 + .20 * np.sin(t * 2.1 + 9 * ph[k]); g.rect(x, y - h, x + w, y + h, C["under"], o, .10 * s, em * .16, C["gold"] * s, em * .07, o)
            elif mode == "dark": g.rect(x, y - h, x + w, y + h, C["tile"], o, 0, em * .16, C["tileedge"], em * .04, o)
            else: u = t * (1.6 + 1.2 * ph[k]) + 9 * ph[k]; j = NEAR[L["ids"][k]][int(u) % 9]; f = u % 1; words.append((j, x + (w - WIDE[j] * em) / 2, y, C["junk"], o * (.62 + .22 * np.sin(np.pi * f))))
        if d > .01:
            z = fresh[k]; r = bad[k]; base_ = C["tile"] * (1 - tint) + C["cross"] * tint; col = base_ * (1 - z) + (C["gold"] * .55 + C["tile"] * .45) * z; col = col * (1 - r) + C["red"] * .75 * r; g.rect(x, y - h, x + w, y + h, col, a * d, .8 * z + .8 * r, em * .16); words.append((L["ids"][k], x + .06 * em, y, C["ink"] * ink, a * d))
    g.surf.flush(); [stamp(g, i, x, y - em * .29, em, col, al) for i, x, y, col, al in words]; g.surf.mark_dirty()


_q = (np.arange(256) + .5) / 256; _key = np.where(np.abs(_q - .55) < .17, 0., np.where(_q > .5, .75, 1.35)) + 1.25 * rnd(21, 256); RANK = np.argsort(np.argsort(_key)); ROUND = RANK / 256 * 12         # 0 to 12
def settled(r, rounds=ROUND): return np.clip((r - np.ceil(rounds + 1e-6)) * 4 + 1, 0, 1)
def glow(r, rounds=ROUND): q = r - np.ceil(rounds + 1e-6) + .25; return np.where(q > 0, np.exp(-q * 1.9), 0)
def cursor(g, L, n, t, a=1.):
    k = min(int(n), len(L["ids"]) - 1); x = L["x"][k]; y = L["y"][k]; em = L["em"]; g.rect(x - .02 * em, y - em * .75, x + .16 * em, y + em * .75, C["gold"], a * (.75 + .25 * np.sin(t * 7)), 1.6, .03)


# ------------------------------------------------------------------ large words
def tile(s, x, y, size=44, h=1.0, w=None, color=INK, edge="#59617A"):
    t = label(s, x, y - size * .0040, size, color); w = w or t.width + size * .0125; return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.14, stroke_color=edge, stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]), t).set_z_index(5)
def blank(x, y, w=2.2, h=1.0, width=5):
    r = RoundedRectangle(width=w, height=h, corner_radius=.14, stroke_color=GOLD, stroke_width=width, fill_color="#2A2618", fill_opacity=1); g = VGroup(r); a, b = (w - .16) / 2, (h - .16) / 2
    for c in np.arange(-a - b + .1, a + b, .19):
        u, v = max(-a, c - b), min(a, c + b)
        if v - u > .04: g.add(Line([u, u - c, 0], [v, v - c, 0], stroke_width=2, color=GOLD, stroke_opacity=.30))
    return g.move_to([x, y, 0]).set_z_index(5)
def flip(scene, a, b, *also, t=.4):
    """a turns over, and b lies there. a and b may be lists: they turn together."""
    a, b = (a, b) if isinstance(a, list) else ([a], [b]); goal = [q.copy() for q in b]; [q.stretch(.02, 0) for q in b]; scene.play(*[q.animate(rate_func=rate_functions.ease_in_quad).stretch(.02, 0) for q in a], *also, run_time=t / 2); scene.remove(*a); scene.add(*b); scene.play(*[Transform(q, z, rate_func=rate_functions.ease_out_quad) for q, z in zip(b, goal)], run_time=t / 2); return b
def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)


class Sentence:
    """She poured [1] from the bottle into the cup / until the [2] was [3]. The last two blanks stand above the ends of the threads."""
    XL, XR, S1, S2 = -2.25, 2.25, 35, 42
    def __init__(self, y1=3.12, y2=1.92):
        self.y1, self.y2 = y1, y2; row = [tile(s, 0, y1, self.S1, .92) if s else blank(0, y1, 1.6, .92) for s in ["She", "poured", None, "from", "the", "bottle", "into", "the", "cup"]]; x = -(sum(q[0].width for q in row) + .13 * 8) / 2
        for q in row: w = q[0].width; q.shift(RIGHT * (x + w / 2 - q[0].get_center()[0])); x += w + .13
        self.b1, self.b2, self.b3 = row.pop(2), blank(self.XL, y2, 2.35), blank(self.XR, y2, 2.35); the = tile("the", 0, y2, self.S2); the.shift(RIGHT * (self.XL - 1.32 - the[0].get_right()[0])); un = tile("until", 0, y2, self.S2); un.shift(RIGHT * (the[0].get_left()[0] - .15 - un[0].get_right()[0])); was = tile("was", (self.XL + self.XR) / 2, y2, self.S2); self.fixed = VGroup(*row, un, the, was); self.blanks = [self.b1, self.b2, self.b3]
    def fill(self, k, s, color=INK, edge="#59617A"): b = self.blanks[k][0].get_center(); return tile(s, b[0], b[1], self.S1 if k == 0 else self.S2, .92 if k == 0 else 1., 1.6 if k == 0 else 2.35, color, edge)
    def all(self): return [*self.fixed, *self.blanks]


# ------------------------------------------------------------------ the bottle and the cup
SHAPE = dict(cup=[(-.38, .30), (-.24, -.30), (.24, -.30), (.38, .30)], bottle=[(-.09, .60), (-.09, .24), (-.21, .06), (-.21, -.52), (.21, -.52), (.21, .06), (.09, .24), (.09, .60)])
def below(P, h):
    """The part of a polygon under the height h."""
    out = []
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        if y0 <= h: out.append((x0, y0))
        if (y0 <= h) != (y1 <= h): u = (h - y0) / (y1 - y0); out.append((x0 + u * (x1 - x0), h))
    return out


def vessel(g, kind, x, y, s, fill=0., turn_=0., known=1., t=0., a=1., rim=None, over=0., lw=.085):
    """2.13's outlines. fill 0 to 1; turn_ in degrees, clockwise; known 0: nobody knows yet what's inside. over: it runs down the sides. Returns a function from the vessel's own places to the screen."""
    c, q = np.cos(np.radians(turn_)), np.sin(np.radians(turn_)); at = lambda u, v: (x + s * (u * c + v * q), y + s * (v * c - u * q)); P = [at(*p) for p in SHAPE[kind]]; rim = C["ink"] if rim is None else rim; col = C["water"] * known + C["slate"] * (1 - known); lo, hi = min(p[1] for p in P), max(p[1] for p in P)
    if kind == "cup": g.line([at(.32 + .21 * np.sin(z), .03 + .17 * np.cos(z)) for z in np.linspace(.1, np.pi - .1, 18)], rim, lw, a)
    g.poly(P, C["panel"], a)
    if fill > .01:
        h = lo + (hi - lo) * (.03 + .94 * fill) + .012 * s * np.sin(t * 2.6 + x); W = below(P, h); g.poly(W, col, a, .5 * known); top = [p for p in W if abs(p[1] - h) < 1e-6]
        if len(top) > 1: g.line([top[0], top[-1]], C["warm"], lw * .5, a * (.4 + .5 * known), .5)
    g.line(P, rim, lw, a, .15, True)
    if over > .01:
        q_ = np.linspace(0, 2 * np.pi, 24); g.poly([at((.30 + .16 * over) * np.cos(z), -.35 + .055 * np.sin(z)) for z in q_], col, a * over, .5)
        for sg in (-1, 1): z = np.linspace(0, over, 12); g.line([at(sg * (.40 - .135 * u + .01 * np.sin(u * 9 + t * 5)), .31 - .62 * u) for u in z], col, max(lw * 1.2, .05), a, .7)
    return at


class Pour(Canvas):
    """tilt: the bottle comes over the cup. flow: the stream. bot, cup: how full they are. lost: what arrives in the cup disappears, so that it stays empty. known: the water has its colour. red: the cup's rim"""
    base = dict(tilt=0., flow=0., bot=.8, cup=0., lost=0., known=1., red=0., over=0.); CX, CY, S = 2.55, -2.12, 4.3
    def draw(self, g, v, t):
        k = ease(0, 1, v["tilt"]); at = vessel(g, "bottle", -3.3 + 2.9 * k, -1.35 + 1.62 * k, 3.6 - .45 * k, v["bot"], 97 * k, v["known"], t); rim = C["ink"] * (1 - v["red"]) + C["red"] * v["red"]; vessel(g, "cup", self.CX, self.CY, self.S, v["cup"], 0, v["known"], t, 1., rim, v["over"]); f = v["flow"]; floor_ = self.CY - .27 * self.S + .56 * self.S * v["cup"]
        if f > .01:
            x0, y0 = at(0, .62); u = np.linspace(0, 1, 24); x1 = self.CX - .45; xs = x0 + (x1 - x0) * np.sqrt(u) + .012 * np.sin(u * 14 - t * 16); ys = y0 + (floor_ - y0) * u; col = C["water"] * v["known"] + C["slate"] * (1 - v["known"]); m = max(2, int(24 * min(1, f)))
            for i in range(m - 1): fade = 1 - v["lost"] * float(ease(.62, 1., u[i])); g.line([(xs[i], ys[i]), (xs[i + 1], ys[i + 1])], col, .20 - .05 * u[i], fade, .7 * fade)
            p = (np.arange(9) / 9 + t * 1.3) % 1; g.dots(np.interp(p, u, xs), np.interp(p, u, ys), C["warm"], (1 - v["lost"] * ease(.55, .95, p)) * f, 3.4, .8)
            if v["cup"] > .02: g.line([(x1 + .5 * np.cos(z), floor_ + .06 * np.sin(z)) for z in np.linspace(0, 6.28, 16)], C["warm"], .03, .6 * f)


class Hundred(Canvas):
    """The hundred stories. up: how many have come, in any order. sort: they gather by their ending. g0, g1, g2: light of the full cups, the overflowing ones and the empty bottles."""
    base = dict(up=0., sort=0., g0=1., g1=1., g2=1.); X0, DX, Y0, DY, GAPS = -6.62, .625, 2.95, 1.17, (0., .42, .84)
    @classmethod
    def middle(q, i): n = [0, 7, 11, 20]; return q.X0 + q.GAPS[i] + q.DX * (n[i] + n[i + 1] - 1) / 2 + .02
    def draw(self, g, v, t):
        mix = np.random.default_rng(3).permutation(100); s = v["sort"]; e = ease(0, 1, s)
        for k in range(100):
            a = float(np.clip(v["up"] - mix[k], 0, 1))
            if a <= 0: continue
            i = 0 if k < 35 else 1 if k < 55 else 2; c, r = divmod(k, 5); x1, y1 = self.X0 + c * self.DX + self.GAPS[i], self.Y0 - r * self.DY; c, r = divmod(mix[k], 5); x0, y0 = self.X0 + .42 + c * self.DX, self.Y0 - r * self.DY; x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e; al = a * (.22 + .78 * v[f"g{i}"])
            if i < 2: vessel(g, "cup", x - .03, y - .1, .62, .98 if i == 0 else 1., 0, 1., t + k, al, None, i * 1., .028)
            else: vessel(g, "bottle", x, y - .05, .80, 0., 0, 1., t, al, None, 0., .028)


# ------------------------------------------------------------------ a hundred stories
PARTS = [CLASH["bars"][1][k] for k in ("full", "overflowing", "empty")]; assert PARTS[0] + PARTS[1] == CLASH["bars"][0]["cup"] and sum(PARTS) == 100
class Stories(Canvas):
    """up: how many threads have come (0 to 100). lit: their light. cup, bottle: 1 while the stories about it are alive, 0 once they have fallen. bars: the white bars. first: the bar of the first blank.
    clash: the red line from cup to empty that finds no thread. dice: how many rolled sentences are drawn. pick: light on the three tallest bars"""
    base = dict(up=100., lit=1., cup=1., bottle=1., bars=1., first=1., clash=0., dice=0., pick=0.); XA, XB, BW, TOP, LOW, GAP = -2.25, 2.25, .26, .95, -3.35, .34
    @classmethod
    def spans(q, cup=1., bottle=1.):
        """(top, bottom) of the three bundles."""
        w = np.array([PARTS[0] * cup, PARTS[1] * cup, PARTS[2] * bottle]); u = (q.TOP - q.LOW - q.GAP * min(cup, bottle)) / w.sum(); y = q.TOP; out = []
        for i in range(3): out.append((y, y - w[i] * u)); y -= w[i] * u + (q.GAP * min(cup, bottle) if i == 1 else 0)
        return out
    @classmethod
    def names(q, cup=1, bottle=1, of=False):
        """The words beside the bars, each with its number."""
        S = q.spans(cup, bottle); mid = lambda a: (a[0] + a[1]) / 2; tot = PARTS[0] * cup + PARTS[1] * cup + PARTS[2] * bottle; g = VGroup(); pc = lambda v: (f"{v} of {tot}" if v == PARTS[0] and tot != v else str(v)) if of else f"{100 * v / tot:.0f}%"
        def add(s, v, x, y, right=False): t = VGroup(label(s, 0, y, 38, INK), label(pc(v), 0, y, 38, SOFT)); t[1].shift(RIGHT * (t[0].get_right()[0] + .18 - t[1].get_left()[0])); t.shift(RIGHT * (x - (t.get_right() if right else t.get_left())[0])); g.add(t)
        if cup: add("cup", PARTS[0] + PARTS[1], q.XA - q.BW - .2, (S[0][0] + S[1][1]) / 2 - .1, True); add("full", PARTS[0], q.XB + q.BW + .2, mid(S[0]) - .1); add("overflowing", PARTS[1], q.XB + q.BW + .2, mid(S[1]) - .1)
        if bottle: add("bottle", PARTS[2], q.XA - q.BW - .2, mid(S[2]) - .1, True); add("empty", PARTS[2], q.XB + q.BW + .2, mid(S[2]) - .1)
        return g.set_z_index(6)
    def curve(self, ya, yb, up=1, m=26): s = np.linspace(0, 1, m); xs = self.XA + self.BW + (self.XB - self.XA - 2 * self.BW) * s; return xs, ya + (yb - ya) * ease(.1, .9, s) + .13 * np.sin(np.pi * s) * up
    def draw(self, g, v, t):
        S = self.spans(v["cup"], v["bottle"]); al = (v["cup"], v["cup"], v["bottle"]); k = 0
        for i in range(3):
            y0, y1 = S[i]
            for j in range(PARTS[i]):
                a = float(np.clip(v["up"] - k, 0, 1)); y = y0 + (y1 - y0) * (j + .5) / PARTS[i]; k += 1
                if a <= 0: continue
                f = 1 - al[i]
                if f > .97: continue
                fall = 5.5 * max(0., f - .25 * rnd(i, PARTS[i])[j]) ** 2; xs, ys = self.curve(y, y, 1 if i < 2 else -1); m = max(2, int(a * len(xs))); sh = .55 + .45 * np.sin(t * 2.4 + k * .9); col = C["warm"] * .8; w = min(.024, .55 * abs(y0 - y1) / PARTS[i]); g.line(list(zip(xs[:m], ys[:m] - fall)), col, w, v["lit"] * (.30 + .40 * sh) * (1 - f) ** .7, .22)
                if a < 1: g.disc(xs[m - 1], ys[m - 1], .05, C["ink"], 1, 1.)
                elif f < .02 and v["lit"] > .3 and k % 3 == 0: z = (t * .33 + k * .381) % 1; q = int(z * 25); g.dots([xs[q]], [ys[q]], C["ink"], v["lit"], 2.6, .7)
        b = v["bars"]
        if b > .01:
            br = lambda i: .93 + .04 * np.sin(t * 2 + i); p = v["pick"]
            for (y0, y1), x, i, fav in (((S[0][0], S[1][1]), self.XA, 0, 1), (S[2], self.XA, 2, 0), (S[0], self.XB, 0, 0), (S[1], self.XB, 1, 0), (S[2], self.XB, 2, 1)):
                h = (y0 - y1) * b
                if h > .02 and al[i] > .02: g.rect(x - self.BW, y0 - h + .025, x + self.BW, y0 - .025, C["ink"] * br(i) * (1 - p * (.45 if not fav else 0)), al[i], .28 + .5 * p * fav, .07)
            if v["first"] > .01: H = self.TOP - self.LOW; f = v["first"]; y = self.LOW + .04 * H; g.rect(-6.7, y + .05, -6.18, y + .05 + (.96 * H - .05) * b, C["water"] * br(4), f, .25 + .4 * p, .07); g.rect(-6.7, self.LOW, -6.18, y, C["ink"] * (.9 - .4 * p), f, .1, .03)
        c = v["clash"]; ya, yb = (S[0][0] + S[1][1]) / 2, (S[2][0] + S[2][1]) / 2; s = np.linspace(0, 1, 40)
        if c > .01:
            xa, xb = self.XA + self.BW + .05, self.XB - self.BW - .05; xs = xa + (xb - xa) * s; ys = ya + (yb - ya) * ease(0, 1, s); m = min(18, int(18 * c * 1.4)); jit = .02 * np.sin(t * 23)
            if m > 1: g.line(list(zip(xs[:m], ys[:m] + jit)), C["red"], .10, 1, 1.2); g.line(list(zip(xs[::-1][:m], ys[::-1][:m] - jit)), C["red"], .10, 1, 1.2)
        n = v["dice"]
        if n > .01:
            r = np.random.default_rng(32); L = r.random(24) < .55; Q = r.random(24); R = np.where(Q < .35, 0, np.where(Q < .55, 1, 2))
            for k in range(int(np.ceil(n))):
                f = float(np.clip(n - k, 0, 1)); ok = L[k] == (R[k] < 2); a0, a1 = (S[0][0], S[1][1]) if L[k] else S[2]; b0, b1 = S[R[k]]; u, w = rnd(k + 50, 2); y0, y1 = a0 + (a1 - a0) * (.1 + .8 * u), b0 + (b1 - b0) * (.1 + .8 * w); xs = self.XA + self.BW + (self.XB - self.XA - 2 * self.BW) * s; ys = y0 + (y1 - y0) * ease(0, 1, s); m = max(2, int(40 * min(1, f * 1.3))); old = max(.35, 1 - .10 * (n - k)); g.line(list(zip(xs[:m], ys[:m])), C["ink"] if ok else C["red"], .07, old, .9 * old)
def broken(n): r = np.random.default_rng(32); L = r.random(24) < .55; Q = r.random(24); return int(((L != (Q < .55))[:n]).sum())
def firstbar(): H = Stories.TOP - Stories.LOW; return VGroup(says("water", -6.03, .50, 32), says("96%", -4.74, .50, 32, SOFT), says("wine 4%", -6.03, Stories.LOW - .02, 30, SOFT)).set_z_index(6)


# ------------------------------------------------------------------ pages side by side, and bars
PAGE_L, PAGE_R = layout(-6.8, 3.6, 6.4, 6.75), layout(.45, 3.6, 6.4, 6.75); FULL = layout(-6.8, 3.65, 13.6, 6.6)
WIN = (96, 166); NEAR_L, NEAR_R = layout(-6.8, 3.5, 6.35, 6.5, 70), layout(.5, 3.5, 6.35, 6.5, 70, first=WIN[0]); _w = ROUND[WIN[0]:WIN[1]]; OWN = np.argsort(np.argsort(_w)) / 70 * 12          # the same places, spread over all twelve rounds
TINT = .26


class Duo(Canvas):
    """Typewriter at the left (n words), crossword at the right (r rounds). z 1: only the left page, large. right: light of the right page. blank: its open places are blanks, not random words.
    near 1: a part of both pages, large (the beginning at the left, the middle at the right); 0: all of them. own: the part at the right fills over all twelve rounds"""
    base = dict(z=0., n=0., r=0., right=1., left=1., blank=0., cur=1., near=0., own=0.)
    def draw(self, g, v, t):
        q = v["near"]
        if q > .01:
            far = 1 - q; mode = "blank" if v["blank"] > .5 else "junk"; R = OWN if v["own"] > .5 else _w; k = np.arange(70); d = np.clip(v["n"] - k, 0, 1); a = v["left"] * q; Z = lambda L, x, y: zoomed(L, 1 - .45 * far, x, y)
            page(g, Z(NEAR_L, -6.8, 3.5), t, d, np.where(d > 0, np.exp(-(v["n"] - k) / 2.2), 0) * a, "dark", a); cursor(g, Z(NEAR_L, -6.8, 3.5), v["n"], t, a * (v["n"] < 70)); page(g, Z(NEAR_R, .5, .2), t, settled(v["r"], R), glow(v["r"], R) * v["right"], mode, v["right"] * q, tint=TINT)
            if q > .99: return
            L = PAGE_L; k = np.arange(256); d = np.clip(v["n"] - k, 0, 1); a = v["left"] * far; page(g, L, t, d, np.where(d > 0, np.exp(-(v["n"] - k) / 2.2), 0) * a, "dark", a); page(g, PAGE_R, t, settled(v["r"]), glow(v["r"]) * v["right"] * far, mode, v["right"] * far, tint=TINT); return
        L = zoomed(PAGE_L, 1 + 1.1 * v["z"], -6.8, 3.6); k = np.arange(256); d = np.clip(v["n"] - k, 0, 1); a = v["left"]
        if a > .01: page(g, L, t, d, np.where(d > 0, np.exp(-(v["n"] - k) / 2.2), 0) * a, "dark", a); cursor(g, L, v["n"], t, a * v["cur"] * (v["n"] < 256))
        if v["right"] > .01: page(g, PAGE_R, t, settled(v["r"]), glow(v["r"]) * v["right"], "blank" if v["blank"] > .5 else "junk", v["right"], tint=TINT)


class Wide(Canvas):
    """One page as wide as the frame. r: rounds. blank: 0 random words, 1 blanks, dark 1: open places are dark. err: light on a few words that don't fit."""
    base = dict(r=0., blank=0., dark=0., err=0., dim=1.); ODD = [31, 77, 118, 160, 203, 236]
    def draw(self, g, v, t):
        d = settled(v["r"]); f = glow(v["r"]) * v["dim"]; bad = np.zeros(256); bad[self.ODD] = v["err"] * (.75 + .25 * np.sin(t * 5)); m = v["dim"]
        if v["dark"] > .5: page(g, FULL, t, d, f, "dark", m, bad, tint=TINT); return
        b = v["blank"]
        if b < .99: page(g, FULL, t, d, f, "junk", m * (1 - b), bad, tint=TINT)
        if b > .01: page(g, FULL, t, d, f, "blank", m * (b if b < .99 else 1), bad, tint=TINT)


class Score(Canvas):
    """Tall bars, up to three. h0, h1, h2: how far each has grown. gold: the last one is golden."""
    vals, XS, Y, U, BW = (88.3, 69.1), (-3.3, 3.3), -2.55, .053, 1.5; base = dict(h0=0., h1=0., h2=0., ghost=0., typed=0.); warm = (1,)
    def __init__(self, vals, xs, bw=1.5, start=0., **v): self.vals, self.XS, self.BW = vals, xs, bw; super().__init__(start, **v)
    def draw(self, g, v, t):
        g.line([(-6.8, self.Y - .05), (6.8, self.Y - .05)], C["edge"], .05)
        for i, (p, x) in enumerate(zip(self.vals, self.XS)):
            h = p * self.U * v[f"h{i}"]; col = C["gold"] if i == 2 else C["cross"] if i in self.warm else C["ink"]
            if h > .02: g.rect(x - self.BW, self.Y, x + self.BW, self.Y + h, col * (.93 + .03 * np.sin(t * 2 + i)), 1, .3, .09)
            for k in range(1, 10):
                if h > k * 10 * self.U: g.line([(x - self.BW + .05, self.Y + k * 10 * self.U), (x + self.BW - .05, self.Y + k * 10 * self.U)], C["dark"], .02, .22)
        for k in range(int(np.ceil(v["typed"]))):          # words one after another, where the third bar will stand
            r, c = k // 5, k % 5; w = 2 * self.BW / 5; X, Y = self.XS[2] - self.BW + c * w, self.Y + 4.3 - .52 * r; new = k == int(np.ceil(v["typed"])) - 1; g.rect(X + .04, Y - .20, X + w - .04, Y + .20, C["gold"] if new else C["ink"] * .85, min(1, v["typed"] - k), .8 if new else .15, .06)
        if v["ghost"] > .01: x = self.XS[2]; y0, y1 = self.Y + self.vals[1] * self.U - .5, self.Y + self.vals[0] * self.U + .3; u = .5 + .5 * np.sin(t * 1.7); h = 2.5 + u * 3.; g.rect(x - self.BW, self.Y, x + self.BW, self.Y + h, C["gold"], .12 * v["ghost"], .2, .09, C["gold"], .05, .8 * v["ghost"])
    def top(self, i, s, color=INK, size=66): return label(s, self.XS[i], self.Y + self.vals[i] * self.U + .28, size, color)
    def foot(self, i, s, size=38, color=INK): return label(s, self.XS[i], self.Y - .55, size, color)
def grown(m, i, **o): return m.to(f"h{i}", 1, rate_func=rate_functions.ease_out_cubic, **o)


class Race(Canvas):
    """go: seconds of the slowed-down race (a hundred times slower than the chip of the numbers). each: words that the crossword fills in one step; step: seconds a step takes. Both start together."""
    base = dict(go=0., near=0.); slow = 1.
    def __init__(self, n=60, each=1, step=1.66, extra=0, start=0., **v):
        self.nn, self.each, self.step = n, each, step; self.A, self.B = (PAGE_L, PAGE_R) if n == 256 else (layout(-6.8, 3.55, 6.3, 6.3, n), layout(.5, 3.55, 6.3, 6.3, n)); r = np.argsort(np.random.default_rng(9).random(n)) if n < 256 else np.argsort(RANK); self.when = np.empty(n); self.when[r] = np.arange(n) // each + 1; super().__init__(start, **v)
    def typed(self): return min(self.nn, int(self["go"] * RATE + 1e-6))
    def filled(self): return min(self.nn, int(self["go"] / self.step + 1e-6) * self.each)
    def draw(self, g, v, t):
        if v["near"] > .01:          # a part of both pages, large
            far = 1 - v["near"]; a = v["near"]; n = v["go"] * RATE; k = np.arange(70); d = (k < int(n + 1e-6)) * 1.; Z = lambda L, x, y: zoomed(L, 1 - .45 * far, x, y); f = np.where(d > 0, np.exp(-(n - k - 1) * .9), 0); page(g, Z(NEAR_L, -6.8, 3.5), t, d, f * a, "dark", a); cursor(g, Z(NEAR_L, -6.8, 3.5), n, t, a)
            q = v["go"] / self.step - self.when[WIN[0]:WIN[1]]; page(g, Z(NEAR_R, .5, .2), t, (q >= -1e-6) * 1., np.where(q >= 0, np.exp(-q * 1.6), 0), "junk", a, tint=TINT)
        w = 1 - v["near"]; k = np.arange(self.nn); n = v["go"] * RATE; d = (k < int(n + 1e-6)) * 1.; f = np.where(d > 0, np.exp(-(n - k - 1) * .9), 0); page(g, self.A, t, d, f * w, "dark", w); cursor(g, self.A, n, t, w); s = v["go"] / self.step; q = s - self.when; d = np.clip(q * self.step * 8 + 1, 0, 1) * (q >= -1e-6); page(g, self.B, t, d, np.where(q >= 0, np.exp(-q * self.step * 1.9), 0) * w, "blank" if self.nn < 256 else "junk", w, tint=TINT)
        for x0, x1, u, col in ((-6.8, -.6, n % 1, C["grey"]), (.5, 6.7, s % 1, C["cross"])):
            y = -3.27; g.rect(x0, y - .07, x1, y + .07, C["tile"], 1, 0, .05); g.rect(x0, y - .07, x0 + max(.02, (x1 - x0) * u), y + .07, col, .9, .5, .05)
RATE = CLASH["race slowed 100 times"]["typewriter, words a second"]; assert abs(RATE - 10 / FETCH) < .1


def taps(scene, line, items, end=None, d=-.1):
    """Each thing swells when its word is spoken, never longer than the time to the next word. items: (word, number, thing)"""
    at = [scene.t(line, w, n, d) for w, n, _ in items] + [end or 1e9]
    for i, (_, _, q) in enumerate(items):
        scene.until(at[i]); room = at[i + 1] - scene.renderer.time - .03
        if room > .12: scene.play(bump(q), run_time=min(.4, room))
