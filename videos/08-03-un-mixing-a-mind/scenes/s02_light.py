"""8.3, scene 2: the machine. The swinging arrows are path_star and the ten starts of data/star.json; the lamps for single dots are worked out here, by the same rule."""
from itertools import combinations
from kit import *

T = dict(a1=0.4, b1=8.2, c1=19.0, d1=31.4, e1=46.7, f1=61.1)
END = 71.2
MUSIC = [(0, .5), (8, .5), (18, .5), (20, .2), (31, .5), (42, .8), (47, .6), (62, .6), (72, .8), (76, .5)]
PATH = np.unwrap(np.radians(np.array(STAR["path_star"])), axis=0); PATH = np.degrees(PATH); TEN = [np.degrees(np.unwrap(np.radians(np.array(q)), axis=0)) for q in STAR["starts"]]
ORDER = [int(np.argmin(np.abs((PATH[-1] - 72 * i + 180) % 360 - 180))) for i in range(5)]; PATH = PATH[:, ORDER]; START = PATH[0]      # lamp i ends on spoke i
LX5 = [1.0 + 1.31 * i for i in range(5)]; OX, OY, OR = -3.55, -.25, 2.62
P0, W0 = star(.1); KEEP = COUNT > 0; P0, W0 = P0[KEEP], W0[KEEP]
def ways(p, D):
    """Ways to reach p with two or three of the arrows D, all of them exact, from the brightest to the dimmest."""
    out = []
    for n in (2, 3):
        for S in combinations(range(5), n):
            A_ = D[list(S)].T; f = np.linalg.lstsq(A_, p, rcond=None)[0]
            if n == 3: null = np.linalg.svd(A_)[2][-1]; null = null * np.sign(null.sum()); f = f + null * (.35 if (f + .35 * null > .03).all() else 0)
            if (f > .03).all() and np.abs(A_ @ f - p).max() < 1e-6 and f.max() < 1.5: g = np.zeros(5); g[list(S)] = f; out.append(g)
    return sorted(out, key=lambda q: -q.sum())
GOAL = [np.array(q) for q in ((.52, -.58), (-.70, .23), (.20, .78))]; NOW = toward(START); WAYS = ways(GOAL[2], NOW)
def under(m, c, v): ground(c, OX, OY, OR); dots(m, c, [(np.array([OX, OY]) + OR * P0, "#AEB7CC", .50 * W0[: len(P0)])], r=.024, halo=.7)
def machine(m, c, v):
    """f0..f4: how brightly each lamp burns. g0..g4: where its arrow points, clockwise from the top. tx, ty: the dot. meter: the price."""
    box(c, 3.75, 0, 7.4, 8.2, .1, "#12141C", .90 * v["side"]); O = np.array([OX, OY]); at = O.copy(); goal = O + OR * np.array([v["tx"], v["ty"]]); s = v["side"]; D = [toward(v[f"g{i}"]) for i in range(5)]
    if v["dot"] > .01: glow(c, *goal, .9, WARM, .9 * v["dot"]); disc(c, *goal, .12, "#FFFFFF", v["dot"]); ink(c, GOLD, v["dot"]); c.set_line_width(.045); c.new_sub_path(); c.arc(*goal, .25, 0, 7); c.stroke()
    for i in range(5):
        f = v[f"f{i}"]; y = 1.72; stroke(c, [(LX5[i], y), (LX5[i], 0)], .04, "#3A4460", s); lamp(c, LX5[i], y, .60, clip(f * 1.15), s); q = np.array([LX5[i], -.55]); disc(c, *q, .64, "#1B2030", s); ink(c, "#3A4460", s); c.set_line_width(.035); c.new_sub_path(); c.arc(*q, .64, 0, 7); c.stroke(); arrow(c, q - D[i] * .52, q + D[i] * .57, .13, mix(rgb("#8A93A8"), rgb(GOLD), clip(f * 3)), s, .38, clip(f))
        if f > .015 and v["sum"] > .01: e = at + D[i] * f * OR; arrow(c, at, e, .13, GOLD, v["sum"], .38, .7); at = e
    if v["meter"] > .01: a = v["meter"]; tot = sum(v[f"f{i}"] for i in range(5)); box(c, 3.75, -2.55, 6.3, .62, .12, "#1B2030", a, "#59617A", .04); L = clip(tot / 2.6, .001) * 6.1; glow(c, .70 + L, -2.55, .8, GOLD, .7 * a); lying(c, .70, -2.55, L, .42, GOLD, a)
def swing(m, c, v):
    """The whole star, five arrows on their way to the spokes. n: step of the search."""
    ground(c, 0, -.1, 3.3); dots(m, c, [(np.array([0, -.1]) + 3.3 * P0, "#AEB7CC", .5 * W0)], r=.029, halo=.7); n = v["n"]; i = min(int(n), 149); a = mix(PATH[i], PATH[i + 1], n - i)
    for q in a: blaze(c, 0, -.1, 3.3, q, GOLD, 1., .042)
_im = {}
def starts(m, c, v):
    """All ten starts. k: 0..61, the step."""
    if "dots" not in _im:
        q = Painted(lambda m_, c_, v_: dots(m_, c_, [(1.10 * P0[:1800], "#AEB7CC", .7 * W0[:1800])], r=.020, halo=.5), live=False); a = q.pixel_array.astype(np.float32); a[..., :3] *= a[..., 3:] / 255; h, w = a.shape[:2]; s = int(1.9 * h / 8); _im["dots"] = a[h // 2 - s:h // 2 + s, w // 2 - s:w // 2 + s].astype(np.uint8)
    for j in range(10):
        X, Y = -5.45 + 2.72 * (j % 5), (1.62, -1.62)[j // 5]; z = clip(v["in"] * 3 - j * .2)
        if z < .01: continue
        box(c, X, Y, 2.55, 3.05, .12, "#161B28", z, "#3A4460", .035); paste(c, _im["dots"], X, Y, 3.8 * .98, 3.8 * .98, z) if False else None; c.save(); c.rectangle(X - 1.27, Y - 1.5, 2.54, 3.0); c.clip(); paste(c, _im["dots"], X, Y, 3.8, 3.8, z); c.restore(); n = v["k"]; i = min(int(n), 60); a = mix(TEN[j][i], TEN[j][i + 1], n - i)
        for q in a: blaze(c, X, Y, 1.14, q, GOLD, z, .06, 1., .5)
E13 = list(range(9)); LIT9 = (2, 6)
def auto(m, c, v):
    """River, lamps, river. s: how far the light has come, 0..3. all: every lamp half lit, before 'sparse'."""
    glow(c, 0, 0, 5, "#33456B", .35); water(m, c, -5.5, 1.7, 1.); y = [2.9 - .725 * i for i in E13]; s = v["s"]; r = np.random.default_rng(2)
    for i in E13:
        for k, y1 in enumerate(np.linspace(2.6, -2.6, 7)):
            stroke(c, [(-4.6, y1), (-.45, y[i])], .018, "#46536F", .8); stroke(c, [(.45, y[i]), (4.6, y1)], .018, "#46536F", .8); f = clip(s) if i not in LIT9 else 1.
            if s > 0 and i in LIT9: beamline(c, (-4.6, y1), mix((-4.6, y1), (-.45, y[i]), clip(s)), .35, .035, WAVE)
            if s > 1.3 and i in LIT9: beamline(c, (.45, y[i]), mix((.45, y[i]), (4.6, y1), clip(s - 1.3)), .5, .04, GOLD)
    for i in E13: lamp(c, 0, y[i], .30, clip(s * 3 - 2) if i in LIT9 else .55 * v["all"], 1.)
    if s > 2: water(m, c, 5.5, 1.7, clip(s - 2)); box(c, 5.5, 0, 1.7, 8.2, .02, GOLD, .10 * clip(s - 2))
    else: box(c, 5.5, 0, 1.7, 8.4, .05, "#1B2030", .9, "#3A4460", .04)
def book(m, c, v):
    """The dictionary: lamps, each with its arrow, as entries."""
    glow(c, 0, 0, 6, "#33456B", .4); c.save(); box(c, 0, -.35, 12.6, 6.0, .25, "#1A1F2D", 1., "#59617A", .05); stroke(c, [(0, 2.4), (0, -3.1)], .03, "#59617A")
    for i in range(10):
        X, Y = (-4.9, 1.4)[i // 5], 1.75 - 1.05 * (i % 5); z = clip(v["n"] * 10 - i); h = clip(v["hot"] * 10 - i) * (1 - clip(v["hot"] * 10 - i - 2)) if v["hot"] < 1 else 0.; lamp(c, X, Y, .34, .25 + .75 * h, z); d = toward((37 + 71 * i * 1.31) % 360); q = np.array([X + 1.35, Y]); disc(c, *q, .45, "#262D3D", z); arrow(c, q - d * .34, q + d * .38, .085, GOLD, z, .26, .4)
        for k in range(2): box(c, X + 3.15 - .25 * k, Y + .13 - .26 * k, 2.2 - .5 * k, .10, .04, "#59617A", z)
    c.restore()


class Light(VoiceScene):
    T, sid = T, "s02_light"
    def lights(self, M, f): return [M.to(f"f{i}", float(q)) for i, q in enumerate(f)]
    def construct(self):
        R = Painted(lambda m, c, v: (water(m, c, 0, 15, bright=.8, seed=7, speed=1.1), rect(c, -7.2, -4, 14.4, 8, BG, .15)), a=0.); self.go(FadeIn(R), t=.3); p = plate("GPT-2: 768 numbers", 0, .9, 84, FOAM, BLUE); self.on("a1", "hundreds", d=-.2); self.go(FadeIn(p)); self.on("a1", "2" if False else "two", d=-.3); p2 = plate("our star: 2 numbers", 0, -1.0, 62); self.go(FadeIn(p2)); self.on("a1", "machine", d=-.4)
        B = Painted(under, z=-7, live=False); M = Painted(machine, z=-5, side=0., dot=0., tx=float(GOAL[0][0]), ty=float(GOAL[0][1]), sum=1., meter=0., **{f"f{i}": 0. for i in range(5)}, **{f"g{i}": float(START[i]) for i in range(5)}); tg = tag("our star again"); self.swap([R, p, p2], [B, M, tg]); h0 = plate("each lamp: one arrow", 3.6, -2.65, 42); self.play(M.to("side", 1.), FadeIn(h0), run_time=.5); self.on("b1", "arrow", d=-.3)
        self.play(*[M.to(f"g{i}", float(START[i] + 360)) for i in range(5)], run_time=1.4); M.set(**{f"g{i}": float(START[i]) for i in range(5)}); self.on("b1", "every", d=-.2); self.play(M.to("dot", 1.), run_time=.3); near = lambda g, k=.90: ways(g * k, NOW)[-1]; self.on("b1", "light", d=-.2); f = near(GOAL[0]); self.play(*self.lights(M, f), run_time=.8); self.on("b1", "added", d=-.3); h = plate("their arrows add up", 3.6, -2.65, 44, GOLD, GOLD); self.play(FadeOut(h0), run_time=.15); self.go(FadeIn(h), t=.3)
        self.on("b1", "sum", d=-.2); self.play(*self.lights(M, ways(GOAL[0], NOW)[-1]), run_time=.6); self.on("b1", "close", d=-.1); self.play(*self.lights(M, [0] * 5), run_time=.2); M.set(tx=float(GOAL[1][0]), ty=float(GOAL[1][1])); self.play(*self.lights(M, ways(GOAL[1], NOW)[-1]), run_time=.55); self.until(self.T["c1"] - .4); self.play(*self.lights(M, [0] * 5), FadeOut(h), run_time=.25); M.set(tx=float(GOAL[2][0]), ty=float(GOAL[2][1]))
        # ---- countless ways, and the price
        pick = [WAYS[int(round(k))] for k in np.linspace(0, len(WAYS) - 1, 5)][::-1]; pick = [pick[0], pick[2], pick[1], pick[4]]; self.play(*self.lights(M, pick[0]), run_time=.5); self.on("c1", "handful", d=-.1)
        for f in pick[1:]: self.play(*self.lights(M, f), run_time=.65); self.wait(.12)
        self.on("c1", "charge", d=-.4); h = label("the price: all the light together", 3.75, -3.28, 30, GOLD, "BOLD"); self.play(M.to("meter", 1.), FadeIn(h), run_time=.5); self.on("c1", "brighter", d=-.1); lo = WAYS[-1]; self.play(*self.lights(M, lo), run_time=.8); self.on("c1", "more", d=-.2); self.play(*self.lights(M, WAYS[0]), run_time=.9); self.on("c1", "lasso", d=-.3); k = plate("a cousin of the lasso", 3.75, 3.25, 44); self.go(FadeIn(k)); self.play(*self.lights(M, lo), run_time=.8); self.until(self.T["d1"] - .1)
        # ---- the cheapest way
        self.play(FadeOut(k), *self.lights(M, [0] * 5), run_time=.3); s1 = .86 * SPOKES[1]; M.set(tx=float(s1[0]), ty=float(s1[1])); f = ways(s1, NOW); self.play(*self.lights(M, f[0]), run_time=.6); self.on("d1", "single", d=-.5); d = START[1] + (72 - START[1] + 180) % 360 - 180; self.play(*self.lights(M, [0, .86, 0, 0, 0]), M.to("g1", float(d)), run_time=1.6); self.until(self.t("d1", "keeps", d=-.75))
        S = Painted(swing, n=0.); self.swap([B, M, h], [S], t=.4); self.play(S.to("n", 12., rate_func=linear), run_time=1.7); self.play(S.to("n", 60., rate_func=linear), run_time=.9); self.play(S.to("n", 150.), run_time=.4); self.on("d1", "10" if False else "from", d=-.35); X = Painted(starts, k=0., **{"in": 0.}); self.swap([S], [X], t=.35); self.play(X.to("in", 1.), run_time=.7); self.play(X.to("k", 14., rate_func=linear), run_time=1.4); self.play(X.to("k", 60.99), run_time=.8)
        self.on("d1", "within", d=-.3); p = plate("10 starts: always within 1°", 0, 0, 62, GOLD, GOLD); self.go(FadeIn(p)); self.until(self.T["e1"] - .15)
        # ---- the words
        K = Painted(book, n=0., hot=0.); h = big("a dictionary", 0, 3.22, 62, GOLD); self.swap([X, p, tg], [K], t=.35); self.play(K.to("n", 1.), run_time=.9); self.on("e1", "dictionary", d=-.2); self.go(FadeIn(h)); self.on("e1", "entries", d=-.1); self.play(K.to("hot", .999, rate_func=linear), run_time=.9); self.on("e1", "features", d=-.25); p = plate("each entry: a feature", 0, -3.35, 48, GOLD, GOLD); self.go(FadeIn(p)); self.on("e1", "small", d=-.4)
        U = Painted(auto, s=0., all=0.); self.swap([K, h, p], [U], t=.45); self.play(U.to("s", 2.9, rate_func=linear), run_time=1.6); self.on("e1", "sparse", d=-.3); w1, w2 = big("sparse", 0, 3.25, 66, GOLD), big("autoencoder", 0, 3.25, 66, INK); w1.shift(RIGHT * (-4.0 - w1.get_left()[0])); w2.shift(RIGHT * (w1.get_right()[0] + .32 - w2.get_left()[0])); n = VGroup(RoundedRectangle(width=w2.get_right()[0] + 4.7, height=1.2, corner_radius=.2, stroke_width=0, fill_color=PANEL, fill_opacity=.92).move_to([(w2.get_right()[0] - 4.0) / 2, 3.2, 0]).set_z_index(21), w1, w2).shift(LEFT * (w2.get_right()[0] - 4.0) / 2); self.go(FadeIn(n)); self.on("e1", "sparse", 1, d=-.2); w2.set_opacity(.35); self.play(U.to("all", 1.), run_time=.5); self.on("e1", "few", d=-.2); self.play(U.to("all", 0.), run_time=.6)
        self.on("e1", "auto", 1, d=-.2); w2.set_opacity(1.).set_color(GOLD); w1.set_color(INK); g1, g2 = plate("given", -5.35, -2.9, 48, FOAM, BLUE), plate("given back", 4.95, -2.9, 48, FOAM, BLUE); U.set(s=1.3); self.go(FadeIn(g1), t=.3); self.play(U.to("s", 3., rate_func=linear), run_time=1.0); self.go(FadeIn(g2)); self.until(self.T["f1"] - .1)
        # ---- two papers
        def paper(x, lines, who, when):
            g = VGroup(sheet(6.1, 5.0).move_to([x, .55, 0])); t = [label(s, x, 2.25 - .56 * i, 27, "#20232C", "BOLD") for i, s in enumerate(lines)]; b = [label(who, x, -.35, 22, "#20232C"), label(when, x, -1.30, 42, "#20232C", "BOLD")]
            for q in t + b: q.may_overlap = True
            return VGroup(g, *t, *b)
        a = paper(-3.4, ["Sparse Autoencoders Find", "Highly Interpretable Features", "in Language Models"], "Hoagy Cunningham and others", "September 2023"); b = paper(3.4, ["Towards Monosemanticity"], "Trenton Bricken and others, Anthropic", "October 2023"); Z = Painted(lambda m, c, v: plain(m, c, 3.4, .04, m.time * .35, m.time * .5, .75)); self.swap([U, n, g1, g2], [Z], t=.35); self.on("f1", "small", d=-.5); self.go(FadeIn(a, shift=UP * .3)); self.on("f1", "team", d=-.3); self.go(FadeIn(b, shift=UP * .3)); self.on("f1", "small", 1, d=-.6); p = plate("works on small language models", 0, -3.2, 50, GOLD, GOLD); self.go(FadeIn(p)); self.finish(END)
