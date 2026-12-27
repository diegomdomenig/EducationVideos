"""10.11, scene 6: what the sheet doesn't say. Kimi K3's report: nine specialists, three kinds of work at three levels of effort. Olmo 3 comes with its texts, code and checkpoints."""
from kit import *

T = dict(a1=0.4, b1=5.5, c1=16.7)
END = 31.5
MUSIC = [(0, .4), (5, .6), (17, .4), (24, .6)]
_r = np.random.default_rng(6); FX, FP, FR = _r.uniform(-6.6, 6.6, 90), _r.random(90), _r.integers(0, 5, 90)


def paper(g, x0, y0, x1, y1, a=1., n=0, seed=0, lamp=.1):
    g.rect(x0 + .06, y0 - .06, x1 + .06, y1 - .06, np.zeros(3), .4 * a, 0, .04); g.rect(x0, y0, x1, y1, C["paper"], a, lamp, .04); z = rnd(seed + 1, max(n, 1)); m = (x1 - x0) * .10
    for k in range(n): y = y1 - (y1 - y0) * (k + 1) / (n + 1); g.line([(x0 + m, y), (x0 + m + (x1 - x0 - 2 * m) * (.75 + .25 * z[k]), y)], rgb("#8D8878"), min(.05, (y1 - y0) / n * .22), a)


class Pages(Canvas):
    """turn: the back of the sheet; rep: the report comes in beside it."""
    base = dict(rep=0.)
    def draw(self, g, v, t): paper(g, -6.7, -3.5, -.35, 3.7); g.rect(.35, -3.5, 6.7, 3.7, C["paper"], v["rep"], .15, .04); n = 13; z = rnd(3, n); [g.line([(.95, 1.55 - .36 * k), (.95 + 5.1 * (.8 + .2 * z[k]) * clip(v["rep"] * 14 - k), 1.55 - .36 * k)], rgb("#8D8878"), .06, v["rep"]) for k in range(n)]; y = 1.55 - .36 * ((t * 1.6) % 13); g.rect(.8, y - .16, 6.25, y + .16, C["gold"], .45 * (v["rep"] > .95), .1, .05)


class Road(Canvas):
    """Three stations, one after another. sift: pages fall through sieves; ring: Muon's needles even out; nine: specialists; up: the student has learned from so many of them."""
    base = dict(sift=1., ring=0., even=0., nine=0., up=0., mv=0.)
    @staticmethod
    def at(i, m): return mix(-4.4 + 4.4 * (i % 3), -6.1 + 2.3 * (i % 3), m), 1.95 - 2.0 * (i // 3)
    def draw(self, g, v, t):
        a = v["sift"]
        if a > .01:
            for y in (1.7, .1, -1.5): g.line([(-6.9, y), (6.9, y)], C["pale"], .07, a, .2); [g.line([(x, y - .13), (x, y + .13)], C["pale"], .035, a) for x in np.arange(-6.75, 6.9, .3)]
            for i in range(90):
                p = (FP[i] + t * .20) % 1; y = 4.6 - 9.2 * p; stop = (2.1, .5, -1.1, -9, -9)[FR[i]]; bad = y < stop; y = max(y, stop); o = a * (clip(1 - (p - (4.6 - stop) / 9.2) * 9) if bad else 1.); paper(g, FX[i] - .30, y - .38, FX[i] + .30, y + .38, o, 4, i, .05); bad and g.rect(FX[i] - .30, y - .38, FX[i] + .30, y + .38, C["red"], .55 * o, .3, .04)
        a = v["ring"]
        if a > .01:
            for q in range(10):
                x, y = -5.6 + 2.8 * (q % 5), 1.75 - 3.5 * (q // 5); u = v["even"]; th0 = 1.1 + q * .7 + .25 * np.sin(t + q); g.disc(x, y, 1.18, C["panel"], a); g.disc(x, y, 1.18, C["edge"], a, 0, .035)
                for k in range(8): th = th0 + k * np.pi / 4; L = 1.05 * mix(1. if k == 0 else .14 + .10 * np.cos(k * 2.1), .92, u); e = (x + L * np.cos(th), y + L * np.sin(th)); g.line([(x, y), e], C["gold"] if k == 0 else C["ink"], .07, a, .4); g.disc(*e, .075, C["gold"] if k == 0 else C["ink"], a, .4)
        a = v["nine"]
        if a > .01:
            sx, sy, sw, sh = 3.1, -3.0, 6.7, mix(-1.2, 3.1, v["up"] / 9)
            for i in range(9): x, y = self.at(i, v["mv"]); x += .78; on = clip(v["up"] - i); on > 0 and g.line([(x, y), (mix(x, 3.05, on), mix(y, -2.5 + 5.2 * (i + .5) / 9, on))], C["gold"], .035, .75 * on, .7)
            for i in range(9):
                f = clip(a * 12 - i); x, y = self.at(i, v["mv"]); w = mix(1.75, .78, v["mv"]); paper(g, x - w, y - .86, x + w, y + .86, f, 6, i); on = clip(v["up"] - i)
                if on > 0: g.rect(x - .78, y - .86, x + .78, y + .86, C["gold"], 0, 0, .05, C["gold"], .06, on)
            if v["up"] > .02: g.rect(sx, sy, sw, max(sh, sy + .3), C["paper"], clip(v["up"] * 2), .2, .05); [g.rect(sx + .3, sy + .22 + .62 * i, sw - .3, sy + .58 + .62 * i, C["gold"] * .9, clip(v["up"] - i), .15, .05) for i in range(9)]


class Crates(Canvas):
    """Olmo 3: texts, code, and the unfinished models along the way."""
    base = dict(c0=0., c1=0., c2=0.)
    def draw(self, g, v, t):
        for k, x in enumerate((-4.6, 0., 4.6)):
            a = v[f"c{k}"]; g.rect(x - 2.1, -2.5, x + 2.1, 2.45, C["panel"], 1, 0, .15, C["edge"], .04, 1)
            if a <= .01: continue
            if k == 0: [paper(g, x - 1.75 + .28 * i, -2.05 + .28 * i, x + .35 + .28 * i, .55 + .28 * i, clip(a * 7 - i), 9, i) for i in range(6)]
            elif k == 1:
                z = rnd(9, 60)
                for i in range(13):
                    y = 2.05 - .33 * i; xx = x - 1.75 + .35 * (i % 4 in (1, 2)) + .3 * (i % 4 == 2)
                    for j in range(3): w = .35 + .7 * z[i * 3 + j]; f = clip(a * 15 - i); xx + w < x + 1.9 and g.rect(xx, y - .07, xx + w * f, y + .07, (C["tealhi"], C["pale"], C["violet"])[(i + j) % 3] * .85, f, .1, .05); xx += w + .14
            else:
                for i in range(5):
                    f = clip(a * 6 - i); X = x - 1.62 + .81 * i; q = (i + 1) / 5; n = 9; lit = (np.arange(n * 3).reshape(n, 3) * 0 + rnd(20 + i, n * 3).reshape(n, 3)) < q; col = np.where(lit[..., None], C["warm"] * .92, C["win"]); g.tiles(col, (X - .33, -2.1, X + .33, 2.05), .18, f, .15 * q)


class Size(Canvas):
    """Weights as areas, to scale: 2,780 billion and 32 billion."""
    base = dict(on=0.)
    def draw(self, g, v, t):
        n, m = 27, 48; z = rnd(5, n * m).reshape(n, m); a = .35 + .65 * v["on"]; g.tiles(C["steel"] * (.35 + .4 * z + .06 * np.sin(t * 1.5 + z * 20))[..., None], (-6.7, -2.95, 2.1, 2.45), .18, a, .05); q = (8.8 * 5.4 * 32 / 2780) ** .5; b = (4.6 - q / 2, .3, 4.6 + q / 2, .3 + q); g.tiles(np.repeat((C["warm"] * (.8 + .1 * np.sin(t * 2)))[None, None], 5, 0).repeat(5, 1), b, .12, 1, .7)


class Leaves(S):
    sid, T = "s06", T
    def construct(self):
        p = Pages(); q = VGroup(label("How were the", -3.52, .55, 48, PENCIL), label("weights made?", -3.52, -.25, 48, PENCIL)); self.play(p.come(.18), FadeIn(q), run_time=.2); h = VGroup(label("Kimi K3", 3.52, 2.75, 54, PENCIL), label("technical report", 3.52, 2.1, 36, PENCIL)); self.on("a1", "report", d=-.5); self.play(p.to("rep", 1), FadeIn(h), run_time=.7)
        # ---- how it was trained
        self.until(T["b1"] - .3); r = Road(); self.swap(r, t=.45); k = plate("sifted", 0, 3.25, 54, INK); self.on("b1", "sifted", d=-.2); self.show(k, t=.25); self.on("b1", "muon", d=-.35); self.play(FadeOut(k), r.to("sift", 0), run_time=.2); k = label("Muon", 0, 3.25, 54, INK); self.play(r.to("ring", 1), FadeIn(k), run_time=.25); self.play(r.to("even", 1), run_time=.8)
        self.on("b1", "nine", d=-.45); self.play(FadeOut(k), r.to("ring", 0), run_time=.12); r.set(nine=.15); k = label("nine specialists", 0, 3.2, 54, INK); self.play(r.to("nine", 1), FadeIn(k), run_time=.6); self.on("b1", "levels", d=-.3); z = VGroup(*[label(s, -4.4 + 4.4 * i, -3.55, 38, SOFT) for i, s in enumerate(("low", "high", "max"))]); self.show(z); self.on("b1", "one", d=-.45); self.play(r.to("mv", 1), k.animate.scale(.85).move_to([-3.8, k.get_center()[1], 0]), *[q.animate.shift(RIGHT * (-1.7 - 2.1 * i)) for i, q in enumerate(z)], run_time=.45); s = label("one student", 4.9, 3.25, 40, GOLD); self.play(r.to("up", 9, rate_func=linear), FadeIn(s), run_time=self.left("b1", "nine", 1, .3))
        # ---- what is missing
        self.until(T["c1"] - .3); w = Sheet(rows=0.); L = lambda s, y: label(s, -2.0, y, 72, PENCIL); a, b = L("tokens read", 1.25), L("training cost", -1.45); m1, m2 = label("?", 4.6, 1.05, 130, "#C8283C"), label("?", 4.6, -1.65, 130, "#C8283C"); self.swap(w, a, t=.45); self.on("c1", "find", d=-.2); self.show(m1); self.on("c1", "what", d=-.1); self.show(b, m2)
        self.on("c1", "weights", d=-.35); self.off(a, b, m1, m2, t=.12); a, b = label("the weights", -1.7, 1.25, 72, PENCIL), label("the whole recipe", -1.1, -1.45, 72, PENCIL); m1 = polyline([(4.0, 1.4), (4.45, 1.0), (5.4, 2.1)], "#1F7A55", 14); m2 = VGroup(polyline([(4.8, -1.7), (5.7, -.8)], "#C8283C", 14), polyline([(5.7, -1.7), (4.8, -.8)], "#C8283C", 14)); self.show(a, m1, t=.25); self.on("c1", "not", d=0); self.show(b, m2, t=.25)
        # ---- Olmo 3
        self.on("c1", "for", d=-.35); k = label("Olmo 3, Allen Institute for AI", 0, 3.0, 54, INK); z = Size(on=.7); l1, l2 = label("Kimi K3: 2.8 trillion", -2.6, -3.55, 40, SOFT), label("32 billion", 4.6, -.75, 48, INK); self.swap(z, k, l1, l2, t=.45); self.on("c1", "smaller", d=-.3); q = Square(1.05, color=GOLD, stroke_width=7).move_to([4.6, .3 + (8.8 * 5.4 * 32 / 2780) ** .5 / 2, 0]); self.play(z.to("on", 1), Create(q), run_time=.5); self.on("c1", "comes", d=-.1); c = Crates(); self.swap(c, keep=(k,), t=.4)
        for i, (wd, s, x) in enumerate((("texts", "texts", -4.6), ("code", "code", 0), ("unfinished", "unfinished models", 4.6))): self.on("c1", wd, d=-.3); self.play(c.to(f"c{i}", 1), FadeIn(label(s, x, -3.2, 35, INK)), run_time=.7)
        self.close(END, .35)
