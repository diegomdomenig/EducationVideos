"""3.4, scene 5: from the same save, again and again. Only the shorter step gets past."""
from kit import *

T = dict(a1=0.5, a2=6.9, b1=17.6, c1=28.8, d1=37.8, d2=43.3, d3=50.7)
END = 58.1
MUSIC = [(0, .4), (6, .5), (17, .35), (28, .3), (33, .75), (38, .45), (46, .7), (50, .4)]
X0, X1, S0, S1 = -5.9, 6.3, 36.55, 38.75; sx = lambda s: X0 + (X1 - X0) * (np.asarray(s) - S0) / (S1 - S0)
ROW, BIG = [2.75, 1.9, 1.05, 0], -1.75            # the thin rows of the earlier tries, and the floor of the one at hand
_r5 = np.random.default_rng(6); SS = np.linspace(36.55, 38.75, 1300)
def lane(spikes, seed):
    y = .22 + .10 * np.abs(np.random.default_rng(seed).normal(0, 1, len(SS)))
    for s, h, w in spikes: y = np.maximum(y, h * np.clip(1 - np.abs(SS - s) / w, 0, 1))
    return y
L0 = lane([(37.399, 16, .012), (37.38, 2.3, .012)], 1); L1 = lane([(37.13, 3.9, .008), (37.17, 2.6, .008), (37.35, 2.2, .008), (37.62, 3, .008), (37.725, 3.6, .008)], 2); L1b = lane([(37.78, 7.5, .010), (37.9, 2.2, .008), (38.35, 1.8, .008)], 3); L2 = lane([(37.383, 12, .012), (37.36, 1.6, .01)], 4); L3 = lane([], 5) * .85


def flat(x): return -2.3 + 0 * np.asarray(x, float)
def fold(x, k): x = np.asarray(x, float); return -1.7 - .10 * x - k * 3.0 * (1 / (1 + np.exp(-(x - 1.6) * 3.2))) + .05 * np.sin(1.6 * x)


def over(m, c, v):
    t = m.time; a = v["la"]
    if a > .01:
        if v["dash"] > .01:
            x = float(sx(37.39))
            for y in np.arange(-2.5, 3.6, .3): stroke(c, [(x, y), (x, y + .16)], .035, GOLD, .75 * v["dash"] * a)
        for k, (ys, key, s0, col) in enumerate(((L0, "r0", 36.55, GOLD), (L1, "r1", 37., SOFT), (L2, "r2", 37., GOLD), (L3, "r3", 37., INK))):
            p = v[key]
            if p <= s0 + .001 and k > 0: continue
            f = v[f"f{k}"]; y0 = ROW[k] * (1 - f) + (-2.5 if k == 0 else BIG) * f; H = .55 * (1 - f) + (4.9 if k == 0 else 2.3) * f; w = .042 + .058 * f; o = a * (.75 + .25 * f)         # f: 1 is the try at hand, 0 a thin row above
            stroke(c, [(X0, y0), (X1, y0)], .02, FAINT, a); parts = [(ys, s0, p)]
            if k == 1 and p > 37.725: parts = [(L1, 37., 37.725), (L1b, 37.7251, p)]
            e = (float(sx(s0)), y0 + .06)
            for yy, u0, u1 in parts:
                q = (SS >= u0) & (SS <= u1)
                if q.sum() > 1: P = np.column_stack([sx(SS[q]), y0 + .04 + .04 * f + yy[q] / 16 * H]); neon(c, P, w, col, o); e = P[-1]
            def cross(s, r): X = float(sx(s)); [stroke(c, [(X - r, y0 - r * d), (X + r, y0 + r * d)], .45 * r, WRONG, a) for d in (1, -1)]
            if k == 1 and p > 37.725: cross(37.725, .09 + .09 * f)
            if p >= {0: 37.399, 1: 38.414, 2: 37.383, 3: 99}[k] - .002: cross({0: 37.399, 1: 38.414, 2: 37.383}[k], .12 + .12 * f)
            else: glow(c, *e, .5, col, .8 * a); disc(c, *e, .13, INK, a)
            if k > 0: save(c, float(sx(37.)), y0, .5 + .65 * f, a)
        if v["pg"] > .01:                               # the pages it reads, in the same order each time
            x = float(sx(37.39)); glow(c, x, -3.1, 1.5, GOLD, .8 * v["pg"] * a)
            for i in range(-6, 9):
                if i: page(c, x + .98 * i, -3.1, .98, i + 20, .42 * v["pg"] * a)
            page(c, x, -3.1, 1.16, 11, v["pg"] * a)
        if v["dl"] > .01: dial(c, -5.95, -.6, .62, v["dv"], v["dl"] * a)
    if v["gd"] > .01:
        a = v["gd"]; x = np.linspace(-7.3, 7.3, 300); y = fold(x, v["k"]); g = cairo.LinearGradient(0, -4.2, 0, 0); [g.add_color_stop_rgba(p, *rgb(k), a) for p, k in ((0, "#0E1017"), (.5, "#3A2E20"), (1, "#A67F38"))]; c.move_to(-7.3, -4.2); [c.line_to(p, q) for p, q in zip(x, y)]; c.line_to(7.3, -4.2); c.close_path(); c.set_source(g); c.fill(); neon(c, np.column_stack([x, y]), .05, GOLD, a)
        f = v["fly"]; bx = -5.4 + 1.05 * min(v["b"], 6); i = v["b"] % 1; by = float(fold(bx, v["k"])) + .27 + .28 * np.sin(np.pi * i) * (v["b"] < 6)
        for j in range(int(min(v["b"], 6)) + 1): disc(c, -5.4 + 1.05 * j, float(fold(-5.4 + 1.05 * j, v["k"])) + .02, .06, INK, a)
        if f > 0: stroke(c, [(bx + 7 * z, by + 5.2 * z) for z in (0, f)], .05, WRONG, .8 * a)
        if v["push"] > .01: z = v["push"]; page(c, bx - 3.0 + 2.55 * min(1, z), by + .25, 1.15, 11, a * (1 - ease(1., 1.6, z)))
        ball(c, bx + 7 * f, by + 5.2 * f, .26, True, a, WRONG if f > .02 else None)
        if v["ga"] > .01:
            for x, h, col in ((-4.9, v["now"], GOLD), (-3.0, v["us"], INK)): rect(c, x - .45, .9, .9, 2.05, "#1C2130", a * v["ga"]); rect(c, x - .45, .9, .9, 2.05 * h, col, .95 * a * v["ga"])


class Tries(VoiceScene):
    T, sid = T, "s05_tries"
    def construct(self):
        P = Painted(over, la=1., r0=36.56, r1=37., r2=37., r3=37., f0=1., f1=1., f2=1., f3=1., dash=0., pg=0., dl=0., dv=.8, gd=0., k=0., b=0., fly=0., push=0., ga=0., now=.18, us=.18); self.add(P); s = source("redrawn after the OPT-175B Logbook, pp. 43 to 47")
        big = lambda q, c_: label(q, 0, BIG + 1.55, 42, c_, "BOLD").align_to(A(X1, 0), RIGHT); row = lambda q, k, c_: label(q, 0, ROW[k] + .26, 28, c_, "BOLD").align_to(A(X1, 0), RIGHT)
        n0 = label("size of the blame", 0, 2.75, 46, GOLD, "BOLD").align_to(A(X0, 0), LEFT); n = [n0]; self.play(FadeIn(s), FadeIn(n0), P.to("r0", 36.7), run_time=.5)
        self.play(P.to("r0", 37.375), run_time=self.left("a1", "broke", d=-.1), rate_func=linear); self.play(P.to("r0", 37.399), run_time=.35, rate_func=linear); st = plate("step 37,400", 1.6, .6, 52, WRONG, WRONG); self.on("a1", "step", d=-.1); self.play(FadeIn(st), run_time=.3)
        # ---- the try at hand is large, the earlier ones are thin rows above
        self.on("a2", "back", d=-.2); n1 = label("size of the blame", 0, 3.3, 30, GOLD, "BOLD").align_to(A(X0, 0), LEFT); w0 = row("first run", 0, GOLD); P.set(r1=37.0015); sv = label("save: step 37,000", float(sx(37)) - .55, BIG + 1.32, 34, INK, "BOLD"); self.play(FadeOut(st), P.to("f0", 0.), ReplacementTransform(n0, n1), FadeIn(w0), FadeIn(sv), run_time=.7)
        self.on("a2", "tried", d=-.2); w1 = big("other settings", SOFT); self.play(FadeIn(w1), run_time=.3); self.play(P.to("r1", 38.414), run_time=self.left("a2", "one", 1, -.45), rate_func=linear); w1s = row("other settings", 1, SOFT); self.play(P.to("f1", 0.), ReplacementTransform(w1, w1s), run_time=.5); P.set(r2=37.0015); w2 = big("the old step size again", GOLD); self.play(FadeIn(w2), P.to("r2", 37.2), run_time=.4, rate_func=linear); self.play(P.to("r2", 37.383), run_time=self.left("a2", "same", d=0.), rate_func=linear); self.play(P.to("dash", 1.), run_time=.5)
        self.until(self.T["b1"] - .1); self.play(P.to("pg", 1.), FadeOut(s), run_time=.6); cap = plate("stopped by the blame, not the loss", 2.75, -.95, 32); self.on("b1", "poisonous", d=-.3); q = label("?", float(sx(37.39)) + .62, -2.42, 56, GOLD, "BOLD"); self.play(FadeIn(q, scale=1.6), P.to("dash", .3, rate_func=there_and_back), run_time=.6); self.on("b1", "blame", d=-.3); self.play(FadeIn(cap), run_time=.4)
        # ---- once more, with a shorter step
        self.until(self.T["c1"] - .1); self.play(FadeOut(cap), FadeOut(q), run_time=.3); self.on("c1", "save", d=-.4); w2s = row("the old step size again", 2, GOLD); self.play(P.to("f2", 0.), ReplacementTransform(w2, w2s), run_time=.5); P.set(r3=37.0015); w3 = big("step size cut by a quarter", INK); self.on("c1", "step", d=-.3); self.play(P.to("dl", 1.), FadeIn(w3), FadeOut(sv), run_time=.35); self.play(P.to("dv", .6), run_time=.5); self.play(P.to("r3", 37.36), run_time=self.left("c1", "run", d=0.), rate_func=linear); self.play(P.to("r3", 38.7), run_time=1.5, rate_func=linear); n = [n1, w0, w1s, w2s, w3]
        # ---- a push, and how you fall
        self.until(self.T["d1"] - .3); il = tag(); self.play(P.to("la", 0.), P.to("gd", 1.), *[FadeOut(q) for q in n], FadeIn(il), run_time=.5); self.on("d1", "push", d=-.6); self.play(P.to("push", 1.), run_time=.45, rate_func=rush_into); self.play(P.to("push", 1.6), P.to("b", 1.), run_time=.5); self.play(P.to("b", 4.), run_time=self.left("d2", None, 0, -.2), rate_func=linear)
        ga = VGroup(label("blame now", -4.9, .42, 24, GOLD, "BOLD"), label("usual", -3.0, .42, 24, INK, "BOLD")); self.play(P.to("ga", 1.), FadeIn(ga), run_time=.35); self.on("d2", "steeper", d=-.4); self.play(P.to("k", 1.), P.to("now", 1.), run_time=.8); self.on("d2", "adams", d=0.); self.play(P.to("us", .27), P.to("b", 6.), run_time=1.6, rate_func=linear); self.on("d2", "step", d=-.1); self.play(P.to("fly", 1.4), run_time=1.3, rate_func=linear)
        self.until(self.T["d3"] - .1); hall = Hall(nx=52, nz=20, light=0., z=-7); self.add(hall); self.play(FadeOut(ga), P.to("gd", 0.), hall.to("light", .5), run_time=.4); g = quote(["Uh oh. The loss exploded.", "We don't know why."], 0, .3, 56, gap=1.05); s2 = source("OPT-175B Logbook, p. 106"); self.play(hall.to("light", .8), FadeIn(g, shift=UP * .3), FadeOut(il), FadeIn(s2), run_time=.6); self.on("d3", "honest", d=-.7); h = highlight(g[1][1]).set_z_index(12); g[1].set_z_index(13); self.play(swipe(h), run_time=.5); self.finish(END)
