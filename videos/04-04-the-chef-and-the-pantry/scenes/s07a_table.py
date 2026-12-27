"""4.4, scene 7, first half: a table with a million scores. Sizes: one head of GPT-2, 1,024 words, 64 numbers for each query and key. Steps: Dao et al. 2022, Algorithm 0."""
from kit import *

T = dict(a1=0.4, b1=17.0, c1=26.6, d1=37.5)
END = 46.1
MUSIC = [(0, .45), (12, .6), (17, .4), (26, .55), (37, .7), (45, .3)]


class Make(Canvas):
    base = dict(lists=0., table=0., sx=0.)
    def draw(self, g, v, t):
        h = 5.4; x0, y0 = -1.7, .15; w = h; r = np.random.default_rng(5); q = r.uniform(.25, 1, (64, 4)); a = v["lists"]; hh = h * a; u = v["table"]
        row = u * 64; f = lambda k: np.clip(1 - abs(np.arange(64) - row) / 1.6, 0, 1)[:, None] * (0 < u < 1)
        g.tiles((rgb("#FF9F43") * q[..., None]) * (.85 + .25 * np.sin(t * 2.4 - np.arange(64) * .35))[:, None, None] * (.75 + .6 * f(0)[..., None]), (x0 - .75, y0 + h / 2 - hh, x0 - .75 + w / 16, y0 + h / 2), .1, 1., .3); s = v["sx"]
        g.tiles((rgb("#1FA59A") * q[::-1].T[..., None]) * 1.15 * (.85 + .25 * np.sin(t * 2.4 - np.arange(64) * .35))[None, :, None], (x0, y0 + h / 2 + .22, x0 + w * a, y0 + h / 2 + .22 + w / 16), .1, 1., .3)
        g.line([(x0, y0 - h / 2), (x0 + w, y0 - h / 2), (x0 + w, y0 + h / 2), (x0, y0 + h / 2)], C["pale"], .02, .4 * a * (u == 0), .2, True, (.14, .14))
        if u > 0: sheet(g, x0 + w / 2, y0, w, h, 50., 1., 1.5, 1., None, u, t, 3.2)
        if 0 < u < 1: y = y0 + h / 2 - u * h; g.line([(x0 - .4, y), (x0 + w, y)], C["hot"], .03, .9, .8)


class Thin(Canvas):
    base = dict(turn=0., inside=1.)
    def draw(self, g, v, t):
        z = v["turn"]; d = 4.6 * (1 - z) + 4.6 * 64 / 1024 * z; m = max(2, int(round(26 * (1 - z) + 2 * z))); block(g, (26, 26, m), (4.6, 4.6, d), (-1.7, 0), .62 + .06 * z + .10 * np.sin(t * .5), .40, v["inside"], (1., 1., 1. + 0 * z), 0., 1., -1., t, edge=.5, gain=1.2)


class Trips(Canvas):
    """The table goes out to the pantry and comes back, twice."""
    base = dict(u=2.6, clock=0., carrots=0., cells=.05)
    def draw(self, g, v, t):
        stacks(g, (-6.6, -1.9, -4.7, 2.9), 1., 1., t, 1, 3); door(g, -1.0, .5, .5, 1., 4.6); field(g, (5.0, -1.9, 6.6, 2.9), 12, 34, v["cells"], t, 1.)
        if v["carrots"] < .99: sheet(g, v["u"], .5, 3.3, 3.3, -1.0, .13, 1.9, 1 - v["carrots"], None, 1., t, 2.6)
        if abs(v["u"] - 2.6) < .02 and v["clock"] > .1 and v["carrots"] < .1: y = 2.15 - 3.3 * ((t * .55) % 1); g.line([(.95, y), (4.25, y)], C["gold"], .035, .9, .9)
        L = 11.8 * v["clock"]; g.rect(-5.9, -2.78, 5.9, -2.43, C["panel"], 1., 0, .05, C["edge"], .02); g.rect(-5.9, -2.78, -5.9 + L, -2.43, C["red"], 1., .5, .05)
        c = v["carrots"]
        if c > 0:
            n = 5200; r = np.random.default_rng(1); p = (r.random(n) + t * .16) % 1; lane = r.uniform(-1, 1, n); x = -4.6 + 9.5 * p; f = .10 + .90 * ease(.15, 3.2, np.abs(x + 1.0)); y = .5 + lane * 2.25 * f; g.dots(x, y, C["carrot"], c * (.55 + .45 * r.random(n)), 2.6, .12)


class TableScene(Sc):
    sid, T = "s07a", T
    def construct(self):
        m = Make(lists=.45); self.play(m.come(.3), run_time=.3); self.play(m.to("lists", 1), run_time=1.6); q = says("queries", -2.7, .1, 27, ORANGE_, True); k = says("keys", 3.95, 3.02, 27, TEAL_); self.play(FadeIn(q), FadeIn(k), run_time=.4); self.on("a1", "one", d=-.2); X = 4.0; h = VGroup(says("one head", X, 2.3, 30, INK), says("1,024 words", X, 1.75, 30, INK)); self.play(FadeIn(h), run_time=.35); self.on("a1", "every", d=-.2); self.play(m.to("table", .55), run_time=self.left("a1", "table", d=-.4), rate_func=linear); self.play(m.to("table", 1), run_time=1.2, rate_func=linear)
        mi = VGroup(says("1,048,576", X, .35, 42, GOLD), says("scores", X, -.15, 28, SOFT)); self.on("a1", "million", d=-.2); self.play(FadeIn(mi), run_time=.35); self.on("a1", "16", d=-.2); st = VGroup(says("16 × one list", X, -1.25, 34, INK)); bar = VGroup(*[Rectangle(width=5.4 / 16, height=5.4, stroke_color=GOLD, stroke_width=2.5).move_to([-1.7 + 5.4 / 16 * (i + .5), .15, 0]) for i in range(16)]).set_z_index(3); self.play(FadeIn(st), LaggedStart(*[Create(b) for b in bar], lag_ratio=.12), run_time=1.6)
        # ---- a strange cube
        self.until(T["b1"] - .3); c = Thin(); self.swap(c, t=.45); self.on("b1", "strange", d=-.3); self.play(c.to("turn", 1), run_time=1.5, rate_func=smooth); s = VGroup(says("1,024 × 1,024", 2.4, 1.2, 34, INK), says("only 64 deep", 2.4, .6, 34, GOLD)); self.play(FadeIn(s[0]), run_time=.3); self.on("b1", "64", d=-.3); self.play(FadeIn(s[1]), run_time=.3); self.on("b1", "not", d=-.6); o = VGroup(says("at most 57 operations", 2.4, -.75, 28, SOFT), says("for each byte", 2.4, -1.2, 28, SOFT)); ct = tag("calculated, not timed"); self.play(FadeIn(o), FadeIn(ct), run_time=.35)
        # ---- out, back, out, back
        self.until(T["c1"] - .2); r = Trips(); self.swap(r, t=.45); n = VGroup(label("memory", -5.65, 3.25, 27, SOFT), label("arithmetic", 5.8, 3.25, 27, SOFT), says("time", -5.9, -2.20, 23, SOFT)); s1 = src("Dao et al. 2022, Algorithm 0"); self.play(FadeIn(n), FadeIn(s1), run_time=.35); names = ("1  write the table", "2  fetch it", "3  write the shares", "4  fetch them"); cues_ = (("wrote", 0), ("fetched", 0), ("wrote", 1), ("fetched", 1)); old = None; ends = ("fetched", 0), ("softmax", 0), ("fetched", 1), ("values", 0)
        for i, ((w, k), s_) in enumerate(zip(cues_, names)):
            self.on("c1", w, k, -.45); q = plate(s_, 0, -3.33, 36, INK)
            if old: self.play(FadeOut(old), run_time=.15)
            e = ends[i]; d = min(1.9, max(.7, self.t("c1", *e, d=-.45) - self.renderer.time)); self.play(r.to("u", -2.75 if i % 2 == 0 else 2.6), r.to("clock", (i + 1) / 4 * .82), FadeIn(q, run_time=.3), run_time=d, rate_func=smooth); old = q
        self.on("d1", "hardly", d=-.1); self.play(r.to("cells", .16, rate_func=there_and_back), run_time=1.0); self.on("d1", "one", d=-.3); self.play(r.to("carrots", 1), FadeOut(old), run_time=.6); q = plate("one chop per carrot", 0, -3.33, 36, CARROT); self.play(FadeIn(q), r.to("clock", 1), run_time=.5); self.on("d1", "two", d=-.2); b = plate("2,097,152 carrots", 1.7, .5, 48, CARROT); self.play(FadeIn(b, scale=1.1), run_time=.4); self.close(END)


ORANGE_, TEAL_ = "#FF9F43", "#3CC9BD"
