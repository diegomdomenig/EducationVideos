"""10.10, scene 4: a rule for the tables, worked out by hand, then sixty of them with and without it, and what it does to four different channels. Everything is computed by experiments/mixing.py."""
from kit import *

T = dict(a1=0.4, b1=18.1, b2=26.3, c1=35.8, c2=50.5, d1=58.5)
END = 74.9
MUSIC = [(0, .4), (18, .45), (36, .65), (45, .5), (58, .4), (73, .3)]
LIGHT = np.minimum(C["blue"] * 1.25 + .12, 1)


class Tanks(Canvas):
    """8 and 4 through a table of 3/4 and 1/4. go: the water crosses. line: no higher than the highest. Dark water comes from the first tank, light water from the second."""
    base = dict(fill=0., go=0., tab=0., cols=0., rows=0., line=0.)
    y0, k, w = -2.72, .70, 1.95; IN, OUT = (-5.95, -3.8), (3.8, 5.95); tx, ty, ts = 0., .75, 1.85
    def draw(self, g, v, t):
        y0, k = self.y0, self.k
        for i, (x, q) in enumerate(zip(self.IN, (8, 4))): left = q * (1 - v["go"]) * v["fill"]; tank(g, x, y0, self.w, 6.25, left * k, t, 1, i, C["mid"] if i == 0 else LIGHT); g.line([(x - self.w / 2, y0 + q * k), (x + self.w / 2, y0 + q * k)], C["foam"], .025, .5 * v["fill"], 0, False, (.1, .1))
        parts = (((6, 0), (1, 1)), ((2, 0), (3, 1)))
        for i, (x, ps) in enumerate(zip(self.OUT, parts)):
            h = 0.; tank(g, x, y0, self.w, 6.25, 0, t)
            for q, who in ps:
                d = q * k * v["go"]
                if d > .02: g.rect(x - self.w / 2 + .05, y0 + .04 + h, x + self.w / 2 - .05, y0 + h + d, C["mid"] if who == 0 else LIGHT, 1, .3, .01); g.line([(x - self.w / 2 + .06, y0 + h + d), (x + self.w / 2 - .06, y0 + h + d)], C["foam"], .035, .9, .4)
                h += d
        f = v["go"] * (1 - v["go"]) * 4
        if f > .02:
            for i in range(2):
                for j in range(2): p = smoothline([(self.IN[i], y0 - .1), (self.IN[i] + 1.6, -3.55), (self.OUT[j] - 1.6, -3.55 + .0 * j), (self.OUT[j], y0 - .1)], 30); water(g, p, .05 + .13 * (i == j), t, f, i * 2 + j, 2.5, .3, C["mid"] if i == 0 else LIGHT)
        a = v["tab"]
        for i in range(2):
            for j in range(2): x, y = self.tx + (i - 1) * self.ts, self.ty + (1 - j) * self.ts; g.rect(x + .07, y - self.ts + .07, x + self.ts - .07, y - .07, C["panel"], a, .1, .12, C["edge"], .03, a)
        for i in range(2): x = self.tx + (i - 1) * self.ts; g.rect(x, self.ty - self.ts, x + self.ts, self.ty + self.ts, C["ink"], 0, 0, .14, C["gold"], .07, v["cols"])
        for j in range(2): y = self.ty + (1 - j) * self.ts; g.rect(self.tx - self.ts, y - self.ts, self.tx + self.ts, y, C["ink"], 0, 0, .14, C["gold"], .07, v["rows"])
        if v["line"] > .01: y = y0 + 8 * k; [g.line([(x, y), (x + 4.25 * v["line"], y)], C["gold"], .06, 1, .6, False, (.22, .16)) for x in (-7.0, 2.75)]


class Pair(Canvas):
    """The same sixty tables without the rule (left) and with it (right). The width of a channel is the water in it."""
    base = dict(up=0.); level = property(lambda s: float(np.clip(s["up"], 0, 1)) * 60)
    def total(self, which): z = np.sum(MIX[which], 1) / 16; return float(np.interp(self.level, np.arange(61), z))
    def draw(self, g, v, t):
        n = max(self.level, .7); lv = np.linspace(0, n, 80); ys = -3.2 + lv / 60 * 5.7; X = np.array([-1.95, -.65, .65, 1.95]); gravel(g, .3)
        for side, which in ((-3.6, "free"), (3.6, "ruled")):
            z = np.array(MIX[which]); g.c.save(); g.c.rectangle(g.X(side - 3.3), g.Y(2.62), 6.6 * g.s, 5.94 * g.s); g.c.clip(); [slab(g, side - 3.3, side + 3.3, -3.2 + i * .95, .04, .8) for i in range(7)]
            for i in range(4):
                for lo in range(0, 60, 6):
                    if lo + 5 < n:
                        for j in range(4):
                            if i != j: y = -3.2 + (lo + 3) / 60 * 5.7; water(g, smoothline([(side + X[i], y - .28), (side + X[i] * .6 + X[j] * .4, y - .05), (side + X[j], y + .28)], 10), .035 * z[min(lo + 3, 60), i] / 4, t, .6, 3, 1, 0, None, None, 0)
            for i in range(4): h = np.array([np.interp(q, np.arange(61), z[:, i]) for q in lv]) * .036; water(g, np.column_stack([0 * ys + side + X[i], ys]), h, t, 1 if which == "ruled" else .93, i + (which == "free") * 5, 1.4)
            g.c.restore(); g.rect(side - 3.3, -3.32, side + 3.3, 2.62, C["ink"], 0, 0, .1, C["red"] if which == "free" and self.level > 25 else C["edge"], .05)


STIR = np.array(MIX["stir"]); WHO = (CUP, FISH, TREE, STAR)
def held(level, i): lo = int(level); w = STIR[lo][i] * (1 - level + lo) + STIR[min(lo + 1, 60)][i] * (level - lo); return np.tensordot(w, PICS[list(WHO)], 1)


class Stir(Canvas):
    """Four channels with a drawing each. Going up, the ruled tables stir them. rows: how many of the four levels are there. new: a fresh drawing enters a channel at the top."""
    base = dict(rows=1., new=0., glow=0.); LV = (0, 3, 8, 60); Y = (-2.95, -.98, .98, 2.95); X = (-3.7, -1.0, 1.7, 4.4)
    def draw(self, g, v, t):
        gravel(g, .35); s = 1.36
        for r in range(4):
            a = float(np.clip(v["rows"] - r, 0, 1))
            if a < .01: continue
            if r:
                A_ = np.linalg.lstsq(STIR[self.LV[r - 1]].T, STIR[self.LV[r]].T, rcond=None)[0].T if r < 3 else np.full((4, 4), .25)
                for i in range(4):
                    for j in range(4): water(g, smoothline([(self.X[i], self.Y[r - 1] + .6), (self.X[i] * .75 + self.X[j] * .25, self.Y[r - 1] + .85), (self.X[i] * .25 + self.X[j] * .75, self.Y[r] - .85), (self.X[j], self.Y[r] - .6)], 14), .02 + .17 * max(0, float(A_[j, i])), t, a, i * 4 + j, 1.6, .2)
            for i in range(4):
                z = held(self.LV[r], i)
                if r == 3 and i == 2: z = z * (1 - .5 * v["new"]) + PICS[BOAT] * .5 * v["new"]
                picture(g, z, self.X[i], self.Y[r], s, t, a, i + r * 4, C["gold"] if r == 3 and v["glow"] > .5 else None)
        if v["new"] > .01: q = v["new"]; water(g, smoothline([(7.4, 2.0), (6.0, 2.2), (5.3, 2.02), (2.3, 2.02)], 24), .14, t, q * (1 - v["glow"]), 5, 2); picture(g, PICS[BOAT], 6.1, 2.95, 1.36, t, q * (1 - v["glow"]))


class RuleScene(S):
    sid, T = "s04", T
    def construct(self):
        c = Tanks(); self.play(c.come(.25), run_time=.25); self.play(c.to("fill", 1), c.to("tab", 1), run_time=1.3); ys = lambda q: c.y0 + q * c.k
        self.on("a1", "eight", d=-.15); e = plate("8", c.IN[0], ys(8) - .95, 112); self.show(e, t=.2); self.on("a1", "four", d=-.15); f = plate("4", c.IN[1], ys(4) - .95, 112); self.show(f, t=.2)
        cell = lambda i, j, s: label(s, c.tx + (i - .5) * c.ts, c.ty + (.5 - j) * c.ts - .21, 74, INK)
        self.on("a1", "three", d=-.15); d1 = VGroup(cell(0, 0, "¾"), cell(1, 1, "¾")); self.show(d1, t=.2); self.on("a1", "quarter", d=-.15); d2 = VGroup(cell(1, 0, "¼"), cell(0, 1, "¼")); self.show(d2, t=.2)
        self.on("a1", "first", d=-.45); self.play(c.to("go", 1), run_time=1.0); self.on("a1", "six", d=-.1); p = [plate("6", c.OUT[0], ys(3), 92), plate("1", c.OUT[0], ys(6.5), 24 * 2)]; self.show(p[0], t=.2); self.on("a1", "one", 2, d=-.1); self.show(p[1], t=.2); self.on("a1", "seven", d=-.1); s7 = label("7", c.OUT[0], ys(7) + .2, 116, GOLD); self.show(s7, t=.2)
        self.on("a1", "two", 1, d=-.1); q = [plate("2", c.OUT[1], ys(1), 78), plate("3", c.OUT[1], ys(3.5), 88)]; self.show(q[0], t=.2); self.on("a1", "three", 1, d=-.1); self.show(q[1], t=.2); self.on("a1", "five", d=-.1); s5 = label("5", c.OUT[1], ys(5) + .2, 116, GOLD); self.show(s5, t=.2)
        self.on("b1", "twelve", d=-.1); t1 = label("8 + 4 = 12", -4.87, -3.6, 64, INK); self.show(t1, t=.2); self.on("b1", "twelve", 1, -.1); t2 = label("7 + 5 = 12", 4.87, -3.6, 64, INK); self.show(t2, t=.2); self.on("b1", "column", d=-.1); s1 = label("each column = 1", 0, -1.85, 48, GOLD); self.play(c.to("cols", 1), FadeIn(s1), run_time=.3)
        self.on("b2", "rows", d=-.15); self.play(FadeOut(s1), c.to("cols", 0), run_time=.2); self.remove(s1); s1 = label("each row = 1", 0, -1.85, 48, GOLD); self.play(c.to("rows", 1), FadeIn(s1), run_time=.3); self.on("b2", "below", d=-.1); s2 = label("nothing below 0", 0, -2.65, 48, GOLD); self.show(s2, t=.25); self.on("b2", "average", 1, d=-.1); self.off(s7, s5, t=.2); self.play(c.to("line", 1), c.to("rows", .3), run_time=1.1)
        self.until(T["c1"] - .3); r = Pair(up=.0); self.swap(r); self.show(tag("computed by our script; width = water"), t=.2); a = label("5% too much", -3.6, 3.05, 46, INK); self.on("c1", "random", d=-.3); self.play(r.to("up", .14, rate_func=linear), run_time=1.6); self.on("c1", "five", d=-.15); self.play(FadeIn(a), r.to("up", .22, rate_func=linear), run_time=1.0); self.on("c1", "corrected", d=-.1); b = label("with the rule", 3.6, 3.05, 46, INK); self.show(b, t=.2); self.on("c1", "left", d=-.2)
        nl, nr = ticker(lambda: r.total('free') + .05, [(i / 10, f"× {i / 10:.1f}") for i in range(10, 186)], lambda x: plate(x, -3.6, -2.35, 84)), plate("× 1.0", 3.6, -2.35, 84); self.show(nl, nr, t=.15); self.play(r.to("up", 1), run_time=self.left("c1", "floods", d=1.6))
        self.on("c2", "smoothly", d=-.1); n = plate("training: smooth", 3.6, .3, 44); self.show(n, t=.25); self.on("c2", "april", d=-.15); br = Braid(split=1.); self.swap(br); self.play(br.to("climb", 2.2, rate_func=linear), run_time=1.4); g = [plate("DeepSeek-V4", 0, .9, 84), plate("April 2026", 0, -.35, 48, SOFT)]; self.show(*g, t=.25); self.on("c2", "four", d=-.1); k = plate("4 channels", 0, -1.6, 60, GOLD); self.show(k, t=.25); self.play(br.to("climb", 3.2, rate_func=linear), run_time=max(.3, T["d1"] - .35 - self.renderer.time))
        self.until(T["d1"] - .3); m = Stir(); self.swap(m); L = lambda s, y, c=SOFT: says(s, -6.75, y - .12, 34, c); lb = [L("start", Stir.Y[0])]; self.show(lb[0], tag("computed by our script"), t=.2); self.on("d1", "way", d=-.3); lb += [L("floor 3", Stir.Y[1]), L("floor 8", Stir.Y[2]), L("floor 60", Stir.Y[3])]; self.play(m.to("rows", 2), FadeIn(lb[1]), run_time=.8); self.play(m.to("rows", 3), FadeIn(lb[2]), run_time=.9); self.on("d1", "top", d=-.4); self.play(m.to("rows", 4), FadeIn(lb[3]), run_time=.8); self.on("d1", "same", d=-.1); self.play(m.to("glow", 1), run_time=.3); self.on("d1", "new", d=-.4); self.play(m.to("glow", 0), run_time=.3); self.play(m.to("new", 1), run_time=1.0); self.on("d1", "whatever", d=-.1); self.play(m.to("new", 0), run_time=.5); self.on("d1", "stirred", d=-.1); self.play(m.to("glow", 1), run_time=.3); self.close(END, .35)
