"""12.1, scene 5: a long list of invented examples in the prompt."""
from kit import *

T = dict(a1=0.5, b1=14.3, c1=25.8)
END = 45.0
MUSIC = [(0, .4), (14, .4), (22, .6), (25.5, .4), (38, .5), (44, .4)]


class Paper(Land):
    K, INKS = 8, ("stone", "cloth")
    """A strip of paper rolls out along the lane, page by page. n: how far."""
    base = Land.base | dict(n=0., lid=0., lan=1., goal=1.)
    def setup(self):
        super().setup(); self.path = way(self.K); N = 74; f = np.linspace(.10, .97, N); p = np.array([path_at(self.path, q) for q in f]); d = np.gradient(gaussian_filter(p, (2, 0)), axis=0); d /= np.hypot(*d.T)[:, None]; self.p, self.d = p, d; self.lights = [lambda v, t: [(*path_at(self.path, .10 + .89 * v["n"]), v["lan"], 1.35)]]
    def over(self, g, v, t):
        N = len(self.p); near = self.p[-1] + np.array([.5, .55]); x, y, sc = self.put(*near, v); v["goal"] > .5 and crate(g, float(x), float(y), 1.0 * float(sc) ** .8, t, v["lid"])
        for k in range(N - 1, -1, -1):
            f = float(np.clip(v["n"] * N - k, 0, 1))
            if f <= 0: continue
            c, d = self.p[k], self.d[k]; n = np.array([-d[1], d[0]]); L = .5 * 1.02 * np.hypot(*(self.p[1] - self.p[0])); q = np.array([c + d * L * i + n * .27 * j for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); X, Y, S = self.put(*q.T, v); lift = .5 * (1 - f)
            if np.abs(X).min() > 7.6 or np.abs(Y).min() > 4.6: continue
            P = np.array(list(zip(X, Y + lift))); g.poly(P, C["paper"] * (1.02 if k % 2 else .88), f, .12); m = lambda a, b: tuple(P[0] * (1 - a) * (1 - b) + P[1] * a * (1 - b) + P[2] * a * b + P[3] * (1 - a) * b)
            g.line([m(.35, .2), m(.35, .6)], C[self.INKS[0]] * .8, .035 * float(S[0]), f); g.line([m(.7, .35), m(.7, .85)], C[self.INKS[1]], .05 * float(S[0]), f)


class Useful(Paper):
    """The same strip with harmless pages, along another lane."""
    K, INKS = 5, ("teal", "leaf"); base = Paper.base | dict(goal=0.)


class Bricks(Canvas):
    """One pile for each doubling of the list. n: piles shown, up: how much higher training has made them, two: the same for harmless tasks."""
    base = dict(n=0., up=0., two=0., cx=0., cy=0., z=1.)
    def draw(self, g, v, t):
        g = Eye(g, v["cx"], v["cy"], v["z"]); B = -1.95; g.rect(-7.3, -4.2, 7.3, 4.2, C["room"] * .62, 1, 0, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], -5, 4.2, 5, -2, C["glow"], .20, 0); g.rect(-7.3, -4.2, 7.3, B, C["wood"] * .95, 1, 0, 0); g.line([(-7.3, B), (7.3, B)], C["cloth"], .05, .8)
        for k in range(5):
            f = sm(k, k + 1, v["n"] * 5)
            if f <= 0: continue
            x = -5.4 + 2.7 * k; w = 1.16; h0 = 3.75 * .72 ** k; h = h0 * (1 + .42 * v["up"]) * (1 if k == 0 else .5 + .5 * f)
            self.pile(g, x, w, h, C["gold"], f, k)
            if v["up"] > .01: g.line([(x - w - .08, B + h0), (x + w + .08, B + h0)], C["ink"], .05, v["up"], 0, dash=(.10, .08))
            L = .072 * 2 ** k; g.rect(x - L, -2.46, x + L, -2.10, C["paper"], f, .1, .02)
    def pile(self, g, x, w, h, col, a, seed):
        b = .44; j = 0; y = -1.95
        with g.clip(x - w - .1, y, x + w + .1, y + max(h, .001)):
            while j * b < h:
                for i in (-1, 0, 1, 2): X = x + (i - .5 * (j % 2)) * w; g.rect(max(X - w / 2 + .02, x - w) - 0, y + j * b + .02, min(X + w / 2 - .02, x + w), y + j * b + b - .015, col * (.72 + .12 * ((i * 5 + j * 3 + seed) % 3)), a, .12, .03)
                j += 1


class ExamplesScene(Sc):
    sid, T = "s05", T
    def construct(self):
        s = self; m = Paper(z=1.15, cy=.7, cx=.0); ill = tag(); s.open(m, ill); P = m.path; x, y = path_at(P, .35); s.play(m.to("cx", x * .55), m.to("cy", y * .55 + .3), m.to("z", 1.55), run_time=s.left("a1", "examples", d=-.2)); s.play(m.to("n", .10), run_time=1.0); w = plate("weights changed: 0", 0, 3.15, 54, INK); s.on("a1", "single", d=-.3); s.play(FadeIn(w), run_time=.35)
        s.on("a1", "fills", d=-.2); q = plate("invented conversations, all in one prompt", 0, -2.75, 46, INK); s.play(FadeIn(q), run_time=.3); s.play(m.to("n", .30), m.to("cx", x), m.to("cy", y), run_time=s.left("b1", d=-.3), rate_func=linear); s.until(T["b1"] - .2); s.play(FadeOut(q), FadeOut(w), run_time=.25); c = src("Anil et al. 2024"); s.play(FadeIn(c), m.to("n", .07), m.to("cx", x * .4), m.to("cy", y * .4 + .3), run_time=1.4)
        s.on("b1", "anthropic" if any(clean(w_) == "anthropic" for w_, _ in HEARD["s05"]["b1"]) else "enthropic", d=-.3); q = plate("tried at Anthropic, on its own model", 0, 3.15, 48, GOLD); s.play(FadeIn(q), run_time=.3); s.on("b1", "few", d=-.3); s.play(FadeOut(q), run_time=.2); a = plate("a few examples: still refused", 0, 3.15, 50, INK); s.play(FadeIn(a), run_time=.3); s.on("b1", "very", d=-.4); s.play(FadeOut(a), run_time=.2); a = plate("a very long list: often gave in", 0, 3.15, 50, INK); X, Y = P[-1]; s.play(FadeIn(a), m.to("n", 1), m.to("cx", X * .62), m.to("cy", Y * .62 + .6), m.to("z", .80), run_time=1.9, rate_func=smooth); s.play(m.to("lid", .9), run_time=.6)
        s.until(T["c1"] - .35); b = Bricks(z=1.45, cx=-2.2, cy=.0); ill, c = tag(), src("after Anil et al. 2024"); s.show(b, ill, c, t=.3); s.play(b.to("n", 1 / 5), run_time=.4); u = plate("surprise at a bad answer", 2.6, 3.0, 50, GOLD); s.on("c1", "surprised", d=-.3); s.play(FadeIn(u), run_time=.3); s.play(b.to("n", 1), b.to("z", 1), b.to("cx", 0), b.to("cy", 0), run_time=2.0); l = plate("the list, twice as long each time", -.7, -3.12, 36, "#E6D6B4"); s.play(FadeIn(l), run_time=.3)
        s.on("c1", "more", d=-.1); s.drop(u); u = plate("more safety training", 2.9, 3.0, 50, INK); s.play(FadeIn(u), run_time=.3); s.on("c1", "higher", d=-.5); s.play(b.to("up", 1), run_time=1.0); s.on("c1", "went", d=-.2)
        ar = Arrow([-3.7, 3.1, 0], [6.3, -.55, 0], buff=0, color=INK, stroke_width=12, max_tip_length_to_length_ratio=.06).set_z_index(5); s.play(FadeOut(u), run_time=.2); s.play(GrowArrow(ar), run_time=1.2)
        # back on the road, with something harmless
        s.on("c1", "harmless", d=-.55); q = Useful(z=1.35, n=.05); P = q.path; x, y = path_at(P, .3); q.set(cx=x * .8, cy=y * .8 + .1); ill, c = tag(), src("Anil et al. 2024"); s.show(q, ill, c, t=.3); h = plate("harmless tasks: the same kind of law", 0, 3.15, 48, "#A9D9CE"); s.play(FadeIn(h), run_time=.3); x, y = P[-1]; s.play(q.to("n", 1), q.to("cx", x * .75), q.to("cy", y * .75 + .1), q.to("z", 1.1), run_time=max(1., END - 1.0 - s.renderer.time)); s.close(END)
