"""13.4, scene 4: one grain on squared sand. One arrow is taken from the other, and what is left is added three times."""
from kit import *

T = dict(a1=0.5, b1=19.2, c1=32.6, d1=44.9)
END = 53.5
MUSIC = [(0, .35), (12, .5), (15.2, .25), (19, .5), (32.5, .55), (39, .75), (44.5, .45), (53, .4)]


class Steps(Map):
    """ox, oy: where the grain lies; U: one step. p, w: the arrows of the plain wind and of the wind with the words; d: the gold one between their tips; n: how many gold ones lie end to end; res: the arrow to the end; ask: a shimmer in the gap."""
    base = Map.base | dict(cy=-.62, shells=0., ox=-5.2, oy=-1.75, U=1.95, p=0., w=0., d=0., n=0., res=0., ask=0., big=0., blow=.6, grid=1., post=0., s=1.)
    def over(self, g, v, t):
        ox, oy, U = v["ox"], v["oy"], v["U"]; Q = lambda x, y: (ox + x * U, oy + y * U); a = .55 * v["grid"]
        for k in range(-3, 14):
            x = ox + k * U
            if abs(x) < 7.3: L = [(x + .03 * math.sin(y * 3 + k), y) for y in np.linspace(-4.2, 4.2, 24)]; g.line([(p + .03, q - .03) for p, q in L], C["ink2"], .05, .5 * a); g.line(L, C["cream"], .028, a)
            y = oy + k * U
            if abs(y) < 4.3: L = [(x, y + .03 * math.sin(x * 2.3 + k)) for x in np.linspace(-7.3, 7.3, 36)]; g.line([(p + .02, q - .035) for p, q in L], C["ink2"], .05, .5 * a); g.line(L, C["cream"], .028, a)
        w = max(.10, .085 * U); O, A_, B = Q(0, 0), Q(1, 2), Q(3, 1); fl = lambda u, k: .035 * U * math.sin(7 * u - 5 * t + k) * u * (1 - u) * 2
        def streamer(P, Q2, f, col, k):
            if f < .01: return
            dx, dy = Q2[0] - P[0], Q2[1] - P[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L; pts = [(P[0] + dx * u * f + nx * fl(u, k) * 2.4, P[1] + dy * u * f + ny * fl(u, k) * 2.4) for u in np.linspace(0, 1, 16)]; bent(g, pts, col, w)
        if v["ask"] > .01: s = .35 + .3 * math.sin(3.5 * t); g.line([A_, B], C["trace"], .10, v["ask"] * (s + .2), .2, dash=(.16, .20))
        streamer(O, A_, v["p"], C["plain"], 0); streamer(O, B, v["w"] * (1 if v["n"] < .5 or v["res"] < .01 else 1), C["rust"], 2); v["d"] > .01 and arrow(g, *A_, A_[0] + (B[0] - A_[0]) * v["d"], A_[1] + (B[1] - A_[1]) * v["d"], C["trace"], w * 1.15, 1, .15)
        for k in (1, 2):
            f = clip1(v["n"] - k)
            if f > .01: P, E = Q(1 + 2 * k, 2 - k), Q(3 + 2 * k, 1 - k); arrow(g, *P, P[0] + (E[0] - P[0]) * f, P[1] + (E[1] - P[1]) * f, C["trace"], w * 1.15, 1, .15)
        if v["res"] > .01: E = Q(7, -1); f = v["res"]; arrow(g, *O, O[0] + (E[0] - O[0]) * f, O[1] + (E[1] - O[1]) * f, C["foam2"], w * 1.25, 1, .1)
        self.one(g, *O, (.36 + .74 * v["big"]) * (1 + .02 * math.sin(3 * t)), t)
    def calm(self, v): return .55
    def one(self, g, x, y, r, t):
        """One grain of sand: an uneven, glassy pebble with a shadow, and a light that wanders over its faces."""
        g.poly(oval(x + .30 * r, y - .42 * r, 1.12 * r, .80 * r), C["ink2"], .22); g.poly(oval(x + .20 * r, y - .28 * r, 1.05 * r, .86 * r), C["ink2"], .42); n = 9; R = [(x + r * (1 + .07 * math.sin(k * 2.3 + 1)) * math.cos(2 * math.pi * k / n + .2), y + r * (.94 + .06 * math.sin(k * 3.1)) * math.sin(2 * math.pi * k / n + .2)) for k in range(n)]; M = [(x + (p - x) * .52 - .06 * r, y + (q - y) * .52 + .08 * r) for p, q in R]
        g.poly(R, C["sandd"], 1, .12)
        for k in range(n): h = 2 * math.pi * (k + .5) / n + .2; b = .5 + .5 * math.cos(h - 2.2); s = max(0., math.cos(h - 1.3 * t)) ** 8; g.poly([R[k], R[(k + 1) % n], M[(k + 1) % n], M[k]], mixc(mixc(C["sand"], C["grain"], .25 + .75 * b), np.ones(3), s), 1)
        g.poly(M, mixc(C["grain"], C["trace"], .18 + .10 * math.sin(2 * t)), 1); g.line(R + R[:1], C["ink2"], .035, .55); f = .55 + .45 * math.sin(2.6 * t); X, Y = x - .22 * r, y + .30 * r; q = r * (.20 + .22 * f)
        for a, b in ((q, .16 * q), (.16 * q, q)): g.poly([(X - a, Y), (X - .1 * q, Y + .1 * q), (X, Y + b), (X + .1 * q, Y + .1 * q), (X + a, Y), (X + .1 * q, Y - .1 * q), (X, Y - b), (X - .1 * q, Y - .1 * q)], np.ones(3), .95, .3)
    def post_(self, g, v, t):
        if v["post"] > .01: post(g, 4.7, -3.0 - 6 * (1 - v["post"]), 5.9, v["s"], 1, t)


def row(a, x, y, op, b, eq="", c="", size=50, cc=GOLDEN):
    """One line of the sum, with its numbers in fixed columns."""
    g = VGroup(*[label(s, x + dx, y, size, col) for s, dx, col in ((a, 0, INK), (op, 1.2, SOFT), (b, 2.4, INK), (eq, 3.6, SOFT), (c, 4.8, cc)) if s]); return g


class Post(Shore):
    """The dial goes up by the sea, and the woman looks at it."""
    base = Shore.base | dict(s=1., sx=-4.2, blow=1.)
    def over(self, g, v, t): post(g, 3.3, -3.35, 6.3, v["s"], 1, t); woman(g, -.2, -3.3, 1.35, t, 1); gull(g, 5.7, -3.1, .95, t, -1, 0, 0, 1.)


class ArrowsScene(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Steps(grain=1., U=1.0, ox=-.6, oy=-.3, big=1.); i = tag(ROUND); self.show(m, i, t=.3); self.on("a1", "single", d=-.5); self.go(m, .8, grain=0.); self.on("a1", "wind", d=-1.2); self.go(m, 1.1, U=1.95, ox=-5.2, oy=-1.75, big=0.); self.on("a1", "wind", d=-.1); self.play(m.to("p", 1), run_time=1.0); p = plate("without words:  1, 2", -1.0, 3.2, 36, "#FFF0CC"); self.on("a1", "2", d=-.1); self.pop(p); self.on("a1", "fox", d=-.3); self.play(m.to("w", 1), run_time=1.0); q = plate("“a fox”:  3, 1", 3.35, .85, 36, "#FFB49E"); self.on("a1", "1", 1, d=-.1); self.pop(q); self.on("a1", "much", d=-.2); self.go(m, .8, ask=1.)
        self.on("b1", "take", d=0.); self.drop(p, q); b = RoundedRectangle(width=7.05, height=2.75, corner_radius=.15, stroke_width=0, fill_color=PLATE, fill_opacity=.93).move_to([3.05, 2.32, 0]).set_z_index(7); H = VGroup(label("“a fox”", .55, 3.10, 35, "#FFB49E"), label("no words", 2.95, 3.10, 35, "#FFF0CC"), label("the word", 5.35, 3.10, 35, GOLDEN)).set_z_index(8)
        r1, r2 = row("3", .55, 2.18, "−", "1", "=", "2").set_z_index(8), row("1", .55, 1.35, "−", "2", "=", "−1").set_z_index(8); cut = lambda r: (VGroup(*r[:4]), r[4]); (a1, c1), (a2, c2) = cut(r1), cut(r2); self.play(FadeIn(b), FadeIn(H[:2]), FadeIn(a1), FadeIn(a2), run_time=.35); self.play(m.to("ask", 0), m.to("d", 1), run_time=.8); self.on("b1", "2", d=-.1); self.play(FadeIn(H[2]), FadeIn(c1), run_time=.25); self.on("b1", "1", 1, d=-.1); self.play(FadeIn(c2), run_time=.25); self.on("b1", "left", d=-.1); self.play(Indicate(H[2], 1.12, color=GOLDEN), run_time=.8)
        self.on("b1", "same", d=-.1); s = src("as in 8.5"); self.play(FadeIn(s), run_time=.3)
        # ---- three times
        self.on("c1", "starting", d=-.3); self.drop(b, H, a1, a2, c1, c2, s); m.set(n=1.); self.play(m.to("w", 0), m.to("d", 0), run_time=.5); m.set(n=0.); self.on("c1", "adding", d=-.3); self.play(m.to("U", 1.52), m.to("ox", -5.3), m.to("oy", -1.45), m.to("d", 1), run_time=.6); m.set(n=1.); self.on("c1", "3", d=-.1); self.play(m.to("n", 3, rate_func=linear), run_time=1.1)
        self.on("c1", "makes", d=-.2); b = RoundedRectangle(width=7.05, height=2.75, corner_radius=.15, stroke_width=0, fill_color=PLATE, fill_opacity=.93).move_to([3.05, 2.32, 0]).set_z_index(7); H = VGroup(label("no words", .72, 3.10, 34, "#FFF0CC"), label("3 × the word", 3.45, 3.10, 34, GOLDEN)).set_z_index(8); r1, r2 = row("1", .55, 2.18, "+", "6", "=", "7", cc=INK).set_z_index(8), row("2", .55, 1.35, "−", "3", "=", "−1", cc=INK).set_z_index(8); (a1, c1), (a2, c2) = cut(r1), cut(r2)
        self.play(FadeIn(b), FadeIn(H), FadeIn(a1), run_time=.3); self.on("c1", "7", d=-.1); self.play(FadeIn(c1), m.to("res", 1), run_time=.6); self.on("c1", "2", d=-.2); self.play(FadeIn(a2), run_time=.25); self.on("c1", "down", d=-.3); self.play(FadeIn(c2), run_time=.25)
        self.until(T["d1"] - .3); m = Post(); i = tag(); s = src("Ho and Salimans, 2022"); self.show(m, i, s); self.on("d1", "become", d=-.2); p = plate("our scale: 1 = no exaggeration", -2.7, 3.3, 34); self.play(FadeIn(p), m.to("s", 3), run_time=1.3); self.on("d1", "guidance", d=-.2); q = plate("guidance", -4.3, 1.85, 54, GOLDEN); self.pop(q); self.hold(END)
