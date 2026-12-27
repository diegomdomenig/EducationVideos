"""11.1, scene 3: a hundred questions from each of 57 subjects. Numbers of flawed questions: Gema et al. 2024, Table 5. Which of the hundred they are is invented. The band is our own reading."""
from kit import *

T = dict(a1=0.5, b1=10.3, c1=17.6, c2=28.2, d1=32.2, e1=42.5, f1=57.4)
END = 67.4
MUSIC = [(0, .35), (12, .5), (20, .45), (32, .55), (40, .35), (54, .55)]
BADS = np.array([57, 26, 25, 18, 17, 14, 13, 12, 12, 11, 10, 9, 9, 9, 6, 6, 6, 5, 5, 5, 4, 4, 4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2] + [1] * 10 + [0] * 9); assert len(BADS) == 57
PLACE = np.array([np.random.default_rng(100 + k).permutation(100) for k in range(57)]); WRONGS = PLACE < BADS[:, None]; V10 = (np.random.default_rng(8).permutation(100) < 57).reshape(10, 10)


class Drawers(Canvas):
    base = dict(open=0., fall=0.)
    def draw(self, g, v, t):
        nx, ny = 19, 3; w, h = 13.4 / nx, 5.1 / ny
        for k in range(57):
            i, j = k % nx, k // nx; x0, y1 = -6.7 + i * w, 1.55 - j * h; f = float(np.clip(v["fall"] * 1.6 - .6 * rnd(5, 57)[k], 0, 1)); on = float(np.clip(v["open"] * 57 - k, 0, 1)); g.rect(x0 + .04, y1 - h + .06, x0 + w - .04, y1 - .06, C["card"], .45 + .55 * on, 0, .07, C["brass"] * .8, .03, .4 + .6 * on); n = 13
            for q in range(int(f * n)): y = y1 - h + .18 + q * .098; g.rect(x0 + .11, y, x0 + w - .11, y + .062, C["paper"] * (.86 + .1 * np.sin(q * 2 + k)), .95, .06, .01)
        if 0 < v["fall"] < 1:
            r = rnd(11, 500).reshape(5, 100); p = (r[2] * 3 + v["fall"] * 3.2) % 1; g.dots(-6.6 + 13.2 * r[0], 3.6 - p * (1.8 + 4.6 * r[1]), C["paper"], np.sin(np.pi * p), 5, .3)


class Wall(Canvas):
    """5,700 questions, one row for each subject. come: rows shown, sweep: rows checked, sort: the flawed ones gather at the right, dim."""
    base = dict(up=0., sweep=0., sort=0., first=0.); BOX = (-6.7, -3.35, 6.7, 3.55)
    def setup(self): flat = np.arange(5700).reshape(100, 57).T; self.end = flat >= 5700 - round(5700 * .0649)
    def draw(self, g, v, t):
        r = np.arange(57)[:, None]; on = np.clip(v["up"] * 100 - np.arange(100)[None] - 6 * rnd(4, 57)[:, None], 0, 1); seen = np.clip(v["sweep"] - r, 0, 1); bad = WRONGS * seen; s = v["sort"]; bad = bad * (1 - s) + self.end * s; lit = np.exp(-((v["sweep"] - r) / 1.4) ** 2) * (0 < v["sweep"] < 56.9); pale = (.62 + .05 * np.sin(t * 1.3 + r + np.arange(100)[None] * .4) + .4 * lit)[..., None] * C["paper"]
        col = pale * (1 - bad[..., None]) + C["red"] * bad[..., None]; col = col * (1 - .75 * v["first"] * (r > 0))[..., None]; col = col * on[..., None] + C["dark"] * (1 - on[..., None]); g.tiles(col, self.BOX, .2); g.lampgrid(bad * on * (1 - .8 * v["first"] * (r > 0)), self.BOX, C["red"], .5)


class Hundred(Canvas):
    """Virology's hundred questions and a score on them. bar in percent."""
    base = dict(out=0., bar=0., a=1.)
    def draw(self, g, v, t):
        s = .665; x0, y1 = -6.65, 3.33; k = 0; good = np.cumsum(~V10.ravel()).reshape(10, 10) - 1
        for r in range(10):
            for c in range(10):
                x, y = x0 + (c + .5) * s, y1 - (r + .5) * s; b = V10[r, c]; o = v["out"]
                if b: y -= 9 * o * o * (.6 + .4 * rnd(9, 100)[r * 10 + c]); g.rect(x - .29, y - .29, x + .29, y + .29, C["red"], 1, .35, .05)
                else: g.rect(x - .29, y - .29, x + .29, y + .29, C["paper"] * (.9 + .05 * np.sin(t * 2 + r + c)), 1, .12 + .3 * o, .05)
        g.rect(1.2, -3.1, 2.9, 2.6, C["tile"], 1, 0, .08, C["edge"], .025); g.rect(1.2, -3.1, 2.9, -3.1 + 5.7 * v["bar"] / 100, C["brass"], 1, .5, .08)


class Split(Canvas):
    """6.5 points of a hundred, enlarged to the width of the frame. two: light on the plain mistakes, rest: on the others."""
    base = dict(two=0., rest=0., open=0.); PARTS = [("two", 1.42), ("two", .62), ("rest", 2.47), ("rest", 1.54), ("rest", .44)]; W = 13.3
    @classmethod
    def edges(q): c = np.concatenate([[0], np.cumsum([p for _, p in q.PARTS])]); return -6.65 + q.W * c / c[-1]
    def draw(self, g, v, t):
        X = self.edges(); o = ease(0, 1, v["open"]); full = 13.3; g.rect(-6.65, 2.75, 6.65, 3.6, C["paper"], 1, .12, .05); xr = 6.65 - full * .0649; hatch(g, xr, 2.75, 6.65, 3.6, 1, .2, .05, lamp=.5, fill=.4)
        for a, b in ((xr, -6.65), (6.65, 6.65)): g.line([(a, 2.75), (a + (b - a) * o, 2.75 - .85 * o)], C["red"], .05, .7)
        for i, (k, p) in enumerate(self.PARTS):
            a = o * (.35 + .65 * v[k]); hatch(g, X[i] + .06, -1.35, X[i + 1] - .06, 1.9, a, .3, .09 if k == "two" else .045, lamp=.5 * v[k] * (k == "two"), fill=.42 if k == "two" else .1); g.rect(X[i] + .06, -1.35, X[i + 1] - .06, 1.9, C["red"], 0, 0, .05, C["red"], .035, a)


class Sky(Canvas):
    """The top of the scale, 90 to 100 percent, with the band. wob: a dashed line that looks for its place."""
    base = dict(band=0., line=1., find=0., drop=0.); Y = staticmethod(lambda p: -3.3 + 6.9 * (p - 90) / 10)
    def draw(self, g, v, t):
        for p in range(90, 101, 2): g.line([(-5.4, self.Y(p)), (6.7, self.Y(p))], C["edge"], .025, .6)
        if v["band"] > .01: band(g, -5.4, 6.7, self.Y(93.5), self.Y(98), self.Y(100), v["band"], t, max(v["drop"], .01))
        if v["line"] > .01: p = 93.5 + v["find"] * (2.25 + 2.15 * np.sin(t * 1.9)); g.line([(-5.4, self.Y(p)), (6.7, self.Y(p))], C["ink"], .07, v["line"], .8, dash=[.24, .2])


class AuditScene(Sc):
    sid, T = "s03", T
    def construct(self):
        s = self; m = Drawers(); h = label("MMLU", 0, 2.35, 120, INK); s.play(m.come(.35), FadeIn(h), run_time=.4); s.play(m.to("open", .35), run_time=2.); s.on("a1", "14", d=-.2); s.play(h.animate.scale(.62).move_to([-5.05, 2.75, 0]), run_time=.35); a = VGroup(label("14,000", -.6, 2.5, 72, INK), label("questions", -.6, 1.92, 40, SOFT)); s.play(FadeIn(a), run_time=.25); s.on("a1", "57", d=-.2); b = VGroup(label("57", 4.6, 2.5, 72, INK), label("subjects", 4.6, 1.92, 40, SOFT)); s.play(FadeIn(b), m.to("open", 1), run_time=.8); s.play(m.to("fall", 1, rate_func=linear), run_time=s.left("a1", "online", d=.45))
        w = Wall(up=.06); s.until(T["b1"] - .3); so = src("Gema et al., 2024 · which ones is invented"); s.swap(w, so, t=.4); s.play(w.to("up", 1.08, rate_func=linear), run_time=s.left("b1", "went", d=-.6)); s.on("b1", "went", d=-.1); s.play(w.to("sweep", 57.5, rate_func=linear), run_time=s.left("c1", d=-.05))
        # ---- virology
        s.on("c1", "came", d=-.3); s.play(w.to("first", 1), run_time=.5); s.on("c1", "something", d=-.35); v = Hundred(); so = src("Gema et al., 2024 · which ones is invented"); t = VGroup(says("Virology", 3.4, 2.3, 58), says("57 of 100", 3.4, 1.35, 54, WRONG), says("are flawed", 3.4, .62, 46, SOFT)); s.swap(v, t[0], so, t=.4); s.on("c1", "57", d=-.15); s.play(FadeIn(t[1:]), run_time=.3); s.on("c1", "score", d=-.2); g = says("GPT-4 Turbo", 3.4, -1.05, 40, SOFT); s.play(FadeIn(g), run_time=.3); s.on("c1", "60", d=-.5); s.play(v.to("bar", 60), run_time=.7); n = says("60%", 3.4, -2.55, 100); s.play(FadeIn(n), run_time=.25)
        s.on("c2", "questions", d=-.1); s.play(v.to("out", 1, rate_func=linear), FadeOut(t[1:]), run_time=.9); u = VGroup(says("43 questions", 3.35, 1.35, 40), says("in order", 3.4, .62, 46, SOFT)); s.play(FadeIn(u), run_time=.25); s.on("c2", "got", d=-.35); s.play(FadeOut(n), v.to("bar", 93), run_time=.6); n = says("93%", 3.4, -2.55, 100, GOLD); s.play(FadeIn(n), run_time=.25)
        # ---- the whole exam
        s.until(T["d1"] - .3); w = Wall(up=1.1, sweep=58); so = src("Gema et al., 2024"); s.swap(w, so, t=.4); s.on("d1", "estimate", d=-.1); s.play(w.to("sort", 1), run_time=.8); s.on("d1", "6", d=-.15); p = plate("6.5%", 2.6, 0, 150, INK, WRONG); s.play(FadeIn(p), run_time=.3); s.on("d1", "perfect", d=-.3); X = 6.7 - 13.4 * .0649; s.play(FadeOut(p), run_time=.2); d = VGroup(DashedLine([X, -3.45, 0], [X, 3.7, 0], color=INK, stroke_width=9, dash_length=.2)).set_z_index(5); q = plate("93.5%?", 2.4, 0, 120, INK, GOLD); s.play(FadeIn(d), run_time=.3); s.on("d1", "93", d=-.2); s.play(FadeIn(q), run_time=.3); s.play(bump(q, 1.08), run_time=1.1)
        # ---- what they counted
        s.on("e1", "depends", d=-.3); c = Split(); X = Split.edges(); so = src("Gema et al., 2024, Table 5"); s.swap(c, so, t=.4); s.play(c.to("open", 1), run_time=.6); s.on("e1", "only", d=-.1); s.play(c.to("two", 1), run_time=.4); mid = lambda i, j: (X[i] + X[j]) / 2; n = plate("2.0", mid(0, 2), .28, 116, INK); s.on("e1", "two", d=-.1); s.play(FadeIn(n), run_time=.25); s.on("e1", "where", d=-.2); l = VGroup(says("the key is wrong", -6.6, -2.0, 36)); s.play(FadeIn(l), run_time=.3); s.on("e1", "right", d=-.2); l2 = VGroup(says("or the right answer", -6.6, -2.6, 36), says("isn't there", -6.6, -3.2, 36)); s.play(FadeIn(l2), run_time=.3)
        s.on("e1", "others", d=-.3); n2 = plate("4.5", mid(2, 5), .28, 116, INK); s.play(c.to("rest", 1), FadeIn(n2), run_time=.35); s.on("e1", "muddled", d=-.2); r = label("the question is muddled", 3.15, -2.05, 40, INK); s.play(FadeIn(r), run_time=.3); s.on("e1", "several", d=-.1); r2 = label("or several answers are right", 3.15, -2.85, 40, INK); s.play(FadeIn(r2), run_time=.3); s.on("e1", "guess", d=-.2); s.play(bump(n2, 1.15), run_time=.9)
        # ---- a band
        s.on("e1", "wanted", d=.35); k = Sky(); ax = VGroup(*[says(f"{p}%", -5.6, Sky.Y(p) - (.12 if p < 100 else .22), 32, SOFT, True) for p in range(90, 101, 2)]); ill = tag("our reading of their count"); s.swap(k, ax, t=.4); s.on("f1", "band", d=-.5); s.play(FadeIn(ill), k.to("band", 1), k.to("drop", 1), run_time=.9); s.on("f1", "98", d=0); e = plate("errors in the answer key", .65, 2.9, 46, INK, WRONG); s.play(FadeIn(e), run_time=.3); s.on("f1", "nobody", d=-.2); z = plate("the ceiling is somewhere in here", .65, .75, 40, INK); s.play(k.to("find", 1), FadeIn(z), run_time=.6); s.close(END, .35)
