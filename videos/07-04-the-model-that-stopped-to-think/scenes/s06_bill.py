"""7.4, scene 6: a thousand attempts, measured with the gold ruler and in dollars."""
from kit import *

T = dict(a1=0.4, b1=15.4, c1=24.3, d1=30.3, e1=41.3, f1=57.1)
END = 71.3
MUSIC = [(0, .35), (14, .5), (23, .55), (27, .1), (31, .55), (42, .35), (53, .1), (57, .6), (64, .4), (74, .3)]
ROWS = [("one attempt", 1, 11.1), ("64, and a vote", 64, 12.5), ("1,000, and a scorer", 1000, 13.9)]; YS = (.72, -1.06, -2.84)


class Exam(Painted):
    """Fifteen cards in a row, filled as far as the average score goes: old (1.8), then s0, s1, s2 for the three ways"""
    def __init__(self): super().__init__(Exam.paint, z=-5, a=1., old=0., r0=0., r1=0., r2=0., many=0.)
    def row(self, c, y, s, a, col=INK, h=.84):
        for i in range(15):
            x = -6.02 + .86 * i; f = clip01(s - i); box(c, x, y, .74, h, .08, "#222838", a, "#59617A", .03)
            if f > .01: c.save(); c.rectangle(x - .37, y - h / 2, .74 * f, h); c.clip(); glow(c, x, y, .8, col, .15 * a); box(c, x, y, .74, h, .08, col, a); c.restore()
    def paint(self, c, v):
        a = v["a"]; night(c, a); t = self.time; self.row(c, 2.50, 0, .4 * a, SOFT); [self.row(c, y, 0, .4 * a) for y in YS]; self.row(c, 2.50, 1.8 * sm(0, 1, v["old"]), a * clip01(4 * v["old"]), SOFT)
        for k in range(3): self.row(c, YS[k], ROWS[k][2] * sm(0, 1, v[f"r{k}"]), a * clip01(4 * v[f"r{k}"]), GOLD if k == 2 else INK)


class Crowd(Painted):
    """n: attempts as short ribbons that fill the frame, in no order"""
    AT = np.random.default_rng(6).permutation(1000)
    def __init__(self): super().__init__(Crowd.paint, z=-6, a=1., n=0.)
    def paint(self, c, v):
        t = self.time; night(c, v["a"])
        for i in range(int(v["n"])):
            j = int(self.AT[i]); x, y = -6.9 + .555 * (j % 25), 3.8 - .195 * (j // 25); w = .36 + .12 * np.sin(i * 2.7); rect(c, x, y, w, .11, TAPE, v["a"] * (.35 + .3 * np.sin(1.7 * t + i) ** 2))


class Long(Painted):
    """Points against doublings: thinking longer (seven dots), then asking again (three dots). r: rulers laid along the attempts"""
    KX, KY = .80, .052
    def __init__(self): super().__init__(Long.paint, z=-5, a=1., think=0., ask=0., r=0., dim=0., gain=0.)
    def X(self, d): return -6.1 + self.KX * d
    def Y(self, s): return -2.45 + self.KY * s
    def paint(self, c, v):
        a = v["a"]; night(c, a); d = np.log2(DATA["test"]["times_first_dot"]); s = DATA["test"]["score"]; e = d[-1]
        for q in range(0, 101, 20): stroke(c, [(-6.3, self.Y(q)), (6.5, self.Y(q))], .018 if q else .06, SOFT if q else INK, (.2 if q else 1) * a)
        o = a * (1 - .45 * v["dim"]); u = v["think"] * 6; k = int(min(u, 5.999)); P = [(self.X(d[i]), self.Y(s[i])) for i in range(k + 1)]; P.append(tuple(np.array(P[-1]) + (u - k) * (np.array([self.X(d[k + 1]), self.Y(s[k + 1])]) - P[-1]))); stroke(c, P, .30, INK, .08 * o); stroke(c, P, .10, INK, o); [dot(c, self.X(d[i]), self.Y(s[i]), .13, o * clip01(u - i + 1)) for i in range(7)]
        A_ = [(e, 74.), (e + 6, 83.), (e + lg(1000), 93.)]; u = v["ask"] * 2; k = int(min(u, 1.999))
        if v["ask"] > .001: P = [(self.X(A_[i][0]), self.Y(A_[i][1])) for i in range(k + 1)]; n = np.array([self.X(A_[k + 1][0]), self.Y(A_[k + 1][1])]); P.append(tuple(np.array(P[-1]) + (u - k) * (n - P[-1]))); stroke(c, P, .30, GOLD, .10 * a); stroke(c, P, .10, GOLD, a); [dot(c, self.X(x), self.Y(y), .15, a * clip01(4 * (u - i) + 1 if i else 1), GOLD) for i, (x, y) in enumerate(A_)]
        for k in range(int(np.ceil(v["r"]))): f = clip01(v["r"] - k); gold_ruler(c, self.X(e + k), self.Y(0) - .42 - .6 * (1 - sm(0, 1, f)), self.KX * min(1, 10 - k), a * f, .36)
        if v["gain"] > .01: x = self.X(e + 10) + .30; g = v["gain"]; stroke(c, [(x, self.Y(74)), (x, mix(self.Y(74), self.Y(93), g))], .16, GOLD, a); stroke(c, [(self.X(e), self.Y(74)), (x, self.Y(74))], .04, GOLD, .7 * a * g)


class Bill(Painted):
    """Three ribbons at true relative length: 1, 64 and 1,000 attempts"""
    def __init__(self): super().__init__(Bill.paint, z=-5, a=1., g0=0., g1=0., g2=0., wob=0.)
    def paint(self, c, v):
        a = v["a"]; night(c, a); t = self.time; W = 12.0 * (1 + .06 * v["wob"] * np.sin(3 * t))
        for k, (n, y) in enumerate(((1, 2.95), (64, 1.62), (1000, -1.52))): w = W * n / 1000; tape(c, -6.3, -6.3 + w * sm(0, 1, v[f"g{k}"]), y, .85, a, t, .16, head=.8); v[f"g{k}"] > .01 and k == 0 and glow(c, -6.3, y, .6, "#FFFBEA", .8 * a * v["g0"])


class Again(VoiceScene):
    T = T
    def construct(self):
        P = Crowd(); hd = plate("ask again, and again", 0, .3, 72); src = source("OpenAI, September 2024: the maker's own scores"); self.play(FadeIn(P), P.to("n", 60.), run_time=.3); self.play(P.to("n", 420., rate_func=linear), run_time=self.left("a1", 4.0)); self.play(P.to("n", 1000.), FadeIn(hd), run_time=1.6); self.on("a1", 6.2)
        E = Exam(); nm = lambda s, y, col=SOFT: typed([s], -6.38, y - .13, 46, 0, col, "BOLD").set_z_index(8); vl = lambda s, y, col=INK: (lambda m: m.shift(RIGHT * (6.4 - m.get_right()[0])))(label(s, 5.75, y - .16, 54, col, "BOLD")).set_z_index(8); l0 = nm("GPT-4o", 3.36); self.swap([P, hd], [E, l0, src], .4); self.play(E.to("old", .3), run_time=1.0); self.on("a1", 9.5); v0 = vl("1.8 of 15", 3.30, SOFT); self.play(E.to("old", 1.), FadeIn(v0), run_time=.8)
        self.on("a1", 11.7); l1 = nm("o1, one attempt", 1.58); self.play(FadeIn(l1), E.to("r0", .2), run_time=.5); self.on("a1", 13.3); v1 = vl("11.1", 1.52); self.play(E.to("r0", 1.), FadeIn(v1), run_time=.9); self.on("b1", .3); l2 = nm("64 attempts, and a vote", -.20); self.play(FadeIn(l2), E.to("r1", .2), run_time=.5); self.on("b1", 2.0); v2 = vl("12.5", -.26); self.play(E.to("r1", 1.), FadeIn(v2), run_time=.9)
        self.on("b1", 3.8); l3 = nm("1,000 attempts, and a scorer", -1.98, GOLD); self.play(FadeIn(l3), E.to("r2", .2), FadeOut(src), run_time=.5); self.on("b1", 6.6); v3 = vl("13.9", -2.04, GOLD); self.play(E.to("r2", 1.), FadeIn(v3), run_time=.9)
        # ---- the ruler
        L = Long(); s2 = source("OpenAI 2024; ratios read off the marks"); self.on("c1", 0, -.45); self.swap([E, l0, l1, l2, l3, v0, v1, v2, v3], [L, s2], .4); self.remove(E); th = plate("thinking longer", -4.2, 2.95, 44); self.play(L.to("think", 1.), FadeIn(th), run_time=.9); tn = plate("10 lengths", 2.2, -1.2, 60, GOLD, GOLD); self.play(L.to("r", 10., rate_func=linear), run_time=1.3); self.go(FadeIn(tn), t=.3); q = big("+ ?", 2.2, 1.0, 110, GOLD); self.on("c1", 2.9); self.go(FadeIn(q)); self.play(Indicate(q, scale_factor=1.15, color=GOLD), run_time=1.2)
        self.on("d1", .1); ag = plate("asking again", 1.2, 2.95, 44, GOLD, GOLD); self.play(FadeOut(q), L.to("ask", 1.), FadeIn(ag), run_time=1.4); g = VGroup(big("+19", 5.62, 1.74, 44, GOLD), big("93%", 5.75, 2.98, 48, GOLD), big("74%", -1.0, .95, 48, GOLD)); self.play(L.to("gain", 1.), FadeIn(g), run_time=.5); self.on("d1", 2.4); two = plate("2 points per doubling", 2.6, -.1, 50, GOLD, GOLD); self.play(FadeOut(tn), FadeIn(two), run_time=.4); self.on("d1", 4.6); ten = plate("10 points", -4.75, 1.6, 44); self.go(FadeIn(ten)); self.on("d1", 7.9); fa = plate("begins where the chart ended", 2.0, -1.4, 42); self.play(FadeIn(fa), L.to("dim", 1.), run_time=.4); self.play(L.to("dim", 0.), run_time=1.5)
        # ---- money
        B = Bill(); self.on("e1", .1); m = plate("$60 for a million tokens", 0, 1.3, 72); R = Painted(lambda mm, c, v: (night(c), tape(c, -7.5, mix(-7.5, 7.6, v["run"]), -.75, 1.1, 1, mm.time, .42, 3.4 * mm.time, head=1.), v["hid"] > .01 and rect(c, -7.5, -1.35, 10.6 * v["hid"], 1.2, "#0E1017", .78)), z=-5, hid=0., run=0.); self.swap([L, th, ag, g, two, ten, fa, s2], [R], .3); self.play(R.to("run", 1., rate_func=linear), run_time=.9); self.on("e1", 1.2); s3 = source("OpenAI's list price for o1, December 2024"); self.play(FadeIn(m), FadeIn(s3), run_time=.4); self.on("e1", 4.2); hi = big("thoughts you never see", -2.2, -.75, 52, SOFT); self.play(R.to("hid", 1.), FadeIn(hi), run_time=.8); self.on("e1", 8.3); asu = plate("assumed: 10,000 tokens per attempt", 0, -2.55, 56, GOLD, GOLD); self.go(FadeIn(asu)); self.on("e1", 10.9); qq = plate("1,000 attempts = $ ?", 0, 1.3, 80, INK); self.play(FadeOut(m), FadeIn(qq), run_time=.4)
        self.on("f1", 0, -.35); self.swap([R, hi, asu, qq], [B], .4); big_ = lambda s, y, size, col: (lambda m: m.shift(RIGHT * (-5.15 - m.get_left()[0])))(label(s, 0, y - .0052 * size, size, col, "BOLD")).set_z_index(9); by = lambda s, y, p: (lambda m: m.shift(RIGHT * (p.get_right()[0] + .45 - m.get_left()[0])))(label(s, 0, y, 50, SOFT, "BOLD")).set_z_index(8)
        p1 = big_("$0.60", 2.95, 100, INK); p2 = big_("$38", 1.62, 100, INK); p3 = big_("$600", .08, 134, GOLD); self.play(B.to("g0", 1.), FadeIn(p1), FadeIn(by("1 attempt", 2.72, p1)), run_time=.5); self.on("f1", 1.8); self.play(B.to("g1", 1.), FadeIn(by("64 attempts", 1.39, p2)), run_time=.5); self.go(FadeIn(p2, scale=1.15), t=.3); self.on("f1", 3.9); self.play(B.to("g2", 1.), FadeIn(by("1,000 attempts", -.18, p3)), run_time=1.0); self.go(FadeIn(p3, scale=1.2), t=.3); self.go(FadeIn(small("assumed: 10,000 tokens per attempt", -6.75, -3.74)), t=.2)
        self.on("f1", 7.0); self.play(B.to("wob", 1.), run_time=.5); self.on("f1", 9.2); x = plate("1,000 × the money", -3.3, -2.72, 56, GOLD, GOLD); self.go(FadeIn(x)); self.on("f1", 11.0); y = plate("+2.8 questions of 15", 3.3, -2.72, 56); self.go(FadeIn(y)); self.finish(END)
