from kit import *
T = dict(a1=0.4, b1=8.0, c1=17.5, d1=32.3)
END = 44.4
MUSIC = [(0, .35), (25.8, .85), (32, .35)]


class Book(Canvas):
    """A thick open book. k: how many pages have flown past; stop: a light on the page where we stop."""
    base = dict(k=0., stop=0.); R, H, B = 5.9, 5.6, -3.0
    def page(self, g, phi, a, n):
        R, H, B = self.R, self.H, self.B; c, s = np.cos(phi), np.sin(phi); P = lambda u, w: (R * u * c * (1 - .06 * w * 0), B + H * w + .95 * u * s + .16 * np.sin(np.pi * u) * (1 - s)); U = np.linspace(0, 1, 9); shade = .50 + .38 * abs(c); g.poly([P(u, 0) for u in U] + [P(u, 1) for u in U[::-1]], C["pale"] * shade, a, .04); g.line([P(u, 0) for u in U] + [P(u, 1) for u in U[::-1]], C["edge"], .02, a, 0, True)
        if abs(c) < .06: return
        for r in range(13):
            w = .91 - .065 * r; e = .60 + .3 * float(hsh(n, r)); U2 = np.linspace(.10, .10 + .8 * e, 6)
            if r % 5 == 4: U2 = np.linspace(.10, .45, 4)
            g.line([P(u, w) for u in U2], C["slate"] * .75, .075, a * .8)
    def draw(self, g, v, t):
        for j in range(7): d = .06 * (7 - j); g.rect(-self.R - d, self.B - d * .9, self.R + d, self.B + .3, C["wood"] * (.7 + .08 * (j % 2)), 1, 0, .05)
        k = v["k"]; n0 = int(k * 5); self.page(g, np.pi, 1, n0 - 3); self.page(g, 0, 1, n0 + 9); n = k * 5
        for j in range(6): f = ((n - j) / 6) % 1; m = int(np.floor((n - j) / 6)) * 6 + j; (self.page(g, np.pi * float(ease(0, 1, f)), 1, m) if .01 < f < .99 and v["stop"] < .5 else None)
        q = v["stop"]
        if q > .01: g.rect(.75, -.55, 5.2, .95, C["gold"], .28 * q, .7, .08); g.rect(.75, -.55, 5.2, .95, C["gold"], 0, 0, .08, C["gold"], .06, q)


class Two(Canvas):
    """The two kinds of note, one cell for every number that is compared."""
    base = dict(small=0., look=0., x=3.1)
    def draw(self, g, v, t):
        z = .55 + .30 * hsh(*np.mgrid[0:24, 0:24]) + .12 * np.sin(t * 2 + 9 * hsh(*np.mgrid[0:24, 0:24], 2)); g.tiles(C["teal"] * z[..., None] * 1.15, (-6.0 + v["x"], -2.75, -.2 + v["x"], 3.05), .18, 1, .25); a = v["small"]
        if a > .01: y = np.mgrid[0:16, 0:8]; z = .7 + .25 * hsh(*y, 4) + .10 * np.sin(t * 3 + 9 * hsh(*y, 5)); w = 5.8 / 24; g.tiles(C["tealhi"] * z[..., None], (3.0, -2.75, 3.0 + 8 * w, -2.75 + 16 * w), .18, a, .5); s = -2.75 + 16 * w * ((t * .55) % 1); g.rect(2.8, s - .03, 3.2 + 8 * w, s + .03, C["warm"], a * v["look"], 1., .02)


class Marks(Canvas):
    """The scout runs along the small notes. x: how far; pick: the best ones go to the heads."""
    base = dict(x=0., pick=0., beam=0.); N = 44; S = np.array([.10 + .85 * float(hsh(i, 11)) ** 3.2 for i in range(N)]); BEST = set(np.argsort(-S)[:6].tolist())
    def draw(self, g, v, t):
        N = self.N; dx = 13.2 / N; X = -6.6 + 13.2 * v["x"]; floor(g, -6.7, 6.7, -1.25)
        for i in range(N):
            x = -6.6 + (i + .5) * dx; done = float(np.clip((X - x) / .25 + .5, 0, 1)); near = float(np.exp(-((X - x) / .22) ** 2)) if v["x"] < .999 else 0; best = i in self.BEST; p = v["pick"]; col = mixc(C["teal"] * .8, C["warm"], near); keep = 1 if best else 1 - .72 * p
            g.rect(x - .09, -1.75, x + .09, -1.38, col, keep, .2 + near, .03); h = 3.9 * self.S[i] * done; column(g, x, .2, -1.1, h, mixc(C["ink"] * .75, C["lit"], p if best else 0), keep, .5 * p if best else .1, t)
            y = -3.0; g.rect(x - .11, y - .42, x + .005, y + .42, C["teal"] * (1.1 if best else .8), keep, .7 * p * best, .02); g.rect(x + .025, y - .42, x + .13, y + .25, C["violet"] * (1 if best else .75), keep, .7 * p * best, .02)
            if best and v["beam"] > .01: g.line([(x, -2.5), (0, 4.2)], C["orange"], .06, .65 * v["beam"] * (.8 + .2 * np.sin(t * 6 + i)), .7)
        if v["x"] < .999: g.rect(X - .03, -3.5, X + .03, 3.2, C["warm"], .9, 1., .02); g.poly([(X, -1.2), (X - 1.5, -1.9), (X - 1.5, -.5)], C["warm"], .10, .2)


class Learn(Canvas):
    """Where the heads look (solid) and what the scout guesses (line). fit: how well it guesses. cut: the heads only get what the scout brings."""
    base = dict(fit=0., cut=0.); N = 160; U = np.linspace(0, 1, N); P = [(.08, .02, .9), (.21, .015, .45), (.37, .03, .75), (.52, .012, .5), (.66, .022, 1.), (.83, .018, .6), (.95, .02, .8)]
    TRUE = (lambda U, P: sum(h * np.exp(-((U - c) / w) ** 2) for c, w, h in P) + .05)(U, P); GUESS = .32 + .18 * np.sin(U * 17) + .16 * np.sin(U * 41 + 2) + .08 * np.sin(U * 73)
    def draw(self, g, v, t):
        x = -6.6 + 13.2 * self.U; f = v["fit"]; w = (1 - f) * .10 * np.sin(self.U * 30 + t * 6) + .012 * np.sin(self.U * 50 + t * 4); q = mixc(self.GUESS, self.TRUE + .03, f) + w; chosen = q > .27; h = self.TRUE * np.where(chosen, 1, 1 - v["cut"]); floor(g, -6.7, 6.7, -2.6)
        for i in range(self.N): g.rect(x[i] - .034, -2.6, x[i] + .034, -2.6 + 5. * h[i], C["orange"], .85, .25, .01); g.rect(x[i] - .034, -3.2, x[i] + .034, -2.8, C["teal"] * (.45 + .65 * (chosen[i] if v["cut"] > .3 else .5)), 1, .3 * chosen[i] * v["cut"], .01)
        g.line(list(zip(x, -2.6 + 5. * q)), C["warm"], .075, 1, .9)


class S06Scout(Look):
    T, sid = T, "s06"
    def construct(self):
        b = Book(); self.play(b.come(.3), run_time=.3); self.play(b.to("k", 11, rate_func=lambda u: 1 - (1 - u) ** 1.7), run_time=self.left("a1", "stop", 0, .1)); self.play(b.to("stop", 1), run_time=.5); self.until(self.t("b1", d=-.2)); so = src("DeepSeek-V3.2, 2025"); self.play(b.to("stop", 0), FadeIn(so), run_time=.3); self.play(b.to("k", 17, rate_func=lambda u: 1 - (1 - u) ** 1.7), run_time=self.left("b1", "on", 0, -.3))
        c = Two(); self.next(c, src("DeepSeek-V3.2, 2025")); l1, l2 = label("the note, to be read", 0, -3.35, 44), label("576 numbers", 0, 3.3, 54); self.play(FadeIn(l1), FadeIn(l2), run_time=.4); self.on("b1", "each", 0, -.5); self.play(c.to("x", 0), l1.animate.shift(LEFT * 3.1), l2.animate.shift(LEFT * 3.1), run_time=.7); self.on("b1", "leaves"); self.play(c.to("small", 1), FadeIn(label("to be glanced at", 3.97, -3.35, 44)), FadeIn(label("128 numbers", 3.97, 1.5, 56)), run_time=.6); self.on("b1", "glanced", 0, -.4); self.play(c.to("look", 1), run_time=.4); self.until(self.t("c1", d=-.5))
        m = Marks(); self.next(m, tag()); self.play(m.to("x", 1, rate_func=linear), run_time=self.left("c1", "2048", 0, -.1)); self.play(m.to("pick", 1), FadeIn(plate("the best 2,048 are read", 0, 3.2, 50)), run_time=.6); self.on("c1", "heads"); self.play(m.to("beam", 1), run_time=.5); self.until(self.t("d1", d=-6.1))
        k = Corridor(all=.42, pick=1., seed=1.); self.next(k); per = (self.t("d1", d=-.45) - self.renderer.time) / 3
        for s in (1, 2, 3):
            k.set(seed=s, scout=.8); self.play(k.to("scout", 45, rate_func=lambda u: u ** 2.6), k.to("cam", 1.7 * s, rate_func=linear), k.to("beams", 1, rate_func=lambda u: ease(.35, .7, u)), run_time=per * .86); self.play(k.to("beams", 0), k.to("cam", 1.7 * s + .25, rate_func=linear), run_time=per * .14)
        l = Learn(); a = says("where the heads look", -6.6, 3.2, 34, ORANGE); b = says("what the scout expects", 6.6, 3.2, 34, "#FFF6DA", True); self.next(l, a, b, tag()); self.on("d1", "practice"); self.play(l.to("fit", 1), run_time=self.left("d1", "then", 0, -.1)); self.on("d1", "make"); self.play(l.to("cut", 1), run_time=1.2); self.close(END, .3)
