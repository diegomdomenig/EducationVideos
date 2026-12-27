"""7.10, scene 3: a teacher has more to offer than its text. The bars behind a word, and Hinton's missing threes."""
from kit import *

T = dict(a1=0.5, a2=9.7, b1=18.6, b2=28.1, c1=36.1, c2=42.0, d1=48.2, d2=57.3)
END = 63.1
MUSIC = [(0, .5), (18, .3), (32, .1), (35, .6), (47, .4)]


def sky(m, c, v): skyline(c, v["rise"], v["a"], int(round(v["pick"])), v["act"])


ORDER = [7, 2, 8, 0, 9, 3, 3, 5, 6, 3, 1, 4]
def tenbars(c, n, x, y, w, h, a, k=0, big_=False):
    """The teacher's ten chances for a digit n, dashed. 2 and 8 have a sliver at 3."""
    r = np.random.default_rng([n, k]); p = r.uniform(0, .05, 10); p[n] = .88; bw = w / 10; stroke(c, [(x - w / 2, y), (x + w / 2, y)], .02 + .02 * big_, SOFT, a)
    if n in (2, 8): p[3] = .14
    for j in range(10): X = x - w / 2 + (j + .5) * bw; hh = h * p[j]; col = GOLD if j == 3 and n in (2, 8) else INK; rect(c, X - .36 * bw, y, .72 * bw, hh, col, (.75 if col == GOLD else .22) * a); dashed(c, [(X - .36 * bw, y), (X - .36 * bw, y + hh), (X + .36 * bw, y + hh), (X + .36 * bw, y)], .022 + .025 * big_, col, a, (.07 + .07 * big_, .05 + .06 * big_))
def lessons(m, c, v):
    """A large network hands digits with all ten chances to a small one. drop: the threes fall out. ask: a large three in front of the small one."""
    a = v["a"]
    if a < .01: return
    o = a * (1 - .85 * v["ask"]); t = m.time; tower(c, -5.6, .1, 2.2, t, o, 5); tower(c, 6.0, -.35, 1.5, t, a, 3)
    for k in range(60):
        x = -2.8 - 3.1 * k + 1.6 * v["run"]; n = ORDER[k % 12]
        if not -3.2 < x < 3.9: continue
        s = sm(-3.2, -2.6, x) * (1 - sm(3.3, 3.9, x)) * (1 - v["ask"]); y = .15; tilt = 0.
        if n == 3 and v["drop"] > .01: d = clip01((x + 1.6) / 2.2) * v["drop"]; y -= 7 * d * d; tilt = -1.1 * d; x -= 0; s *= 1 - sm(.75, 1., d)
        c.save(); c.translate(x, y); c.rotate(tilt); c.scale(1.45, 1.45); box(c, 0, 0, 1.95, 3.1, .14, "#1B2130", o * s, WRONG if n == 3 and v["drop"] > .3 else SOFT, .045); digit(c, n, 0, .62, 1.25, o * s, k % 12); tenbars(c, n, 0, -1.3, 1.65, 1.0, o * s, k % 12); c.restore()
    if v["ask"] > .01: q = v["ask"] * a; box(c, -.4, .1, 4.4, 5.0, .3, "#1B2130", q, GOLD, .07); digit(c, 3, -.4, .1, 3.5, q, 5); arrow(c, (2.2, .1), (4.7, .1), .16, INK, q, .55)


COLS, ROWS = 46, 22; RIGHT_ = np.random.default_rng(3).permutation(1010)
def wall(m, c, v):
    """All 1,010 threes of the test. lit: how many the small network gets right."""
    a = v["a"]
    if a < .01: return
    for r in range(1010): i, j = divmod(RIGHT_[r], COLS); q = clip01((v["lit"] - r) / 12 + 1) if v["lit"] > r - 12 else 0.; digit(c, 3, -6.63 + .2946 * j, 3.62 - .268 * i, .205, a * (.9 if q < .5 else 1.), int(RIGHT_[r]) % 40, mixed(rgb("#8F3545"), rgb("#FFF3C4"), q), .13)


def alike(m, c, v):
    """This two looks a little like a three, and so does that eight."""
    a = v["a"]
    for n, x, o, s in ((2, -3.5, v["two"], 11), (8, 3.5, v["eight"], 4)):
        if o * a > .01: box(c, x, .1, 6.2, 6.9, .25, "#171C29", o * a, EDGE, .04); digit(c, n, x, 1.65, 2.5, o * a, s); tenbars(c, n, x, -2.25, 5.5, 2.2, o * a, s, True)


def lanes(m, c, v):
    """Distillation in full, above, and with only the text, below."""
    a = v["a"]
    if a < .01: return
    t = m.time
    for y, o, full in ((1.95, v["up"], True), (-1.5, v["low"], False)):
        o *= a
        if o < .01: continue
        box(c, 0, y, 13.2, 3.2, .2, "#141925", o, EDGE, .035); tower(c, -5.4, y, 1.7, t, o, 4); tower(c, 5.5, y, 1.25, t, o, 3)
        for k in range(5):
            f = (k / 5 + .10 * t) % 1; x = -4.0 + 8.2 * f; s = o * sm(0, .1, f) * (1 - sm(.9, 1, f)); fall = 0. if full else sm(.22, .55, f)
            for j, p in enumerate((.5, .3, .18, .12, .06)):
                first = j == 0; X = x + (j - 2) * .27; Y = y - .62 - (0 if first else 2.2 * fall * fall); h = 2.5 * p; rect(c, X - .10, Y, .20, h, GOLD if first and not full else INK, s * (1 if first else 1 - .95 * fall) * (.85 if first else .45))


class Bars(VoiceScene):
    T, sid = T, "s03_bars"
    def construct(self):
        s0 = big("The trees are", -1.55, 2.75, 66); s1 = big("close", 3.05, 2.75, 66, GOLD); tg = tag(); S = Painted(sky, live=False, a=1., rise=0., pick=-1., act=0.); g = VGroup(s0, s1); g.move_to([0, .2, 0]); self.add(tg)
        C = Cabin(teacher=1., lamp=1., talk=1., student=1.); self.add(C); self.play(FadeIn(C), run_time=.4); self.on("a1", "when", d=-.1); self.play(C.to("dim", .82), run_time=.4); self.on("a1", "the", 0, d=-.1); self.play(FadeIn(s0), run_time=.4); self.on("a1", "close", d=-.1); self.play(FadeIn(s1, scale=1.3), run_time=.35)
        self.until(self.T["a2"] - .1); W_ = next_words(); self.play(FadeOut(C), g.animate.move_to([0, 3.0, 0]), run_time=.35); self.remove(C); self.add(S); self.play(FadeIn(W_), S.to("rise", 1.), run_time=1.5)
        hf = big("½", NX_[0], NB + 4.2, 60, GOLD); self.on("a2", "half", d=-.2); self.play(FadeIn(hf), S.to("pick", 0., run_time=.01), S.to("act", 1.), run_time=.4); self.on("a2", "purple", d=-.2); self.play(Swell(W_[6], 1.35), run_time=.8)
        L = Painted(lessons, a=1., run=0., drop=0., ask=0.); src = source("Hinton, Vinyals & Dean 2015"); self.until(self.T["b1"] - .15); self.swap([S, W_, hf, g], [L], .5, [src]); r0 = self.renderer.time; ln, ls = big("large network", -5.4, 3.15, 29), big("small one", 5.9, 3.15, 29); self.play(FadeIn(ln), FadeIn(ls), L.to("run", .4, rate_func=linear), run_time=.4)
        end = self.t("b2", "could", d=-.2); mid = self.t("b2", "took"); d1 = mid - self.renderer.time; self.play(L.to("run", .4 + d1, rate_func=linear), run_time=d1); d2 = end - self.renderer.time; self.play(L.to("run", .4 + d1 + d2, rate_func=linear), L.to("drop", 1., rate_func=lambda x: min(1, 4 * x)), run_time=d2)
        self.play(L.to("ask", 1.), FadeOut(ln), run_time=.5); qm = big("?", 6.0, 1.45, 110, GOLD); self.on("b2", "recognize", d=-.1); self.play(FadeIn(qm, scale=1.4), run_time=.4); self.play(Swell(qm), run_time=1.)
        W2 = Painted(wall, live=False, a=1., lit=0.); n1, n2 = big("877 of 1,010 threes right", 0, -3.05, 46), big("996 of 1,010 threes right", 0, -3.05, 46, GOLD); s2 = source("drawing: illustration"); self.until(self.T["c1"] - .15); self.swap([L, qm, ls], [W2], .4); self.play(W2.to("lit", 877.), FadeIn(n1), run_time=.9)
        self.on("c1", "single", d=-.1); self.play(W2.to("lit", 996.), FadeOut(n1), run_time=.6); self.play(FadeIn(n2, scale=1.15), run_time=.3)
        A2 = Painted(alike, live=False, a=1., two=0., eight=0.); self.until(self.T["c2"] - .1); self.swap([W2, n2], [A2], .4); dn = lambda x: VGroup(*[label(str(j), x - 2.75 + .55 * (j + .5), -2.72, 26, GOLD if j == 3 else SOFT, "BOLD") for j in range(10)]).set_z_index(20)
        a_, b_ = dn(-3.5), dn(3.5); self.play(A2.to("two", 1.), FadeIn(a_), run_time=.5); self.until(self.T["c2"] + 1.5); self.play(A2.to("eight", 1.), FadeIn(b_), run_time=.5)
        F = Painted(lanes, a=1., up=0., low=0.); self.until(self.T["d1"] - .15); self.swap([A2, a_, b_], [F], .4); u1, u2 = big("distillation: all the chances", 0, 2.92, 38), big("only the text", 0, -.53, 38, GOLD); self.play(F.to("up", 1.), FadeIn(u1), run_time=.4); self.on("d1", "people", d=-.2); self.play(F.to("low", 1.), FadeIn(u2), run_time=.5)
        self.until(self.T["d2"] - .1); S.set(pick=-1., act=0., rise=1.); S.k = 1.; S.show(); st = big("The trees are …", 0, 3.0, 66); W3 = next_words(); self.swap([F, u1, u2, src], [S], .45, [W3, st]); self.on("d2", "whatever", d=-.3); S.set(pick=1.)
        self.play(S.to("act", 1.), run_time=.35); self.play(S.to("act", 0.), run_time=.25); S.set(pick=4.); self.play(S.to("act", 1.), run_time=.3); self.play(S.to("act", 0.), run_time=.25); S.set(pick=2.); self.play(S.to("act", 1.), run_time=.3); self.play(S.to("act", 0.), run_time=.25); S.set(pick=0.); self.play(S.to("act", 1.), run_time=.35); self.finish(END)
