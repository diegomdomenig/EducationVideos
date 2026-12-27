"""13.3, scene 5: the dive. The curve is a hundred and twenty daisies, and the perfect student is a copying machine."""
from kit import *

T = dict(a1=0.5, b1=11.7, c1=23.7, d1=32.1, e1=46.1)
END = 53.6
MUSIC = [(0, .4), (7.9, .75), (11.5, .5), (19.6, .2), (20, .8), (23.6, .5), (45, .55), (53, .35)]
GRID = [(-5.4 + 1.543 * i, 3.0 - 1.4 * j) for j in range(5) for i in range(8)]


class Pupil(Plain):
    """Her exercise book: an arrow for every place, each of them right. n: how many are ticked."""
    base = Plain.base | dict(n=0., cy=-.35)
    def over(self, g, v, t):
        girl(g, -4.1, -3.55, 2.05, t, book=1.)
        g.rect(-.70, -3.02, 6.38, 3.03, C["inkd"], .28, 0, .08); g.rect(-.8, -2.9, 6.3, 3.15, C["petal"], 1, .04, .08); [g.line([(-.6, 2.72 - .5 * k), (6.1, 2.72 - .5 * k)], C["skyt"], .02, .8, 0) for k in range(11)]; r = np.random.default_rng(5)
        for k in range(20):
            x, y = .15 + 1.32 * (k % 5), 2.46 - 1.46 * (k // 5); a = sm(0, .5, v["n"] * 20 - k); b = sm(.4, 1, v["n"] * 20 - k); q = math.atan2(-.2 - y, 2.8 - x) + .25 * r.normal() + .08 * math.sin(t * 2 + k)
            if a > .01: g.disc(x - .34 * math.cos(q), y - .34 * math.sin(q), .07, C["inkd"], a, 0); arrow(g, x - .34 * math.cos(q), y - .34 * math.sin(q), x - .34 * math.cos(q) + .78 * a * math.cos(q), y - .34 * math.sin(q) + .78 * a * math.sin(q), C["trace"], .085)
            if b > .01: L = [(x + .26, y - .52), (x + .38, y - .66), (x + .62, y - .30)]; g.line(L if b > .6 else L[:2], C["grassd"], .075, 1, 0)


class Forty(Plain):
    """Forty frames of static, and what the perfect wind makes of them."""
    base = Plain.base | dict(u=0.)
    def over(self, g, v, t):
        for k, (x, y) in enumerate(GRID): u = sm(0, .45, v["u"] - .55 * k / 40); pic(g, x, y, 1.12, fade(np.roll(STARTS[k], int(t * 7 + k) * 7 % 40 if u < .01 else 0, 0), EIGHT[COPIES[k]], u), glow=.5 * sm(.8, 1, u) * (1 - sm(.6, 1., v["u"])))


class LastBit(Plain):
    """Near the end: many lines lead to a daisy, but only one of them could have come through here. rest: the lines from elsewhere; u: how far the seed is."""
    base = Plain.base | dict(rest=1., u=0., lean=1., z=1.2); HERE = (3.0, .2)
    def wind(self, x, y, v): X, Y = self.P(x, y, v); return (self.HERE[0] - X) * .6, (self.HERE[1] - Y) * .6
    def over(self, g, v, t):
        hx, hy = self.HERE; r = np.random.default_rng(8); P = (-6.2, -2.3); D = [(hx, hy)] + [(-3.9, 3.0), (-.6, -3.2), (6.3, 3.3), (6.2, -3.0), (-6.3, 1.6)]
        if v["rest"] > .01:
            for j, (dx, dy) in enumerate(D):
                for k in range(7): a = 6.28 * k / 7 + j; g.line([(dx + 17 * math.cos(a), dy + 17 * math.sin(a)), (dx, dy)], C["petal"], .03, .5 * v["rest"], 0)
        u = v["u"]; x, y = P[0] + (hx - P[0]) * (.55 + .45 * u), P[1] + (hy - P[1]) * (.55 + .45 * u); g.line([P, (hx, hy)], C["inkd"], .15, .3); g.line([P, (hx, hy)], C["trace"], .085, 1, .3); [daisy(g, a, b, 1.05 if j == 0 else .7, t + j) for j, (a, b) in enumerate(D)]; g.disc(x, y, .5, C["trace"], .3, .3); star(g, x, y, .40, t * .3)


class Copier(Plain):
    """A small wooden press on the slope. n: how many copies have come out."""
    base = Plain.base | dict(n=0.)
    def over(self, g, v, t):
        w, d, l = C["wood"], C["woodd"], C["woodl"]; cast(g, -4.0, -3.35, 4.6, 3.2)
        g.rect(-1.9, -2.62, 7.3, -2.42, d, 1, 0, .04); g.rect(-1.9, -2.46, 7.3, -2.34, l, 1, 0, .04); [g.line([(x, -2.6), (x + .12, -3.5)], d, .17) for x in (.6, 3.4, 6.2)]
        for k in range(int(math.ceil(v["n"]))):
            x = -2.6 + 1.95 * (v["n"] - k)
            if x < 8.6: pic(g, x, -1.42, 1.62, EIGHT[5])
        [g.line([(x, -2.4), (x + q, -3.55)], d, .30) for x, q in ((-5.7, -.15), (-2.3, .15))]; pic(g, -4.0, 1.72 - .10 * abs(math.sin(math.pi * v["n"])), 2.1, EIGHT[5], glow=.5)
        for e in (-1, 1): g.rect(-4.0 + 1.62 * e - .2, -.7, -4.0 + 1.62 * e + .2, .92, d, 1, .03, .08); g.disc(-4.0 + 1.62 * e, .30, .15, C["brass"], 1, .2)
        for y, s in ((.42, 1), (-.02, -1)):
            g.rect(-5.45, y - .23, -2.55, y + .23, C["rustdog"], 1, .05, .20)
            for k in range(4): q = math.sin(v["n"] * 6.28 * s + k * 1.57); math.cos(v["n"] * 6.28 * s + k * 1.57) > 0 and g.line([(-5.3, y + .19 * q), (-2.7, y + .19 * q)], C["rustd"], .035, .8, 0)
        g.rect(-6.15, -2.62, -1.85, -.45, d, 1, .03, .12); g.rect(-6.05, -2.52, -1.95, -.55, w, 1, .06, .10); [g.line([(-6.0, y), (-2.0, y)], d, .035, .7, 0) for y in (-1.05, -1.55, -2.05)]; g.rect(-2.25, -2.32, -1.85, -.62, C["inkd"], .85, 0, .06); [g.disc(x, y, .06, C["brass"], 1, .2) for x in (-5.85, -2.5) for y in (-.75, -2.32)]
        cx, cy, r, a = -5.35, -1.45, 1.05, -v["n"] * 6.28; g.disc(cx + .07, cy - .08, r + .06, C["inkd"], .3); n = 40; ring = [(cx + r * math.cos(6.283 * k / n), cy + r * math.sin(6.283 * k / n)) for k in range(n + 1)]; g.line(ring, C["brassd"], .24); g.line(ring, C["brass"], .14, 1, .15); [g.line([(cx, cy), (cx + r * math.cos(a + k * 1.047), cy + r * math.sin(a + k * 1.047))], C["brass"], .09) for k in range(6)]; g.disc(cx, cy, .20, C["brassd"]); g.disc(cx, cy, .11, C["brass"], 1, .2); hx, hy = cx + .78 * r * math.cos(a), cy + .78 * r * math.sin(a); g.disc(hx, hy, .19, C["poppyd"]); g.disc(hx - .03, hy + .03, .13, C["poppy"], 1, .15)


class Between(Plain):
    """Two daisies, and a seed that comes down on the grass between them."""
    base = Plain.base | dict(u=0., z=1.2)
    def over(self, g, v, t):
        for x, y in ((-7.0, -2.3), (-3.6, -.5), (3.6, .6), (7.0, 1.9)): daisy(g, x, y, 1.35, t + x)
        u = v["u"]; x, y = -5.2 * (1 - u) ** 1.4, 3.9 * (1 - u) + .55 * math.sin(u * 7) * (1 - u) + .05; [g.disc(x, y, r, C["trace"], .22 * u, .35) for r in (1.0, .7)]; star(g, x, y, .55, 1.6 * u, 1)


class PupilScene(Sc):
    sid, T, hour = "s05", T, 1.
    def construct(self):
        self.add(Plain()); m = Pupil(ang=1.); i = tag(x=-4.0); i.shift(LEFT * 2.45); self.show(m, i, t=.3); self.on("a1", "perfect", d=-.2); self.play(m.to("n", 1, rate_func=linear), run_time=3.6); self.on("a1", "pictures", d=-.3); p = plate("What would she draw?", 2.75, -3.42, 38); self.pop(p)
        self.until(T["a1"] + 8.05); m = Flight(lean=1., girl=0., dog=0., flowers=0.); i = tag(); self.show(m, i); self.play(m.to("time", 1, rate_func=linear), run_time=3.4); self.play(m.to("lean", 0), run_time=.6); self.on("b1", "handful", d=-.2); p = plate("no network, just a formula", 0, -3.35, 38); self.pop(p); self.on("b1", "so", d=0); self.drop(p)
        D = DAISY[74]; self.until(T["c1"] - 3.85); self.play(FadeOut(i), run_time=.2); m.set(flowers=1.); self.play(m.to("z", 6.6), m.to("cx", D[0]), m.to("cy", D[1]), run_time=3.2, rate_func=lambda a: smooth(a, 6.)); E = DAISY[77]; self.play(m.to("cx", E[0]), m.to("cy", E[1]), run_time=3.2, rate_func=linear); E = DAISY[80]; p = plate("4,000 seeds, 120 daisies", 0, -3.3, 42); self.play(m.to("cx", E[0]), m.to("cy", E[1]), FadeIn(p, rate_func=lambda a: smooth(min(1, 8 * a))), run_time=3.2, rate_func=linear); self.play(m.to("z", 5.4), run_time=T["d1"] - .35 - self.renderer.time)
        m = Forty(); i = tag(); self.show(m, i); self.on("d1", "formula", d=-1.0); self.play(m.to("u", 1, rate_func=linear), run_time=2.6); self.on("d1", "out", d=-.4); p = plate("40 out of 40", 0, .2, 72, TRACE); self.pop(p); self.on("d1", "close", d=-.1); m = LastBit(); i = tag(); self.show(m, i); self.on("d1", "only", d=-.2); self.play(m.to("rest", 0), run_time=1.0); self.play(m.to("u", 1), run_time=3.4)
        self.until(T["e1"] - .35); m = Copier(ang=1.); i = tag(); self.show(m, i); self.play(m.to("n", 4.6, rate_func=linear), run_time=self.left("e1", "whatever", d=-.4)); m = Between(); i = tag(); self.show(m, i); self.play(m.to("u", 1), run_time=2.6); self.hold(END, i)
