"""10.4, scene 2: five words on one trip. The trip: 10.1's experiments/door.py. The words and the bars are invented."""
from kit import *

T = dict(a1=0.4, a2=9.9, b1=19.8, b2=26.7, c1=38.4, d1=48.7, d2=59.6)
END = 63.2
MUSIC = [(0.0, 0.4), (10.2, 0.5), (20.4, 0.4), (27.5, 0.6), (38.7, 0.7), (48.9, 0.5), (60.1, 0.3), (63.2, 0.4)]

GUESS = ["until", "it", "was", "full"]; TX = [-5.4, -2.7, 0., 2.7, 5.4]


class Helper(Canvas):
    """The big tower waits in the dark, the small one is quick. head: how high the small one's river is. wake: the big one gets something to do."""
    base = dict(head=0., wake=0.)
    def draw(self, g, v, t):
        tower(g, (-6.85, -1.4, .3, 2.72), t, 6, .4 + .6 * v["wake"], [-3.3], climb(.17 + .83 * v["wake"], 6), wide=.32, feet=.3); h = v["head"]; f = np.exp(-((h * 3 - np.arange(3) - .5) / .5) ** 2) * (0 < h < 1); tower(g, (1.7, -1.4, 6.85, 1.75), t, 3, 1., [4.27], h, flash=np.clip(f, 0, 1), wide=.32, feet=.3)


class Five(Canvas):
    """Five rivers over five tiles, one flash of weights on each floor, and the trip to scale."""
    base = dict(head=0., bar=0., chop=0.)
    def draw(self, g, v, t):
        h = v["head"]; at = h * 5; f = np.exp(-((at - np.arange(5) - .55) / .32) ** 2) * (0 < h < 1); tower(g, (-6.8, -.75, 6.8, 3.55), t, 5, 1., TX, climb(h, 5), flash=np.clip(f, 0, 1), wide=.3, feet=.3)
        if v["bar"] > .01:
            x0, x1, y0, y1 = -6.7, 2.5, -3.45, -2.45; timebar(g, x0, x1, y0, y1, 1., 5 * CHOP / FETCH * v["chop"], 0., t, v["bar"], 1., 0); x = x0 + (x1 - x0) * ((t * .3) % 1); g.line([(x, y0 + .03), (x, y0 + .44)], C["ink"], .04, .6 * v["bar"], .5)


class FiveScene(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Trip(); N = named(m); self.play(m.come(.3), FadeIn(N), run_time=.35); y = label("your word", Trip.MINE[0], 3.5, 34, INK); self.on("a1", "every", d=-.1); self.play(FadeIn(y), run_time=.3); self.on("a1", "door", d=-.1); self.play(Indicate(N[0], 1.2, INK), run_time=.8); self.on("a1", "chef", d=-.1); self.play(Indicate(N[1], 1.2, WARM), run_time=.8); w = plate("waiting", m.X, .3, 32, WRONG, WRONG); self.play(FadeIn(w), run_time=.3)
        self.on("a2", "costs", d=0); self.play(m.to("others", 5), run_time=1.6); st = label("strangers", 3.25, 3.5, 34, SOFT); self.on("a2", "strangers", d=-.2); self.play(FadeIn(st), run_time=.3); self.on("a2", "why", 1, -.1); self.play(m.to("others", 0), FadeOut(w), FadeOut(st), m.to("ghost", 1), run_time=.7); q = label("your next words?", 1.75, 3.5, 34, GOLD); self.on("a2", "your", d=-.2); self.play(FadeIn(q), run_time=.3)
        # ---- a thread from word to word
        self.until(T["b1"] - .3); bye(self); xs = [-5.5, -2.75, 0., 2.75, 5.5]; a = [tok("cup", xs[0], -.3, "ink", 86, 2.2, 2.5)] + [tok("", x, -.3, "blank", 86, 2.2, 2.5) for x in xs[1:]]; self.play(*[FadeIn(o) for o in a], run_time=.35); arcs = [CurvedArrow(A(xs[k] + .12, .98), A(xs[k + 1] - .12, .98), angle=-2.2, color=SOFT, stroke_width=8, tip_length=.34) for k in range(4)]; self.on("b1", "each", d=-.2)
        for c in arcs: self.play(Create(c), run_time=.42)
        self.on("b1", "suppose", d=-.1); l = label("a guess?", 1.4, -2.55, 88, GOLD); self.play(FadeIn(l), *[bump(o, 1.08) for o in a[1:]], run_time=.9)
        # ---- the helper
        self.until(T["b2"] - .3); bye(self); h = Helper(); tl = [tok("cup", TX[0], -2.65, "ink", 58, 1.25, 2.5)] + [tok("", x, -2.65, "blank", 58, 1.25, 2.5) for x in TX[1:]]; L = VGroup(label("the big model", -3.3, 3.5, 40, SOFT), label("the small one", 4.27, 2.45, 44, INK)); self.play(h.come(.3), *[FadeIn(o) for o in tl], run_time=.35); self.play(FadeIn(L), run_time=.3); self.on("b2", "quick", d=-.2); new = []
        for k, s in enumerate(GUESS): p = tok(s, TX[k + 1], -2.65, "pencil", 58, 1.25, 2.5); self.play(h.to("head", 1), FadeOut(tl[k + 1]), FadeIn(p), run_time=.55, rate_func=linear); h.set(head=0. if k < 3 else 1.); new.append(p); self.until(self.t("b2", "quick") + .72 * (k + 1))
        self.on("b2", "wrong", d=-.2); q = VGroup(*[label("?", x, -3.76, 36, GOLD) for x in TX[1:]]); self.play(FadeIn(q), run_time=.3); self.on("b2", "big", d=-.2); self.play(Indicate(L[0], 1.2, INK), h.to("wake", 1), run_time=1.6); self.on("b2", "reading", d=-.2); self.play(Indicate(L[0], 1.1, INK), *[bump(o, 1.08) for o in new], run_time=.9)
        # ---- one trip for five
        self.until(T["c1"] - .3); self.play(FadeOut(q), FadeOut(L), h.gone(.25), run_time=.25); self.remove(h); m = Five(); strip = VGroup(tl[0], *new); self.play(m.come(.3), strip.animate.shift(UP * 1.0), run_time=.45); self.on("c1", "five", d=-.1); five = VGroup(*[SurroundingRectangle(o[0], color=GOLD, buff=.04, corner_radius=.15, stroke_width=4) for o in strip]); self.play(LaggedStart(*[Create(o) for o in five], lag_ratio=.15), run_time=.5); self.on("c1", "all", d=-.2); self.play(FadeOut(five), m.to("bar", 1), m.to("head", 1), run_time=2.0, rate_func=linear)
        self.on("c1", "longer", d=-.2); b = says("4.8 ms, as before", 2.85, -2.85, 32, INK); self.play(FadeIn(b), run_time=.3); self.on("c1", "five", 1, -.2); c = says("5 words: 1.7%", 2.85, -3.4, 32, GOLD); m.set(head=0.); self.play(m.to("chop", 1), FadeIn(c), run_time=.4); self.play(m.to("head", 1), run_time=2.2, rate_func=linear)
        # ---- an opinion at every word, and the chain
        self.until(T["d1"] - .3); bye(self); b = Bars(TX, -1.65, 4.55, 2.4, 6); il = tag(); tl = [tok(s, x, -2.95, "pencil" if k else "ink", 52, 1.1, 2.4) for k, (s, x) in enumerate(zip(["cup"] + GUESS, TX))]; self.play(b.come(.3), *[FadeIn(o) for o in tl], FadeIn(il), run_time=.35); self.play(b.to("up", 5), run_time=self.left("d1", "come", d=.2), rate_func=linear)
        self.on("d1", "each", d=-.2); self.play(b.to("all_", 0), *[b.to(f"chain{k}", 1) for k in range(4)], run_time=.9)
        self.on("d1", "likely", d=-.1); self.play(LaggedStart(*[bump(o, 1.12) for o in tl[1:]], lag_ratio=.35), run_time=1.6)
        self.on("d1", "taking", d=-.35); self.play(tl[2].animate.shift(DOWN * .62).rotate(-.12), *[b.to(f"dark{k}", 1) for k in (2, 3, 4)], tl[3].animate.set_opacity(.25), tl[4].animate.set_opacity(.25), run_time=.45); self.wait(.75); back = [tok(GUESS[k - 1], TX[k], -2.95, "pencil", 52, 1.1, 2.4) for k in (2, 3, 4)]; self.play(*[FadeOut(tl[k]) for k in (2, 3, 4)], run_time=.2); self.play(*[FadeIn(o) for o in back], *[b.to(f"dark{k}", 0) for k in (2, 3, 4)], run_time=.35)
        self.until(T["d2"]); q = plate("which may stay?", 0, 3.42, 46, GOLD, GOLD); self.play(FadeIn(q), run_time=.3); self.play(LaggedStart(*[bump(o, 1.15) for o in (tl[1], *back)], lag_ratio=.25), run_time=1.6); self.close(END, .2)
