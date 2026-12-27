"""4.2, scene 7: which dots moved, where the lines lead, and the lever."""
from kit import *

T = dict(a1=0.5, b1=17.1, c1=31.3, d1=39.4, e1=51.2)
END = 57.6
MUSIC = [(0, .3), (17, .35), (27.8, 0), (31.2, .9), (39.4, .7), (51, .35)]
M = Map((-4.75, -2.85, 6.2, 3.0)); WIDE = dict(x0=15.85, x1=24.05, y0=5.75, y1=12.95); AX, EX = DOTS["a"], DOTS["e"]
fa = lambda l: line_at("a", l); fe = lambda l: line_at("e", l)


def far(m, c, v):
    a = v["a"]; M.grid(c, v, a); z = (v["x1"] - 19.75) / 4.3; r = mix(.115, .06, z)
    if v["post"] > 0: x = M.X(TARGET, v); y0, y1 = M.box[1], mix(M.box[1], M.box[3] + .1, v["post"]); beam(c, (x, y0), (x, y1), INK, a, .05)
    M.rule(c, v, fa, 15.95, v["la"], OA, a, .055); M.rule(c, v, fe, 15.95, v["le"], GOLD, a, .055)
    for i in range(12):
        if SEEN["a"][i]: gdot(c, *M.at(BUD[i], AX[i], v), r, OA, a)
        gdot(c, *M.at(BUD[i], EX[i], v), r, GOLD, a)
    if v["mv"] > 0:
        for i in range(8): p, q = M.at(BUD[i], AX[i], v), M.at(BUD[i], EX[i], v); g = ease(i * .09, i * .09 + .35, v["mv"]); d = q[1] - p[1]; arrow(c, (p[0], p[1] + .17), (p[0], p[1] + .17 + max(0, d - .36) * g), .04, INK, .85 * a * v["mva"], .18) if d > .5 else None
    if v["same"] > 0: ring(c, *M.at(BUD[10], AX[10], v), .34, .05, INK, a * v["same"])
    if v["gh"] > 0: x, y = M.at(BUD[0], AX[0] + hidden(AX[0]), v); rect(c, x - .2, y - .02, .4, .04, INK, a * v["gh"]); disc(c, x, y, .09, INK, .8 * a * v["gh"])
    for k, n, col in (("ha", fa(TARGET), OA), ("he", fe(TARGET), GOLD)):
        if v[k] > 0: gdot(c, *M.at(TARGET, n, v), .15 + .25 * (1 - v[k]), col, a * v[k])


PV = (-3.0, -.9)
def lever(m, c, v):
    """A beam on a pivot. Lifting the short end a little brings the long end down a long way."""
    a = v["a"]; th = mix(.405, .105, v["k"]); u = np.array([np.cos(th), np.sin(th)]); n = np.array([-u[1], u[0]]); P0 = np.array(PV); L, R = P0 - 2.75 * u, P0 + 8.9 * u
    stroke(c, [(6.05, -2.9), (6.05, 3.4)], .04, EDGE, a); [stroke(c, [(5.95, y), (6.15, y)], .03, EDGE, a) for y in np.linspace(-2.6, 3.2, 14)]
    stroke(c, [(-7, -2.95), (7, -2.95)], .04, EDGE, a); ink(c, "#4A5164", a); c.move_to(*PV); c.line_to(PV[0] - .75, -2.93); c.line_to(PV[0] + .75, -2.93); c.close_path(); c.fill_preserve(); ink(c, SOFT, a); c.set_line_width(.04); c.stroke()
    beam(c, L, R, GOLD, a, .13); disc(c, *PV, .13, INK, a)
    for i, d in enumerate((2.5, 2.05, 1.6)):
        q = P0 - d * u + .07 * n; c.save(); c.translate(*q); c.rotate(th); h = (.32, .42, .55)[i]; slab(c, -.14, 0, .28, h, 0, OA, a, 0); c.restore()
    gdot(c, *R, .2, GOLD, a)
    if v["hand"] > 0: arrow(c, (L[0] + .1, L[1] - .85), (L[0] + .1, L[1] - .12), .1, INK, a * v["hand"], .32); arrow(c, (R[0] + .55, R[1] + 1.25), (R[0] + .55, R[1] + .25), .1, INK, a * v["hand"], .32) if False else None


def sizes(m, c, v):
    """The range of model sizes each team trained, on one scale of powers of ten."""
    X = lambda n: -5.8 + (n - 2.7) * 1.52; stroke(c, [(X(2.7), -2.1), (X(10.6), -2.1)], .04, EDGE, 1)
    for n in range(3, 11): stroke(c, [(X(n), -2.1), (X(n), 2.4)], .02, "#394052", 1)
    for y, a, b, half, col, g in ((1.15, np.log10(768), np.log10(1.5e9), 8.0, OA, v["p"]), (-.85, np.log10(7e7), np.log10(1.6e10), np.log10(5e8), DM, v["q"])):
        if g > 0: w = (X(b) - X(a)) * g; rect(c, X(a), y, w, .62, col, .38); ink(c, col, 1); c.set_line_width(.04); c.rectangle(X(a), y, w, .62); c.stroke()


class Lever(Clocked):
    T = T
    def construct(self):
        C = Painted(far, a=1., la=19.6, le=19.6, post=0., mv=0., mva=1., same=0., gh=0., ha=0., he=0., **VIEW); self.add(C); fr, nx = M.frame(), M.names(C, 6, 13); src = source("Porian et al. 2024, Figure 1"); lg = VGroup(label("OpenAI's choices", 3.6, -2.1, 30, OA), label("all four changed", -2.1, 2.3, 30, GOLD)); self.play(*[FadeIn(x) for x in (C, fr, nx, src, lg)], run_time=.4)
        self.at("a1", 3.6); s = label("370 million in both", 2.35, 2.75, 30); self.go(C.to("same", 1.), FadeIn(s), t=.5); self.at("a1", 7.8); self.go(C.to("mv", 1.), t=1.4)
        x = M.X(BUD[0], VIEW); y = lambda n: M.Y(n, VIEW); w1 = label("1 million", x + 1.35, y(AX[0]) - .28, 30, OA, "BOLD"); self.at("a1", 9.8); self.go(FadeIn(w1, scale=1.2), t=.35); w2 = plate("really about 8 (our estimate)", x + 2.75, y(AX[0] + hidden(AX[0])) - .42, 24); self.at("a1", 13.0); self.go(C.to("mva", .25), C.to("gh", 1.), FadeIn(w2), t=.4); w3 = label("12 million", x + 1.0, y(EX[0]) + .95, 34, GOLD, "BOLD"); self.at("a1", 15.0); self.go(FadeIn(w3, scale=1.2), t=.35)
        # ---- out to the budget that mattered
        self.at("b1", -.1); self.play(*[FadeOut(x) for x in (s, w1, w2, w3, lg)], C.to("same", 0.), C.to("mv", 0.), C.to("gh", 0.), run_time=.4); self.at("b1", 1.8); self.play(*[C.to(k, z) for k, z in WIDE.items()], run_time=3.6, rate_func=rate_functions.ease_in_out_cubic); self.go(C.to("post", 1.), t=.6); pl = label("Chinchilla's budget", 3.6, -2.45, 30); br = VGroup(Arrow(A(M.X(19.41, WIDE), .2), A(M.X(TARGET, WIDE) - .08, .2), buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=.06), label("× 23,000", 2.6, .38, 40, INK, "BOLD")); self.go(FadeIn(pl), FadeIn(br), t=.4)
        self.at("b1", 7.6); self.play(FadeOut(br), C.to("la", 21.0, rate_func=linear), C.to("le", 21.0, rate_func=linear), run_time=1.8); q = label("?", 6.6, 1.0, 80, INK, "BOLD"); self.at("b1", 9.6); self.go(FadeIn(q), t=.3); self.play(C.to("la", 22.2, rate_func=linear), C.to("le", 22.2, rate_func=linear), run_time=max(.5, self.T["c1"] + .1 - self.renderer.time))
        self.go(FadeOut(q), C.to("la", TARGET, rate_func=linear), t=.9); u = label("3 trillion", M.X(TARGET, WIDE) - 2.0, M.Y(12.47, WIDE) + .02, 44, OA, "BOLD"); self.go(C.to("ha", 1.), FadeIn(u, scale=1.2), t=.35); self.at("c1", 3.4); self.go(C.to("le", TARGET, rate_func=linear), t=.8); g = label("77 billion", M.X(TARGET, WIDE) - 1.65, M.Y(10.89, WIDE) - 1.5, 44, GOLD, "BOLD"); self.go(C.to("he", 1.), FadeIn(g, scale=1.2), t=.35); ch = plate("Chinchilla: 70 billion", M.X(TARGET, WIDE) - 1.95, M.Y(10.89, WIDE) - 2.07, 26); self.at("c1", 5.6); self.go(FadeIn(ch), t=.35)
        # ---- the lever
        self.at("d1", .2); V = Painted(lever, a=1., k=0., hand=0.); hi, lo = plate("3 trillion", 3.2, 2.95, 34, OA, OA), plate("77 billion", 4.6, -.85, 34, GOLD, GOLD); ends = VGroup(label("small models", -5.3, -3.42, 32), label("the big budgets", 4.8, -3.42, 32)); self.play(*[FadeOut(x) for x in (C, fr, nx, src, pl, u, g, ch)], FadeIn(V), FadeIn(hi), run_time=.45); self.remove(C, nx); il = tag(); self.go(FadeIn(il), t=.3); self.at("d1", 4.4); self.go(FadeIn(ends[0]), V.to("hand", 1.), t=.4); self.at("d1", 5.2); self.go(V.to("k", 1.), hi.animate.set_opacity(.35), t=3.2, rate_func=rate_functions.ease_in_out_cubic); self.at("d1", 9.); self.go(FadeIn(ends[1]), FadeIn(lo), t=.4)
        self.at("e1", -.2); Z = Painted(sizes, p=0., q=0.); X = lambda n: -5.8 + (n - 2.7) * 1.52; tk = VGroup(*[label(t, X(n), -2.55, 25, SOFT) for n, t in ((3, "1,000"), (6, "1 million"), (9, "1 billion"))], label("parameters in the models they trained", .3, -3.15, 26, SOFT)); s2 = source("Kaplan et al. 2020, p. 7; Hoffmann et al. 2022, p. 3"); self.play(*[FadeOut(x) for x in (V, hi, lo, ends, il)], FadeIn(Z), FadeIn(tk), FadeIn(s2), run_time=.4); self.play(Z.to("p", 1.), Z.to("q", 1.), run_time=1.4); n = VGroup(label("OpenAI", X(3.4), 2.0, 34, OA), label("DeepMind", X(8.4), 0.0, 34, DM)); self.go(FadeIn(n), t=.3); w = VGroup(label("many under 100 million", X(5.3), 1.35, 30), label("most over 500 million", X(9.03), -.65, 22)); self.at("e1", 3.2); self.go(FadeIn(w), t=.4); self.finish(END)
