"""10.4, scene 4: the wrong repair, what is missing, and the forty that fill it exactly. Counts: experiments/leftover.py."""
from kit import *

T = dict(a1=0.4, b1=16.2, b2=25.8, c1=33.8, d1=45.6, d2=49.7, e1=64.6, e2=72.3, f1=79.2)
END = 92.6
MUSIC = [(0.0, 0.4), (12.3, 0.3), (17.5, 0.5), (35.0, 0.4), (49.4, 0.5), (61.7, 0.1), (63.8, 0.9), (70.0, 0.8), (74.1, 0.5), (92.6, 0.4)]


def kinds(*parts): return np.concatenate([np.full(n, k) for n, k in parts])


KEPT = stacks_of([40, 10, 10]); CLOUD = cloud(40)
settled = lambda k: kinds((60, INK_), (40, k))
WRONGLY = np.array([slot(0, 40 + k) for k in range(16)] + [slot(1, 10 + k) for k in range(16)] + [slot(2, 10 + k) for k in range(8)])
ON_TOP = np.array([slot(0, 40 + k) for k in range(40)])
order_ = np.lexsort((-ON_TOP[:, 0], -ON_TOP[:, 1])); FILL = np.empty((40, 2)); dest = [slot(1, 10 + k) for k in range(30)] + [slot(2, 10 + k) for k in range(10)]; mix = [0, 1, 2, 30] * 10
i, j = iter(range(30)), iter(range(30, 40))
for n, q in enumerate(order_): FILL[q] = dest[next(j) if n % 4 == 3 else next(i)]
both = lambda P: np.concatenate([KEPT, P])


class Sums(Canvas):
    """Two sets of bars. one 0: side by side; one 1: each set piled into a single column of a hundred."""
    base = dict(one=0., up=0.)
    def draw(self, g, v, t):
        S = .0485; y0 = -2.55
        for x0, vals, col, s in ((-6.3, SMALL, C["pencilhi"], 0), (.9, BIG, C["ink"], 1)):
            base = 0.
            for k, q in enumerate(vals):
                f = v["one"]; e = ease(0, 1, f); x = (x0 + k * 1.85) * (1 - e) + (x0 + 1.0) * e; w = 1.6 + 1.8 * e; y = y0 + base * S * e + np.sin(np.pi * e) * .5 * k * .5; h = q * S * v["up"]
                g.rect(x, y + .02, x + w, y + h - .03, col * (.95 - .13 * k), 1, .2 + .05 * np.sin(t * 2 + k + s), .06); base += q
        if v["one"] > .98: y = y0 + 100 * S; g.line([(-6.6, y), (6.6, y)], C["gold"], .06, .6 + .4 * np.sin(t * 4) ** 2, 1.)


def plays(seed):
    """The three shares after more and more plays, up to a million, drawn with the rule's own chances."""
    r = np.random.default_rng(seed); ns = np.r_[np.arange(20, 90), np.unique(np.round(np.logspace(np.log10(90), 6, 110)).astype(int))]; c, out, last = np.zeros(3), [], 0
    p, q, left = np.array(BIG) / 100, np.array(SMALL) / 100, np.array(LEFT_["gap"]) / sum(LEFT_["gap"]); keep = np.minimum(p, q); rest = (1 - keep.sum()) * left; cells = np.r_[keep, rest]
    for n in ns: z = r.multinomial(n - last, cells / cells.sum()); c = c + z[:3] + z[3:]; last = n; out.append(100 * c / n)
    return ns, np.array(out)
NS, SHARES = plays(1); assert [round(x, 1) for x in SHARES[-1]] == [40., 40., 20.] and SHARES.max() < 56 and SHARES[:, 2].min() > 11


class Million(Canvas):
    """The shares from real plays. at: 0 to 1 along the plays. one: a single place, a coin and a ball."""
    base = dict(at=0.)
    def now_(self): return SHARES[int(round(self["at"] * (len(NS) - 1)))]
    def n(self): return NS[int(round(self["at"] * (len(NS) - 1)))]
    def draw(self, g, v, t):
        S = .1; y0 = -2.5
        for c, q in enumerate(self.now_()):
            x = CX[c]; g.rect(x - 1.7, y0, x + 1.7, y0 + q * S, C["ink"] * .92, 1, .25, .05); y = y0 + BIG[c] * S; g.line([(x - 2.0, y), (x + 2.0, y)], C["gold"], .06, 1, .7)
            if 0 < v["at"] < 1: r = np.random.default_rng(int(t * 30) + c); m = 16; g.dots(x + r.uniform(-1.6, 1.6, m), y0 + q * S + r.random(m) * (3.6 - y0 - q * S), C["pale"], .8, 3., .6)


class Once(Canvas):
    """One place. A coin flips, and then a ball drops on what is missing: three parts and one."""
    base = dict(coin=0., ball=0.)
    def draw(self, g, v, t):
        a = v["coin"]; q = np.cos(a * 5 * np.pi); r = 1.75; x, y = -3.7, .6 + 1.0 * np.sin(np.pi * min(1, a)); g.poly([(x + r * np.cos(z), y + max(.07, abs(q)) * r * np.sin(z)) for z in np.linspace(0, 6.28, 40)], C["coin"] * (1 if q > 0 else .75), 1, .6); g.line([(x + .8 * r * np.cos(z), y + max(.05, abs(q)) * .8 * r * np.sin(z)) for z in np.linspace(0, 6.28, 40)], C["coinlo"], .04, 1)
        x0, x1, y0 = -.2, 6.7, -.7; m = x0 + (x1 - x0) * .75; g.rect(x0, y0, m - .04, y0 + 1.5, C["ink"] * .92, 1, .25, .05); g.rect(m + .04, y0, x1, y0 + 1.5, C["ink"] * .75, 1, .2, .05); f = v["ball"]; g.disc(2.0 + .8 * f, y0 + 1.72 + 2.2 * (abs(np.cos(f * np.pi * 1.5)) * (1 - f)), .24, C["gold"], 1, 1.3)


class GapsScene(Sc):
    sid, T = "s04", T
    def construct(self):
        poses = [(both(ON_TOP), settled(OUT_), "line"), (both(CLOUD), settled(BLANK_), "line"), (both(WRONGLY), settled(INK_), "fall"), (both(WRONGLY), kinds((60, INK_), (16, EXTRA_), (24, INK_)), "line"), (both(CLOUD), settled(BLANK_), "line"), (both(ON_TOP), settled(OUT_), "line"), (both(FILL), settled(INK_), "pour")]
        m = Hundred(poses, need=(0, 30, 10)); n = feet([40, 10, 10]); il = tag(); self.play(m.come(.3), FadeIn(n), FadeIn(il), run_time=.35); self.on("a1", "40", d=-.2); self.play(m.to("stage", 1), run_time=1.3); fc = label("40 empty places", 0, 3.3, 50, GREY); self.play(FadeIn(fc), run_time=.3)
        self.on("a1", "40", 1, -.2); d = VGroup(*[label(s, CX[c], .55, 52, GOLD) for c, s in enumerate(("40", "40", "20"))]); [self.play(FadeIn(x, shift=UP * .15), run_time=.3) for x in d]
        self.until(T["a1"] + 11.6); self.play(FadeOut(d), FadeOut(fc), FadeOut(n), run_time=.3); self.play(m.to("stage", 2), run_time=2.6, rate_func=linear); n = feet(None); a = VGroup(*[label(s, CX[c], 1.45, 46, INK) for c, s in enumerate(("+ 16", "+ 16", "+ 8"))]); self.play(FadeIn(a), FadeIn(n), run_time=.4)
        self.on("b1", "full", d=0); self.play(Indicate(a[0], 1.3, GOLD), run_time=.7); self.on("b1", "56", d=-.15); n2 = feet([56, 26, 18], gold=(0,)); self.play(FadeOut(n), run_time=.2); self.play(FadeIn(n2), run_time=.25); self.play(Indicate(n2[0][1], 1.5, GOLD), run_time=.8); self.on("b1", "wanted", d=-.1); w = plate("wanted: 40", CX[0], 2.35, 38, INK, GOLD); self.play(FadeIn(w), FadeOut(a[0]), run_time=.35)
        self.until(T["b2"]); self.play(m.to("stage", 3), run_time=.8); self.on("b2", "share", d=-.2); self.play(Indicate(n2[0][0], 1.25, INK), run_time=.8); self.on("b2", "exactly", d=-.2); k = plate("40 kept, 16 too many", CX[0] + .1, 1.35, 32, WRONG); self.play(FadeIn(k), run_time=.3)
        # ---- what is missing
        self.until(T["c1"] - .45); self.play(FadeOut(VGroup(n2, w, k, a[1:])), run_time=.25); self.play(m.to("stage", 4), run_time=1.); n = feet([40, 10, 10]); self.play(FadeIn(n), run_time=.3); self.on("c1", "missing", d=-.2); self.play(m.to("gap", 1), run_time=.5)
        self.on("c1", "all", d=-.2); z = [label(s, CX[c], y, 44, GOLD if c else INK) for c, s, y in ((0, "0", -.3), (1, "30", -.3), (2, "10", -1.33))]; self.play(FadeIn(z[0]), run_time=.3); self.on("c1", "30", d=-.2); self.play(FadeIn(z[1]), run_time=.3); self.on("c1", "10", 1, -.2); self.play(FadeIn(z[2]), run_time=.3)
        self.until(T["d1"]); e = label("30 + 10 = 40", 0, .62, 54, GOLD); self.play(FadeIn(e, scale=.9), run_time=.4); self.on("d1", "exactly", d=0); self.play(Indicate(e, 1.12, GOLD), run_time=.8)
        # ---- why it has to fit
        self.until(T["d2"] - .15); self.swap(t=.25); s = Sums(); L = VGroup(label("the small model", -3.6, -3.2, 34, GREY), label("the big model", 3.6, -3.2, 34, INK)); self.play(s.come(.25), s.to("up", 1), FadeIn(L), run_time=.6); self.on("d2", "bars", d=-.3); self.play(s.to("one", 1), run_time=.9); h = VGroup(label("100", -3.6, 2.72, 48, GOLD), label("100", 3.6, 2.72, 48, GOLD)); self.play(FadeIn(h), run_time=.3); self.on("d2", "extra", d=-.45); self.play(FadeOut(h), s.to("one", 0), run_time=.7); X = VGroup(label("40 too many", -5.0, 1.75, 32, GOLD), label("30 + 10 too few", -.95 - 1.0, -1.65, 32, GOLD)); self.play(FadeIn(X[0]), run_time=.3); self.on("d2", "takes", d=-.1); self.play(FadeIn(X[1]), run_time=.3)
        # ---- the shot to remember
        self.until(T["d2"] + 7.5); bye(self); m = Hundred(poses, need=(0, 30, 10), stage=5., gap=1.); n = feet(None); self.play(m.come(.3), FadeIn(n), run_time=.35); self.play(m.to("stage", 6), run_time=4.6, rate_func=linear); m.set(gap=0.); self.play(m.to("gold", 1), run_time=.35); self.play(m.to("gold", .25), run_time=.8)
        self.on("e1", "empty", d=-.1); q = [label("10 + 30 = 40", CX[1], -.27, 40, GOLD), label("10 + 10 = 20", CX[2], -1.3, 40, GOLD)]; self.play(FadeIn(q[0]), run_time=.35); self.on("e1", "gone", d=-.1); self.play(FadeIn(q[1]), run_time=.35)
        self.until(T["e2"]); r = label("after a rejection, roll only for what's missing", 0, 2.75, 42, INK); self.play(FadeIn(r), run_time=.35); self.on("e2", "three", d=-.3); c3 = VGroup(label("3", CX[1], .9, 96, GOLD), label(":", (CX[1] + CX[2]) / 2, .95, 76, SOFT), label("1", CX[2], .9, 96, GOLD), label("never", CX[0], .95, 54, SOFT)); self.play(FadeIn(c3[:3]), run_time=.35); self.on("e2", "never", d=-.15); self.play(FadeIn(c3[3]), run_time=.3)
        # ---- once, and a million times
        self.until(T["f1"] - .3); bye(self); o = Once(); L = VGroup(label("one coin", -3.7, -2.5, 46, INK), label("empty", 2.35, -1.3, 38, INK), label("gone", 5.85, -1.3, 38, INK), label("one roll", 3.25, -2.5, 46, INK)); self.play(o.come(.3), FadeIn(L[1:3]), run_time=.3); self.on("f1", "coin", d=-.4); self.play(FadeIn(L[0]), o.to("coin", 1), run_time=.9); self.play(FadeIn(L[3]), o.to("ball", 1), run_time=1.1)
        self.on("f1", "computer", d=-.5); bye(self); z = Million(); N = VGroup(*[label(s, CX[c], -3.12, 36, INK) for c, s in enumerate(NAMES)]); self.play(z.come(.3), FadeIn(N), run_time=.3); P = [count(lambda c=c: z.now_()[c], CX[c], -1.85, 54, "#141722", "{:.1f}") for c in range(3)]; cn = count(lambda: z.n(), 0, 3.35, 48, GOLD, "{:,.0f} plays"); self.add(*P, cn); self.play(z.to("at", 1), run_time=self.left("f1", "came", d=.3), rate_func=linear); [x.clear_updaters() for x in (*P, cn)]; self.on("f1", "40", d=0); self.play(*[bump(x, 1.3) for x in P], run_time=.9); self.close(END, .2)
