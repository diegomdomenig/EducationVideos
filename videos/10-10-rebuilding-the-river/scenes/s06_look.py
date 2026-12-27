"""10.10, scene 6: every floor's stream is kept on its own, and a higher floor looks back at all of them."""
from kit import *

T = dict(a1=0.4, b1=10.3, c1=26.8, c2=34.5)
END = 44.9
MUSIC = [(0, .45), (6, .9), (10, .5), (20, .75), (27, .45), (40, .5), (44, .3)]
SHARE = np.array([.71, .05, .03, .06, .02, .04, .02, .03, .01, .03]); PX = (-5.75, -1.65)


class Balconies(Canvas):
    """Ten floors, two to a row, each with its own drawing. A higher floor at the right throws light on them and takes from each by its share."""
    base = dict(n=0., q=0., beam=0., scores=0., soft=0., clear=0., pulse=0.); WX, WY = 4.35, .35
    at = staticmethod(lambda i: (PX[i % 2], -3.12 + 1.56 * (i // 2)))
    def draw(self, g, v, t):
        gravel(g, .3)
        for r in range(6): slab(g, -7.3, 1.0, -3.9 + 1.56 * r, .12)
        xs = np.linspace(-4.3, 4.3, 24)
        w = SHARE * v["soft"] + .1 * (1 - v["soft"])
        if v["beam"] > .01:
            for i in np.argsort(w):
                x, y = self.at(i); beam(g, (self.WX - 1.9, self.WY + 1.2 - .25 * (9 - i)), (x + .66, y), min(1, .35 + 2.2 * w[i]) * (1 if v["soft"] < .5 or w[i] > .04 else .6), .05 + .42 * w[i], .8, float(np.clip(v["beam"] * 1.6 - .06 * (9 - i), 0, 1)))
        for i in range(10):
            a = float(np.clip(v["n"] - i, 0, 1)); x, y = self.at(i)
            if a < .01: continue
            s = (-1, 1)[i % 2]; picture(g, PICS[i], x + (1 - a) * -s * 1.2, y, 1.32, t, a, i, C["gold"] if v["soft"] > .5 and i == 0 else None, .15, 1 - .45 * v["soft"] * (i > 0))
        z = blend(np.full(10, .1)) * (1 - v["clear"]) + blend(SHARE) * v["clear"] ; f = max(v["beam"], .0)
        g.rect(self.WX - 2.35, self.WY - 2.35, self.WX + 2.35, self.WY + 2.35, C["panel"], v["q"], .1, .25); picture(g, z * f, self.WX, self.WY, 4.5, t, v["q"], 5, C["orange"], .2)


class Many(Canvas):
    """A hundred thousand words as points, and ninety-three floors as bars."""
    base = dict(words=0., floors=0., x=2.4)
    def setup(self): r = np.random.default_rng(5); n = 100000; self.x, self.y, self.o, self.h = -6.8 + 8.8 * r.random(n), -3.0 + 6.0 * r.random(n), r.random(n), r.random(n)
    def draw(self, g, v, t):
        s = self.o < v["words"]; g.dots(self.x[s] + v["x"], self.y[s], C["ink"], .14 + .32 * self.h[s] ** 4, 1.0, .06); g.rect(-6.9 + v["x"], -3.1, 2.1 + v["x"], 3.1, C["ink"], 0, 0, .1, C["pale"], .035, min(1, v["words"] * 3))
        for i in range(int(93 * v["floors"])): y = -3.0 + 6.0 * i / 93; g.rect(3.3, y + .012, 6.4, y + .053, C["mid"], 1, .35, .01)


class Heaps(Canvas):
    """The 93 floors of the giant as drawings, in seven heaps of twelve and one of nine. pile: each heap is added up."""
    base = dict(n=0., pile=0., beam=0.); X = staticmethod(lambda k: -5.95 + 1.70 * k)
    def setup(self): self.sums = [PICS[[(k * 12 + i) % 60 for i in range(12 if k < 7 else 9)]].mean(0) for k in range(8)]
    def draw(self, g, v, t):
        gravel(g, .3); p = v["pile"]; yb = -2.35
        for k in range(8):
            for i in range(12 if k < 7 else 9):
                if k * 12 + i >= v["n"] * 93: continue
                x = self.X(k) + (-.39, .39)[i % 2] * (1 - ease(0, .9, p)); y = -2.55 + .8 * (i // 2); a = 1 - ease(.55, 1, p); picture(g, PICS[(k * 12 + i) % 60], x, y + (yb - y) * ease(0, .9, p), .72 + .5 * ease(0, .9, p), t, a, i, None, .05)
            if p > .5: picture(g, self.sums[k], self.X(k), yb, 1.52, t, ease(.5, 1, p), k)
        if v["beam"] > .01:
            for k in range(8): beam(g, (0, 2.3), (self.X(k), yb + .85), .85, (.07, .05, .12, .06, .09, .05, .16, .22)[k], .8, v["beam"])
        g.disc(0, 2.3, .5, C["orange"], ease(.0, .6, v["beam"]), .8)


class LookScene(S):
    sid, T = "s06", T
    def construct(self):
        c = Balconies(); ill = tag("illustration").shift(RIGHT * 8.15); self.play(c.come(.25), FadeIn(ill), run_time=.25); self.play(c.to("n", 10, rate_func=linear), run_time=self.left("a1", "own", d=.2)); self.on("a1", "higher", d=-.2); h = label("a higher floor", c.WX, 3.05, 46, ORANGE_); self.play(c.to("q", 1), FadeIn(h), run_time=.4)
        self.on("a1", "looks", d=-.15); self.play(c.to("beam", 1, rate_func=smooth), run_time=2.4)
        self.on("b1", "question", d=-.15); q = plate("Who has the cup?", c.WX, -2.75, 40, ORANGE_, ORANGE_); self.show(q, t=.25); self.on("b1", "softmax", d=-.1); self.play(c.to("soft", 1), run_time=1.0)
        self.on("b1", "shares", d=-.1); pc = VGroup(*[plate(f"{100 * s:.0f}%", c.at(i)[0] + (1.62 if i == 0 else 1.25 if i % 2 == 0 else -1.25), c.at(i)[1] + .15, 42 if i == 0 else 28, GOLD if i == 0 else INK) for i, s in enumerate(SHARE)]); self.show(pc, t=.3); self.on("b1", "cup", d=-.3); self.play(c.to("clear", 1), run_time=.9)
        self.on("b1", "moonshot", d=-.2); self.off(q, h, t=.2); n = label("attention residuals", c.WX, 3.05, 42, GOLD); self.show(n, t=.25); self.on("b1", "march", d=-.1); d = label("Moonshot, March 2026", c.WX, -2.85, 33, INK); self.show(d, src("Kimi Team 2026"), t=.25)
        self.until(T["c1"] - .3); m = Many(words=.25); self.swap(m); self.play(m.to("words", 1), run_time=.8); self.on("c1", "hundred", d=-.1); a = plate("100,000 words", 0, 0, 80); self.show(a, t=.25); self.on("c1", "even", d=-.2); self.play(m.to("x", .2), a.animate.shift(LEFT * 2.2), run_time=.6); self.play(m.to("floors", 1), run_time=.9); self.on("c1", "k3", d=-.1); b = label("Kimi K3", 4.85, 3.25, 44, INK); self.show(b, t=.2); self.on("c1", "ninety-three", d=-.1); e = plate("93 floors", 4.85, 0, 48); self.show(e, t=.2)
        self.until(T["c2"] - .3); p = Heaps(n=.14); self.swap(p); self.play(p.to("n", 1), run_time=1.1); self.on("c2", "adds", d=-.1); self.play(p.to("pile", 1), run_time=.75); self.on("c2", "twelve", d=-.1); L = label("12 floors each, 9 in the last", 0, -3.6, 34, SOFT); self.show(L, tag("illustration"), t=.25); self.on("c2", "looks", d=-.1); self.play(p.to("beam", 1), run_time=.9); self.on("c2", "eight", d=-.1); e = label("8 small heaps", -4.25, 2.9, 54, GOLD); self.show(e, t=.25); self.close(END, .35)
