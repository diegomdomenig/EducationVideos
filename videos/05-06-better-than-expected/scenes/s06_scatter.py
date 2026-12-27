"""5.6, scene 6: what a baseline does and doesn't do. No error to correct, only scatter; and not always less of it."""
from kit import *

T = dict(a1=0.5, b1=13.7, c1=24.8)
END = 32.8
MUSIC = [(0, .35), (6, .5), (12, .55), (15, .4), (22, .75), (26, .4), (30, .7)]
PB = np.array([.93, .05, .02]); SEQ = np.random.default_rng(0).choice(3, 100, p=PB); TRI = np.array([[0, .45], [-2.9, -2.95], [2.9, -2.95]])


def pair(m, c, v):
    """The burst twice, without and with the average taken off. The dashed arrow is the same in both."""
    a = v["a"]; q = spot(P0); z = 2.3
    if a < .005: return
    for s, (x0, x1) in enumerate(((-7.12, -.06), (.06, 7.12))):
        O = np.array([(-3.4, 3.7)[s], -.55]); W = (CLOUD * (SCORE + (10. if s == 0 else -.45))) @ (EYE - P0) @ CORNERS * z; c.save(); c.rectangle(x0, -4, x1 - x0, 8); c.clip(); net(c, O + (CORNERS - q) * z, .7 * a, 20)
        for k in range(200): p = (m.time / 2.6 + .618034 * k) % 1; f = 1 - (1 - min(1., 4 * p)) ** 3; arrow(c, O, O + W[k] * v["on"] * f, .045, INK, (.5 + .25 * v["hot"] * (s == 0)) * min(1., 5 * (1 - p)) * a, .28)  # each arrow shoots out, fades and comes again
        if v["up"] > .01: u = (TRUE @ CORNERS) * z * v["up"]; arrow(c, O, O + u, .20, BG, .8 * a, .6); arrow(c, O, O + u, .14, GOLD, a, .55, dash=True)
        light(c, *O, .18, INK, a); c.restore()
    stroke(c, [(0, -4), (0, 4)], .03, EDGE, a)


def near(m, c, v):
    """A model that's right 93 times in 100, scored 1 or 0. Its last hundred throws, without a baseline and with the average."""
    a, n = v["a"], v["n"]
    if a < .005: return
    for s, x in enumerate((-3.5, 3.5)):
        C = TRI + np.array([x, 0]); q = PB @ C; net(c, C, a)
        for k in range(int(np.ceil(n))):
            j = SEQ[k]; r = (1. if j == 0 else 0.) - (0. if s == 0 else .93); w = .62 * r * (C[j] - q); f = min(1., n - k); new = max(0., 1 - (n - k) / 6)
            if j > 0 and s == 1: arrow(c, q, q + w * f, .10, WRONG, (.65 + .35 * new) * a, .36)
            elif j == 0 and s == 0: arrow(c, q, q + w * f * 1.0, .08, INK, .5 * a, .2)
        light(c, *q, .13, INK, a)
        for k in range(int(n)):                                       # a tally of the throws under each triangle
            j = SEQ[k]; X, Y = x - 2.87 + .115 * (k % 50), -3.40 - .26 * (k // 50); rect(c, X, Y, .08, .20, "#FFDF6B" if j == 0 else WRONG, a)
    stroke(c, [(0, -3.7), (0, 2.6)], .03, EDGE, a)


class Scatter(VoiceScene):
    T, sid = T, "s06_scatter"
    def construct(self):
        pg = VGroup(sheet(11.4, 6.3), typed(["Williams, 1992"], -5.1, 2.35, 34, color=PENCIL), ink_lines(10.2, 2, .30, .8).move_to([0, 1.65, 0]), label("Δw  =  α ( r − b ) e", 0, .15, 80, PENCIL, "BOLD"), typed(["b is a reinforcement baseline"], -5.1, -1.5, 46, color=PENCIL), ink_lines(10.2, 3, .30, .5).move_to([0, -2.35, 0])); hl = Rectangle(width=6.2, height=.72, stroke_width=0, fill_color=GOLD, fill_opacity=.8).move_to([.6, -1.40, 0]).set_z_index(.5); pg[3].set_z_index(1); pg[4].set_z_index(1); hl.move_to([(pg[4][0][4].get_left()[0] + pg[4].get_right()[0]) / 2, pg[4].get_center()[1], 0]).stretch_to_fit_width(pg[4].get_right()[0] - pg[4][0][4].get_left()[0] + .25)
        src = source("Williams 1992, Machine Learning 8, section 4"); self.play(FadeIn(pg, shift=UP * .3), FadeIn(src), run_time=.45); self.on("a1", "number", d=-.2); self.play(swipe(hl), run_time=.6)
        self.on("a1", "easy", d=-.1); M = Painted(pair, a=0., on=1., up=0., hot=0.); self.add(M); h = VGroup(plate("no baseline", -5.3, 3.4, 40), plate("minus the average", 5.0, 3.4, 40, GOLD, GOLD)); self.play(FadeOut(pg), FadeOut(hl), FadeOut(src), M.to("a", 1.), FadeIn(h), run_time=.5); self.on("a1", "average", d=-.2); self.play(M.to("up", 1.), run_time=.7); ok = plate("same on average", 0, -3.4, 46, GOLD, GOLD); self.on("a1", "right", d=-.2); self.go(FadeIn(ok), t=.3); self.on("a1", "take", d=-.3); sc = plate("scatter", -5.6, -3.4, 46, INK); self.play(M.to("hot", 1.), FadeIn(sc), run_time=.4)
        # ---- when it adds scatter
        self.until(self.T["b1"] - .1); N = Painted(near, live=False, a=0., n=0.); self.add(N); h2 = VGroup(plate("no baseline", -3.5, 3.4, 40), plate("minus the average", 3.5, 3.4, 40, GOLD, GOLD)); self.play(*[FadeOut(x) for x in (h, ok, sc)], M.to("a", 0.), N.to("a", 1.), FadeIn(h2), run_time=.45); self.remove(M); self.on("b1", "nearly", d=-.3); r = label("right 93 times in 100", -3.5, 2.35, 40, SOFT); self.go(FadeIn(r), t=.3); self.play(N.to("n", 100.), run_time=self.left("b1", "rare", d=.2), rate_func=linear); w = VGroup(plate("hardly any scatter", -3.5, 1.45, 40), plate("rare misses, hard pushes", 3.5, -2.1, 36, WRONG, WRONG)); self.on("b1", "miss", d=-.1); self.go(FadeIn(w), t=.3)
        # ---- the gift drops out
        self.until(self.T["c1"] - .1); L = Level(a=0., s=4.4, y=-.1, w=1., cut=.95); self.add(L); nm = VGroup(*[label(s, LX[k], -3.6, 50, GOLD if k == 0 else INK, "BOLD") for k, s in enumerate(ANSWERS)]).set_z_index(7); left = VGroup(label("+0.55", LX[0], 2.5, 52, GOLD, "BOLD"), label("+0.05", LX[1], .32, 52, INK, "BOLD"), label("−0.45", LX[2], -2.55, 46, WRONG, "BOLD")).set_z_index(7); G = [plate(s, 4.6, 3.1, 60, GOLD, GOLD) for s in ("gift  +10", "gift  +50", "gift  +1,000")]; W = [VGroup(label("average", 5.6, .95, 36, WATER), label(s, 5.55, .32, 38, WATER, "BOLD")) for s in ("10.45", "50.45", "1,000.45")]
        self.play(*[FadeOut(x) for x in (r, w, h2)], N.to("a", 0.), L.to("a", 1.), *[FadeIn(x) for x in (nm, left, G[0], W[0])], run_time=.45); self.remove(N); self.on("c1", "generous", d=-.3); self.out(G[0], W[0], t=.15); self.go(FadeIn(G[1], shift=UP * .3), FadeIn(W[1]), t=.25); self.on("c1", "calculator", d=.0); self.out(G[1], W[1], t=.15); self.go(FadeIn(G[2], shift=UP * .3), FadeIn(W[2]), t=.25); self.on("c1", "drops", d=-.2); self.play(LaggedStart(*[Indicate(m, scale_factor=1.25, color=c_) for m, c_ in zip(left, (GOLD, INK, WRONG))], lag_ratio=.15), run_time=.9); self.finish(END)
