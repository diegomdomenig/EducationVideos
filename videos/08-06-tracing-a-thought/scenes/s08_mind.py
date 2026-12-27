"""8.6, scene 8: what the map can't do. Lindsey et al. 2025, Limitations and Discussion; Lindsey, Priorities update, 3 December 2026."""
from kit import *

T = dict(a1=0.5, b1=10.7, c1=21.1, d1=31.4, e1=45.3)
END = 54.7
MUSIC = [(0, .4), (21, .2), (30, .4), (45, .7)]
AT = [(x, y) for y in (.85, -2.0) for x in (-5.1, -1.7, 1.7, 5.1)]; G4 = np.random.default_rng(21); _n = [np.sort(G4.uniform(-1.2, 1.2, (3, 3)), 1) for _ in AT]


def small_map(c, x, y, i, on, a, t):
    box(c, x, y, 3.15, 2.55, .15, "#151A26", a, GOLD if on > .5 else "#4A5670", .05); on > .01 and glow(c, x, y, 2.0, GOLD, .28 * on * a)
    for r in range(2):
        for j in range(3): thread(c, curve_((x + _n[i][r][j], y - .80 + .85 * r), (x + _n[i][r + 1][(j + i) % 3], y - .10 + .85 * r)), 1., on, .06, WARM, a, t + j, False)
    for r in range(3):
        for j in range(3): X, Y = x + _n[i][r][j], y - .85 + .85 * r; grey_lamp(c, X, Y, .15, a * (1 - on), t); lamp(c, X, Y, .16, 1., a * on, WARM)
def grid(m, c, v):
    glow(c, 0, 0, 7, "#33456B", .35); [small_map(c, x, y, i, max(v["on"] * (i in (1, 6)), v["try"] * .85 * clip(1.9 * np.sin(1.9 * m.time - 2.4 * i) - .8)), clip(v["n"] * 10 - i), m.time) for i, (x, y) in enumerate(AT)]
def hour(m, c, v):
    """One word, an hour."""
    x, y, R = 3.7, .35, 2.45; glow(c, x, y, 4, "#33456B", .6); disc(c, x, y, R, "#1A2030"); ink(c, INK, 1.); c.set_line_width(.09); c.arc(x, y, R, 0, 7); c.stroke(); k = v["h"]; ink(c, GOLD, .30); c.move_to(x, y); c.arc_negative(x, y, R * .92, np.pi / 2, np.pi / 2 - 2 * np.pi * min(k, .9999)); c.close_path(); k > .01 and c.fill(); c.new_path()
    for h in range(12): g = np.pi / 6 * h; stroke(c, [(x + .84 * R * np.cos(g), y + .84 * R * np.sin(g)), (x + .93 * R * np.cos(g), y + .93 * R * np.sin(g))], .07, SOFT)
    for w, L, W, col in ((k, .80, .11, GOLD), (k / 12 + .25, .52, .15, INK)): g = np.pi / 2 - 2 * np.pi * w; stroke(c, [(x, y), (x + L * R * np.cos(g), y + L * R * np.sin(g))], W, col)
    disc(c, x, y, .16, INK); box(c, -3.6, .35, 5.6, 1.9, .25, NODE, 1., GOLD, .07); glow(c, -3.6, .35, 3.4, GOLD, .3); stamp(c, T_("Austin", 110, GOLD), -3.6, .35)
def looks(m, c, v):
    """Attention: beams back to earlier words, only dashed."""
    z = v["look"]
    if z > .01:
        rect(c, -6.85, -3.0, 13.7, 5.9, BG, .84 * z); q = m.seat[-1][0]
        for w, h in (("Dallas", 1.6), ("state", 3.2), ("capital", 4.4)):
            x = m.seat[SAID.index(w)][0]; u = np.linspace(0, 1, 40); P = np.c_[mix(q, x, u), -2.95 + h * np.sin(np.pi * u)]; [stroke(c, P[i:i + 2], .11, GOLD, z) for i in range(int((m.time * 8) % 3), int(39 * clip(z * 1.2)), 3)]
        for s, x in (("capital", 0), ("state", 0), ("Dallas", 0), ("is", 0)): X, w = m.seat[SAID.index(s)]; box(c, X, -3.38, w, .74, .12, "#1D2330", z, GOLD, .06); stamp(c, T_(s, 38), X, -3.38, z, m.sk * .94)
        stamp(c, T_("why there?", 90, GOLD), -.4, -.6 + .05 * np.sin(2 * m.time), z)
def whole(m, c, v):
    """The thirty million lamps, the stand-in that leaves, and the model's own parts."""
    s = v["own"]; sea(c, .55 * (1 - s)); x = 0; k = 6 * (1 - s); stand_in(m, c, x, -3.3, 6.0, 9.5, k, 6, 1., .16); t = m.time / 1.1; j = int(t); q = np.sin(np.pi * (t - j))
    if s < .99: lit_up(c, x, -3.3, 6.0, 9.5, 6, q * (1 - s), 100 + j, 46, m.time); Y = -3.3 + 6.0 * ((m.time / 2.6) % 1); box(c, x, Y, 9.7, .5, .2, WARM, .20 * np.sin(np.pi * ((m.time / 2.6) % 1)) * (1 - s))
    if s > .01:
        for i in range(6):
            y = -3.3 + 6.0 / 6 * (i + .5)
            for j in range(12):
                X = (1.15 + .60 * (j % 6)) * (1 if j < 6 else -1); on = clip(np.sin(.9 * m.time + 1.7 * i + 2.3 * j) * 3 - 1.8)
                if i % 2: lamp(c, X, y - .03, .20, on, s, WARM)
                else: X += 0; ink(c, mix(rgb("#8A93A8"), rgb(WARM), on), s); c.set_line_width(.07); c.arc(X, y - .03, .19, 0, 7); c.stroke(); disc(c, X, y - .03, .07, INK, s)
STEPS = [("Dallas", -4.9, WARM), ("Texas", 0, GOLD), ("Austin", 4.9, WARM)]
def steps(m, c, v):
    glow(c, 0, 0, 7, "#33456B", .4); off = v["off"]
    for i, (w, x, col) in enumerate(STEPS):
        z = clip(v["k"] * 3 - i); on = z * (1 - off if i else 1); capsule(c, w, x, -1.2 + (.0 if i != 1 else 1.5 * off), on if i != 1 else max(on, .3), col, 78, clip(v["k"] * 6), 1., 1.5)
        if i < 2: a = T_(w, 78)[1] / 2 + .5; b = T_(STEPS[i + 1][0], 78)[1] / 2 + .5; thread(c, np.c_[np.linspace(x + a, STEPS[i + 1][1] - b, 20), np.full(20, -1.2)], clip(v["k"] * 3 - i - .4), 1 - off * (i > 0 or 1), .20, col if i else WARM, 1., m.time)
    beam(c, 0, .9, off, .9)


class Mind(VoiceScene):
    T, sid = T, "s08_mind"
    def construct(self):
        T_("Austin", 110, GOLD); T_("why there?", 90, GOLD); [T_(w, 78) for w, _, _ in STEPS]
        H = big("Now we can read its mind", 0, 3.15, 74); K = Painted(grid, n=0., on=0., **{"try": 1.}); self.go(FadeIn(H), t=.35); self.play(K.to("n", 0.), run_time=.05); self.add(K); self.play(K.to("n", 1.), run_time=1.2, rate_func=linear); self.on("a1", "quarter", d=-.4); self.play(K.to("on", 1.), K.to("try", 0.), run_time=.6); so = source("Lindsey et al. 2025"); q = big("about a quarter", 0, 3.15, 74, GOLD); self.go(FadeOut(H), t=.2); self.go(FadeIn(q), FadeIn(so), t=.3); self.on("a1", "ive", d=-.2); self.play(K.v["on"].animate(rate_func=there_and_back).set_value(.55), run_time=.8); self.until(self.T["b1"] - .1)
        # ---- an hour for one word
        O = Painted(hour, h=0.); w1, w2 = big("one word", -3.6, -1.55, 60, SOFT), big("an hour or more", 3.7, -3.0, 60, SOFT); self.swap([K, q], [O, w1], t=.4); self.on("b1", "person", d=-.9); self.play(O.to("h", 1.), FadeIn(w2), run_time=1.7)
        M = Map(extra=looks, look=0., **Map.ALL); self.on("b1", "there", d=-.2); self.swap([O, w1, w2, so], [M], t=.35); self.play(M.to("grey", 1.), run_time=.7); self.on("b1", "attention", d=-.3); self.play(M.to("look", 1.), run_time=.8); self.until(self.T["c1"] - .1)
        # ---- the authors' warning
        P = sheet(12.6, 5.0).shift(UP * .1); g = VGroup(*[label(s, 0, y, 47, PENCIL, "SEMIBOLD") for s, y in (("“a very significant likelihood", 1.35), ("our present method would miss", .35), ("the important safety-relevant", -.65), ("computation”", -1.65))]); [t.move_to([-5.8, t.get_y(), 0], aligned_edge=LEFT) for t in g]; hl = highlight(g[1][11:] if False else g[1]).set_z_index(1); g.set_z_index(3); P.set_z_index(0); tt = big("up to something?", 0, 3.25, 66, GOLD); so = source("Lindsey et al. 2025, Discussion")
        self.go(FadeOut(M), t=.25); self.remove(M); D = Painted(lambda m, c, v: (sea(c, .35), stand_in(m, c, 0, -3.3, 5.7, 10.5, 6, 6, 1., .16), lit_up(c, 0, -3.3, 5.7, 10.5, 6, 1., 5, 34, m.time)), a=1., z=-9); self.go(FadeIn(D), FadeIn(tt), t=.3); self.on("c1", "but", d=-.2); self.go(FadeIn(P), FadeIn(so), t=.35); self.on("c1", "a", 2, d=-.5) if False else self.on("c1", "very", d=-.35)
        self.play(LaggedStart(*[FadeIn(t) for t in g], lag_ratio=.75), run_time=3.0); self.on("c1", "miss", d=-.1); hl.stretch(.01, 0, about_edge=LEFT); self.add(hl); self.play(hl.animate.stretch(100, 0, about_edge=LEFT), run_time=.5); self.until(self.T["d1"] - .1)
        # ---- December 2026
        W = Painted(whole, own=0.); d = plate("December 2026", 0, 3.4, 48, GOLD, GOLD); s2 = source("Lindsey, Priorities update, 3 December 2026"); self.swap([D, P, g, hl, tt, so], [W, d, s2], t=.45); self.on("d1", "proven", d=-.3); r = plate("“has proven difficult”", 0, 0, 84); self.go(FadeIn(r, scale=.9), t=.4); self.on("d1", "find", d=-.2); self.go(FadeOut(r), FadeOut(d), t=.3); self.on("d1", "studies", d=-.3); o = plate("the model's own neurons and heads", 0, 3.42, 48, GOLD, GOLD); self.play(W.to("own", 1.), FadeIn(o), run_time=1.8); self.until(self.T["e1"] - .1)
        # ---- what is left
        L = Painted(steps, k=0., off=0.); H = big("Now we can read its mind", 0, 2.75, 72); self.swap([W, o, s2], [L, H], t=.4); X = Line([-6.5, 2.75, 0], [6.5, 2.75, 0], stroke_color=WRONG, stroke_width=14).set_z_index(30); self.play(Create(X), run_time=.4); self.on("e1", "follow", d=-.2); self.play(L.to("k", 1.), run_time=1.6, rate_func=linear); self.on("e1", "find", d=-.5); f = big("and find out if we're wrong", 0, 2.75, 66, GOLD); self.go(FadeOut(H), FadeOut(X), t=.25); self.play(FadeIn(f), L.to("off", 1.), run_time=.7); self.finish(END)
