"""7.4, scene 5: the shot to remember. The ribbon doubles and doubles, and the wall of thirty questions gains four or five cards a time."""
from kit import *

T = dict(a1=0.4, b1=12.3, c1=20.4, d1=29.2)
END = 37.9
MUSIC = [(0, .3), (6, .3), (12, .5), (18, .6), (24, .75), (29, .5), (36, .3)]
STOPS = [(1., 4), (2., 9), (4., 13), (7.3, 17), (8.5, 17)]; _o = np.random.default_rng(30).permutation(30); RANK = np.empty(30, int); RANK[_o] = np.arange(30)          # which cards light up is our choice


class Wall(Painted):
    """len: thousands of tokens so far; wide: width of a thousand tokens on screen; lit: how many cards are on; turn: circles in the ribbon; parts: each stretch gets its own frame"""
    def __init__(self): super().__init__(Wall.paint, z=-5, a=1., cards=0., len=0., wide=5.6, lit=0., parts=0., hold=0., now=-1.)
    def left(self): return min(0., 5.6 + 6.3 - self["len"] * self["wide"])          # the camera follows the ribbon's end
    def X(self, q): return -6.3 + self.left() + q * self["wide"]
    def paint(self, c, v):
        a, t = v["a"], self.time; night(c, a)
        for i in range(30):
            f = sm(0, 1, clip01((v["cards"] - i) / 1.5)); x, y = -6.03 + 1.34 * (i % 10), 2.98 - 1.13 * (i // 10); r = RANK[i]; on = clip01(v["lit"] - r); new = on * clip01(1 - abs(v["now"] - (0 if r < 4 else 1 if r < 9 else 2 if r < 13 else 3)))
            if f < .01: continue
            if on > .01: glow(c, x, y, 1.05, GOLD if new > .3 else INK, (.16 + .28 * new) * on * a)
            box(c, x, y - 1.1 * (1 - f), 1.18, .98, .1, "#222838", a * f, "#59617A", .035)
            if on > .01: box(c, x, y, 1.18, .98, .1, GOLD if new > .3 else INK, a * on)
            k = "#8A93A8" if on < .5 else "#7A6B34" if new > .3 else "#8D92A0"; [rect(c, x - .42, y - 1.1 * (1 - f) + .26 - .2 * q, .84 * w, .07, k, a * f * (1 - .8 * on * (q > 0))) for q, w in enumerate((1, .85, .6))]
            if on > .3: tick(c, x, y - .10, .22 * min(1, on * 1.3), a * on, .10, "#1B1F2B")
        x1 = self.X(v["len"]); y = -2.0
        if v["len"] > .001:
            tape(c, self.X(0), x1, y, .95, a, t, max(.10, .11 * v["wide"]))
            for (p, _), (q, _) in zip([(0., 0)] + STOPS, STOPS):
                if q <= v["len"] + .01: x = self.X(q); stroke(c, [(x, y - .48), (x, y - .78)], .06, INK, a); x > -7 and stroke(c, [(x, y - .48), (x, y + .48)], .05, TILE2, a)
                if v["parts"] > .01 and p < v["len"]: x0, x2 = self.X(p), min(self.X(q), x1); ink(c, GOLD, v["parts"] * a); c.set_line_width(.06); c.rectangle(x0 + .03, y - .50, x2 - x0 - .06, 1.0); c.stroke()
    def stops(self, names): return VGroup(*[pinned(s, (lambda q=q: (self.X(q), -3.08, 1, self["a"] * clip01((self["len"] - q + .03) * 30) * clip01((self.X(q) + 6.6) * 4) * clip01((6.4 - self.X(q)) * 4))), 40, INK) for (q, _), s in zip(STOPS, names) if s])


class Doubling(VoiceScene):
    T = T
    def construct(self):
        P = Wall(); src = source("s1: Muennighoff et al. 2025, Fig. 4, read off the figure"); hd = plate("30 exam questions", 0, -1.6, 76); self.play(FadeIn(P), FadeIn(src), P.to("cards", 2., rate_func=linear), run_time=.3); self.play(P.to("cards", 9., rate_func=linear), run_time=1.1); nu = plate("an axis with numbers", 0, -1.6, 66, GOLD, GOLD); self.play(FadeIn(nu), P.to("cards", 11.4, rate_func=linear), run_time=.35); self.play(P.to("cards", 25., rate_func=linear), run_time=self.left("a1", 3.75)); self.play(FadeOut(nu), P.to("cards", 27., rate_func=linear), run_time=.25); self.play(FadeIn(hd), P.to("cards", 31.6, rate_func=linear), run_time=.7); self.on("a1", 5.4); st = P.stops(["1,000 tokens", "2,000", "4,000", "7,300", "8,500"]); self.add(st)
        cnt = lambda s, col=GOLD: plate(s, 0, -.62, 52, col, col); self.play(FadeOut(hd), run_time=.25); self.play(P.to("len", 1., rate_func=linear), run_time=self.left("a1", 9.5)); c1 = cnt("4 of 30"); P.set(now=0.); self.play(P.to("lit", 4.), FadeIn(c1), run_time=.6)
        self.on("b1", -.1); self.play(P.to("len", 2.), run_time=1.2); c2 = cnt("9   (+5)"); P.set(now=1.); self.play(P.to("lit", 9.), FadeOut(c1), FadeIn(c2), run_time=.9); self.on("b1", 4.7); self.play(P.to("len", 4., rate_func=linear), run_time=1.7); c3 = cnt("13   (+4)"); P.set(now=2.); self.play(P.to("lit", 13.), FadeOut(c2), FadeIn(c3), run_time=.6)
        self.on("c1", .9); self.play(P.to("len", 5.3, rate_func=linear), run_time=1.0); w = []
        self.on("c1", 2.2); w1 = plate("Wait", 5.0, -2.0, 48, GOLD, GOLD); self.play(FadeIn(w1, shift=DOWN * .5), run_time=.25); self.play(w1.animate.shift(LEFT * 12), P.to("len", 6.6, rate_func=linear), run_time=1.3); self.remove(w1); w2 = plate("Wait", 5.0, -2.0, 48, GOLD, GOLD); self.play(FadeIn(w2, shift=DOWN * .5), run_time=.25); self.play(w2.animate.shift(LEFT * 5), P.to("len", 7.3, rate_func=linear), run_time=.9); self.play(FadeOut(w2), run_time=.2); c4 = cnt("17   (+4)"); P.set(now=3.); self.play(P.to("lit", 17.), FadeOut(c3), FadeIn(c4), run_time=.8)
        # ---- a little further, then the whole ribbon at once
        self.on("d1", .1); self.play(P.to("len", 8.5, rate_func=linear), run_time=1.0); c5 = cnt("still 17", INK); self.play(FadeOut(c4), FadeIn(c5), run_time=.35); P.set(now=-1.); self.on("d1", 2.5); g = [pinned(s, (lambda q=q: (P.X(q), -.95, 1, P["parts"])), 56, GOLD) for s, q in (("4", .5), ("+5", 1.5), ("+4", 3.), ("+4", 5.65), ("0", 7.9))]; one = pinned("1,000", lambda: (P.X(1.), -3.08, 1, P["parts"]), 40); self.add(*g, one); self.play(FadeOut(c5), FadeOut(st[0]), FadeOut(st[1]), run_time=.25); self.play(P.to("wide", 1.42), P.to("parts", 1.), run_time=1.5); self.finish(END)
