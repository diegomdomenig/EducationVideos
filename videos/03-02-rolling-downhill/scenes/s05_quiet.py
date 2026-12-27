"""3.2, scene 5: why so loud, why so quiet? Because words are common or rare."""
from kit import *

T = dict(a1=0.5, a2=10.2, b1=20.4, b2=27.4, c1=38.1, c2=44.4, d1=56.3, e1=59.4, e2=72.0, f1=75.0)
END = 81.0
MUSIC = [(0, .45), (18, .5), (27, .4), (33, .15), (37, .45), (52, .35), (58, .15), (60, .5), (68, .12), (71.8, .8), (75, .3)]
ROWS = ["the", "of", "and", "water", "river", "seven", "bread", "lantern", "ferret"]; RATE = [6., 4., 3.4, .5, .3, .34, .16, .05, 0]
_r = np.random.default_rng(8); CELL = _r.uniform(.12, 1, (9, 26)) ** 1.6; Y = lambda i: 3.05 - .76 * i
HITS = [np.sort(_r.uniform(0, 26, _r.poisson(26 * q))) if q else np.array([]) for q in RATE]; HITS[7] = np.array([14.])
NW, NH = 1024, 512; FX, FY, FW = -6.15, -2.45, 12.3; FH = FW / 2
_ids = _r.permutation(NW * NH); THE, FERRET = _ids[:20000], (331, 777)


def table(m, c, v):
    """The word table: a row of weights for every word. Blame flies in from the right whenever the row's own word was the right answer."""
    t = m.time; a = v["a"]
    for i in range(9):
        y = Y(i); d = t - HITS[i][HITS[i] < t]; hot = min(1, float(np.exp(-d / .35).sum())) * v["go"] if len(d) else 0; pick = v["pick"] > .01 and i == 8
        for j in range(26): rect(c, -3.5 + .27 * j, y - .22, .23, .44, rgb(SLATE) * (.5 + .4 * CELL[i, j]) * (1 - hot) + rgb(INK) * (.35 + .65 * CELL[i, j]) * hot, a * v["in"])
        for q in d[d < .5] if v["go"] > .1 else []: x = 6.9 - 3.0 * ease(0, .5, q); arrow(c, (x + 1.1, y), (x, y), .12, INK, a * v["go"] * (1 - ease(.38, .5, q)), .36)
        if pick: ink(c, GOLD, v["pick"]); c.set_line_width(.05); c.rectangle(-3.62, y - .32, 7.2, .64); c.stroke()
    if v["one"] > .01: y = Y(4); x = 7.4 - 3.5 * v["one"]; arrow(c, (x + 2.2, y), (x, y), .22, INK, a, .55)


class Field(ImageMobject):
    """Half a million words, one speck each. the: how many of the 20,000 are lit."""
    def __init__(self):
        self.base = np.clip(46 + 26 * _r.normal(0, 1, (NH, NW)), 20, 110).astype(np.uint8); super().__init__(self.pic(0)); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"]); self.height = FH; self.width = FW; self.move_to([0, FY + FH / 2, 0]).set_z_index(-4)
    def pic(self, f):
        p = np.zeros((NH, NW, 4), np.uint8); p[..., 0] = self.base * .82; p[..., 1] = self.base * .9; p[..., 2] = np.minimum(self.base * 1.15, 255); p[..., 3] = 255; k = THE[:int(f * len(THE))]; p[k // NW, k % NW, :3] = 245; y, x = FERRET; p[y % NH, x, :3] = (255, 230, 128); return p
    def show(self, f): self.pixel_array = self.pic(f); return self


def shares(m, c, v):
    """Both words' blame, before and after it is shared out over half a million words."""
    a = v["a"]; s = v["s"]; arrow(c, (-5.6, 1.1), (-5.6 + 10.6, 1.1), .34, INK, a * v["on"], .9)
    n = 6.8 * (1 - s) ** 2; arrow(c, (-5.6, -1.6), (-5.6 + n + .02, -1.6), max(.34 * (1 - s), .02), GOLD, a, .9 * (1 - .6 * s)); disc(c, -5.6, -1.6, .045, GOLD, a * s); glow(c, -5.6, -1.6, .5, GOLD, a * .5 * s * (1 + .3 * np.sin(5 * m.time)))


def zipf(m, c, v):
    """How often each word turns up, the commonest first. n: how many words fit on the screen."""
    n = v["n"]; a = v["a"]; w = 11.6 / n; k = np.arange(1, int(min(n, 900)) + 2)
    for i in k:
        x = -5.8 + (i - 1) * w
        if x < 5.8: h = 4.9 / i; rect(c, x, -2.2, max(min(w * .8, 5.8 - x), .012), max(h, .06), rgb(INK) * (1 - v["t"] * ease(8, 20, i)) + rgb(GOLD) * v["t"] * ease(8, 20, i), a * (1 if i > 3 else 1))


class Quiet(VoiceScene):
    T, sid = T, "s05_quiet"
    def construct(self):
        P = Painted(table, a=1., go=0., one=0., pick=0., **{"in": 0.}); self.add(P); ill = tag(); W = VGroup(*[label(w, -4.7, Y(i) - .11, 32).set_x(-3.85, RIGHT) for i, w in enumerate(ROWS)]); self.play(P.to("in", .8), FadeIn(W), FadeIn(ill), run_time=.5); self.play(P.to("go", 1.), run_time=.6); self.on("a1", "others"); self.play(P.to("pick", 1.), W[8].animate.set_color(GOLD), run_time=.4)
        self.on("a1", "think"); self.play(P.to("go", 0.), P.to("pick", 0.), W[8].animate.set_color(INK), P.to("in", 1.), run_time=.6); self.on("a1", "row"); self.play(*[q.animate(rate_func=there_and_back).set_color(GOLD) for q in W], run_time=1.2)
        self.on("a2", "own"); ra = plate("right answer: river", 5.2, Y(4) + .85, 25); self.play(FadeIn(ra), W[4].animate.set_color(GOLD), run_time=.4); self.on("a2", "right"); self.play(P.to("one", 1.), run_time=.5); self.wait(.3); self.play(FadeOut(ra), P.to("one", 0.), W[4].animate.set_color(INK), run_time=.4)
        P.time = 1.; self.on("a2", "which"); self.play(P.to("go", 1.), run_time=.5); self.on("a2", "hardly"); self.play(P.to("pick", 1.), W[8].animate.set_color(GOLD), run_time=.4)
        # ---- one step, half a million words
        self.on("b1", "race", d=-.3); F = Field(); w = [label("one step reads 524,288 words", 0, -3.05, 34)]; self.play(FadeOut(P), FadeOut(W), FadeOut(ill), run_time=.35); self.remove(P); self.play(FadeIn(F, scale=1.06), run_time=.7); self.on("b1", "half", d=-.3); self.play(FadeIn(w[0]), run_time=.4)
        f = ValueTracker(0.); F.add_updater(lambda m: m.show(f.get_value())); src = tag("illustration: counts chosen as an example"); l1 = label("the: 20,000", -2.6, -3.05, 38, INK, "BOLD"); self.on("b2", "the", d=-.1); self.play(FadeOut(w[0]), FadeIn(src), run_time=.3); self.play(f.animate.set_value(1.), FadeIn(l1), run_time=1.6)
        F.clear_updaters(); x = FX + FW * (FERRET[1] + .5) / NW; y = FY + FH * (1 - (FERRET[0] + .5) / NH); ring = Circle(.42, color=GOLD, stroke_width=6).move_to([x, y, 0]).set_z_index(5); g = glow_dot(A(x, y), .06, GOLD).set_z_index(5); l2 = label("ferret: 1", 2.6, -3.05, 38, GOLD, "BOLD"); self.on("b2", "once", d=-.5); self.play(FadeIn(ring, scale=3), FadeIn(g), FadeIn(l2), run_time=.5)
        S = Painted(shares, a=1., s=0., on=0., z=3); self.on("b2", "share", d=-.6); self.play(FadeOut(F), FadeOut(ring), FadeOut(g), l1.animate.move_to([-4.3, 2.1, 0]), l2.animate.move_to([-4.55, -.6, 0]), FadeIn(S), run_time=.5); self.play(S.to("on", 1.), run_time=.4); self.on("b2", "shout", d=-.4); sh = label("÷ 524,288", 3.7, -1.75, 44, GOLD, "BOLD"); self.play(S.to("s", .12, rate_func=there_and_back), run_time=.5); self.play(FadeIn(sh), S.to("s", 1.), run_time=1.3); self.on("b2", "whisper", d=.55)
        # ---- so many of them
        self.until(self.T["c1"] - .2); Z = Painted(zipf, live=False, a=1., n=12., t=0.); zl = VGroup(*[label(w, -5.8 + 11.6 / 12 * (i + .4), -2.65, 24) for i, w in enumerate(["the", "of", "and", "to", "in", "a", "is", "that", "for", "it", "as", "was"])]); yl = label("how often each word turns up", 1.2, 2.3, 34, INK); self.play(FadeOut(S), FadeOut(l1), FadeOut(l2), FadeOut(sh), FadeOut(src), FadeIn(Z), FadeIn(zl), FadeIn(yl), FadeIn(ill), run_time=.45)
        self.on("c1", "rare"); self.play(FadeOut(zl), Z.to("n", 40.), Z.to("t", 1.), run_time=1.2); rr = VGroup(Arrow(A(-4.6, -2.65), A(5.8, -2.65), color=GOLD, stroke_width=6, buff=0, max_tip_length_to_length_ratio=.03), label("rarer and rarer words", .8, -3.2, 32, GOLD)); self.play(FadeIn(rr), run_time=.3); self.on("c1", "there", d=-.3); self.play(Z.to("n", 700.), run_time=1.9, rate_func=rate_functions.ease_in_out_sine)
        # ---- ten equal parts
        self.until(self.T["c2"] - .1); K = Tanks("sgd", -6.2, 6.2, -2.1, 3.1, fill=0.); cut = VGroup(*[RoundedRectangle(width=K.left_(i)[1] + .06, height=5.26, corner_radius=.08, stroke_color=EDGE, stroke_width=3).move_to([K.left_(i)[0] + K.left_(i)[1] / 2, .5, 0]) for i in range(10)]); ten = label("each part: one tenth of the text. One lamp: one word", 0, -3.45, 28, SOFT)
        self.play(FadeOut(Z), FadeOut(yl), FadeOut(rr), run_time=.35); self.remove(Z); self.add(K); self.play(FadeIn(cut, lag_ratio=.05), FadeIn(ten), run_time=.8); mid_ = lambda i: K.left_(i)[0] + K.left_(i)[1] / 2
        self.on("c2", "first"); self.play(K.to("fill", 1.), run_time=.5); n0 = label("2 words", mid_(0) + .05, -2.65, 30, INK, "BOLD"); self.on("c2", "two"); self.play(FadeIn(n0), run_time=.3); self.play(K.to("fill", 9.), run_time=self.left("c2", "last", 0, .1), rate_func=linear); n9 = label("34,187 words", mid_(9) - .6, -2.65, 30, INK, "BOLD"); self.play(K.to("fill", 10.), run_time=1.); self.on("c2", "tens"); self.play(FadeIn(n9), run_time=.3); self.until(self.T["d1"] - .25)
        # ---- two rows of tanks, one for each optimizer
        a, b = Tanks("sgd", -4.5, 6.4, .45, 3.15), Tanks("adam", -4.5, 6.4, -2.95, -.15); q = VGroup(label("plain", -5.65, 1.95, 36, PLAIN, "BOLD"), label("descent", -5.65, 1.5, 24, PLAIN), label("Adam", -5.65, -1.65, 36, INK, "BOLD")); dash = VGroup(*[DashedLine(A(-4.55, z.y(START)), A(6.45, z.y(START)), color=INK, stroke_width=3, dash_length=.12) for z in (a, b)]); ax = VGroup(label("common words", -3.4, -3.42, 24, SOFT), label("rare words", 5.6, -3.42, 24, SOFT)); src = source("values read from Kunstner et al. 2024, Figure 1; lamps: illustration")
        self.play(*[FadeOut(z) for z in (K, cut, ten, n0, n9, ill)], run_time=.3); self.remove(K); self.add(a, b); self.play(FadeIn(q), FadeIn(dash), FadeIn(ax), FadeIn(src), run_time=.4); gold = label("gold: surprise left. Dashed: before training", .3, 3.46, 24, GOLD); self.play(FadeIn(gold), run_time=.3); st = always_redraw(lambda: label(f"step {int(round(a['step'], -2)):,}", -5.65, .75, 26, SOFT)); s2 = always_redraw(lambda: label(f"step {int(round(b['step'], -2)):,}", -5.65, -2.4, 26, SOFT)); self.add(st, s2)
        self.until(self.T["e1"] - .1); self.play(a.to("step", 900.), run_time=self.left("e1", "middle", 0, -.3), rate_func=linear); self.play(a.to("step", 6000.), run_time=self.left("e1", "but", 0, 0), rate_func=linear); self.play(a.to("step", 15000.), run_time=self.left("e1", "model", 0, 0), rate_func=linear); X, w9 = a.left_(9); box = RoundedRectangle(width=w9 + .14, height=2.85, corner_radius=.08, stroke_color=WRONG, stroke_width=6).move_to([X + w9 / 2, 1.8, 0]); self.on("e1", "better", d=-.3); self.play(Create(box), run_time=.5)
        self.until(self.T["e2"] + .05); self.play(b.to("step", 15000.), run_time=2.0, rate_func=rate_functions.ease_in_out_sine)
        self.until(self.T["f1"] - .05); self.play(b.to("light", .3), FadeOut(box), run_time=.4); X0, _ = a.left_(0); self.on("f1", "the", 1); t0 = plate("the", X0 + .5, a.y(6.), 32); self.play(FadeIn(t0), run_time=.3); self.on("f1", "still"); self.play(a.to("pick", 9., run_time=.02)); self.play(FadeIn(box), run_time=.3); self.on("f1", "for", d=.1); t9 = plate("ferret", X + w9 / 2 - .2, 1.95, 32, GOLD, GOLD); self.play(FadeIn(t9, scale=.8), run_time=.4); self.finish(END)
