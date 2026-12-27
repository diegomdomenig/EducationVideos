"""8.2, scene 7: the neuron for cats and cars again. The wheel's two numbers with a lamp on each; then the car in Olah et al. 2020 and "social security" in Gurnee et al. 2023, both redrawn as illustrations: the brightnesses are invented."""
from kit import *

T = dict(a1=0.4, b1=24.6, c1=40.0)
END = 54.9
MUSIC = [(0, .5), (5, .6), (18, .6), (24, .4), (32, .6), (39, .4), (50, .8), (54.5, .6)]


def layer(m, c, v):
    """A layer of lamps, one for each number, flickering as words go by."""
    k = 0
    for i in range(5):
        for j in range(9): x, y = (j - 4) * 1.62, (2 - i) * 1.58; s = np.sin(2.1 * m.time * (1 + .13 * ((7 * k) % 5)) + 2.4 * k); lamp(c, x, y, .56, .9 * clip(1.6 * s - .7) * v["on"], 1., GOLD if k == 22 else WARM); k += 1
SX, SY = -1.6, 0.
def axes(m, c, v):
    """How far across, how far up, and the lamp on each of the two numbers."""
    R = v["R"]; O = np.array([v["x"], v["y"]]); b = m.river(v) * R
    for z, u, q, L in ((v["ax"], np.array([1., 0]), b[0], np.array([4.75, SY])), (v["up"], np.array([0, 1.]), b[1], np.array([4.75, 2.75]))):
        if z < .01: continue
        first = u[0] > 0; on = clip(q / R); 
        if first: beamline(c, O + u * 1.36 * R, L - [.8, 0], (.15 + .8 * on) * z, .09)
        else: P = O + u * 1.12 * R; beamline(c, P, (L[0] - .8, P[1]), (.15 + .8 * on) * z, .09)
        if on > .01: stroke(c, [O, O + u * q], .15 * R / 2, GOLD, .85 * z); dashed(c, O + b, O + u * q, .035, WARM, .9 * z)
        lamp(c, L[0], L[1] if first else (O + u * 1.12 * R)[1], .80 if first else .66, on, z)
def cards(m, c, v):
    """2.8's neuron: cat faces, car fronts, cat legs, one lamp."""
    k = v["k"]
    for i, (n, y) in enumerate((("cat", 2.45), ("car", 0), ("legs", -2.45))): z = clip(k * 3 - i); photo(c, n, -4.1, y, 2.05, z, z, 0., 1.5); beamline(c, (-2.35, y), (2.35, .5 * y * .5), .85 * z, .10)
    lamp(c, 3.8, 0, 1.45, clip(k), 1.)
SIX = np.linspace(2.95, -2.45, 4); PART = [.50, .36, .55, .42]; FULL = [.95, 1., .9, 1.]
def spread(m, c, v):
    """car, dog: which photo is there. mid: the light has reached the first layer, six: the next one, tags: the dog photos beside its lamps."""
    for i, y in enumerate(SIX):
        for p, on in (((-.9, 1.55), v["car"] * PART[i]), ((-.9, -1.55), v["dog"] * FULL[i])): stroke(c, [p, (2.2, y)], .03, "#2F384E", v["next"]); beamline(c, p, mix(np.array(p), (2.2, y), clip(v["six"])), on * v["next"] * clip(4 * v["six"]), .075)
    for y, on in ((1.55, v["car"]), (-1.55, v["dog"])): stroke(c, [(-3.7, 0), (-1.5, y)], .03, "#2F384E", 1. if y > 0 else v["next"]); beamline(c, (-3.7, 0), mix(np.array([-3.7, 0.]), (-1.5, y), clip(v["mid"])), .9 * on * clip(4 * v["mid"]), .11); lamp(c, -1.2, y, .85 if y > 0 else .62, on * clip(v["mid"] * 3 - 2), 1. if y > 0 else v["next"])
    for i, y in enumerate(SIX): lamp(c, 2.75, y, .72, clip(v["six"] * 3 - 2) * (v["car"] * PART[i] + v["dog"] * FULL[i]), v["next"]); photo(c, "dog", 5.2, y, 1.58, v["tags"], 0., 0., 1.45)
    photo(c, "car", -5.2, 0, 2.3, v["car"], 1.); photo(c, "dog", -5.2, 0, 2.3, v["dog"], 0.)
PHRASES = ["social security", "birthday cake", "front door", "heavy rain", "tennis court", "orange juice", "train station"]; VAL = np.array([[.86, .82, .90], [.78, .06, .10], [.12, .80, .05], [.64, .10, .16], [.08, .12, .84], [.05, .70, .12], [.88, .05, .14]]); ROW = np.linspace(2.2, -2.95, 7); LX, LU = -2.15, 3.05
def phrases(m, c, v):
    """k: how many of the three lamps have been added up so far."""
    for i, y in enumerate(ROW):
        x = LX; rect(c, LX - .06, y - .33, .05, .66, "#59617A")
        for j in range(3):
            w = VAL[i, j] * LU * clip(v["k"] - j); lying(c, x + w / 2 if False else x, y, w, .56, (GOLD if i == 0 else mix(rgb("#D5DAE6"), rgb("#7E889F"), j / 2)), 1.)
            if j and w > .03: rect(c, x - .02, y - .28, .04, .56, BG)
            x += w
        if i == 0 and v["win"] > .01: glow(c, x, y, 1.9, GOLD, .8 * v["win"])
    for j in range(3): z = clip(v["k"] - j); lamp(c, -.65 + LU * j, 3.35, .40, z, max(.35, z))


class Back(VoiceScene):
    T, sid = T, "s07_back"
    def construct(self):
        A = Painted(layer, on=0.); self.go(FadeIn(A), t=.35); self.play(A.to("on", 1.), run_time=.9); self.on("a1", "take", d=-.1); W = Wheel(x=SX, y=SY, R=2.35, ring=1., over=axes, ax=0., up=0., b=1., bx=0., by=.0); N = [W.called(i, 40) for i in range(5)]; self.swap([A], [W, *N], t=.45); self.on("a1", "lamp", 1, d=-.2); self.play(W.to("ax", 1.), run_time=.5); self.on("a1", "across", d=-.3); p = plate("across", 4.75, -1.45, 46, GOLD, GOLD); self.play(FadeIn(p), W.to("bx", .45), W.to("by", .25), run_time=.6)
        self.on("a1", "ferret", d=-.4); self.play(W.to("bx", float(SPOKES[1][0])), W.to("by", float(SPOKES[1][1])), W.to("lit1", 1.), run_time=.5); f = big("0.95", 4.75, 1.45, 64, GOLD); self.go(FadeIn(f), t=.2); self.on("a1", "satin", d=-.4); self.go(FadeOut(f), t=.15); self.play(W.to("bx", float(SPOKES[2][0])), W.to("by", float(SPOKES[2][1])), W.to("lit1", 0.), W.to("lit2", 1.), run_time=.5); f = big("0.59", 4.75, 1.45, 64, GOLD); self.go(FadeIn(f), t=.2)
        self.on("a1", "five", d=-.1); self.play(FadeOut(f), W.to("lit2", 0.), W.to("b", .001), W.to("bx", .001), W.to("by", .001), run_time=.3)
        for i in range(5): self.play(W.to(f"lit{i}", 1.), run_time=.1)
        self.on("a1", "two", d=-.2); q = plate("up", 6.15, 2.62, 46, GOLD, GOLD); W.set(b=1.); self.play(W.to("up", 1.), FadeIn(q), *[W.to(f"lit{i}", 0.) for i in range(5)], run_time=.4)
        for i in (0, 4, 2, 1): self.play(W.to("bx", float(SPOKES[i][0])), W.to("by", float(SPOKES[i][1])), *[W.to(f"lit{j}", 1. if j == i else 0.) for j in range(5)], run_time=.55)
        self.on("a1", "neuron", 1, d=-.3) if [clean(w) for w, _ in HEARD[self.sid]["a1"]].count("neuron") > 1 else self.on("a1", "cats", d=-.7)
        C = Painted(cards, k=0.); self.swap([W, *N, p, q], [C], t=.4); self.play(C.to("k", 1.), run_time=.8); self.on("a1", "doesnt", d=-.2); g = plate("a good guess, not a proof", 3.3, -3.0, 38, INK, GOLD); self.go(FadeIn(g)); self.until(self.T["b1"] - .15)
        # ---- the car that is spread over dogs
        B = Painted(spread, car=1., dog=0., mid=0., six=0., next=0., tags=0.); so, tg = source("Olah et al. 2020"), tag(); self.swap([C, g], [B, so, tg], t=.45); self.on("b1", "seems", d=-.4); self.play(B.to("mid", 1.), run_time=.9); self.on("b1", "clean", d=-.3); n1 = plate("cars, and only cars", -1.2, 3.1, 44, GOLD, GOLD); self.go(FadeIn(n1)); self.on("b1", "next", d=-.2); self.play(B.to("next", 1.), run_time=.4); self.on("b1", "spread", d=-.2); self.play(B.to("six", 1., rate_func=linear), run_time=1.0); self.on("b1", "busy", d=-.2); self.play(B.to("tags", 1.), run_time=.6); self.on("b1", "their", d=-.1); self.go(FadeOut(n1), t=.2)
        for a, b in (("dog", "car"), ("car", "dog"), ("dog", "car")): self.play(B.to(b, 0.), run_time=.2); B.set(mid=0., six=0.); self.play(B.to(a, 1.), run_time=.2); self.play(B.to("mid", 1., rate_func=linear), run_time=.35); self.play(B.to("six", 1., rate_func=linear), run_time=.55)
        self.until(self.T["c1"] - .15)
        # ---- three neurons and a phrase
        P = Painted(phrases, k=0., win=0.); so2 = source("Gurnee et al. 2023"); L = VGroup(*[label(s, 0, y - .14, 40, GOLD if i == 0 else INK, "BOLD") for i, (s, y) in enumerate(zip(PHRASES, ROW))]); [q.shift(RIGHT * (-2.45 - q.get_right()[0])) for q in L]; self.swap([B, so], [P, so2], t=.45); self.play(LaggedStart(*[FadeIn(q) for q in L], lag_ratio=.1), P.to("k", 1.), run_time=1.3); self.on("c1", "light", d=-.2); self.play(P.to("win", .8), run_time=.4); self.on("c1", "but", d=0.); self.play(P.to("win", 0.), run_time=.4); self.on("c1", "all", d=-.2); R = [RoundedRectangle(width=4.6, height=.72, corner_radius=.12, stroke_color=INK, stroke_width=4).move_to([-4.42, ROW[i], 0]).set_z_index(3) for i in (1, 3, 6)]
        for q in R: self.play(Create(q), run_time=.3)
        self.on("c1", "add", d=-.2); self.play(*[FadeOut(q) for q in R], run_time=.2); self.play(P.to("k", 3., rate_func=linear), run_time=1.0); self.on("c1", "stands", d=-.4); self.play(P.to("win", 1.), run_time=.5); self.play(P.to("win", .5), run_time=.6); self.play(P.to("win", 1.), run_time=.6); self.finish(END)
