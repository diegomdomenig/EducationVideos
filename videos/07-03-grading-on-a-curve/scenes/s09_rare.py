"""7.3, scene 9: why seven times as much, and every token gets it."""
from kit import *

T = dict(a1=0.5, b1=17.2, c1=27.1)
END = 33.9
MUSIC = [(0, .5), (12, .7), (17, .5), (26, .6), (30, .8), (36, .5)]
RW_ = np.random.default_rng(7).uniform(.35, 1.0, (60, 9))


def working(m, c, v):
    """A page of working, token by token. n: how many lines are written. lit: how many tokens carry the weight. up: how far it has scrolled."""
    a = v["a"]; x0, x1 = -3.6, 5.9; gap = .55; box(c, (x0 + x1) / 2, 0, x1 - x0 + .7, 9.4, .1, "#171B27", a, EDGE, .04); seen = 0
    for l in range(60):
        y = 3.2 - gap * l + v["up"]; f = clip01(v["n"] - l); x = x0
        if f <= 0: break
        for q in RW_[l]:
            w = q * 1.5
            if x + w > x1 + .1 or x > x0 + f * (x1 - x0): break
            on = clip01(v["lit"] - seen); seen += 1
            if -4.4 < y < 4.4: on > .01 and glow(c, x + w / 2, y, .6, COIN, .20 * on * a); rect(c, x, y - .15, w - .12, .30, "#%02x%02x%02x" % tuple((255 * mix(rgb("#7C8496"), rgb(COIN), on)).astype(int)), a)
            x += w
    k = a * v["clock"]
    if k > .01:
        x, y, r = -5.45, -1.6, 1.05; glow(c, x, y, 1.9, INK, .18 * k); disc(c, x, y, r, "#262C3B", k); ink(c, SOFT, k); c.set_line_width(.08); c.arc(x, y, r, 0, 7); c.stroke(); [stroke(c, [(x + .82 * r * np.cos(z), y + .82 * r * np.sin(z)), (x + .93 * r * np.cos(z), y + .93 * r * np.sin(z))], .05, SOFT, k) for z in np.arange(12) * np.pi / 6]
        for s, L, w in ((3.2, .78, .07), (.27, .5, .11)): z = np.pi / 2 - s * m.time; stroke(c, [(x, y), (x + L * r * np.cos(z), y + L * r * np.sin(z))], w, INK, k)


class Rare(VoiceScene):
    T, sid = T, "s09_rare"
    def construct(self):
        D = Stand(gl=.72, gr=.72, xl=-3.45, xr=3.45, yl=-2.6, yr=.1, u=1.42 / SPREAD * .92, l=0., r=0.); P = [plate("5 × 3 + 7 = 22", x, 0, 58, COIN).scale(1.0) for x in (-3.45, 3.45)]; self.play(*[FadeIn(q) for q in P], run_time=.4); w = [num("+2.65", -3.45, 1.35, 96, COIN), num("+0.38", 3.45, 1.35, 60, COIN)]; self.on("a1", "worth", d=-.4); self.go(*[FadeIn(q, shift=UP * .2) for q in w], t=.4); self.on("a1", "seven", d=-.2); self.go(Indicate(w[0], scale_factor=1.25), t=.8)
        self.on("a1", "one", d=-.3); self.add(D); self.play(P[0].animate.scale(.8).move_to([-3.45, 3.0, 0]), P[1].animate.scale(.8).move_to([3.45, 3.0, 0]), w[0].animate.scale(.62).move_to([-1.75, 1.1, 0]), w[1].animate.scale(.95).move_to([5.2, 1.5, 0]), D.to("l", 1.), run_time=.6); self.on("a1", "hardly", d=-.1); self.play(D.to("u", 3.0, rate_func=there_and_back), run_time=.9); self.on("a1", "other", d=-.2); self.play(D.to("r", 1.), D.to("l", .4), run_time=.5); self.on("a1", "nearly", d=-.1); self.play(D.to("u", 3.0, rate_func=there_and_back), run_time=.9)
        self.on("a1", "good", d=-.3); self.play(D.to("l", .4), D.to("r", .4), *[Indicate(q, scale_factor=1.1) for q in P], run_time=.7); self.on("a1", "rare", d=-.5); self.play(D.to("l", 1.), D.to("r", 1.), D.to("fl", 1.), D.to("fr", 1.), run_time=.5); self.go(*[Indicate(q, scale_factor=1.2) for q in w], t=.5); self.on("a1", "right", 1, d=-.2); n = [num(s, x, 2.65, 106, COIN) for s, x in (("rare", -3.45), ("common", 3.45))]; self.go(*[FadeOut(q) for q in P], t=.2); self.play(*[FadeIn(q, scale=.85) for q in n], run_time=.35)
        # ---- every token
        self.until(self.T["b1"] - .2); W = Painted(working, a=0., n=13., lit=0., up=0., clock=0.); self.add(W); g = num("+2.65", -5.5, 1.2, 64, COIN); self.swap([D.to("a", 0.), *[FadeOut(q) for q in (*n, *w)]], [W.to("a", 1.), FadeIn(g)], .45); self.remove(D); self.on("b1", "every", d=-.3); self.play(W.to("lit", 170.), run_time=self.left("b1", "line", d=.3, least=2.), rate_func=linear); self.on("b1", "nobody", d=-.1); self.go(Indicate(g, scale_factor=1.08), t=.6)
        self.on("b1", "long", d=-.3); self.play(W.to("n", 26.), W.to("up", 7.), run_time=self.left("b1", "write", d=.6, least=2.), rate_func=smooth)
        # ---- as long as it likes
        self.until(self.T["c1"] - .1); self.play(FadeOut(g), W.to("clock", 1.), W.to("n", 58.), W.to("up", 25.2), run_time=3.0, rate_func=rate_functions.ease_in_quad); E = ending("Next", "The Model That", "Stopped to Think"); self.swap([W.to("a", 0.)], [FadeIn(E, shift=UP * .2)], .6); self.remove(W); self.finish(END, .5)
