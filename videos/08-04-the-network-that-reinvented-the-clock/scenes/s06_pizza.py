"""8.4, scene 6: two hands laid end to end do nearly what turning a hand would do. The clock, the pizza, and what's still being argued about."""
from kit import *

T = dict(a1=0.4, b1=20.1, c1=39.3, d1=56.8, e1=71.9)
END = 85.0
MUSIC = [(0, .4), (17, .3), (20, .55), (33, .85), (39, .5), (57, .45), (72, .35), (80, .55)]
DX, R = 2.75, 3.65; vec = lambda h, r=1.: np.array([r * np.cos(ang(h)), r * np.sin(ang(h))])
_c = ("#F4C9A0", "#F0A98F", "#E88B9A", "#C989B0", "#A987C4", "#9A93B6", "#8FA0A8", "#B0B8AE", "#D9D7B8", "#E9DFB0", "#EBD5A8", "#F0CFA4"); LINES = [np.array(rgb(q)) for q in _c]


def two(m, c, v):
    """Both hands on the dial. parts: how far up and across each one goes. half: they're drawn half as long, slide: the second is laid at the end of the first.
    p, q: the two numbers. mid: the arrow to the middle. far: that arrow turned on to twice its angle."""
    x = v["x"]; face(c, x, 0, R); L = R * mix(.70, .5, v["half"]); p, q = v["p"], v["q"]; o = np.array([x, 0.]); a, b = vec(p, L), vec(q, L); s = v["slide"]
    for m_ in range(1, 13): X, Y = at(x, 0, .88 * R, m_); g = m_ == 5 and v["five"] > .5; (glow(c, X, Y, 1.2, GOLD, .6) if g else None); stamp(c, S["g" if g else "n"][m_], X, Y, 1., 1.25 if g else 1.05)
    if v["parts"] > .01:
        z = v["parts"]
        for h in (a, b): stroke(c, [o, o + [h[0], 0]], .13, "#8A93A8", z); stroke(c, [o + [h[0], 0], o + h], .13, "#D5DAE6", z)
    hand(c, *o, L, p, w=.10); e = o + a * s
    if s > .01: glow(c, *(e + b), .5, INK, .4)
    arrow(c, tuple(e), tuple(e + b), .10, "#C3CADA", 1., .42); disc(c, *o, .13, INK)
    if v["mid"] > .01: t = a + b; arrow(c, tuple(o), tuple(o + t * v["mid"]), .15, GOLD, 1., .5)
    if v["far"] > .01: h = (p + q) / 2; now = h + (h % 12) * v["turn"]; sweep(c, x, 0, .55 * R, h, now, color=GOLD, a=v["far"], fill=.12); hand(c, x, 0, .72 * R, now, a=v["far"], color=GOLD, w=.13)
PAIRS = [(i, j) for i in range(1, 13) for j in range(1, 13)]
def lines(m, c, v):
    """Every pair of twelve hours as a point halfway between its hands. five: those that make five. rest: how many of the other answers are drawn."""
    x = v["x"]; face(c, x, 0, R)
    for m_ in range(1, 13): X, Y = at(x, 0, .88 * R, m_); g = m_ == 5; stamp(c, S["g" if g else "n"][m_], X, Y, 1., 1.25 if g else 1.05)
    for s in (*range(6, 17), 5):
        k = s % 12; f = v["five"] if k == 5 else sm(0, 1, v["rest"] * 3 - 2 * (s - 6) / 10); col = rgb(GOLD) if k == 5 else LINES[k]
        if f < .01: continue
        d = vec(k / 2, .76 * R); stroke(c, [(x - d[0] * f, -d[1] * f), (x + d[0] * f, d[1] * f)], .05 if k == 5 else .035, col, .85)
        if k == 5: stroke(c, [(x - d[0] * f, -d[1] * f), (x + d[0] * f, d[1] * f)], .22, GOLD, .25)
        for i, j in PAIRS:
            if (i + j) % 12 == k:
                q = (vec(i) + vec(j)) / 2 * .76 * R
                if np.hypot(*q) <= .76 * R * f + .02: disc(c, x + q[0], q[1], .085 if k == 5 else .06, col)
def kinds(m, c, v):
    """All 12,769 pairs, both ways. The clock is a ring, the pizza a disc."""
    w = .16 * m.time
    for x, t, a in ((-3.45, 1., v["clock"]), (v["px"], 0., v["pizza"])):
        glow(c, x, .3, 4.1, "#5A6B96", .3 * a); discs(c, x, .3, 2.55, t, a, 47 if t < .5 else None, 1., px=230); h = 1.5 + 2.2 * w; g = np.array([x, .3])
        if t > .5: hand(c, x, .3, 2.2, 2 * h, a=a, color=INK, w=.09)
        else: u, z = vec(h + 1.7 * np.sin(m.time * .7), 1.27), vec(h - 1.7 * np.sin(m.time * .7), 1.27); arrow(c, tuple(g), tuple(g + u), .08, INK, a, .34); arrow(c, tuple(g + u), tuple(g + u + z), .08, INK, a, .34); disc(c, *g, .1, INK, a)
def opened(m, c, v): glow(c, 0, -.35, 5.4, "#5A6B96", .35); r = 2.95 * v["r"]; discs(c, 0, -.35, r, v["turned"], 1., 47 if v["turned"] < .02 else None, px=290)
SMALL = {}
def many(m, c, v):
    """Lots of networks, each one's first layer as a disc with a slightly thinner or fuller middle."""
    g = np.random.default_rng(8)
    for i in range(32):
        x, y = -5.85 + 1.671 * (i % 8), 2.65 - 1.62 * (i // 8); f = sm(0, 1, v["n"] * 2.2 - (i % 8 + i // 8) / 9); t = .02 + .13 * g.random(); a0 = g.uniform(0, 6)
        if f < .01: continue
        if i not in SMALL:
            z = cairo.ImageSurface(cairo.FORMAT_ARGB32, 220, 220); d = cairo.Context(z); d.translate(110, 110); d.scale(110, -110); d.rotate(a0); discs(d, 0, 0, .96, t, 1., px=105); z.flush(); SMALL[i] = z
        c.save(); c.translate(x, y); q = .74 * f / 110; c.scale(q, -q); c.set_source_surface(SMALL[i], -110, -110); c.paint(); c.restore()
def path(m, c, v):
    """Rings at the start, waves at the end, and a cloud that can't decide in between."""
    for x, a in ((-4.55, v["first"]), (0, v["middle"]), (4.55, v["last"])): box(c, x, 0, 4.1, 5.2, .3, "#161B27", 1., mix(rgb("#59617A"), rgb(GOLD), max(0, a - .35) / .65), .05)
    for x in (-2.27, 2.27): arrow(c, (x - .20, 0), (x + .24, 0), .09, SOFT, 1., .36)
    a = v["first"]
    for k, x, y in ((35, -5.45, 1.25), (41, -3.6, 1.25), (52, -4.52, -.75)): star(c, x, y, .86, k, 1., GOLD, .75 * a, .009); [disc(c, *at(x, y, .86, h, P), .017, INK, a) for h in range(P)]
    b = v["middle"]; discs(c, 0, .3, 1.72, .5 + .5 * np.sin(1.1 * m.time), b, px=130); a = v["last"]
    for i, k in enumerate((2, 3, 4, 5, 6)): s = np.linspace(-1, 1, 120); stroke(c, np.c_[4.55 + 1.75 * s, 1.95 - .72 * i + .25 * np.cos(np.pi * k * s - 0)], .05, GOLD, a); (glow(c, 4.55, 2.2 - .72 * i, .35, GOLD, .7 * a), disc(c, 4.55, 2.2 - .72 * i, .07, GOLD, a))


class Pizza(VoiceScene):
    T, sid = T, "s06_pizza"
    def construct(self):
        numerals(); O = Painted(two, x=DX, half=0., slide=0., parts=0., p=10., q=10., mid=0., far=0., turn=0., five=0.); X = -4.05; t0 = big("10 + 7", X, 1.5, 110); self.go(FadeIn(O), FadeIn(t0), t=.35); tt = big("turned?", X, -.7, 96, GOLD); self.on("a1", "hand", 0, d=-.2); self.play(O.to("q", 17.), FadeIn(tt), run_time=1.3); self.on("a1", "2", d=-.1); self.play(FadeOut(tt), FadeOut(t0), O.to("q", 19.), run_time=.4); O.set(q=7.)
        A1, A2 = X - 1.6, X + 1.62; n = VGroup(big("10", A1, 2.85, 90), big("7", A2, 2.85, 90)); up = VGroup(big("up", X, 1.75, 56, SOFT), big("0.50", A1, .75, 62), big("−0.87", A2, .75, 62)); ac = VGroup(big("across", X, -.75, 56, SOFT), big("−0.87", A1, -1.75, 62), big("−0.50", A2, -1.75, 62)); self.go(FadeIn(n), t=.35); self.on("a1", "up", d=-.4); self.play(O.to("parts", 1.), FadeIn(up), run_time=.5); self.on("a1", "across", d=-.2); self.go(FadeIn(ac), t=.35); mu, ad = [VGroup(*[big(q, X - .03, y, 54, GOLD) for y in (.75, -1.75)]) for q in "×+"]; self.on("a1", "multiply", d=-.15); self.go(FadeIn(mu, scale=1.3), t=.35); self.on("a1", "add", d=-.3); self.play(FadeOut(mu), run_time=.2); self.go(FadeIn(ad, scale=1.3), t=.3)
        self.on("a1", "lay", d=-.2); self.play(O.to("parts", 0.), O.to("half", 1.), *[FadeOut(z) for z in (n, up, ac, ad)], run_time=.4); tw = big("end to end", X, .4, 76); self.play(O.to("slide", 1.), FadeIn(tw), run_time=.9); self.until(self.T["b1"] - .2)
        # ---- halfway, doubled
        self.play(FadeOut(tw), run_time=.2); t1, t2, t3 = big("10 + 7", X, 2.3, 110), big("half past eight", X, .3, 56, SOFT), big("× 2  =  5", X, -1.6, 96, GOLD); self.go(FadeIn(t1), t=.3); self.on("b1", "arrow", d=-.1); self.play(O.to("mid", 1.), run_time=.6); self.on("b1", "half", d=-.1); self.go(FadeIn(t2), t=.3); self.on("b1", "double", d=-.1); self.play(O.to("far", 1.), run_time=.25); self.play(O.to("turn", 1.), run_time=self.left("b1", "5", 0, d=0.)); self.play(O.to("five", 1.), FadeIn(t3), run_time=.35)
        self.on("b1", "12", d=-.35); self.play(*[FadeOut(z) for z in (t1, t2, t3)], O.to("far", 0.), O.to("five", 0.), O.to("mid", 0.), run_time=.25); O.set(turn=0.); t1, t2, t3 = big("12 + 5", X, 2.3, 110), big("half past two", X, .3, 60, SOFT), big("× 2  =  5", X, -1.6, 96, GOLD); self.play(O.to("p", 12.), O.to("q", 5.), FadeIn(t1), run_time=.4); O.set(p=0., q=5.); self.play(O.to("mid", 1.), run_time=.4); self.on("b1", "half", 1, d=-.1); self.go(FadeIn(t2), t=.3); self.on("b1", "twice", d=-.1); self.play(O.to("far", 1.), run_time=.2); self.play(O.to("turn", 1.), run_time=.45); self.play(O.to("five", 1.), FadeIn(t3), run_time=.3)
        self.on("b1", "all", d=-.35); N = Painted(lines, x=DX, five=0., rest=0.); self.play(*[FadeOut(z) for z in (t1, t2, t3)], run_time=.2); self.remove(O); self.add(N); l5 = big("all pairs", X, .9, 80, GOLD); l6 = big("that make 5", X, -.5, 70, GOLD); self.play(N.to("five", 1.), FadeIn(l5), FadeIn(l6), run_time=1.5); self.on("b1", "every", d=-.3); self.play(FadeOut(l5), FadeOut(l6), run_time=.2); le = big("a line for", X, .9, 80); lf = big("every answer", X, -.5, 62); self.play(N.to("rest", 1.), FadeIn(le), FadeIn(lf), run_time=1.5)
        # ---- clock and pizza
        self.until(self.T["c1"] - .2); K = Painted(kinds, clock=0., pizza=1., px=0.); so = source("Zhong et al. 2023"); tg = tag("computed, not trained"); self.swap([N, le, lf], [K, so, tg], t=.5); q = big("pizza", 0, -2.9, 60); self.on("c1", "pizza", d=-.2); self.go(FadeIn(q), t=.3); w = big("clock", -3.45, -2.9, 60); self.on("c1", "opposed", d=-.1); self.play(K.to("px", 3.45), q.animate.shift(RIGHT * 3.45), K.to("clock", 1.), FadeIn(w), run_time=.7)
        self.on("c1", "real", d=-.1); at_ = plate("attention: ×", -3.45, 3.42, 42); self.go(FadeIn(at_), t=.35); self.on("c1", "2", d=-.3); self.play(FadeOut(at_), run_time=.2); te = VGroup(plate("33%", -3.45, 3.42, 42), plate("99%", 3.45, 3.42, 42), label("one of", 0, 3.45, 28, SOFT), label("their tests", 0, 3.0, 28, SOFT)); self.go(FadeIn(te), t=.35)
        # ---- MIT’s own clock, opened
        self.until(self.T["d1"] - .2); U = Painted(opened, r=1., turned=1.); mt = plate("MIT’s clock", 0, 3.42, 42); self.swap([K, so, tg, q, w, te], [U, mt, so := source("illustration, after Moisescu-Pareja et al. 2026")], t=.5); self.on("d1", "first", d=-.1); fl = plate("first layer", 0, 3.42, 42, GOLD, GOLD); self.play(FadeOut(mt), run_time=.15); self.play(FadeIn(fl), U.to("turned", 0.), run_time=self.left("d1", "pizza", d=.1)); self.on("d1", "by", 0, d=-.2); M = Painted(many, n=0.); self.swap([U, fl], [M], t=.35); self.play(M.to("n", 1.), run_time=1.2); no = plate("no published answer known", 0, .22, 60, GOLD, GOLD); self.on("d1", "no", d=-.2); self.go(FadeIn(no), t=.35)
        # ---- nearly all the way
        self.until(self.T["e1"] - .2); Y = Painted(path, first=.35, middle=.35, last=.35); la = big("17 + 105", -4.55, 3.2, 72); lb = big("9", 4.55, 3.2, 84, GOLD); self.swap([M, no, so], [Y, la, lb, tg := tag("illustration")], t=.5); self.on("e1", "rings", d=-.2); r = big("rings", -4.55, -2.1, 48); self.play(Y.to("first", 1.), FadeIn(r), run_time=.5); self.on("e1", "waves", d=-.2); s = big("waves", 4.55, -2.1, 48); self.play(Y.to("last", 1.), FadeIn(s), run_time=.5); self.on("e1", "whats", d=-.1); self.play(Y.to("middle", 1.), run_time=.5); h = big("?", 0, .3, 190); self.on("e1", "step", d=-.3); self.go(FadeIn(h, scale=1.3), t=.4); self.finish(END)
