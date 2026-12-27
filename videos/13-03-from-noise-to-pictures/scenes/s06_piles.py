"""13.3, scene 6: two piles of photos, two networks, almost the same face."""
from kit import *

T = dict(a1=0.5, b1=26.2)
END = 41.7
MUSIC = [(0, .4), (18.9, .3), (20, .15), (25.8, .7), (32, .45), (41, .4)]
TILES = [(int(a), int(b)) for a, b in zip(np.random.default_rng(3).permutation(16), np.random.default_rng(4).integers(0, 8, 16))]


class Glue(Plain):
    """Somebody cuts up the eight and glues the pieces together. n: how many pieces are down."""
    base = Plain.base | dict(n=0.)
    def over(self, g, v, t):
        for j in range(8): pic(g, *((-5.6, 2.55 - 1.7 * (j // 2)) if j % 2 == 0 else (5.6, 2.55 - 1.7 * (j // 2))), 1.35, EIGHT[j])
        g.rect(-2.75, -2.55, 2.85, 3.05, C["inkd"], .3, 0, .05); g.rect(-2.8, -2.5, 2.8, 3.1, C["cream"], 1, .04, .05); c = 1.32
        for k, (q, j) in enumerate(TILES):
            u = sm(0, 1, v["n"] * 18 - k * 1.05); i, r = q % 4, q // 4
            if u < .01: continue
            sx, sy = (-5.6 if j % 2 == 0 else 5.6), 2.55 - 1.7 * (j // 2); x, y = -1.98 + c * i, 2.28 - c * r; x, y = sx + (x - sx) * u, sy + (y - sy) * u; h = .34 + (c * .96 - .34) * u; g.rect(x - h / 2 + .04, y - h / 2 - .05, x + h / 2 + .04, y + h / 2 - .05, C["inkd"], .25, 0, .02); tile(g, x, y, h, EIGHT[j][r * 10:r * 10 + 10, i * 10:i * 10 + 10])


FK, FD, FT = 5, .5, 5            # the face that both give, and how the second differs


class Piles(Plain):
    """n: how many photos have dropped into the piles; f: the two frames; u: static to face; own: each gives one of its own pile."""
    base = Plain.base | dict(n=0., f=0., u=0., big=0., own=0., few=0., near=0.)
    def wind(self, x, y, v): X, Y = self.P(x, y, v); e = np.where(X < 0, -1, 1); return (e * 3.45 - X) * .6, (1.1 - Y) * .6
    def over(self, g, v, t):
        few = v["few"]; pan = -.0
        for e in (-1, 1):
            cx = 3.55 * e; N = 30
            for k in range(N):
                a = clip1(v["n"] * (N + 2) - k)
                if few > .5 and k not in (1, 3, 5): continue
                if a > .01: q = k * 2.4 + e; x = cx + (k % 7 - 3) * (.5 - .1 * min(k // 7, 2)) + .05 * math.sin(q * 3); y = -1.22 - .55 * min(k // 7, 2) + .1 * math.sin(q) + 5 * (1 - sm(0, 1, a)); pic(g, x, y, .92, face(20 + k + (40 if e > 0 else 0)), sm(0, .3, a))
            basket(g, cx, -2.98, 1.75)
            if v["f"] > .01:
                own = face(20 + (40 if e > 0 else 0) + 3); im = face(FK) if e < 0 else face(FK, FD, FT); n = np.roll(STARTS[11], int(t * 8) * 7 % 40 if v["u"] < .01 else 0, 0); pic(g, cx, 1.12, 3.15, fade(n, own if v["own"] > .5 else im, v["u"]), v["f"], glow=v["near"])


class Faces(Plain):
    """Closer: the two faces, and under each a fan of cards from its own pile. no: how many of them are crossed out."""
    base = Plain.base | dict(size=3.15, u=1., fan=0., no=0., glow=0.); wind = Piles.wind
    def over(self, g, v, t):
        for e in (-1, 1):
            cx, s = 3.4 * e, v["size"]; im = face(FK) if e < 0 else face(FK, FD, FT); pic(g, cx, 1.15, s, fade(np.roll(STARTS[11], int(t * 8) * 7 % 40 if v["u"] < .01 else 0, 0), im, v["u"]), stake=1.5, glow=v["glow"])
            for k in range(5):
                a = sm(0, 1, v["fan"] * 7 - k); x, y = cx + (k - 2) * 1.17, -2.42 - .07 * (k - 2) ** 2 - 1.2 * (1 - a); q = sm(0, 1, v["no"] * 6 - k)
                if a > .01: pic(g, x, y, 1.06, face((20, 21, 23, 25, 26)[k] + (40 if e > 0 else 0)), a)
                if q > .01: w = .36 * q; [g.line([(x - w, y - w * m), (x + w, y + w * m)], C["red"], .10, 1, .1) for m in (-1, 1)]


class PilesScene(Sc):
    sid, T, hour = "s06", T, 1.25
    def construct(self):
        self.add(Plain()); m = Glue(ang=1.); i = tag(); self.show(m, i, t=.3); self.play(m.to("n", 1, rate_func=linear), run_time=3.3); self.on("a1", "a", d=-.35); m = Piles(z=1.05, ang=1.); i, s = tag("our drawings"), src("Kadkhodaie et al., 2024"); self.show(m, i, s); self.on("a1", "lovely", d=-.1); self.play(m.to("n", .5, rate_func=linear), run_time=self.left("a1", "hundred", d=-.2)); a, b = plate("100,000 photos", -3.55, 1.1, 46), plate("another 100,000", 3.55, 1.1, 46); self.pop(a, b); self.play(m.to("n", 1, rate_func=linear), run_time=self.left("a1", "static", d=-1.6)); self.drop(a, b); self.play(m.to("f", 1), run_time=.5); self.on("a1", "static", d=0); p = plate("the same static", 0, 3.5, 38); self.pop(p); self.on("a1", "alike", d=-.2); self.drop(p); p = plate("How alike will they be?", 0, 3.5, 42); self.pop(p)
        self.until(T["b1"] - 2.2); self.play(m.to("u", 1), run_time=2.0); self.drop(p); k = Faces(ang=1., front=0.); i, s = tag("our drawings"), src("Kadkhodaie et al., 2024"); self.show(k, i, s, t=.25); self.play(k.to("size", 4.4), run_time=.7); self.on("b1", "look", d=-.3); self.play(k.to("fan", 1), run_time=.6); p = plate("in neither pile", 0, -1.62, 32); self.play(k.to("no", 1, rate_func=linear), FadeIn(p), run_time=.8); self.on("b1", "small", d=-.35); n = Piles(z=1.05, ang=1., n=1., f=1., few=1., own=1.); i, s = tag("our drawings"), src("Kadkhodaie et al., 2024"); self.show(n, i, s); self.play(n.to("u", 1), run_time=1.0); p = plate("small piles: copies", 0, 3.5, 40); self.pop(p); self.on("b1", "but", d=-.2); m = Faces(ang=1., front=0., lean=1., size=4.4, u=0.); i, s = tag("our drawings"), src("Kadkhodaie et al., 2024"); self.show(m, i, s); self.play(m.to("u", 1), run_time=1.2); p = plate("large piles: nearly the same wind", 0, -2.35, 42); self.pop(p); self.on("b1", "common", d=-1.2); self.play(m.to("glow", 1), run_time=.6); self.hold(END, p, i, s)
