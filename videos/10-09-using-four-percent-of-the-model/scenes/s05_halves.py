"""10.9, scene 5: 28 and 1,820. Test scores: Dai et al. 2024, Figure 3 (data/figures.json, relative to the best). Which rooms light up in the row is an illustration; all 28 pairs are shown once each."""
from kit import *
from itertools import combinations

T = dict(a1=0.5, a2=10.2, b1=24.6, c1=36.5, c2=50.8)
END = 62.6
MUSIC = [(0, .5), (9, .5), (18, .6), (24, .3), (26, .9), (36, .6), (44, .5), (52, .6), (58, .4)]
PAIRS = list(combinations(range(8), 2)); FOURS = list(combinations(range(16), 4)); assert len(PAIRS) == 28 and len(FOURS) == 1820; MIXED = np.random.default_rng(1).permutation(1820)


class Row(Canvas):
    """Eight rooms, or sixteen halves (cut 1). n: which combination is lit. squares: the 28 as a small grid filled up to n."""
    base = dict(cut=0., n=-1., squares=0., pick=1.)
    def draw(self, g, v, t):
        c = v["cut"]; n = int(np.floor(v["n"])); lit = changing(t, 10, 32, 1.2, .5); on = set() if n < 0 else ({2 * j + h for j in PAIRS[n % 28] for h in (0, 1)} if c < .5 else set(FOURS[MIXED[n % 1820]]))
        for h in range(16):
            j = h // 2; me = 1. * (h in on)
            if c < .02:
                if h % 2 == 0: room(g, (-6.95 + j * 1.74, -.75, -6.95 + j * 1.74 + 1.62, 3.4), 4, 10, lit[:, 2 * h:2 * h + 4], me, 1., t, me)
            else: x0 = -6.95 + j * 1.74 + (.79 + .10 * c) * (h % 2) - .02 * c; room(g, (x0, -.75, x0 + .82 - .12 * c, 3.4), 2, 10, lit[:, 2 * h:2 * h + 2], me, 1., t, me, False)
        if v["squares"] > .01:
            for k in range(28):
                i, q = k // 7, k % 7; x, y = -4.6 + q * .5, -1.35 - i * .5; a = 1. if k <= n else 0.; g.rect(x - .21, y - .21, x + .21, y + .21, C["gold"] if a else C["win"], v["squares"], .4 * a, .05)


class Field28(Canvas):
    """28 squares on the left, 1,820 of the same size on the right. fill: how many are there."""
    base = dict(fill=0.); S = .156
    def draw(self, g, v, t):
        s = self.S; q = np.ones((7, 4)) * (.95 + .05 * np.sin(t * 2)); g.tiles(C["gold"] * q[..., None], (-6.3, -.55, -6.3 + 4 * s, -.55 + 7 * s), .2, 1., .3); n, m = 35, 52; k = np.arange(1820).reshape(n, m); on = np.clip((v["fill"] - k) / 30, 0, 1) * (.80 + .20 * np.sin(t * 2.6 + order(n, m) * 40)); b = (-1.5, -2.75, -1.5 + m * s, -2.75 + n * s); g.tiles(C["win"] * .55 + (C["gold"] - C["win"] * .55) * on[..., None], b, .2, 1.); g.lampgrid(on, b, C["gold"], .5)


class Package(Canvas):
    """A word needs the lamps of one half. big: one large room has to open completely; small: two halves that fit."""
    base = dict(small=0., go=0., mid=1.)
    def draw(self, g, v, t):
        o = float(ease(0, 1, v["go"])); sm = v["small"]; need = changing(t, 9, 5, 1.3, .55)
        for s, (x0, a) in enumerate(((-6.5 + 3.6 * v["mid"], 1.), (.7, sm))):
            if a < .01: continue
            if s == 0: lit = np.concatenate([need, np.zeros((9, 5))], 1); room(g, (x0, -2.4, x0 + 5.8, 2.75), 10, 9, lit, o, a, t, o); g.rect(x0 + 2.95, -2.3, x0 + 5.72, 2.65, C["red"], .16 * o * a, 0, .06)
            else:
                room(g, (x0, -2.4, x0 + 2.7, 2.75), 5, 9, need, o, a, t, o); room(g, (x0 + 3.1, -2.4, x0 + 5.8, 2.75), 5, 9, changing(t + 5, 9, 5, 1.1, .55, 30), o, a, t, o)


class Tests(Canvas):
    """Six tests, three cuts. up: how many cuts have grown. facts: zoom in on the last two, the tests of facts."""
    base = dict(up=0., facts=0.); XS = np.linspace(-5.7, 5.7, 6); Y, U = -2.45, 4.7; ROWS = ["1 of 15", "3 of 31", "7 of 63"]; TO = [-19., -16., -13., -10., -3.4, 3.4]
    def draw(self, g, v, t):
        cols = [C["slate"] * 1.1, C["grey"] * .85, C["gold"]]; f0 = float(v["facts"]); s = 1 + 1.9 * f0
        for i in range(6):
            x = self.XS[i] * (1 - f0) + self.TO[i] * f0
            for k in range(3):
                f = float(np.clip(v["up"] - k - i * .05, 0, 1))
                if f > .01: xx = x + (k - 1) * .60 * s; g.rect(xx - .27 * s, self.Y, xx + .27 * s, self.Y + self.U * FIG["deepseekmoe"][self.ROWS[k]][i] * f, cols[k], 1, .15 + .35 * (k == 2), .04)
        g.line([(-6.8, self.Y - .03), (6.8, self.Y - .03)], C["edge"], .05)


class Counts(Canvas):
    """Left Mixtral's eight rooms, two open; right one floor of Kimi K3, 896 rooms, sixteen open. right: it is there."""
    base = dict(right=0.)
    def draw(self, g, v, t):
        k = int(t / .8); two = np.random.default_rng(k).permutation(8)[:2]
        for j in range(8): x, y = -6.0 + (j % 4) * 1.42, 1.25 - (j // 4) * 2.35; on = 1. * (j in two); room(g, (x - .62, y - 1.05, x + .62, y + 1.05), 4, 7, awake(k + 9 * j, 7, 4, .5), on, 1., t, on)
        if v["right"] > .01:
            on = np.zeros(896); on[np.random.default_rng(60 + k).permutation(896)[:16]] = 1; on = on.reshape(28, 32); b = (.55, -2.15, 6.85, 2.3); g.tiles(C["door"] * (.75 + .3 * order(28, 32)[..., None]) * (1 - on[..., None]) + C["gold"] * on[..., None], b, .18, v["right"]); g.lampgrid(on, b, C["gold"], 1.6 * v["right"])


class HalvesScene(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Row(); self.play(m.come(.2), run_time=.3); self.on("a1", "but", d=-.1); q = plate("Why eight?", 0, 1.3, 70, GOLD); self.play(FadeIn(q), run_time=.3); self.on("a1", "if", d=-.3); self.play(FadeOut(q), m.to("squares", 1), run_time=.3); m.set(n=0.); c = count(lambda: min(28, np.floor(m["n"]) + 1), 2.2, -2.55, 100, GOLD, "{:.0f} pairs"); self.add(c); self.play(m.to("n", 27.02), run_time=self.left("a1", "28", d=.2), rate_func=linear); c.clear_updaters()
        # ---- cut in half
        self.until(T["a2"] - .1); self.play(FadeOut(c), m.to("squares", 0), run_time=.25); m.set(n=-1.); self.on("a2", "half", d=-.4); self.play(m.to("cut", .03), run_time=.1); self.play(m.to("cut", 1), run_time=.6); l = label("16 small rooms", 0, -1.75, 56, INK); self.on("a2", "16", d=-.1); self.play(FadeIn(l), run_time=.3); self.on("a2", "four", d=-.5); m.set(n=0.); self.play(m.to("n", 4), run_time=self.left("a2", "just", d=-.1), rate_func=linear); self.play(FadeOut(l), run_time=.2); e = VGroup(label("just as many weights", 0, -1.75, 48, INK), label("just as many in use", 0, -2.6, 48, INK)); self.play(FadeIn(e[0]), m.to("n", 5), run_time=.4, rate_func=linear); self.on("a2", "use", d=-.7); self.play(FadeIn(e[1]), run_time=.3)
        self.on("a2", "how", d=-.1); self.play(FadeOut(e), run_time=.2); q = label("4 of 16: how many?", 0, -2.35, 72, GOLD); self.play(FadeIn(q), m.to("n", 6), run_time=.3, rate_func=linear); self.play(m.to("n", 60), run_time=max(1., T["b1"] - .55 - self.renderer.time), rate_func=rate_functions.ease_in_quad)
        self.until(T["b1"] - .3); bye(self, .25); f = Field28(); l28 = label("28", -5.98, -1.4, 64, INK); self.play(f.come(.2), FadeIn(l28), run_time=.25); n = count(lambda: f["fill"] / 1850 * 1820, 2.55, -3.55, 72, GOLD); self.add(n); self.play(f.to("fill", 1850), run_time=1.7, rate_func=smooth); n.clear_updaters()
        self.on("b1", "a", d=-.15); bye(self, .2); p = Package(); a = label("a package deal", 0, 3.15, 54, INK); self.play(p.come(.2), FadeIn(a), run_time=.25); self.on("b1", "half", d=-.6); self.play(p.to("go", 1), run_time=.7); w = plate("not needed", 1.45, .2, 40, WRONG); self.on("b1", "whole", d=-.2); self.play(FadeIn(w), run_time=.3); self.on("b1", "small", d=-.4); b = label("a closer fit", 3.6, 3.15, 54, GOLD); self.play(p.to("mid", 0), VGroup(a, w).animate.shift(LEFT * 3.6), run_time=.6); self.play(p.to("small", 1), FadeIn(b), run_time=.35); xx = VGroup(label("one large room", -3.6, -3.15, 36, SOFT), label("two halves of different rooms", 3.6, -3.15, 36, SOFT)); self.play(FadeIn(xx), run_time=.3)
        # ---- tried
        self.on("c1", "but", d=-.3); bye(self, .2); m = Tests(up=.2); s = src("Dai et al. 2024, Figure 3, 2 billion weights: HellaSwag, PIQA, ARC easy and hard, TriviaQA, Natural Questions"); key = VGroup(*[VGroup(Square(.42, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, 3.34, 0]), says(q, x + .4, 3.17, 46, INK)) for q, x, c in (("15 rooms", -5.6, "#646D7F"), ("31 rooms", -1.35, "#9DA2AF"), ("63 rooms", 2.9, GOLD))]); six = label("six tests, as a share of the best score", 0, -3.2, 42, INK); self.play(m.come(.2), m.to("up", .5), FadeIn(key[0]), FadeIn(s), FadeIn(six), run_time=.4)
        self.play(m.to("up", 1.25), run_time=self.left("c1", "tried", d=.4)); self.on("c1", "cutting", d=0); self.play(FadeIn(key[1]), m.to("up", 2.25), run_time=.7); self.on("c1", "finest", d=-.2); self.play(m.to("up", 3.4), FadeIn(key[2]), run_time=.8); self.on("c1", "clearly", d=-.2); nf = VGroup(label("TriviaQA", -3.4, -3.2, 50, GOLD), label("Natural Questions", 3.4, -3.2, 50, GOLD)); self.play(FadeOut(six), m.to("facts", 1), run_time=.8); self.play(FadeIn(nf), run_time=.3)
        self.until(T["c2"] - .3); bye(self, .25); m = Counts(right=.3); a = VGroup(label("Mixtral, 2023", -3.87, 3.05, 44, INK), label("2 of 8", -3.87, -3.1, 64, GOLD)); self.play(m.come(.2), FadeIn(a[0]), run_time=.3); self.on("c2", "two", d=-.2); self.play(FadeIn(a[1]), run_time=.3); self.on("c2", "k3", d=-.6); b = VGroup(label("Kimi K3, 2026", 3.7, 3.05, 44, INK), label("16 of 896", 3.7, -3.1, 64, GOLD)); self.play(m.to("right", 1), FadeIn(b[0]), run_time=.4); self.on("c2", "16", d=-.2); self.play(FadeIn(b[1]), run_time=.3)
        self.until(T["c2"] + 8.6); self.play(FadeOut(a[1]), FadeOut(b[1]), run_time=.2); z = VGroup(label("MiniMax-M4, December 2026: 4 of 384", 0, -2.95, 44, INK), label("how many to open isn't settled", 0, -3.55, 32, SOFT)); self.play(FadeIn(z), run_time=.3); self.close(END, .3)
