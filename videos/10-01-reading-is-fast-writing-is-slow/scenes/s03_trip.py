"""10.1, scene 3: the weights come through the door. The shot to remember is the swap of the two columns. Times: experiments/door.py."""
from kit import *

T = dict(a1=0.4, a2=6.5, b1=17.8, c1=27.2, d1=40.8, e1=54.9, e2=57.3)
END = 63.3
MUSIC = [(0, .4), (7, .5), (18, .4), (27, .4), (41, .6), (51.3, .15), (52, .9), (55, .7), (63, .4)]


class Kitchen(Canvas):
    def draw(self, g, v, t): ar = 1.1 * self.now; kitchen(g, t, dict(arrive=ar, chop=float(np.clip(1.4 - abs((ar % 1) - .14) * 9, 0, 1))))


class Chip(Canvas):
    base = dict(got=0.)
    def draw(self, g, v, t): chip(g, (-6.6, -1.35, 6.6, 3.0), t, .0034, 1., 1., (40, 20), .3, 1., 9, lamp=.5); timebar(g, -6.6, 6.6, -3.0, -2.05, v["got"], 0., 0., t, 1., 0.)


class Bar(Canvas):
    base = dict(chop=0., red=0.)
    def draw(self, g, v, t):
        timebar(g, -6.6, 6.6, -1.9, 2.3, 1., CHOP / FETCH * v["chop"], 0., t, 1., v["red"]); p = (np.arange(40) * .618 + t * .09) % 1; g.dots(-6.5 + 13 * p, .55 + 1.5 * rnd(3, 40), C["dark"], 0, 3); r = rnd(9, 40)
        for a, b in zip(p, r): g.line([(-6.5 + 12.7 * a, .45 + 1.65 * b), (-6.2 + 12.7 * a, .45 + 1.65 * b)], C["ink"], .035, .55)
        if v["red"] > .5: x = -6.55 + 13.1 * ((t * .25) % 1); g.line([(x, -1.85), (x, .12)], C["ink"], .04, .7, .6)


class Counter(Canvas):
    """Left: the model and the counter, to scale. Right: slices that come, are used once and are pushed off."""
    base = dict(mark=0., sent=0.)
    def draw(self, g, v, t):
        blocks(g, -6.6, -2.5, 3.4, 5.9, 16, 1., t, C["grey"] * .32)
        for k in range(16): f = float(np.clip(16 - v["sent"] - (15 - k), 0, 1)); y = -2.5 + k * 5.9 / 16; g.rect(-6.56, y + .03, -3.24, y + 5.9 / 16 - .03, C["grey"] * (.76 + .05 * np.sin(t * 2 + k)), f, .15, .06)
        g.rect(-2.6, -2.5, -.4, -2.5 + 5.9 * .05 / 16 + .02, C["gold"], 1, 1.2 + .8 * v["mark"] * np.sin(t * 4), 0); y0 = -1.45; H = 3.4; X = 3.05; D = 2.45; g.rect(-1.5, y0 - .36, 6.8, y0 - .04, C["wood"] * 1.3, 1, 0, .05); g.rect(X - 1.45, y0 - .04, X + 1.45, y0 + H + .25, C["dark"], .9, 0, .1, C["gold"], .06, .55 + .45 * v["mark"]); u = t * .75
        for k in range(-1, 5):
            q = 1. - (k - u % 1); x = X + q * D; on = float(np.exp(-(q / .28) ** 2)); a = float(np.clip((x + 1.7) / 1.1, 0, 1) * np.clip((6.5 - x) / 1.0, 0, 1)); col = C["grey"] * (.8 if q < .4 else .32); col = col + (C["hot"] - col) * on; g.rect(x - .82, y0, x + .82, y0 + H, col, a, .1 + .8 * on, .09)


class Two(Canvas):
    """One word and a page side by side, to scale: together they fill the frame. Lines on the page: how often the word would fit."""
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        G = .25; w = (13.2 - G) / (1000 * CHOP + FETCH); xa, xb = -6.6, -6.6 + FETCH * w + G; y0, y1 = -2.3, 1.5
        for x, L, q, c in ((xa, FETCH, v["a"], C["grey"]), (xb, 1000 * CHOP, v["b"], C["hot"])):
            if q <= 0: continue
            g.rect(x, y0, x + L * w * q, y1, c * .9, 1, .3, .08); n = int(60 * L / 16); p = (rnd(n, n) + t * .12) % 1; g.dots(x + .06 + (L * w * q - .12) * p, y0 + .12 + (y1 - y0 - .24) * rnd(n + 1, n), C["dark"], 0, 3); g.line([(x + L * w * q, y0 - .1), (x + L * w * q, y1 + .1)], C["ink"], .05, 1, .6 + .3 * np.sin(t * 3))
        for k in (1, 2, 3): g.line([(xb + k * FETCH * w, y0 + .1), (xb + k * FETCH * w, y1 - .1)], C["slate"], .05, float(np.clip(v["b"] * 4 - k, 0, 1)) * .9)


class TripScene(Sc):
    sid, T = "s03", T
    def construct(self):
        k = Kitchen(start=1); self.play(k.come(.2), run_time=.3); self.on("a1", "pantry", d=-.2); p = plate("the pantry", -4.6, -2.7, 46, CARROT); self.play(FadeIn(p), run_time=.3); self.on("a1", "door", 1, -.2); q = plate("the door", -2.05, .2, 46, GOLD); self.play(FadeIn(q), run_time=.3)
        self.until(T["a2"] - .3); bye(self); c = Chip(); s = src("NVIDIA H100 SXM: 3.35 trillion bytes a second"); self.play(c.come(.2), run_time=.3); w = label("the model: 16 GB", -4.2, 3.27, 42, INK); self.play(FadeIn(s), run_time=.3); self.on("a2", "16", d=-.1); self.play(FadeIn(w), run_time=.3); self.on("a2", "come", d=-.2); r = label("3,350 GB a second", 2.6, 3.27, 42, INK); self.play(FadeIn(r), run_time=.3)
        n = count(lambda: c["got"] * FETCH, -5.3, -3.7, 50, GOLD, "{:.1f} ms"); self.on("a2", "fetch", d=-.1); self.add(n); self.play(c.to("got", 1), run_time=self.left("a2", "4", d=.4), rate_func=linear); n.clear_updaters(); self.play(Indicate(n, 1.15, GOLD), run_time=.6)
        # ---- the chopping beside it
        self.until(T["b1"] - .3); bye(self); b = Bar(); l1 = says("the door: 4.8 ms for the whole model", -6.6, 2.7, 48, INK); self.play(b.come(.2), FadeIn(l1), run_time=.35); self.on("b1", "one", d=-.1); self.play(b.to("chop", 1), run_time=.3); a = Arrow(A(-6.55, -2.95), A(-6.57, -2.08), buff=0, stroke_width=7, color=GOLD, tip_length=.26); l2 = says("the chef: 0.016 ms of work", -6.3, -3.05, 48, GOLD); self.on("b1", "16", d=-.1); self.play(GrowArrow(a), FadeIn(l2), run_time=.4)
        self.on("b1", "spends", d=-.1); self.play(b.to("red", 1), run_time=.7); l3 = plate("99.7 % waiting", 0, -.88, 54, INK); self.on("b1", "99", d=-.1); self.play(FadeIn(l3), run_time=.3)
        # ---- why not leave them out?
        self.until(T["c1"] - .3); bye(self); o = Counter(); self.play(o.come(.2), run_time=.3); l = VGroup(label("the model: 16 GB", -4.35, -3.3, 42, INK), label("the counter, to scale", .55, -3.3, 42, GOLD)); l[1].shift(RIGHT * (-1.6 - l[1].get_left()[0])); self.play(FadeIn(l[0]), run_time=.3); self.on("c1", "counter", d=-.1); z = label("the counter", 3.05, 2.6, 42, GOLD); self.play(o.to("mark", 1), FadeIn(z), run_time=.35); self.on("c1", "300", d=-.3); self.play(FadeIn(l[1]), run_time=.35); self.on("c1", "by", d=0); u = VGroup(label("next", .4, 2.6, 38, SOFT), label("cleared", 5.8, 2.6, 36, SOFT)); self.play(FadeIn(u), run_time=.35); self.play(o.to("sent", 16), run_time=self.left("c1", "away", d=.2), rate_func=linear)
        self.on("c1", "next", 1, -.45); bye(self); c = Chip(); self.play(c.come(.2), run_time=.2); n = count(lambda: c["got"] * FETCH, 0, -3.7, 50, GOLD, "the next word: {:.1f} ms"); self.add(n); self.play(c.to("got", 1), run_time=self.left("d1", d=-.45), rate_func=linear); n.clear_updaters()
        # ---- the two columns
        self.until(T["d1"] - .3); bye(self); e = Engine(page=1.); N = ends(e); h1 = label("reading a page", 0, 3.3, 50, INK); self.play(e.come(.2), run_time=.3); self.on("d1", "chef", d=-.2); self.play(FadeIn(N[1]), run_time=.3); self.on("d1", "door", d=-.2); self.play(FadeIn(N[0]), run_time=.3); self.on("d1", "page", d=-.2); self.play(FadeIn(h1), run_time=.3)
        self.on("d1", "chef", 1, 0); self.play(Indicate(N[1], 1.2, WARM), run_time=.7); self.on("d1", "weights", d=0); self.play(Indicate(N[0], 1.2, PALE), run_time=.7)
        self.until(T["d1"] + 11.1); self.play(FadeOut(h1), run_time=.25); e.now = 0.; self.play(e.to("page", 0), run_time=2.1, rate_func=smooth); h2 = label("writing a word", 0, 3.3, 50, GOLD); self.play(FadeIn(h2), run_time=.3); self.on("e1", "door", d=-.1); self.play(Indicate(N[0], 1.25, GOLD), run_time=.6)
        self.on("e2", "word", d=-.45); self.swap(t=.25); w2 = Two(); L1, L2 = VGroup(says("one word", -6.6, 2.75, 46, GOLD), says("4.8 ms", -6.6, 1.9, 46, GOLD)), VGroup(says("a page of 1,000 words", -3.33, 2.75, 46, INK), says("16 ms", -3.33, 1.9, 46, INK)); self.play(w2.come(.25), FadeIn(L1), w2.to("a", 1), run_time=.5); self.on("e2", "page", d=-.5); self.play(FadeIn(L2), w2.to("b", 1), run_time=.7); self.close(END, .3)
