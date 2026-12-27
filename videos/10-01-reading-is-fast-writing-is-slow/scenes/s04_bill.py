"""10.1, scene 4: three hundred times as long, five times the price. Times: experiments/door.py. Prices: FACTS.md."""
from kit import *

T = dict(a1=0.4, a2=10.3, b1=20.2)
END = 36.2
MUSIC = [(0, .5), (10, .5), (20, .5), (26, .8), (32, .2), (36, .4)]


class Pages(Canvas):
    """Two pages of 1,000 words: one read in a flash, one written in real time."""
    base = dict(read=0., wrote=0.)
    def draw(self, g, v, t):
        for k, (x0, x1) in enumerate(((-6.75, -.3), (.3, 6.75))):
            b = (x0, -1.95, x1, 3.65); g.rect(x0 - .06, b[1] - .06, x1 + .06, b[3] + .06, C["panel"], 1, 0, .08, C["edge"], .025, 1); i, j = np.mgrid[0:25, 0:40]; q = i * 40 + j; f = np.clip((v["read"] * 1000 if k == 0 else v["wrote"]) - q, 0, 1); new = np.exp(-np.maximum(v["wrote"] - 1 - q, 0) / 9) * f * (v["wrote"] < 999) if k else np.zeros(q.shape); col = C["idle"] * .7 + (C["pale"] * .8 - C["idle"] * .7) * f[..., None]; col = col + (C["gold"] - col) * new[..., None]; g.tiles(col, (x0 + .1, b[1] + .1, x1 - .1, b[3] - .1), .24); g.lampgrid(f * .12 * (1 + .3 * np.sin(t * 2)) + new, b, C["warm"], .6)


class Cells(Canvas):
    """295 cells round one byte. on: the share that has something to do."""
    base = dict(on=0.)
    def draw(self, g, v, t):
        i, j = np.mgrid[0:10, 0:30]; there = i * 30 + j < 295; d = np.hypot(i - 4.5, (j - 14.5) * .9); r = np.argsort(np.argsort(np.where(there, d, 99).ravel())).reshape(d.shape); on = np.clip(1 + v["on"] * 294 - r, 0, 1); one = r == 0; wave = np.exp(-(((t * 7.5) % 19 - d) / 1.1) ** 2) + np.exp(-(((t * 7.5 + 9.5) % 19 - d) / 1.1) ** 2); col = C["idle"] * (1 + .15 * np.sin(t * 1.5 + r) + .9 * wave)[..., None]; col = col + (C["hot"] * (.62 + .38 * wave[..., None]) - col) * on[..., None]; col = np.where(one[..., None], C["gold"], col); col = np.where(there[..., None], col, NIGHT); bx = (-6.7, -2.5, 6.7, 2.3); g.tiles(col, bx, .16); g.lampgrid(on * there * (.25 + .95 * wave), bx, C["warm"], .5)


class Tall(Canvas):
    """One coin beside a stack of n, and a camera that can climb after it."""
    base = dict(a=1., n=5., cam=0., x=0.)
    def draw(self, g, v, t):
        y = -1.75 - v["cam"]; coins(g, -3.5, y, v["a"], 2., .78); coins(g, 3.5, y, v["n"], 2., .78)
        for k in range(26): z = (rnd(4, 26)[k] * 60 - v["cam"] * .5) % 9 - 4.5; g.line([(-7 + 14 * rnd(6, 26)[k], z), (-7 + 14 * rnd(6, 26)[k], z + .5)], C["edge"], .02, .5 * min(1., v["cam"] / 6))


class BillScene(Sc):
    sid, T = "s04", T
    def construct(self):
        p = Pages(); self.play(p.come(.2), run_time=.3); l1 = label("reading a page", -3.52, -2.78, 44, INK); l2 = label("writing a page", 3.52, -2.78, 44, INK); n1 = count(lambda: p["read"] * CHOP, -3.52, -3.65, 54, GOLD, "{:.3f} s"); n2 = count(lambda: p["wrote"] / 1000 * FETCH, 3.52, -3.65, 54, GOLD, "{:.1f} s"); self.play(FadeIn(l1), FadeIn(l2), FadeIn(n1), FadeIn(n2), run_time=.35); p.set(read=1.); self.play(p.to("wrote", 1000), run_time=FETCH, rate_func=linear); n2.clear_updaters(); n1.clear_updaters()
        self.on("a1", "reading", d=-.1); self.play(Indicate(n1, 1.2, GOLD), run_time=.6); self.on("a1", "300", d=-.25); x = plate("about 300 × as long", 0, .85, 60, GOLD, GOLD); self.play(FadeIn(x), run_time=.35)
        self.until(T["a2"] - .3); bye(self); c = Cells(); self.play(c.come(.2), run_time=.3); self.on("a2", "295", d=-.2); h = label("295 things to do for every byte", 0, 2.85, 54, GOLD); self.play(FadeIn(h), c.to("on", 1), run_time=1.0); self.on("a2", "word", d=-.3); self.play(c.to("on", 0), run_time=.9); h2 = label("a word that travels alone: 1", 0, -3.4, 52, INK); self.play(FadeIn(h2), run_time=.35)
        self.until(T["b1"] - .3); bye(self); m = Tall(); L = VGroup(label("read", -3.5, -3.1, 48, INK), label("written", 3.5, -3.1, 48, INK)); d = src("list prices, newest models of OpenAI and Anthropic, prompts of ordinary length, 27 December 2026"); self.play(m.come(.2), FadeIn(L), FadeIn(d), run_time=.35); f = VGroup(label("1", -.95, -1.2, 60, GOLD), label("5", .95, -1.2, 60, GOLD)); self.play(FadeIn(f), run_time=.3)
        self.on("b1", "gap", d=-.2); self.play(FadeOut(L), FadeOut(d), FadeOut(f), run_time=.25); n = count(lambda: m["n"], -.6, .3, 84, GOLD); self.add(n); top = lambda q: max(0., q * .78 - 3.6)
        go = lambda a, b, t: self.play(UpdateFromAlphaFunc(m.v["n"], lambda q, z: (q.set_value(a * (b / a) ** z), m.v["cam"].set_value(top(a * (b / a) ** z)))), run_time=t, rate_func=smooth); go(5., 300., self.left("b1", "300", d=.3)); self.on("b1", "only", d=-.5); go(300., 5., 1.5); n.clear_updaters(); self.play(FadeOut(n), run_time=.2); q = label("?", 0, -.7, 150, GOLD); self.play(FadeIn(L), FadeIn(d), FadeIn(f[0]), FadeIn(f[1]), run_time=.3); self.play(f.animate.shift(DOWN * 0), FadeIn(q.shift(UP * 1.2)), run_time=.35); self.play(Indicate(q, 1.12, GOLD), run_time=1.2); self.play(m.to("n", 5.), Indicate(f[1], 1.2, GOLD), run_time=1.0); self.close(END, .3)
