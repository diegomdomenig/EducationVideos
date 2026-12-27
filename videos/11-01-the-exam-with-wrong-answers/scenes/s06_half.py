"""11.1, scene 6: ARC, from five percent to nearly solved, and its third version. Scores: ARC Prize, leaderboard of 27 December 2026. The wall of puzzles and the small game are our own drawings."""
from kit import *

T = dict(a1=0.4, b1=8.5, c1=26.8, d1=35.2, e1=41.3)
END = 51.7
MUSIC = [(0, .4), (10, .5), (22, .2), (27, .6), (36, .6), (43, .4)]


class Many(Canvas):
    """Two hundred small puzzles. solved: percent of them."""
    base = dict(solved=0.)
    def draw(self, g, v, t):
        nx, ny = 20, 10; s = 13.5 / nx; col = np.zeros((ny * 5, nx * 5, 3), np.float32) + C["dark"]; lit = np.zeros((ny, nx)); o = np.random.default_rng(2).permutation(200).reshape(ny, nx)
        for i in range(ny):
            for j in range(nx):
                r = np.random.default_rng(i * 31 + j); on = float(np.clip(v["solved"] * 2 - o[i, j], 0, 1)); lit[i, j] = on; q = r.random((4, 4)); a = C["idle"] * 1.1 * np.ones((4, 4, 3)); a[q > .72] = C["orange"] * (.28 + .72 * on); a[(q < .14)] = C["pale"] * (.3 + .65 * on); col[i * 5:i * 5 + 4, j * 5:j * 5 + 4] = a * (.62 + .38 * on)
        g.tiles(col, (-6.75, -3.45, 6.75 + s / 5, 3.65), .12); g.lampgrid(lit, (-6.75, -3.45, 6.75, 3.65), C["orange"], .12)


class Game(Canvas):
    """A small game without instructions: a square, two walls, a switch that opens a gate, a goal nobody mentions. step: how far along the path."""
    base = dict(step=0., a=1.); NX, NY = 13, 6
    WALLS = [(4, 0), (4, 1), (4, 2), (4, 3), (8, 1), (8, 2), (8, 4), (8, 5), (8, 0)]; GATE, SWITCH, GOAL = (8, 3), (6, 1), (11, 4); PATH = [(1, 1), (2, 1), (3, 1), (3, 1), (3, 2), (3, 3), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 3), (6, 3), (6, 2), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (11, 4), (11, 4)]
    def draw(self, g, v, t):
        s = 1.02; P = lambda c, r: ((c - (self.NX - 1) / 2) * s, .1 - (r - (self.NY - 1) / 2) * s); st = v["step"]; i = int(min(st, len(self.PATH) - 1)); f = ease(0, 1, st - i); a, b = self.PATH[i], self.PATH[min(i + 1, len(self.PATH) - 1)]; hit = float(np.clip(st - 14.8, 0, 1)); end = float(np.clip(st - 22.8, 0, 1))
        sq = lambda c, r, col, k=.46, lamp=0., al=1.: g.rect(P(c, r)[0] - k * s, P(c, r)[1] - k * s, P(c, r)[0] + k * s, P(c, r)[1] + k * s, col, al, lamp, .1)
        g.rect(-6.78, -3.1, 6.78, 3.3, C["dark"], 1, 0, .12, C["edge"], .04)
        for c in range(self.NX):
            for r in range(self.NY): sq(c, r, C["idle"] * 1.15 + (C["orange"] * .6 - C["idle"]) * .7 * end * max(0, np.sin(t * 5 - np.hypot(c - 11, r - 4))))
        for c, r in self.WALLS: sq(c, r, C["grey"])
        sq(*self.GATE, C["brass"], .46 * (1 - .8 * hit), .5, 1 - .9 * hit); x, y = P(*self.SWITCH); g.disc(x, y, .3, C["brass"] * (1 - hit) + C["pale"] * hit, 1, .7, .12); x, y = P(*self.GOAL); g.poly([(x, y + .33), (x + .33, y), (x, y - .33), (x - .33, y)], C["pale"], .75 + .25 * np.sin(t * 3), .6)
        for q in self.PATH[max(0, i - 7):i + 1]: g.disc(*P(*q), .08, C["orange"], .6, .3)
        sq(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, C["orange"], .4, .8)


class Plain(Chart):
    XB = 6.3
    def marks(self): return VGroup(*[label(n, self.at(x, 0)[0], self.YA - .55, 36, SOFT) for n, x in (("March", 3), ("July", 7), ("September", 9), ("December", 12))], *[says(f"{y}%", self.XA - .15, self.at(0, y)[1] - .12, 34, SOFT, True) for y in range(0, 101, 20)])


class Moves(Canvas):
    """The same goal, reached in few moves and in many. n: moves made."""
    base = dict(n=0.)
    def draw(self, g, v, t):
        for y, N, col, w in ((1.55, 9, C["brass"], 0), (-1.55, 26, C["orange"], 1)):
            X = np.linspace(-6.1, 5.4, N + 1); k = min(v["n"], N); wig = (lambda u: 0 * u) if not w else (lambda u: .62 * np.sin(u * 2.1) * (u < N))
            for i in range(N + 1):
                if i <= k: g.disc(X[i], y + float(wig(np.array(float(i)))), .15, col, 1, .7)
                if i < k: j = min(i + 1, k); g.line([(X[i], y + float(wig(np.array(float(i))))), (X[i] + (X[1] - X[0]) * (j - i), y + float(wig(np.array(float(j)))))], col, .07, .85, .4)
            x = 6.15; g.poly([(x, y + .45), (x + .45, y), (x, y - .45), (x - .45, y)], C["pale"], 1, .7 if v["n"] >= N else .1)


class Labs(Canvas):
    """Three bars as wide as the frame, on the same scale as the 87 percent before them, which stay as a dashed line."""
    base = dict(up=0., line=0.); X = staticmethod(lambda p: -6.65 + 13.3 * p / 100)
    def draw(self, g, v, t):
        for i, p in enumerate((100., 99.1, 100.)): y = 1.45 - 1.85 * i; g.rect(-6.65, y - .8, 6.65, y + .8, C["dark"], .75, 0, .1, C["edge"], .03); g.rect(-6.65, y - .8, self.X(p * v["up"]), y + .8, C["brass"], 1, .35, .1)
        x = self.X(86.6); g.line([(x, -3.2), (x, 2.5)], C["pencil"] if v["up"] > .9 else C["ink"], .08, v["line"], 0, dash=[.2, .16])


class HalfScene(Sc):
    sid, T = "s06", T
    def construct(self):
        s = self; m = Many(); ill = tag(); s.play(m.come(.35), FadeIn(ill), run_time=.4); s.on("a1", "called", d=-.1); h = plate("ARC", 0, .1, 170, INK); s.play(FadeIn(h), run_time=.3); s.on("a1", "2024", d=-.2); s.play(FadeOut(h), run_time=.25); s.on("a1", "5", d=-.6); s.play(m.to("solved", 5), run_time=.5); n = VGroup(plate("5%", 0, .3, 170, INK), plate("GPT-4o, 2024", 0, -2.35, 44, SOFT)); s.play(FadeIn(n), run_time=.3); s.on("a1", "today", d=-.45); s.play(FadeOut(n), run_time=.2); s.play(m.to("solved", 98.5), run_time=1.0); n = VGroup(plate("98.5%", 0, .3, 170, INK), plate("December 2026", 0, -2.35, 44, SOFT)); so = src("ARC Prize, ARC-AGI-1"); s.play(FadeIn(n), FadeIn(so), run_time=.3)
        # ---- a game without instructions
        s.on("b1", "third", d=-.3); g = Game(); ill = tag("our own drawing"); s.swap(g, ill, t=.4); t = label("ARC-AGI-3", 0, 3.35, 56, SOFT); s.play(FadeIn(t), run_time=.3); s.on("b1", "games", d=0); s.play(g.to("step", 24, rate_func=linear), run_time=s.left("b1", "could", d=-.1))
        s.on("b1", "every", d=-.2); p = VGroup(plate("people", -3.4, 2.1, 44, SOFT), plate("100%", -3.4, .1, 130, INK)); s.play(FadeIn(p), run_time=.3); s.on("b1", "best", d=-.1); q = VGroup(plate("best AI, March", 3.4, 2.1, 44, SOFT), plate("0.5%", 3.4, .1, 130, INK)); s.on("b1", "half", d=-.3); s.play(FadeIn(q), run_time=.3); s.on("b1", "where", 1, -.1); s.play(FadeOut(p), FadeOut(q), run_time=.25); z = VGroup(plate("best AI, December", 0, 2.1, 50, SOFT), plate("?", 0, -.4, 140, GOLD)); s.play(FadeIn(z), run_time=.3)
        while s.renderer.time < T["c1"] - 1.35: s.play(bump(z[1], 1.1), run_time=.9)
        # ---- the plain setup
        s.until(T["c1"] - .3); c = Plain([(3.8, .5), (7.3, 7.8), (7.75, 30.2), (9.1, 62.7), (12.68, 86.6)], (3, 13), 0, 0); M = c.marks(); so = src("ARC Prize, standard setup · as of 27 December 2026"); s.swap(c, M, so, t=.4); at = lambda i, dx, dy, w, size=32, col=INK, r=False: says(w, c.at(*c.pts[i])[0] + dx, c.at(*c.pts[i])[1] + dy, size, col, r); N = [at(1, -.35, .2, "GPT-5.6 Sol  8%", 38, SOFT, True), at(2, -.35, 0, "Claude Opus 5  30%", 38, SOFT, True), at(3, -.35, .05, "GPT-6 Astra  63%", 38, SOFT, True), at(4, -.4, .15, "Claude Opus 5.6", 44, INK, True)]; dis = disclosed(3.3, -1.8); s.play(c.to("go", 4, rate_func=linear), run_time=1.5); s.play(*[FadeIn(n) for n in N[:3]], FadeIn(dis), run_time=.25); s.on("c1", "87", d=-.55); s.play(c.to("go", 5), run_time=.5); e = at(4, .4, -1.75, "87%", 96, GOLD, True); s.play(FadeIn(e), FadeIn(N[3]), run_time=.3)
        s.on("c1", "counts", d=-.4); k = Moves(); ill = tag(); a, b = says("a typical person", -6.4, 2.65, 52, INK), says("a model with more moves: fewer points", -6.4, -.35, 50, C_ORANGE); s.swap(k, ill, a, b, t=.4); s.play(k.to("n", 26, rate_func=linear), run_time=s.left("c1", "got", d=.4))
        # ---- the makers' own way
        s.on("d1", "memory", d=-.5); l = Labs(line=1.); L = VGroup(*[says(n, -6.3, 1.45 - 1.85 * i - .25, 76, DARKW) for i, n in enumerate(("Anthropic", "Google", "OpenAI"))]); h = says("with the makers' own memory", -6.65, 2.95, 46, INK); h2 = says("before: 87%", 6.65, 2.95, 40, SOFT, True); so = src("ARC Prize, ARC-AGI-3, December 2026"); s.swap(l, h, h2, so, t=.35); s.play(l.to("up", 1), run_time=.8); s.play(FadeIn(L), run_time=.2); V = VGroup(*[says(n, 4.6, 1.45 - 1.85 * i - .28, 84, DARKW, True) for i, n in enumerate(("100%", "99%", "100%"))]).set_z_index(7); s.on("d1", "99", d=-.3); s.play(FadeIn(V), run_time=.3)
        # ---- nine months
        s.on("e1", "built", d=-.2); W = VGroup(label("0.5%", -4.4, .9, 120, INK), label("March", -4.4, -.35, 44, SOFT), label("99% or more", 3.15, .9, 78, GOLD), label("December", 3.2, -.35, 44, SOFT)); ar = VGroup(pen([(-1.95, 1.3), (-.55, 1.3)], 12), pen([(-1.0, 1.7), (-.5, 1.3), (-1.0, .9)], 12)).set_color(INK); so = src("ARC Prize, ARC-AGI-3 · from 25 March 2026"); ex = label("an exam built to test learning", 0, 2.6, 56, SOFT); s.swap(W[:2], ex, so, t=.4); s.on("e1", "test", d=0); s.play(bump(ex, 1.05), run_time=.6); s.on("e1", "passed", d=-.2); s.play(Create(ar), FadeIn(W[2:]), run_time=.5); s.on("e1", "nine", d=-.2); n = label("nine months", 0, -2.35, 110, INK); s.play(FadeIn(n), run_time=.3); s.on("e1", "remarkable", d=0); s.play(bump(n, 1.08), run_time=.8)
        s.on("e1", "but", d=-.2); q = VGroup(label("Solving it completely", 0, 1.85, 72, PENCIL), label("wouldn't be", 0, .8, 72, PENCIL), label("“proof of achieving AGI”", 0, -.65, 72, "#A85F0C"), label("the ARC Prize Foundation, which made the test", 0, -2.3, 36, "#6E5F48")); so = src("ARC Prize, 2026"); fr = paper(13.2, 6.9, 0, .15); s.swap(fr, q[0], q[1], so, t=.4); s.on("e1", "prove", d=-.5); s.play(FadeIn(q[2]), FadeIn(q[3]), run_time=.35); s.play(bump(q[2], 1.06), run_time=1.2); s.close(END, .35)


C_ORANGE = "#FF9F43"
