"""Pieces shared by the scenes of 10.4, on top of 10.1's painters (part10.py) and the Canvas and Pen of 4.4.

    tok           a word on a tile: "ink" (settled), "pencil" (guessed), "blank", "out" (struck through in red)
    Hundred       a hundred tiles over three outlines. Scenes give it a list of poses, and "stage" moves the tiles from one to the next
    Bars          words on a strip, bars for the next word over each of them, and the chain that joins them
    Trip          the tower between door and chef: your river, your guesses, strangers
The bars in Bars are invented. The counts in Hundred are those of data/leftover.json.
"""
from part10 import *

LEFT_ = json.loads((DATA / "leftover.json").read_text()); BIG, SMALL = LEFT_["big"], LEFT_["small"]; NAMES = LEFT_["words"]
GREY = "#A7AEBD"; C |= dict(pencil=rgb("#6E7690"), pencilhi=rgb("#A7AEBD"), tile=rgb("#1B1F2B"))


# ------------------------------------------------------------------ words on tiles
def tok(s, x, y, kind="ink", size=36, h=.82, w=None):
    t = label(s, x, y - size * .0040, size, {"ink": INK, "pencil": GREY, "blank": GREY, "out": GREY}[kind]) if s else VGroup(); w = w or max(h * .72, t.width + size * .0125)
    p = RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=INK, stroke_width=2.6 if kind == "ink" else 0, fill_color="#232838" if kind == "ink" else "#161923", fill_opacity=1).move_to([x, y, 0]); g = VGroup(p, t)
    if kind != "ink": g.add(DashedVMobject(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color="#8B93A6", stroke_width=2.4).move_to([x, y, 0]), num_dashes=max(14, int((w + h) * 9)), dashed_ratio=.6))
    if kind == "out": g.add(strike(x, y, w * .9))
    return g.set_z_index(5)


def bump(q, s=1.12, **o):
    """A tile swells for a moment and stays readable (Indicate would paint over its word)."""
    return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)


def strike(x, y, w): return Line(A(x - w / 2, y - .10), A(x + w / 2, y + .10), color=WRONG, stroke_width=7).set_z_index(7)


# ------------------------------------------------------------------ a hundred tiles over three outlines
CX, TS, TH, FLOOR = (-4.1, .2, 4.5), .415, .52, -2.62


def slot(col, k):
    """Place number k in a stack, ten to a row."""
    return np.array([CX[col] + (k % 10 - 4.5) * TS, FLOOR + (k // 10 + .5) * TH])


def stacks_of(counts): return np.array([slot(c, k) for c in range(3) for k in range(counts[c])])


def cloud(n, y0=1.72, per=20):
    k = np.arange(n); r = np.random.default_rng(2); rows = int(np.ceil(n / per)); return np.stack([-6.35 + (k % per + .5) * 12.7 / per + r.uniform(-.02, .02, n), y0 + (k // per) * .82 + r.uniform(-.04, .04, n)], 1)


PENCIL_, INK_, OUT_, BLANK_, EXTRA_ = range(5)
class Hundred(Canvas):
    """poses: (places, kinds, way). way tells how the tiles come to this pose: "line", "coin" (they turn where they are), "pour" (an arc, in a stream), "fall".
    stage 2.4 is 40% of the way from pose 2 to pose 3. outline: light of the big model's bars. gap: glow of what is missing. gold: the outlines flash. over: light on what sticks out. tease: a few tiles turn over and back. sweep: a light runs across, 0 to 1."""
    base = dict(stage=0., outline=1., gap=0., gold=0., over=0., show=1., tease=0., sweep=0.); poses, goal = [], BIG
    def __init__(self, poses, goal=BIG, need=None, start=0., **v): self.poses, self.goal, self.need = poses, goal, need or (0, 0, 0); super().__init__(start, **v)
    def draw(self, g, v, t):
        s = float(np.clip(v["stage"], 0, len(self.poses) - 1)); i = min(int(s), len(self.poses) - 2) if len(self.poses) > 1 else 0; u = s - i; P0, K0, _ = self.poses[i]; P1, K1, way = self.poses[min(i + 1, len(self.poses) - 1)]
        moving = (np.abs(P1 - P0).sum(1) > .01) | (K0 != K1); n = len(P0); rank = np.zeros(n)
        if moving.any(): q = np.flatnonzero(moving); by = {"pour": -P0[q, 1] * 100 - P0[q, 0], "coin": np.random.default_rng(6).random(len(q)), "fall": P1[q, 1] * 10 + np.random.default_rng(6).random(len(q))}.get(way, P0[q, 0]); rank[q[np.argsort(by, kind="stable")]] = np.arange(len(q)) / max(len(q) - 1, 1)
        wide = {"pour": .42, "coin": .22, "fall": .3}.get(way, .6); f = np.where(moving, np.clip((u - rank * (1 - wide)) / wide, 0, 1), u); e = f * f * (3 - 2 * f); P = P0 + (P1 - P0) * e[:, None]; spin = np.zeros(n)
        if way == "pour": f = f * moving; x = P0[:, 0] + (P1[:, 0] - P0[:, 0]) * ease(.12, .88, f); p, hi = .42, np.maximum(3.25, P0[:, 1]); y = np.where(f < p, hi - (hi - P0[:, 1]) * (1 - f / p) ** 2, hi - (hi - P1[:, 1]) * ((f - p) / (1 - p)) ** 2); P = np.where(moving[:, None], np.stack([x, y], 1), P0); spin = f * 2 * np.pi * moving
        elif way == "fall": P[:, 1] = P0[:, 1] + (P1[:, 1] - P0[:, 1]) * f ** 2; P[:, 0] = P0[:, 0] + (P1[:, 0] - P0[:, 0]) * ease(0, .8, f)
        for c in range(3):         # the outlines and what is missing in them
            x0, x1, top = CX[c] - 5 * TS - .05, CX[c] + 5 * TS + .05, FLOOR + self.goal[c] / 10 * TH
            g.line([(x0 - .05, FLOOR - .06), (x1 + .05, FLOOR - .06)], C["edge"], .05, 1)
            if v["gap"] > .01 and self.need[c]: y0 = top - self.need[c] / 10 * TH; g.rect(x0 + .03, y0, x1 - .03, top, C["gold"], v["gap"] * (.20 + .07 * np.sin(t * 4)), .5, .05)
        half0, hv0, kinds = TS * .43, TH * .43, np.where(f < .5, K0, K1); big = (K0 == BLANK_) * (1 - e) + (K1 == BLANK_) * e if len(self.poses) > 1 else (K0 == BLANK_) * 1.; tz = np.full(n, 9); up = np.flatnonzero(P0[:, 1] > FLOOR + 2.6 * TH); up = np.random.default_rng(11).permutation(up)[:9]; tz[up] = np.arange(len(up)); xs = -8 + 16 * v["sweep"]
        for k in np.argsort(moving * 1.):
            x, y = P[k]; kind = int(kinds[k]); half, hv = half0 * (1 + .55 * big[k]), hv0 * (1 + .55 * big[k]); hw = half; a = v["show"]; glow = np.exp(-((x + .4 * y - xs) / .9) ** 2) * (0 < v["sweep"] < 1)
            if tz[k] < 9 and 0 < v["tease"] < 1: z = float(np.clip(v["tease"] * 2.6 - tz[k] * .2, 0, 1)); hw = half * max(.1, abs(np.cos(2 * np.pi * z))); kind = INK_ if .25 < z < .75 else kind
            if way == "coin" and moving[k] and 0 < f[k] < 1 and K0[k] == PENCIL_: q = np.cos(f[k] * 3 * np.pi); g.disc(x, y, half * 1.25, C["dark"], a); r = half * 1.25; g.poly([(x + r * np.cos(z), y + max(abs(q), .08) * r * np.sin(z)) for z in np.linspace(0, 6.28, 18)], C["coin"] * (1. if q > 0 else .72), a, .8); continue
            if spin[k]: hw = half * max(.12, abs(np.cos(spin[k])))
            sh = .93 + .07 * np.sin(t * 2.2 + k * 1.7); top = P0[k, 1] > FLOOR + self.goal[self.col(P0[k, 0])] / 10 * TH
            if kind == PENCIL_: col = C["pencil"] * sh; b = v["over"] * top * (.5 + .5 * np.sin(t * 5)); g.rect(x - hw, y - hv, x + hw, y + hv, col + (C["pencilhi"] - col) * b, a, .05 + .5 * b, .05)
            elif kind == INK_: g.rect(x - hw, y - hv, x + hw, y + hv, C["ink"] * (.93 * sh), a, .14 + .5 * v["gold"] + 1.3 * glow, .05)
            elif kind == OUT_: g.rect(x - hw, y - hv, x + hw, y + hv, C["pencil"] * .62, a, .05, .05); g.line([(x - hw, y - hv * .8), (x + hw, y + hv * .8)], C["red"], .06, a, .5)
            elif kind == EXTRA_: g.rect(x - hw, y - hv, x + hw, y + hv, C["red"] * (.85 + .15 * np.sin(t * 5)), a, .5, .05)
            else: wob = .05 * np.sin(t * 1.7 + k); g.rect(x - hw, y - hv + wob, x + hw, y + hv + wob, C["panel"], a, .05, .05, C["pencilhi"], .03, .9 * a)
        o = v["outline"]
        for c in range(3):
            x0, x1, y1 = CX[c] - 5 * TS - .05, CX[c] + 5 * TS + .05, FLOOR + self.goal[c] / 10 * TH * min(1, o); col = C["ink"] + (C["gold"] - C["ink"]) * v["gold"]
            if o > .01: g.line([(x0, FLOOR - .03), (x0, y1), (x1, y1), (x1, FLOOR - .03)], col, .075 + .03 * v["gold"], min(1, o * 2), .45 + .8 * v["gold"])
    @staticmethod
    def col(x): return int(np.argmin([abs(x - c) for c in CX]))


def feet(counts=None, gold=(), y=-3.3, size=38):
    """The three words under the stacks, each with its number."""
    g = VGroup()
    for c, s in enumerate(NAMES):
        if counts is None: g.add(VGroup(label(s, CX[c], y, size, INK), VGroup()))
        else: g.add(VGroup(label(s, CX[c] - .62, y, size, INK), label(str(counts[c]), CX[c] + 1.0, y, size + 6, GOLD if c in gold else INK)))
    return g


# ------------------------------------------------------------------ a strip, its bars and the chain
def some_bars(k, n=6, hit=None, peak=None):
    r = np.random.default_rng(40 + k); p = r.dirichlet(np.ones(n) * .9); p = np.sort(p)[::-1]; q = r.permutation(n)
    if hit is not None: j = int(np.flatnonzero(q == 0)[0]); q[[j, hit]] = q[[hit, j]]
    p = p[q]; return p / p.max() * (.93 if peak is None else peak)


class Bars(Canvas):
    """n places at xs. up: how many sets of bars have come. all_: light of every bar but the chosen one. dark_i: set i goes out. chain_i: the link from set i to the next word."""
    def __init__(self, xs, y0=-1.0, h=4.0, w=2.0, n=6, hits=None, picks=None, start=0., **v):
        self.xs, self.y0, self.hh, self.w, self.n = xs, y0, h, w, n; m = len(xs); self.hits = hits or [1, 3, 2, 4, 1][:m]; self.picks = picks or self.hits; self.sets = [some_bars(k, n, self.hits[k]) for k in range(m)]
        self.base = dict(up=0., all_=1., ball=0., fav=-1.) | {f"dark{i}": 0. for i in range(m)} | {f"chain{i}": 0. for i in range(m)} | {f"bad{i}": 0. for i in range(m)}; super().__init__(start, **v)
    def bx(self, i, j): return self.xs[i] + ((j + .5) / self.n - .5) * self.w
    def draw(self, g, v, t):
        for i, x in enumerate(self.xs):
            f = float(np.clip(v["up"] - i, 0, 1)); a = 1 - .93 * v[f"dark{i}"]
            if f <= 0: continue
            g.line([(x - self.w / 2 - .05, self.y0 - .05), (x + self.w / 2 + .05, self.y0 - .05)], C["edge"], .04, a)
            for j, p in enumerate(self.sets[i]):
                me = j == self.picks[i]; al = a * (1 if me else .18 + .62 * v["all_"]); b = self.w / self.n * .41; X = self.bx(i, j); h = max(.03, self.hh * p * f * (1 + .012 * np.sin(t * 2 + i + j))); g.rect(X - b, self.y0, X + b, self.y0 + h, C["ink"] * (.95 if me else .62), al, (.45 if me else .1) * a, .04)
            c = v[f"chain{i}"]
            if c > .01 and i + 1 < len(self.xs):
                X = self.bx(i, self.picks[i]); q = np.linspace(0, 1, 24) * c; xx = X + (self.xs[i + 1] - X) * q * q * (3 - 2 * q); yy = self.y0 - .12 - .55 * q; col = C["red"] if v[f"bad{i}"] > .5 else C["pale"]; g.line(list(zip(xx, yy)), col, .06, .9 * a, .5); z = (t * .6 + i * .3) % 1; k = int(z * 23)
                if c > .98: g.disc(xx[k], yy[k], .07, C["ink"], a * np.sin(np.pi * z), 1.)
        if v["fav"] > -.99:        # a gold ball that hops from one favourite to the next. -1: not there yet, falls in; 0, 1, 2 ...: on the favourite of that place
            u = v["fav"]; i = int(np.clip(np.floor(u), 0, len(self.xs) - 1)); j = min(i + 1, len(self.xs) - 1); z = float(np.clip(u - i, 0, 1)) if u >= 0 else 0.; Xa, Xb = (self.bx(q, self.hits[q]) for q in (i, j)); ya, yb = (self.y0 + self.hh * self.sets[q][self.hits[q]] + .2 for q in (i, j)); fall = max(0., -u); g.disc(Xa + (Xb - Xa) * z, ya + (yb - ya) * z + .55 * np.sin(np.pi * z) + 1.6 * fall ** 2, .17, C["gold"], 1 - fall, 1.4)
        if v["ball"] > .01:
            m = len(self.xs); u = (t * .9) % m; i = int(u); z = u - i; r = np.random.default_rng(int(t * .9)); j = int(r.integers(0, self.n)); X = self.bx(i, j) + (1 - ease(0, .6, z)) * (-.9); y = self.y0 + self.hh * self.sets[i][j] + .16 + 1.3 * abs(np.cos(z * np.pi * 1.5)) * (1 - z) ** 1.2; g.disc(X, y, .15, C["gold"], v["ball"], 1.4)


# ------------------------------------------------------------------ a trip with your guesses and with strangers
class Trip(Canvas):
    """Your river is the bright one. guess: how many of your four guesses climb beside it. others: strangers on board, 0 to 290. ghost: dashed empty places. grey: your guesses fade to pencil."""
    base = dict(guess=0., others=0., ghost=0., grey=0., pace=.30, cols=1., notes=0.); X, W, Y0, Y1, BOX, FL = 5.75, 1.6, -2.7, 3.35, (-4.3, -2.35, 4.3, 2.85), 6
    MINE = np.array([-1.7, -.85, 0., .85, 1.7])
    def draw(self, g, v, t):
        q = 1 + v["guess"] + v["others"]; u = (t * v["pace"]) % 1.2; h = float(climb(min(u, 1), self.FL)); fl = np.arange(self.FL); at = min(u, 1) * self.FL; f = np.exp(-((at - fl - .55) / .28) ** 2) * (u < 1.05); r = np.random.default_rng(3); show = int(min(34, round(v["others"] / 290 * 34 if v["others"] > 6 else v["others"])))
        pos = r.permutation(np.r_[np.linspace(-4.05, -2.2, 17), np.linspace(2.2, 4.05, 17)])[:show] if v["others"] > 6 else np.array([-3.3, 3.2, -2.5, 2.4, -3.9, 3.8])[:show]
        tower(g, self.BOX, t, self.FL, 1., pos, h, 0., 0, .4, np.clip(f, 0, 1), .16 if show < 8 else .06); y0, top = self.BOX[1] - .35, self.BOX[3] + .25; hi = y0 + (top - y0) * h; river(g, self.MINE[0], y0, hi, .30, t, 1., 9)
        for k in range(4):
            a = float(np.clip(v["guess"] - k, 0, 1)); x = self.MINE[k + 1]; gr = v["grey"]
            if v["ghost"] > .01 and a < .5: g.line([(x - .15, y0), (x - .15, top - .1)], C["foam"], .03, .8 * v["ghost"], .2, dash=[.16, .14]); g.line([(x + .15, y0), (x + .15, top - .1)], C["foam"], .03, .8 * v["ghost"], .2, dash=[.16, .14])
            river(g, x, y0, hi, .30, t, a * (1 - .55 * gr), k)
            if gr > .01 and a > .5: g.line([(x - .22, y0), (x - .22, hi)], C["pencilhi"], .035, gr, .1, dash=[.12, .1]); g.line([(x + .22, y0), (x + .22, hi)], C["pencilhi"], .035, gr, .1, dash=[.12, .1])
        k = v["cols"]; c = min(1., q * CHOP / FETCH)
        if k > .01:
            column(g, -self.X, self.Y0, self.Y1, self.W, [(1., C["grey"], .35)], t, k); column(g, self.X, self.Y0, self.Y1, self.W, [(c, C["hot"], .85)], t, k); g.dots([self.X], [self.Y0 + .12], C["gold"], k * (c < .03) * (.75 + .25 * np.sin(t * 6)), 9, 1.5)
            z = (np.arange(8) / 8 + t * 1.1) % 1; y = self.BOX[1] + (int(np.clip(at, 0, 5)) + .75) * (self.BOX[3] - self.BOX[1]) / 6; g.dots(-self.X + self.W / 2 + (self.X - self.W / 2 - 4.3) * z, y + .12 * np.sin(np.arange(8) * 2.4), C["pale"], k, 3., .8)


def named(e, y=-3.25): return VGroup(label("the door", -e.X, y, 32, "#C9CEDA"), label("the chef", e.X, y, 32, WARM))


# ------------------------------------------------------------------ the thirty-seven tokens of Leviathan et al., Figure 1
RUNS = [(["japan", "'", "s", "benchmark"], "bond", "n"), (["ik", "ke", "i", "22"], ",", "5"), (["index", "rose", "22"], ".", "6"), ([".", "69"], ",", "points"), ([",", "or"], "0", "1"),
        ([".", "5", "percent", ",", "to", "10", ",", "98"], "5", "9"), ([".", "79"], ".", "in"), ([], "tokyo", "late"), (["morning", "trading", ".", "stop"], None, None)]
WORDS = [(w, r, "guess", None) if k < len(g) else (w, r, "own", bad) for r, (g, bad, own) in enumerate(RUNS) for k, w in enumerate(g + ([own] if own else []))]
assert len(WORDS) == 37 and sum(k == "guess" for *_, k, _ in WORDS) == 29
BREAK = {10, 20, 29}


def sheet_of(kind, size=37):
    """The whole text as tiles, on four lines. kind(entry) -> how the tile looks."""
    rows, g = [[]], []
    for i, e in enumerate(WORDS):
        if i in BREAK: rows.append([])
        rows[-1].append((i, e))
    for r, row in enumerate(rows):
        ts = [tok(e[0], 0, 2.5 - 1.38 * r, kind(e), size, .80) for _, e in row]; total = sum(t[0].width for t in ts) + .12 * (len(ts) - 1); x = -total / 2
        for t in ts: w = t[0].width; t.shift(RIGHT * (x + w / 2 - t[0].get_center()[0])); x += w + .12; g.append(t)
    return g


class Behind(Canvas):
    """The tower behind the text. run: how far the current run has come through the floors; only its fraction counts."""
    def animate_run(self, n): return self.to("run", n)
    base = dict(run=1., mid=.34, done=0., beads=1.)
    def draw(self, g, v, t):
        u = v["run"] % 1; f = .85 * np.exp(-((u * 6 - np.arange(6) - .5) / .7) ** 2) * (0 < u < 1); tower(g, (-6.95, -2.75, 6.95, 3.55), t, 6, v["mid"], flash=np.clip(f, 0, 1))
        for k in range(9): on = float(np.clip(v["done"] - k, 0, 1)); x = -1.9 + k * .56; g.disc(x, -3.33, .17, C["idle"] * 1.5, v["beads"]); g.disc(x, -3.33, .17 + .03 * np.sin(t * 3 + k), C["gold"], on * v["beads"], .9)
