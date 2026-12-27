"""11.2, scene 7: the real twenty-seven. The Leaderboard Illusion, the arena's answer, and our own rough count."""
from kit import *
import style

T = dict(a1=0.4, b1=19.4, c1=27.7, d1=34.0, e1=48.8, f1=64.8)
END = 76.6
MUSIC = [(0.0, 0.4), (19.0, 0.6), (27.0, 0.3), (33.5, 0.5), (48.0, 0.4), (56.0, 0.5), (64.0, 0.4), (76.0, 0.3)]
NXT, NYT = 17, 9; META = np.random.default_rng(8).permutation(NXT * NYT)[:27]


TONE = np.array([rgb(q) for q in ("#54402F", "#634530", "#5A3A38", "#4A3A34", "#6A4E34")])[np.random.default_rng(21).integers(0, 5, NXT * NYT)]
def arena_(g, t, votes=1., meta=0., own_=0., dim=1.):
    """A field of models without names. dim: how much of it shows when it lies behind something else."""
    P = .81; k = np.arange(NXT * NYT); X = (k % NXT - (NXT - 1) / 2) * P; Y = (k // NXT - (NYT - 1) / 2) * P; r = np.random.default_rng(2); own = r.permutation(NXT * NYT)[:9]; glow = np.zeros(len(k)); lamp = C["cream"]
    for q in range(9):
        u = t * .8 + q / 9; e = int(u); f = u - e; p = np.random.default_rng(e * 31 + q).integers(0, len(k), 2); a = np.sin(np.pi * f) * votes; glow[p] = np.maximum(glow[p], a * .55); win = p[0]; glow[win] = max(glow[win], a if f > .45 else 0)
        if p[0] != p[1]: g.line([(X[p[0]], Y[p[0]]), (X[p[1]], Y[p[1]])], C["a"], .045, .6 * a * dim, .3)
    rank = {m: i for i, m in enumerate(META)}
    for i in k:
        m = float(np.clip(meta - rank[i], 0, 1)) if i in rank else 0.; o = own_ * (i in own); col = mixc(TONE[i], lamp, glow[i] * .85); col = mixc(col, C["gold"], m); s = .31 + .04 * m * np.sin(t * 3 + i); g.rect(X[i] - s, Y[i] - s, X[i] + s, Y[i] + s, col, dim + (.85 - dim) * .7 * glow[i] * (dim < 1), .05 + .6 * m + .5 * glow[i], .08, C["cream"], .08, o)


class Arena(Canvas):
    """votes: how busy it is. meta: how many of the 27 have lit up. own: the tiles of the authors' company get a ring."""
    base = dict(votes=1., meta=0., own=0.)
    def draw(self, g, v, t): arena_(g, t, v["votes"], v["meta"], v["own"])


class Frost(Canvas):
    """27 heights nobody outside has seen."""
    base = dict(up=0.)
    def draw(self, g, v, t):
        for k in range(27): x = -6.1 + k * 12.2 / 26; h = (2.2 + 1.5 * np.sin(t * (.7 + .11 * (k % 5)) + k * 2.4)) * v["up"]; g.rect(x - .17, -3.0, x + .17, -3.0 + h + .6, C["a"], .75, .35, .06)
        g.rect(-6.8, -3.25, 6.8, 2.75, rgb("#5A4238"), .72, .05, .15, C["edge"], .04, 1)
        for q in range(9): x = -6.4 + q * 1.6 + .1 * np.sin(t * .5 + q); g.line([(x, 2.6), (x - .8, -3.1)], C["ink"], .3, .03)


sx = lambda p, k=.117: (p - 1060.5) * k          # k .30 is the close view
class Scale(Canvas):
    """Two copies of one model on the arena's own scale. apart: from one point to two. four: the models between them. rng: the ranges from the paper."""
    base = dict(apart=0., four=0., rng=0., votes=0.); near = False
    def draw(self, g, v, t):
        k_ = .30 if self.near else .117; sx = lambda p: (p - 1060.5) * k_; f = v["apart"]; arena_(g, t, .9, dim=.42); g.rect(-7.3, -4.2, 7.3, -1.9, C["dark"], .88, 0, .01); g.line([(-7.2, -1.9), (7.2, -1.9)], C["cream"], .08, 1, .2)
        for p in (range(1038, 1084) if self.near else range(1005, 1120, 5)): g.line([(sx(p), -1.9), (sx(p), -1.9 + (.34 if p % 10 == 0 else .18))], C["cream"], .055, .8)
        for q in range(4): x = 1056.75 + q * 2.5; a = float(np.clip(v["four"] - q, 0, 1)); q_ = .24 * a; g.rect(sx(x) - q_, -q_, sx(x) + q_, q_, C["sand"], a, .3, .07)
        for p, lo, hi, s in ((1052, 22, 21, -1), (1069, 23, 19, 1)):
            x = 1060.5 + (p - 1060.5) * f; y = .0 + s * .95 * v["rng"]
            if v["rng"] > .01: r = v["rng"]; g.rect(sx(p - lo * r), y - .55, sx(p + hi * r), y + .55, mixc(C["dark"], C["sand"], .62), .94, .2, .14, C["cream"], .06, .9)
            if v["votes"] > .01: u = (np.arange(12) / 12 + t * .4) % 1; g.dots(sx(x) - s * (6.2 * (1 - u) + .4), y + .22 * np.sin(np.arange(12) * 2.4), C["pale"], v["votes"] * np.sin(np.pi * u), 8., .8)
            big = .72 if self.near else .40; breath = big * (1 + .03 * np.sin(t * 2.4 + s)); g.line([(sx(x), y - .1), (sx(x), -1.9)], C["cream"], .10, .9, .2); g.rect(sx(x) - breath, y - breath, sx(x) + breath, y + breath, C["cream"], 1, .9, .16)


class Rain(Canvas):
    """New votes pile up on the lucky ones, and the score sinks towards what the model is worth."""
    base = dict(n=0.)
    def light(self): return 1 / (1 + self["n"])
    def draw(self, g, v, t):
        n = v["n"]; y0 = -2.95; h0 = .62; h = h0 * (1 + n); x0, x1 = -6.3, -1.3; cols = 24; w = (x1 - x0) / cols; rows = int(np.ceil(h / w))
        r = np.random.default_rng(4)
        for i in range(rows):
            for j in range(cols):
                y = y0 + (i + .5) * w
                if i * w + .02 > h: continue
                lucky = i * w < h0 - .01; g.disc(x0 + (j + .5) * w, y, w * .40, C["gold"] if lucky else C["sand"] * (.75 + .25 * r.random()), 1, .35 if lucky else .02)
        if n < 5.8 and n > 0: q = np.random.default_rng(int(t * 25)); m = 46; top = y0 + h; g.dots(q.uniform(x0, x1, m), top + q.random(m) * max(3.0 - top, .1), C["pale"], .9, 7., .6)
        base, up = -2.0, 4.3; g.line([(.6, base), (6.6, base)], C["cream"], .13, 1, .4); y = base + up * self.light(); past = np.linspace(0, n, 50); g.line([(1.0 + 4.9 * p / 6, base + up / (1 + p)) for p in past], C["gold"], .20, .9, .4); x = 1.0 + 4.9 * n / 6; g.disc(x, y, .44, C["gold"], 1, 1.3)


class MarchScene(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Arena(); self.play(m.come(.3), run_time=.3); ti = plate("27", 0, 0, 130, GOLD); self.on("a1", "27", d=-.2); self.play(FadeIn(ti, scale=.8), run_time=.35); self.on("a1", "theres", d=-.1); self.play(FadeOut(ti), run_time=.25); c = plate("Chatbot Arena", 0, 2.45, 64, INK); cy = plate("its name in 2025", 0, 1.45, 40, SAND); self.on("a1", "chat", d=-.2); self.play(FadeIn(c), FadeIn(cy), run_time=.3); self.on("a1", "two", d=-.2); vo = VGroup(plate("answer 1", -2.9, -.6, 68, INK), plate("answer 2", 2.9, -.6, 68, INK)); self.play(FadeIn(vo), run_time=.3); self.on("a1", "vote", d=-.1); box = RoundedRectangle(width=vo[1].width + .25, height=vo[1].height + .25, corner_radius=.14, stroke_color=GOLD, stroke_width=7).move_to(vo[1]).set_z_index(8); self.play(FadeIn(box), run_time=.25)
        self.on("a1", "2025", d=-.2); self.play(FadeOut(VGroup(vo, box, c, cy)), run_time=.25); sr = plate("Singh et al. 2025, The Leaderboard Illusion", 0, 2.45, 42, INK); self.play(FadeIn(sr), run_time=.3); self.on("a1", "whose", d=-.2); co = plate("led by Cohere, whose models compete there too", 0, 1.35, 34, SAND); self.play(FadeIn(co), m.to("own", 1), run_time=.4); self.on("a1", "many", d=-.3); rp = plate("reported: many versions tested in private", 0, -.75, 40, INK); self.play(FadeIn(rp), run_time=.3); self.on("a1", "publish", d=-.2); r2 = plate("and only the preferred score published", 0, -1.85, 40, INK); self.play(FadeIn(r2), run_time=.3)
        self.until(T["b1"] - .3); self.play(FadeOut(VGroup(sr, co, rp, r2)), m.to("own", 0), m.to("votes", .25), run_time=.3); s2 = src("Singh et al. 2025, abstract, p. 11 and p. 28"); wd = plate("March 2025", -4.6, 3.3, 40, INK); self.play(FadeIn(wd), FadeIn(s2), run_time=.3); self.on("b1", "they", d=-.2); self.play(m.to("meta", 27), run_time=2.0, rate_func=linear); ct = plate("27, seemingly Meta's", 0, .0, 60, GOLD); self.play(FadeIn(ct), run_time=.3); self.on("b1", "said", d=-.2); q = plate("“Who are you?”", 0, -1.6, 50, INK); self.play(FadeIn(q), run_time=.3)
        self.until(T["c1"] - .35); bye(self); f = Frost(); s2 = src("Singh et al. 2025, p. 14"); self.play(f.come(.2), f.to("up", 1), FadeIn(s2), run_time=.4); qs = VGroup(label("scores: unknown", 0, .55, 66, INK), label("how one was chosen: unknown", 0, -.75, 48, INK)); self.play(FadeIn(qs[0]), run_time=.3); self.on("c1", "how", 1, d=-.1); self.play(FadeIn(qs[1]), run_time=.3); self.on("c1", "luck", d=-.2); h = label("was it luck? nobody outside can say", 0, 3.2, 40, GOLD); self.play(FadeIn(h), run_time=.3)
        # ---- one model, twice
        self.until(T["d1"] - .35); bye(self); Scale.near = True; s = Scale(); s2 = src("Singh et al. 2025, p. 15"); self.play(s.come(.25), FadeIn(s2), run_time=.3); a = plate("one model", 0, 2.1, 84, INK); self.play(FadeIn(a), run_time=.3); self.on("d1", "twice", d=-.2); self.play(FadeOut(a), run_time=.15); a = plate("sent in twice, under two names", 0, 3.0, 56, INK); self.play(FadeIn(a), run_time=.3); self.on("d1", "scale", d=-.2); ax = VGroup(*[label(f"{p}", sx(p, .30), -2.65, 48, SAND) for p in (1040, 1050, 1060, 1070, 1080)]); self.play(FadeIn(ax), run_time=.3); ar = label("the arena's own scale", 0, -3.45, 38, SAND); self.play(FadeIn(ar), run_time=.3); self.on("d1", "one", 1, d=-.2); self.play(s.to("apart", 1), run_time=.7); n1 = label("1069", sx(1069, .30) + .3, 1.15, 88, GOLD); self.on("d1", "1069", d=-.2); self.play(FadeIn(n1), run_time=.3); n2 = label("1052", sx(1052, .30) - .3, 1.15, 88, INK); self.on("d1", "1052", d=-.2); self.play(FadeIn(n2), run_time=.3); self.on("d1", "four", d=-.3); tg = tag("places of the four sketched"); self.play(s.to("four", 4), FadeIn(tg), run_time=.9)
        # ---- the answer, and our count
        self.until(T["e1"] - .3); bye(self); bg = Arena(votes=.5); pg = style.sheet(11.4, 5.4); hd = label("The arena's answer, May 2025", 0, 1.6, 44, PENCIL); q1 = typed(["any provider may test in private,", "“as long as we have capacity for it”"], -5.0, .55, 38, .68, PENCIL); q2 = typed(["the difference is “within the", "expected statistical noise”"], -5.0, -1.25, 38, .68, PENCIL); s2 = src("LMArena, Our Response to “The Leaderboard Illusion”"); self.play(bg.come(.2), FadeIn(pg), FadeIn(hd), FadeIn(s2), run_time=.3); self.on("e1", "any", d=-.2); self.play(FadeIn(q1), run_time=.3); self.on("e1", "difference", d=-.2); self.play(FadeIn(q2), run_time=.3)
        self.on("e1", "thats", d=-.35); bye(self); Scale.near = False; s = Scale(apart=1.); ax = VGroup(*[label(f"{p}", sx(p), -2.65, 44, SAND) for p in (1010, 1030, 1050, 1070, 1090, 1110)]); s2 = src("ranges: Singh et al. 2025, p. 15"); tg = tag("our rough estimate"); self.play(s.come(.2), FadeIn(s2), FadeIn(tg), FadeIn(ax), run_time=.3); self.play(s.to("rng", 1), run_time=.6); n1, n2 = label("1069", sx(1069 + 19) + 1.4, .72, 64, INK), label("1052", sx(1052 - 22) - 1.4, -1.18, 64, INK); self.play(FadeIn(n1), FadeIn(n2), run_time=.25); self.on("e1", "own", d=-.4); self.play(s.to("votes", 1), run_time=.4); self.on("e1", "roughly", d=.1); st = stamp("about 1 in 4", 0, 2.62, 68, INK, -4); self.on("e1", "one", 2, d=-.2); self.play(slam(st), s.to("votes", 0))
        # ---- new votes
        self.until(T["f1"] - .3); bye(self); r = Rain(); tg = tag(); L = VGroup(label("votes", -3.8, 3.15, 58, INK), label("score", 3.9, 3.15, 58, GOLD), label("what it's worth", 3.6, -2.95, 50, INK)); self.play(r.come(.2), FadeIn(L), FadeIn(tg), run_time=.3); self.on("f1", "new", d=-.2); self.play(r.to("n", 2.2), run_time=self.left("f1", "help", d=.3)); self.play(r.to("n", 6), run_time=self.left("f1", "wait", d=.8), rate_func=rate_functions.ease_out_sine); self.close(END, .3)
