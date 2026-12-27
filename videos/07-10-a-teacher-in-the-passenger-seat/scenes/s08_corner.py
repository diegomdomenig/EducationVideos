"""7.10, scene 8: the dark corner, lit. What a teacher can't do, and a question for the last video of this part."""
from kit import *

T = dict(a1=0.6, b1=8.9, b2=16.4, c1=26.6)
END = 41.3
MUSIC = [(0, .6), (9, .5), (18, .5), (30, .4), (40, .7)]


def lights(m, c, v):
    """The words that the student writes on the windscreen, and the teacher's mark under each."""
    X = -5.6
    for k, w in enumerate((1.0, 1.45, .9, 1.6, 1.05, 1.35)):
        q = clip01(v["n"] * 7 - k); word_block(c, X + w / 2, 2.45, w, .60, INK, q * v["a"]); d = (1, .5, -1, .7, .4, 1)[k]; arrow(c, (X + w / 2, 1.45 - .38 * d), (X + w / 2, 1.45 + .38 * d), .12, GOLD if d > 0 else WRONG, clip01(v["n"] * 7 - k - .7) * v["a"], .32); X += w + .28


def signs(m, c, v):
    """The road from the driver's eye, and the machines of these two parts as signs beside it. p0..p3: how near each one is."""
    a = v["a"]
    if a < .01: return
    c.push_group(); c.save(); c.translate(0, .62); c.scale(1.52, 1.52); c.translate(0, -.62); nightroad(c, m.time, CABIN | dict(moon=0., curve=.6), 1.); c.restore()
    for k in range(4):
        p = v[f"p{k}"]
        if p < .01: continue
        z = p ** 2.2; s = -1 if k % 2 == 0 else 1; x, y, h = s * (.5 + 3.4 * z), .72 + .35 * z, 3.6 * z; o = clip01(p * 5) * (1 - sm(1.12, 1.3, p)); stroke(c, [(x, y - 1.5 * h), (x, y)], .07 * h, "#59617A", o); glow(c, x, y + .2 * h, 1.1 * h, GOLD, .25 * o); box(c, x, y + .25 * h, 1.45 * h, 1.1 * h, .09 * h, "#1B2540", o, INK, .035 * h); c.save(); c.translate(x, y + .25 * h); c.scale(h, h)
        if k == 0: stroke(c, [(-.62, -.40), (.62, -.40)], .03, SOFT, o); stroke(c, [(-.45, -.38), (-.45, .26)], .09, "#8A90A0", o); disc(c, -.45, .28, .08, "#8A90A0", o); cord(c, (-.45, .26), (.42, -.12), .10, o, .07); disc(c, .45, -.12, .13, INK, o)
        elif k == 1: stroke(c, [(-.52, .4), (-.52, -.38), (.55, -.38)], .035, SOFT, o); X = np.linspace(-.46, .5, 30); stroke(c, [(u, -.30 + .62 * np.sin(np.pi * ((u + .46) / .96) ** .8) ** 1.3) for u in X], .06, GOLD, o)
        elif k == 2: [(frame_(c, -.42, .27 - .27 * j, .17, .17, .03, SOFT, o, .025), tick(c, -.42, .28 - .27 * j, .08, o, .04) if j < 2 else None, stroke(c, [(-.22, .27 - .27 * j), (.48 - .15 * j, .27 - .27 * j)], .05, INK, o)) for j in range(3)]
        else: person(c, -.22, -.40, .62, INK, o); person(c, .24, -.40, .78, GOLD, o)
        c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a)


_a = np.random.default_rng(17); GOALX, GOALY = 5.2, 1.7; TRY = []
for _k in range(26):
    _s = np.linspace(0, 1, 40); _q = _a.uniform(-1.35, 1.35); _b = _a.uniform(-1.6, 1.6); _len = _a.uniform(2.2, 6.2); TRY.append(np.column_stack([-1.9 + _len * _s * np.cos(_q * _s * .8), -.6 + _len * _s * np.sin(_q * _s * .8) + .45 * _b * np.sin(np.pi * _s)]))
_s = np.linspace(0, 1, 60); FOUND = np.column_stack([-1.9 + (GOALX + 1.9) * _s, -.6 + (GOALY + .6) * _s ** 1.4 + 1.15 * np.sin(2 * np.pi * _s) * (1 - _s) ** .5])
def frontier(m, c, v):
    """The road that the teacher knows ends. n: how many karts have tried to go on. win: the one that got through."""
    a = v["a"]
    if a < .01: return
    t = m.time; space(c, t, a); X = np.linspace(-7.3, -1.9, 60); Y = -.6 + .55 * np.sin(.9 * (X + 1.9)); U = lambda d: list(zip(X, Y + d)); ink(c, "#55486B", a); c.move_to(X[0], Y[0] - .8); [c.line_to(*p) for p in U(-.8)]; [c.line_to(*p) for p in U(-1.08)[::-1]]; c.close_path(); c.fill(); ink(c, "#2A3145", a); c.move_to(X[0], Y[0] + .8); [c.line_to(*p) for p in U(.8)]; [c.line_to(*p) for p in U(-.8)[::-1]]; c.close_path(); c.fill(); [stroke(c, U(d), .07, INK, a) for d in (.8, -.8)]
    for u in np.arange(-6.9, -2.2, .75): y = lambda s: float(np.interp(s, X, Y)); q = a * v["known"]; arrow(c, (u, y(u)), (u + .5, y(u + .5)), .08, GOLD, q, .26)
    glow(c, GOALX, GOALY, 1.9 + .15 * np.sin(2 * t), GOLD, (.25 + .6 * v["win"]) * a * v["goal"]); disc(c, GOALX, GOALY - .1, .95, "#3A4461", a * v["goal"]); disc(c, GOALX, GOALY, .92, "#55618A", a * v["goal"]); coin(c, GOALX, GOALY + .05, .5, a * v["goal"] * (.35 + .65 * v["win"]))
    for k, P in enumerate(TRY):
        q = (v["n"] - k) / 5
        if q <= 0: continue
        i = max(2, int(40 * min(1, q))); stroke(c, P[:i], .05, ORANGE, a * (.75 if q < 1 else .28))
        if q < 1: d = P[i - 1] - P[i - 2]; kart_top(c, *P[i - 1], float(np.arctan2(d[1], d[0])), .62, a)
        else: cross(c, *P[-1], .15, a * .75, .07); f = q - 1; f < .5 and kart_top(c, P[-1][0], P[-1][1] - 6 * f * f, 6 * f, .62 * (1 - 1.6 * f), a * (1 - 2 * f))
    w = v["win"]
    if w > .01: i = max(2, int(60 * w)); stroke(c, FOUND[:i], .26, GOLD, .25 * a); stroke(c, FOUND[:i], .11, GOLD, a); d = FOUND[i - 1] - FOUND[i - 2]; w < .97 and kart_top(c, *FOUND[i - 1], float(np.arctan2(d[1], d[0])), .85, a)
    if v["wait"] > .01: x = -2.5; kart_top(c, x, float(np.interp(x, X, Y)), .5 * np.sin(1.6 * t) * .5, 1.05, a * v["wait"])


def essay(m, c, v):
    """One lit page in the dark."""
    if v["a"] < .01: return
    space(c, m.time, v["a"]); glow(c, 0, 0, 5.2 + .2 * np.sin(1.5 * m.time), GOLD, .5 * v["a"]); page(c, 0, 0, 5.4, 7.0, 11, v["a"], 5, first=.23)


def scales(m, c, v):
    """Clever ideas on one side, a great deal of trying on the other. The beam hasn't settled."""
    a = v["a"]
    if a < .01: return
    t = m.time; space(c, t, a); z = .10 * np.sin(1.15 * t) * v["load"]; piv = np.array([0, 2.1]); L = 4.1; e = [piv + L * np.array([s * np.cos(z), s * np.sin(z)]) for s in (-1, 1)]
    ink(c, "#4B5162", a); c.move_to(-.17, 2.1); c.line_to(.17, 2.1); c.line_to(.34, -2.9); c.line_to(-.34, -2.9); c.close_path(); c.fill(); box(c, 0, -2.98, 3.0, .24, .1, "#59617A", a); stroke(c, e, .20, "#8A92A6", a); disc(c, *piv, .26, GOLD, a)
    for s, (x, y) in zip((-1, 1), e): [stroke(c, [(x, y), (x + d, y - 2.75)], .03, SOFT, a) for d in (-1.95, 1.95)]; ink(c, "#3A4461", a); c.save(); c.translate(x, y - 2.75); c.scale(2.15, .55); c.arc(0, 0, 1, np.pi, 0); c.restore(); c.close_path(); c.fill(); stroke(c, [(x - 2.15, y - 2.75), (x + 2.15, y - 2.75)], .07, INK, a)
    x, y = e[0]; y -= 2.72; o = a * v["clever"]
    if o > .01: box(c, x - 1.05, y + .55, 1.15, 1.05, .1, "#1B2540", o, INK, .05); [tick(c, x - 1.38, y + .8 - .3 * j, .09, o, .05) or stroke(c, [(x - 1.15, y + .8 - .3 * j), (x - .65, y + .8 - .3 * j)], .06, INK, o) for j in range(3)]; cord(c, (x - .3, y + .35), (x + .75, y + .85), .3, o, .13); person(c, x + 1.15, y + .02, 1.4, GOLD, o)
    x, y = e[1]; y -= 2.72; o = a * v["load"]
    if o > .01:
        for k in range(28):
            r, i = 0, k
            while i >= 7 - r: i -= 7 - r; r += 1
            kart_top(c, x + (i - (6 - r) / 2) * .56, y + .20 + .30 * r, 0, .52, a * clip01(v["load"] * 30 - k))


class Corner(VoiceScene):
    T, sid = T, "s08_corner"
    def construct(self):
        P = Painted(corners, **(CORNERS | dict(good=1., write=1., score=1., push=1., grey=1., pulse=1.))); cols, rows = corner_words(); tg = tag(); self.add(P, tg); self.play(FadeIn(P), FadeIn(cols), FadeIn(rows), FadeIn(tg), run_time=.4); self.on("a1", "dark", d=-.2); self.play(P.to("w1", 1.), run_time=.4); self.play(P.to("marks", 1., rate_func=linear), run_time=self.left("a1", "you", d=-.35, least=.8))
        C = Cabin(teacher=1., lamp=1., screen=.6, talk=0., moon=0.); W = Painted(lights, live=False, a=1., n=0., z=-2); self.swap([P, cols, rows], [C, W], .5); self.play(W.to("n", .45, rate_func=linear), run_time=self.left("a1", "tells", d=-.1)); self.play(C.to("talk", 1.), W.to("n", 1.2, rate_func=linear), run_time=2.2)
        S = Painted(signs, a=1., p0=0., p1=0., p2=0., p3=0.); self.until(self.T["b1"] - .1); self.swap([C, W], [S], .5)
        go = [S.to(f"p{k}", 1.3 if k < 3 else .97, rate_func=linear, run_time=3.2 if k < 3 else 2.6) for k in range(4)]; w = [self.t("b1", x, d=-2.15 + (.25 if k == 3 else 0)) for k, x in enumerate(("leashes", "curves", "checklists", "teachers"))]; self.until(w[0]); self.play(AnimationGroup(*[Succession(Wait(max(.02, u - w[0])), g) for u, g in zip(w, go)]))
        F = Painted(frontier, a=1., known=1., goal=0., n=0., win=0., wait=1.); self.until(self.T["b2"] - .1); self.swap([S], [F], .5); e1 = plate("the teacher’s road ends", -3.7, 2.55, 36, GOLD); self.on("b2", "road", d=-.2); self.play(FadeIn(e1), run_time=.35); self.on("b2", "never", d=-.2); self.play(F.to("goal", 1.), run_time=.5)
        self.on("b2", "go", d=-.2); self.play(FadeOut(e1), F.to("wait", 0.), run_time=.25); self.play(F.to("n", 31., rate_func=linear), run_time=self.left("b2", "score", d=-.6)); self.play(F.to("win", 1.), run_time=1.6)
        G = Painted(scales, a=1., clever=0., load=0.); Y = Painted(essay, a=1.); self.until(self.T["c1"] - .1); y0 = big("2019", 0, 1.75, 96, PENCIL); self.swap([F], [Y], .5, [y0]); y = big("2019", 0, 2.85, 72); self.on("c1", "what", d=-.3); self.swap([Y, y0], [G], .45, [y]); k1, k2 = big("clever ideas", -4.1, 2.85, 44, GOLD), big("trying, a lot of it", 4.1, 2.85, 44, ORANGE); self.on("c1", "clever", 0, d=-.2); self.play(G.to("clever", 1.), FadeIn(k1), run_time=.5); self.on("c1", "all", d=-.1); self.play(G.to("load", 1.), FadeIn(k2), run_time=1.2)
        self.until(self.T["c1"] + 11.3); self.play(*[FadeOut(x) for x in (G, y, k1, k2, tg)], run_time=.35); D = Cabin(teacher=1., lamp=1., screen=.8, moon=0.); self.remove(G); self.add(D); nx, nt = big("Next", 0, 2.9, 40, SOFT), big("The Bitter Lesson", 0, 1.8, 80); self.play(FadeIn(D), run_time=.4); self.play(FadeIn(nx), FadeIn(nt), run_time=.5); self.finish(END)
