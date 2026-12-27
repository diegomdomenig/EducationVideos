"""8.3, scene 5: a ring has no spokes. Our own dots and our own runs, path_ring and ring_4 to ring_12 of data/star.json: 3,000 moments of the day, midnight at the top, eight arrows. The two results are the two best of eight starts."""
from kit import *

T = dict(a1=0.4, b1=10.4, c1=15.1, d1=22.9, e1=33.5, f1=49.7)
END = 68.9
MUSIC = [(0, .5), (9, .4), (12.6, .1), (14.4, .1), (15, .5), (22, .9), (32, .6), (36, .4), (48, .4), (60, .6), (66, .4)]
Y0, R0 = -.05, 2.75; RP = [np.degrees(np.unwrap(np.radians(np.array(q)), axis=0)) for q in STAR["path_ring"]]; RA, RB = (np.array(STAR["ring_8"][i]["angles"]) for i in (0, 1)); FOUR, SIX, TWELVE = (np.array(STAR[f"ring_{n}"][0]["angles"]) for n in (4, 6, 12)); G0, W0_ = STAR["path_ring"][0][-1], STAR["path_ring"][1][-1]
SPOT = (HOUR + 0); CLUMP = DAY + 360 / 14
def ring(m, c, v):
    """even: 0 seven weekdays, 1 any hour. clock: the face with 24 hours. dim: the dots step back."""
    ground(c, 0, Y0, R0 * 1.15); e = v["even"]; a = mix(CLUMP, SPOT, e); P = np.array([0, Y0]) + R0 * toward(a) * FAR[:, None]; k = clip(v["in"]); dots(m, c, [(P * [1, 1], mix(rgb(GOLD), rgb("#DDE3F0"), e), .62 * k * (1 - .45 * v["dim"]) * np.ones(3000))], r=.032, halo=.9)
    if v["clock"] > .01:
        z = v["clock"]
        for h in range(24): t = toward(h * 15.); r = (1.115, 1.17 if h % 6 else 1.20); O = np.array([0, Y0]); stroke(c, [O + t * R0 * 1.10, O + t * R0 * (1.135 if h % 6 else 1.165)], .03 if h % 6 else .07, INK, z * (.6 if h % 6 else 1.))
def runs(m, c, v):
    """ghost: eight even arrows, turned by gt degrees. g, w: the gold and the white dictionary, i: step of the search. noon: a light at noon, near: on gold's two neighbours of noon, wn: on white's."""
    if v["ghost"] > .01:
        for i in range(8): blaze(c, 0, Y0, R0, 45 * i + v["gt"], INK, .85 * v["ghost"], .045, .96, .4)
    n = v["i"]; j = min(int(n), 149); O = np.array([0, Y0])
    if v["noon"] > .01: p = O + toward(180.) * R0; glow(c, *p, 1.7, GOLD, .95 * v["noon"]); stroke(c, [O + toward(180.) * R0 * .05, p], .55, WARM, .10 * v["noon"])
    for k, col, z in ((0, GOLD, v["g"]), (1, INK, v["w"])):
        if z < .01: continue
        for t in mix(RP[k][j], RP[k][j + 1], n - j):
            u = t % 360; hot = max(v["near"] * (k == 0 and 140 < u < 205), v["wn"] * (k == 1 and 178 < u < 184)); blaze(c, 0, Y0, R0, t, col, z * (1 if hot or not (v["near"] or v["wn"]) else 1 - .5 * max(v["near"], v["wn"])), .050 + .02 * hot, .97 * min(1, z * 1.5), .7 + hot)
    disc(c, 0, Y0, .13, INK, max(v["ghost"], v["g"], v["w"]))
def fans(m, c, v):
    """Every entry's own stretch of the ring, brightest at its arrow and fading into the next. which: 0 gold, 1 white, 2, 3, 4: four, six, twelve arrows."""
    z = m.px / 2; N = int(2 * 3.45 * z); q = (np.arange(N) + .5) / z - 3.45; x, y = np.meshgrid(q, -q); r = np.hypot(x, y) / R0; th = np.degrees(np.arctan2(x, y)) % 360; band = np.clip((r - .16) / .05, 0, 1) * np.clip((1.05 - r) / .04, 0, 1) * (.35 + .65 * np.clip(r, 0, 1) ** 1.5); out = np.zeros((N, N, 3)); w = v["which"]; sets = [(RA, GOLD), (RB, "#FFFFFF"), (FOUR, GOLD), (SIX, GOLD), (TWELVE, GOLD)]; lo = int(np.floor(w)); f = w - lo; tot = np.zeros((N, N))
    for k, a in ((lo, 1 - f), (min(lo + 1, 4), f)):
        if a < .01: continue
        A_, col = sets[k]; A_ = np.sort(A_); n = len(A_); pos = np.interp(th, np.r_[A_[-1] - 360, A_, A_[0] + 360], np.arange(-1, n + 1)); i = np.floor(pos).astype(int); g = pos - i; s = g * g * (3 - 2 * g); two = [rgb(col), rgb("#85500F") if col == GOLD else rgb("#46557A")]; c0 = np.where((i % 2 == 0)[..., None], two[0], two[1]); c1 = np.where((i % 2 == 0)[..., None], two[1], two[0]); out += a * (c0 * (1 - s)[..., None] + c1 * s[..., None])
    al = (band * .88 * v["a"])[..., None]; im = np.empty((N, N, 4), np.uint8); im[..., :3] = np.clip(out, 0, 1) * al * 255; im[..., 3:] = al * 255; paste(c, im, 0, Y0, 6.9, 6.9)
    for k, a in ((lo, 1 - f), (min(lo + 1, 4), f)):
        for t in sets[k][0]: blaze(c, 0, Y0, R0, t, "#12141C", a * v["a"], .040, 1.0, 0)
SIZES = ((-4.55, 1, "1 million"), (0, 2, "4 million"), (4.55, 11, "34 million"))
def frisco(m, c, v):
    """One city, one, two and eleven entries: the same disc, cut finer and finer."""
    for k, (x, n, _) in enumerate(SIZES):
        z = clip(v["n"] * 3 - k); s = v["n"]
        if z < .01: continue
        glow(c, x, .15, 3.2, GOLD, .28 * z)
        if n == 1: lamp(c, x, .15, 1.35 * z, 1., z)
        elif n == 2: [lamp(c, x + d, .15 + e, .92 * z, 1., z) for d, e in ((-.82, .42), (.82, -.42))]
        else:
            P = [(0, 0)] + [(1.22 * np.cos(t), 1.22 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 11)[:-1]]; [lamp(c, x + 1.12 * p[0], .15 + 1.12 * p[1], (.60 if i == 0 else .37) * clip(z * 2 - i * .09), 1., z) for i, p in enumerate(P)]
_q = np.random.default_rng(41); CL = _q.normal(0, 1, (2600, 3)) * [2.6, 1.45, 1.6]; SETS = [np.radians(_q.uniform(0, 360, 16)) for _ in range(3)]; E1, E2 = np.array([1, .14, .10]), np.array([-.12, .85, .25])
def flat(P, t):
    y = .45 * np.sin(.25 * t) + .3; X = P[:, 0] * np.cos(y) + P[:, 2] * np.sin(y); Z = -P[:, 0] * np.sin(y) + P[:, 2] * np.cos(y); Y = P[:, 1] * .93 - Z * .36; k = 14 / (14 - Z); return np.c_[X * k, Y * k - .1]
def slices(m, c, v):
    """One sheet inside the cloud; the entries that don't come back lie in it every time. run: 0..2, which dictionary."""
    glow(c, 0, 0, 7, "#33456B", .6); dots(m, c, [(flat(CL, m.time), "#C9D2E6", .50 * np.ones(len(CL)))], r=.028, halo=.6); S = 3.2; Q = flat(np.array([a * S * E1 + b * S * E2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), m.time); z = v["in"]; g = cairo.LinearGradient(*Q[0], *Q[2]); g.add_color_stop_rgba(0, *rgb(WRONG), .30 * z); g.add_color_stop_rgba(1, *rgb(WRONG), .12 * z); c.move_to(*Q[0]); [c.line_to(*p) for p in Q[1:]]; c.close_path(); c.set_source(g); c.fill_preserve(); ink(c, "#FFB3BA", .9 * z); c.set_line_width(.05); c.stroke(); O = flat(np.zeros((1, 3)), m.time)[0]; r = v["run"]; i = min(int(r), 1); f = r - i; f = f * f * (3 - 2 * f); a = mix(np.sort(SETS[i]), np.sort(SETS[i + 1]), f)
    for k, t in enumerate(a): L = 2.2 + .9 * ((k * 7) % 5) / 5; p = flat((np.cos(t) * E1 + np.sin(t) * E2)[None] * L, m.time)[0]; arrow(c, O, mix(O, p, z), .10, WRONG, z, .28, .6)


class Ring(VoiceScene):
    T, sid = T, "s05_ring"
    def construct(self):
        B = Painted(ring, z=-7, even=0., clock=0., dim=0., **{"in": 0.}); self.add(B); so = source("weekdays: Engels et al. 2024"); self.play(B.to("in", 1.), FadeIn(so), run_time=.35); tg = tag("drawn after their ring"); D = [label(s, *(np.array([0, Y0 - .16]) + R0 * 1.0 * toward(360 / 7 * (i + .5)) * [1.36 if abs(np.sin(np.radians(360 / 7 * (i + .5)))) > .6 else 1.42, 1.23]), 40, INK, "BOLD") for i, s in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))]; self.go(*[FadeIn(d) for d in D], FadeIn(tg)); self.on("a1", "lets", d=-.1); self.play(*[FadeOut(d) for d in D], FadeOut(so), FadeOut(tg), B.to("even", 1.), run_time=1.3); tg = tag("illustration: a ring I made up"); H = [label(s, x, y - .13, 34, INK, "BOLD") for s, x, y in (("midnight", 0, 3.43), ("6:00", 3.85, Y0), ("noon", 0, -3.50), ("18:00", -3.95, Y0))]; self.play(B.to("clock", 1.), *[FadeIn(h) for h in H], FadeIn(tg), run_time=.5)
        self.on("a1", "every", d=-.1); X = Painted(runs, z=-4, ghost=0., gt=0., g=0., w=0., i=0., noon=0., near=0., wn=0.); self.add(X); self.on("a1", "8" if False else "eight", d=-.2); p = plate("8 arrows", -5.1, 3.2, 56, GOLD, GOLD); self.go(FadeIn(p)); self.on("a1", "where", 1, d=-.2) if False else self.until(self.t("a1", "should", d=-.4)); q = big("where?", 0, Y0 - .1, 84, GOLD); self.go(FadeIn(q, scale=.7)); self.until(self.T["b1"] - .15); self.play(FadeOut(q), X.to("ghost", 1.), run_time=.4); self.on("b1", "but", d=-.1); self.play(X.to("gt", 45., rate_func=smooth), run_time=1.6); self.play(X.to("gt", 22., rate_func=smooth), run_time=max(.3, self.T["c1"] - .1 - self.renderer.time)); self.on("c1", "no", 1, d=-.3) if False else None
        self.play(X.to("gt", 112., rate_func=linear), run_time=self.left("c1", "ran", d=-.3)); self.play(X.to("ghost", 0.), FadeOut(p), run_time=.3); self.play(X.to("g", 1.), run_time=.35); self.play(X.to("i", 30., rate_func=linear), run_time=1.1); self.play(X.to("i", 150.), run_time=.6); self.on("c1", "two", d=-.2); self.play(X.to("w", 1.), B.to("dim", 1.), run_time=.6); p = [plate("first dictionary", -4.35, 3.15, 46, GOLD, GOLD), plate("second", 4.95, 3.15, 46, INK)]; self.go(*[FadeIn(a) for a in p]); self.until(self.T["d1"] - .05)
        self.on("d1", "entry", d=-.4); self.play(X.to("noon", .8), X.to("wn", 1.), run_time=.5); self.on("d1", "first", d=-.2); self.play(X.to("wn", 0.), run_time=.3); self.on("d1", "nearest", d=-.2); self.play(X.to("near", 1.), run_time=.4); self.on("d1", "shortly", d=-.1); a = Y0 + R0 * 1.0; b = [plate("9:51", 2.85, -2.85, 44, GOLD, GOLD), plate("13:22", -2.3, -2.95, 44, GOLD, GOLD)]; self.go(FadeIn(b[0])); self.on("d1", "20", d=-.2); self.go(FadeIn(b[1])); self.on("d1", "both", d=-.2); self.play(X.to("near", 0.), X.to("noon", 0.), *[FadeOut(q) for q in b], run_time=.4); e = [plate("rebuilt: 98.8%", -4.8, 1.98, 36, GOLD, GOLD), plate("98.8%", 4.95, 1.98, 36, INK)]; self.go(*[FadeIn(q) for q in e]); self.until(self.T["e1"] - .1)
        # ---- where one ends
        self.play(X.to("g", 0.), X.to("w", 0.), B.to("dim", 0.), *[FadeOut(q) for q in e + p], run_time=.5); F = Painted(fans, z=-4, which=0., a=0.); self.add(F); self.on("e1", "both", d=-.2); self.play(F.to("a", 1.), run_time=.7); self.on("e1", "fades", d=-.4); self.play(F.to("which", 1.), run_time=.9); self.on("e1", "chance", d=-.4); self.play(F.to("which", 0.), run_time=.6); self.on("e1", "how", d=-.1); F.set(which=2.); p = plate("4 arrows", -5.1, 3.2, 50, GOLD, GOLD); self.go(FadeIn(p), t=.25); self.until(self.t("e1", "up", d=-.1)); F.set(which=4.); q = plate("12 arrows", -5.0, 3.2, 50, GOLD, GOLD); self.remove(p); self.add(q); self.until(self.t("e1", "sonnets", d=-.25))
        S = Painted(frisco, n=.33); t = big("San Francisco", 0, 3.15, 66); so = source("Templeton et al. 2024"); L = [VGroup(big(str(n), x, -2.12, 90, GOLD), label("entry" if n == 1 else "entries", x, -3.25, 30, SOFT)) for x, n, s in SIZES]; M = [label(s, x, 2.2, 36, SOFT, "BOLD") for x, n, s in SIZES]; self.swap([B, X, F, q, tg, *H], [S, t, so, *M, L[0]], t=.4); self.on("e1", "2" if False else "two", d=-.4); self.play(S.to("n", 2 / 3), FadeIn(L[1]), run_time=.5); self.on("e1", "eleven", d=-.5); self.play(S.to("n", 1.), FadeIn(L[2]), run_time=.5); self.until(self.T["f1"] - .1)
        # ---- a guess
        B = Painted(ring, z=-7, even=1., clock=1., dim=0., **{"in": 1.}); F = Painted(fans, z=-4, which=0., a=1.); tg = tag("illustration: a ring I made up"); self.swap([S, t, so, *L, *M], [B, F, tg], t=.4); self.on("f1", "made", d=-.3); p = plate("a ring I made up", 0, Y0, 62); self.go(FadeIn(p)); self.on("f1", "real", d=-.2); self.play(FadeOut(p), run_time=.2); p = plate("a real model? a guess", 0, Y0, 62, GOLD, GOLD); self.go(FadeIn(p)); self.on("f1", "paulo", d=-.1); so = source("suggested in Paulo & Belrose 2025, page 2"); self.go(FadeIn(so)); self.on("f1", "and", 1, d=-.25)
        C = Painted(slices, run=0., **{"in": 0.}); so2, tg2 = source("GPT-2: Gerasimov et al. 2026"), tag("illustration, flattened to three directions"); self.swap([B, F, p, so, tg], [C, so2, tg2], t=.4); self.play(C.to("in", 1.), run_time=.8); self.on("f1", "come", d=-.2); self.play(C.to("run", 1.), run_time=.8); h = plate("the same slice, other entries", 0, 3.3, 50, WRONG, WRONG); self.on("f1", "slice", d=-.5); self.go(FadeIn(h)); self.play(C.to("run", 2.), run_time=.8); self.on("f1", "id", d=-.3) if False else self.until(self.t("f1", "careful", d=-.8)); B = Painted(ring, z=-7, even=1., clock=0., dim=0., **{"in": 1.}); F = Painted(fans, z=-4, which=0., a=1.); h2 = plate("the features?", 0, Y0, 66); tg = tag("illustration: a ring I made up"); self.swap([C, so2, tg2, h], [B, F, tg], t=.4); self.on("f1", "calling", d=.1); self.go(FadeIn(h2)); self.on("f1", "one", d=-.3); self.play(FadeOut(h2), run_time=.2); self.play(F.to("which", 1.), run_time=.7); h = plate("one way of cutting it", 0, Y0, 66, GOLD, GOLD); self.go(FadeIn(h)); self.play(F.to("which", 0.), run_time=.8); self.finish(END)
