"""13.3, scene 2: every scarecrow has his place on the slope, and so has every picture."""
from kit import *

T = dict(a1=0.5, b1=16.8)
END = 33.8
MUSIC = [(0, .4), (11, .55), (17, .4), (29, .7), (33.5, .45)]
def _man(h, c):
    f = lambda q, b: tuple(int(np.clip(v * (.42 + .78 * b) + 60 * max(0, b - .6), 0, 255)) for v in q)
    def go(d, z):
        p = lambda *q: [(x * z, y * z) for x, y in q]; d.rectangle([0, 0, 40 * z, 40 * z], fill=(246, 222, 178)); d.rectangle(p((0, 33), (40, 40)), fill=(150, 160, 84)); d.line(p((20, 17), (20, 38)), fill=(100, 70, 46), width=2 * z); d.polygon(p((15, 26), (25, 26), (26, 36), (21.2, 36), (20, 29), (18.8, 36), (14, 36)), fill=(112, 78, 54)); d.polygon(p((3, 15), (37, 15), (37, 20), (26, 20), (26.5, 27), (13.5, 27), (14, 20), (3, 20)), fill=f((206, 92, 60), c)); d.ellipse(p((14.5, 6), (25.5, 17)), fill=(240, 206, 150)); [d.ellipse(p((x - .7, 10.3), (x + .7, 11.9)), fill=(70, 48, 40)) for x in (17.8, 22.2)]; d.arc(p((17.4, 10.6), (22.6, 14.8)), 25, 155, fill=(150, 70, 50), width=z // 2); d.polygon(p((9, 8.4), (31, 8.4), (26, 6.4), (24.5, 1), (15.5, 1), (14, 6.4)), fill=f((226, 168, 74), h))
    return painted(40, go)
KEPT = {}
def man(h, c):
    k = (round(h * 24), round(c * 24))
    if k not in KEPT: KEPT[k] = _man(k[0] / 24, k[1] / 24)
    return KEPT[k]


class Place(Plain):
    """h, c: how bright the hat and the coat are. grid: how many of his neighbours have appeared."""
    base = Plain.base | dict(h=.12, c=.12, grid=0., size=2.5, z=1.1)
    at = staticmethod(lambda h, c: (-6.2 + 12.4 * h, -1.15 + 4.35 * c))
    def over(self, g, v, t):
        for j in range(4, -1, -1):
            for i in range(11):
                a = clip1(v["grid"] * 16 - i - j)
                if a > .01: x, y = self.at(i / 10, j / 4); pic(g, x, y, 1.02, man(i / 10, j / 4), a)
        x, y = self.at(v["h"], v["c"]); s = v["size"]; pic(g, x, y, s, man(v["h"], v["c"]), stake=1.3 * v["ang"], glow=.8 * v["grid"] ** 2); [dialk(g, u, -2.86, .96, v[k]) for u, k in ((-2.1, "h"), (2.1, "c"))]


class Close(Plain):
    """The same man, so large that every square shows its own dial."""
    base = Plain.base | dict(size=2.5, dials=0., fx=0., fy=.6)
    def over(self, g, v, t):
        s = v["size"]; X, Y = -v["fx"] * (s - 2.5) / 40, -v["fy"] * (s - 2.5) / 40; im = man(.75, .75); pic(g, X, Y, s, im, gap=.10 * sm(8, 20, s)); c = s / 40; a = v["dials"]
        if a > .01:
            r = np.random.default_rng(4).random((40, 40))
            for i in range(40):
                for j in range(40):
                    x, y = X - s / 2 + (i + .5) * c, Y + s / 2 - (j + .5) * c
                    if abs(x) < 7.8 and abs(y) < 4.6: dialk(g, x, y, .31 * c, clip1(float(im[j, i].mean() + 1) / 2 + .03 * math.sin(t * 2 + 9 * r[j, i])), a)


class Sea(Plain):
    """Static as far as one can see, a scarecrow and a lighthouse. blow: the wind that carries the static to them."""
    base = Plain.base | dict(blow=0., lit=0.); R = np.random.default_rng(6); SPOTS = [((i - 6.5) * 1.16 + .5 * (j % 2) + R.uniform(-.1, .1), 3.15 - 1.12 * j + R.uniform(-.08, .08), int(R.integers(40))) for j in range(7) for i in range(14)]; ENDS = ((-3.4, .3, 0), (3.4, .1, 1))
    def wind(self, x, y, v): X, Y = self.P(x, y, v); e = np.where(X < 0, -1, 1); return (e * 3.4 - X) * .5, (.2 - Y) * .5
    def over(self, g, v, t):
        b = v["blow"]; pics = (man(.75, .75), LIGHT)
        for k, (x, y, n) in enumerate(self.SPOTS):
            e = self.ENDS[0 if x < 0 else 1]; d = math.hypot(x - e[0], y - e[1])
            if d < 1.45: continue
            u = sm(.04 * d, .45 + .07 * d, b); q = 1 - .0 * u; a = 1 - sm(.85, 1, u); s = .88 * (1 - .25 * u); pic(g, x + (e[0] - x) * u, y + (e[1] - y) * u, s, fade(np.roll(STARTS[n], int(t * 5 + k) % 40, 0), pics[e[2]], sm(.3, .95, u)), a)
        [pic(g, x, y, 2.0 + .75 * sm(.3, 1, b), pics[k], glow=v["lit"]) for x, y, k in self.ENDS]


class DialsScene(Sc):
    sid, T, hour = "s02", T, .35
    def construct(self):
        m = Place(h=.5, c=.45, size=4.4, ang=1.); m.at = lambda h, c: (0, .75); i = tag(); self.add(Framed_()); self.show(m, i, t=.3); self.play(m.to("h", .85), m.to("c", .8), run_time=1.6); self.play(m.to("h", .3), m.to("c", .3), run_time=1.6); a, b = plate("hat", -3.86, -2.86, 42), plate("coat", 4.02, -2.86, 42); self.on("a1", "two", d=-.2); self.pop(a, b); self.on("a1", "one", d=-.1); self.play(m.to("h", .95), run_time=.6); self.play(m.to("h", .12), m.to("size", 2.5), run_time=.6)
        n = Place(h=.12, c=.12, size=2.5, ang=1.); self.play(n.come(.3), run_time=.3); self.remove(m); m = n; self.on("a1", "right", d=-.9); self.play(m.to("h", .88), m.to("ang", 0), run_time=1.3); self.on("a1", "coat", d=-.3); self.play(m.to("c", .30), run_time=.5); self.on("a1", "up", d=-.3); self.play(m.to("c", .85), run_time=1.0)
        self.on("a1", "every", d=-.3); self.play(m.to("grid", 1), m.to("size", 1.75), run_time=2.0); self.play(m.to("h", .4), m.to("c", .5), run_time=1.2, rate_func=smooth); self.play(m.to("h", .7), m.to("c", .75), run_time=.9, rate_func=smooth)
        self.until(T["b1"] - .3); m = Close(); j = tag(); self.show(m, j); self.play(m.to("size", 34), run_time=1.9, rate_func=smooth); self.on("b1", "each", d=-.2); self.play(m.to("dials", 1), run_time=.6); self.play(m.to("fx", -5), m.to("fy", -3), run_time=2.4, rate_func=smooth)
        self.on("b1", "i", d=-.2); m = Sea(z=1.05); j = tag(); self.show(m, j); self.play(m.to("z", 1.0), run_time=.65); self.on("b1", "one", d=-.1); self.play(m.to("lit", 1), run_time=.5); self.on("b1", "static", d=-.3); self.play(m.to("lit", 0), run_time=.5); self.on("b1", "wind", d=-.2); self.play(m.to("lean", 1), run_time=.4); self.play(m.to("blow", 1), run_time=2.0); self.play(m.to("lit", 1), run_time=.3); self.hold(END, j)


def Framed_(): return Plain()
