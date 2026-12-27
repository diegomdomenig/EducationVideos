"""8.1, scene 2: the rule of Othello, a square that turns without being named, and the river in which a board would have to be."""
from kit import *

T = dict(a1=0.4, b1=11.8, c1=22.6, d1=35.1)
END = 39.6
MUSIC = [(0, .5), (12, .5), (22, .6), (34, .7)]
CX = [-5.4, -2.7, 0, 2.7, 5.4]


def rows(c):
    for y in (-2.78, 3.48):
        for x in CX: box(c, x, y, 2.62, 2.9, .06, "#1F3A3E", .42, "#0B1418", .05)
def row(m, c, v):
    """Five squares of a board, very large."""
    rows(c)
    for i, x in enumerate(CX): box(c, x, .35, 2.62, 2.9, .06, "#1F3A3E", 1., "#0B1418", .05)
    coin(c, CX[0], .35, 1.05, 0)
    for i in (1, 2, 3): coin(c, CX[i], .35, 1.05, 1, turn=clip(v["f"] - .55 * (3 - i)), shine=v["hold"])
    if v["in"] > 0: coin(c, CX[4], .35 + 3.5 * (1 - v["in"]), 1.05, 0, clip(v["in"] * 2))
def dud(m, c, v):
    rows(c)
    for i, x in enumerate(CX): box(c, x, .35, 2.62, 2.9, .06, "#1F3A3E", 1., "#0B1418", .05)
    coin(c, CX[1], .35, 1.05, 0); coin(c, CX[3], .35 + 3.5 * (1 - v["in"]), 1.05, 0, clip(v["in"] * 2) * (1 - v["out"]))
    if v["x"] > .01: cross(c, CX[3], .35, .85 * v["x"], 1., .20)
def table(m, c, v):
    board(c, BX, BY, BS, v["g"], 1., t=m.time, rim=dict(E4=v["rim"]))
    if v["fl"] > .01: p, q = spot(BX, BY, BS, "C2"), spot(BX, BY, BS, "F5"); e = mix(p, q, min(1, v["fl"])); k = clip(2 - v["fl"]); stroke(c, [p, e], .34, GOLD, .16 * k); stroke(c, [p, e], .11, GOLD, .95 * k); glow(c, *e, .8, GOLD, .8 * k)
RN = np.random.default_rng(4); NX, NY = 11, 8; VALS = RN.normal(0, .8, (NX, NY + 1)); OFF = RN.uniform(0, 1, NX)
S = {}
def flood(m, c, v):
    k = v["draw"]; water(m, c, 0, 14.6 * (1 - k) + .001, 1 - k ** 3, bright=.62, seed=2)
    for i in range(NX):
        for j in range(NY + 1):
            x = -6.5 + 1.3 * i; y = ((j + OFF[i] + m.time * (.16 + .1 * OFF[i])) % (NY + 1)) * 1.05 - 4.6; X, Y = mix((x, y), (0, .2), k ** 1.5); stamp(c, S["nums"][(i * 9 + j) % len(S["nums"])], X, Y, (.55 + .4 * OFF[(i + j) % NX]) * (1 - .8 * k), 1 - .75 * k)
    if k > .3: q = sm(.3, 1, k); glow(c, 0, .2, 4.2 * q, FOAM, .55 * q); glow(c, 0, .2, 1.4, "#FFFFFF", q); disc(c, 0, .2, .20 * q, "#FFFFFF")


class Where(VoiceScene):
    T, sid = T, "s02_where"
    def construct(self):
        P = Painted(row, **{"in": 0., "f": 0., "hold": 0.}); self.go(FadeIn(P), t=.35); self.on("a1", "put", d=-.1); self.play(P.to("in", 1.), run_time=.6); self.on("a1", "caught", d=-.3); br = VGroup(Line([-3.9, -1.55, 0], [3.9, -1.55, 0], color=GOLD, stroke_width=6), *[Line([x, -1.55, 0], [x, -1.25, 0], color=GOLD, stroke_width=6) for x in (-3.9, 3.9)]); ca = big("caught", 0, -2.35, 76, GOLD); self.play(FadeIn(br), FadeIn(ca), run_time=.5)
        self.on("a1", "turns", d=-.2); self.play(P.to("f", 2.1, rate_func=linear), run_time=1.6); self.on("a1", "if", d=-.1); D = Painted(dud, **{"in": 0., "out": 0., "x": 0.}); self.swap([P, br, ca], [D], t=.35); self.play(D.to("in", 1.), run_time=.5); no = big("catches nothing", 0, -2.35, 76, WRONG); self.play(D.to("x", 1.), FadeIn(no), run_time=.4); self.on("a1", "go", d=-.3); self.play(D.to("out", 1.), run_time=.5); self.until(self.T["b1"] - .15)
        # ---- E4
        B = Painted(table, g=0., rim=0., fl=0.); co = coords(BX, BY, BS, size=28); G = moves(); self.swap([D, no], [B, co, G], t=.45); self.on("b1", "e4", d=-.2); self.play(B.to("rim", 1.), run_time=.35)
        for k in range(7): self.play(B.to("g", k + 1., rate_func=linear), *lit(G[k]), *(lit(G[k - 1], INK) if k else []), run_time=max(.22, (self.t("b1", "white", d=-.5) - self.renderer.time) / (7 - k)))
        self.on("b1", "c2", d=-.35); self.play(B.to("g", 8., rate_func=linear), B.to("fl", 1.), *lit(G[7]), *lit(G[6], INK), run_time=1.1); self.play(B.to("fl", 2.), run_time=.6); self.on("b1", "no", d=-.2); p = spot(BX, BY, BS, "E4"); no = VGroup(Line([p[0] + .3, p[1] + .3, 0], [4.3, 2.2, 0], color=GOLD, stroke_width=6).set_z_index(18), plate("never listed", 4.25, 2.55, 40, GOLD, GOLD)); self.go(FadeIn(no)); self.until(self.T["c1"] - .15)
        # ---- the river
        S["nums"] = [sprite(f"{x:.1f}".replace("-", "−"), 36, INK) for x in VALS.ravel()]; F = Painted(flood, draw=0.); self.swap([B, co, G, no], [F], t=.45); self.on("c1", "residual", d=-.2); a = plate("the river: residual stream", 0, 2.6, 58, FOAM, BLUE); self.go(FadeIn(a)); self.on("c1", "512", d=-.2); b = plate("512 numbers over every move", 0, -2.6, 58); self.go(FadeIn(b)); self.on("c1", "board", 1, d=-.2)
        w = plate("a board?", 0, 0, 110, GOLD, GOLD); self.go(FadeIn(w, scale=.8)); self.until(self.T["d1"] - .3); self.go(FadeOut(a), FadeOut(b), FadeOut(w), t=.3); self.play(F.to("draw", 1.), run_time=1.5); e = big("a place", 0, -1.5, 84); self.go(FadeIn(e)); self.finish(END)
