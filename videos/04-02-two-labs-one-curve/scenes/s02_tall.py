"""4.2, scene 2: tall or wide. The sheet is turned, two rules, the giants, Chinchilla."""
from kit import *

T = dict(a1=0.5, b1=11.0, c1=23.3, d1=38.1, e1=52.4, f1=66.7)
END = 72.2
MUSIC = [(0, .35), (11, .45), (23, .35), (38, .5), (52, .55), (63, .8), (66.7, .3)]
R1, R2 = 10 ** .73, 10 ** .27; RT = 10 ** .5


def turn(m, c, v):
    """4.1's sheet, parameters across and tokens down, swings up on its corner until the parameters are the height."""
    c.save(); c.translate(0, -.1); c.rotate(np.pi / 2 * v["r"]); slab(c, -2.75, -.95, 5.5, 1.9, m.time, DM, v["a"], 1 - ease(0, .2, v["r"])); c.restore()


def ten(m, c, v):
    a = v["a"]; g, h = v["g"], v["h"]; b = .92; y = -2.6
    for x, k, w, col, q in ((-3.6, R1, R2, OA, g), (3.0, RT, RT, DM, h)):
        hh, ww = b * mix(1, k, q), b * mix(1, w, q); slab(c, x - ww / 2, y, ww, hh, m.time, col, a); stroke(c, [(x - ww / 2, y + b), (x - ww / 2 + b, y + b), (x - ww / 2 + b, y)], .035, INK, a * ease(.1, .5, q), [.1, .1])


CELL = 2.62; CX, CY = -5.3, -2.85
def rules(m, c, v):
    a = v["a"]; at = lambda l, n: (CX + CELL * l, CY + CELL * .82 * n)
    for i in range(5): stroke(c, [at(i, 0), at(i, 2.4)], .02, "#394052", a); stroke(c, [at(0, min(i, 2.4)), at(4.3, min(i, 2.4))], .02, "#394052", a if i < 3 else 0)
    stroke(c, [at(0, 2.4), at(0, 0), at(4.3, 0)], .035, EDGE, a); fl = 1 - .6 * v["doubt"] * (np.sin(9 * m.time) > .2)
    for s, col, f in ((.73, OA, v["l"] * 1.), (.5, DM, v["r"])):
        if f > 0: L = f * (3.15 if s > .6 else 4.3); beam(c, at(0, .05), at(L, .05 + s * L), col, a * (fl if s > .6 else 1), .06)
    for q, s, col, l in ((v["s1"], .73, OA, 1), (v["s2"], .5, DM, 2)):
        if q > 0:
            p = at(l, .05 + s * l); e = at(l + ease(0, .4, q), .05 + s * l); stroke(c, [p, e], .05, INK, a, [.1, .1])
            if q > .4: r = ease(.4, 1, q); x = at(l + 1, 0)[0]; arrow(c, e, (x, p[1] + CELL * .82 * s * r), .075, col, a, .24); stroke(c, [(x, p[1] + CELL * .82 * s), (x, p[1] + CELL * .82)], .04, SOFT, a * ease(.9, 1, q) * (s > .6), [.07, .09])
    if v["doubt"] > 0: x, y = at(0, .05); ring(c, x, y, .28 + .06 * np.sin(5 * m.time), .05, GOLD, a * v["doubt"]); gdot(c, x, y, .1, GOLD, a * v["doubt"])


UH = 5.0 / 530; UW = 1.35 / 300
GIANTS = [("GPT-3", "2020", 175, 300, -.9), ("Jurassic-1", "2021", 178, 300, 1.15), ("Gopher", "2021", 280, 300, 3.2), ("MT-NLG", "2022", 530, 270, 5.35)]
def sky(m, c, v):
    a = v["a"]; stroke(c, [(-2, -2.75), (6.7, -2.75)], .03, EDGE, a)
    for i, (_, _, p, t, x) in enumerate(GIANTS):
        g = ease(i, i + 1, v["n"]); slab(c, x - t * UW / 2, -2.75, t * UW, p * UH * g, m.time + i, OA if i < 1 else DM if i == 2 else SOFT, a * min(1, g * 5))


def pour(m, c, v):
    """Gopher's tower turns into Chinchilla's low slab. Heights and widths to one scale."""
    p = v["p"]; a = v["a"]; h = mix(280, 70, p) * .0165; w = (1 - p) * 300 * .0052 + p * 1400 * .0052; w = mix(w, 280 * 300 * .0052 / mix(280, 70, p), (1 - p)); x = mix(-2.2, -5.9, p); slab(c, x, -2.5, w, h, m.time, DM, a)
    if p > .02: ink(c, INK, .5 * a * (1 - v["wall"])); c.set_line_width(.035); c.set_dash([.1, .1]); c.rectangle(-2.2, -2.5, 300 * .0052, 280 * .0165); c.stroke(); c.set_dash([])


ORD = np.random.default_rng(2).permutation(57); KIND = np.array([0] * 51 + [1] * 2 + [2] * 4)[np.random.default_rng(6).permutation(57)]
def tests(m, c, v):
    for j in range(57):
        g = ease(0, .12, v["n"] - .88 * ORD[j] / 57); x, y = .55 + .585 * (j % 10) - .1, 2.75 - .585 * (j // 10); rect(c, x, y, .5, .5, NODE, v["a"]); col = (GOLD, SLATE, WRONG)[KIND[j]]
        if g > 0: rect(c, x + .25 * (1 - g), y + .25 * (1 - g), .5 * g, .5 * g, col, v["a"] * g)


class Tall(Clocked):
    T = T
    def construct(self):
        S = Painted(turn, a=0., r=0.); self.add(S); p, q = label("parameters", 0, 1.15, 34), label("tokens", -3.75, -.22, 34); self.play(S.to("a", 1.), FadeIn(p), run_time=.4); self.at("a1", 3.); self.go(FadeIn(q), t=.4)
        self.at("a1", 4.2); self.go(FadeOut(p), FadeOut(q), t=.25); self.go(S.to("r", 1.), t=1.4, rate_func=rate_functions.ease_in_out_cubic); p2, q2 = label("the model", 2.7, -.1, 36, INK, "BOLD"), label("the text", 0, -3.4, 36); br = VGroup(Arrow(A(1.25, -2.8), A(1.25, 2.6), buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=.05)); self.at("a1", 6.1); self.go(FadeIn(p2), FadeIn(br), t=.4); self.go(FadeIn(q2), t=.4); ar = label("area = the bill", -3.4, -.1, 36, SOFT); self.at("a1", 8.8); self.go(FadeIn(ar), t=.4)
        # ---- ten times the budget
        self.at("b1", -.2); K = Painted(ten, a=0., g=0., h=0.); self.play(*[FadeOut(x) for x in (S, p2, q2, br, ar)], run_time=.35); self.remove(S); self.add(K); hd = label("budget × 10", 0, 3.15, 44, INK, "BOLD"); n = VGroup(label("OpenAI", -3.6, -3.35, 34, OA), label("DeepMind", 3.0, -3.35, 34, DM)); self.play(K.to("a", 1.), FadeIn(n), run_time=.4); self.at("b1", 1.4); self.go(FadeIn(hd, scale=1.2), t=.35)
        self.at("b1", 3.4); self.go(K.to("g", 1.), t=2.); g = VGroup(label("× 5.4", -1.8, -.2, 42, INK, "BOLD"), label("× 1.9", -5.55, -2.4, 42, INK, "BOLD")); self.go(FadeIn(g[0]), t=.3); self.at("b1", 6.6); self.go(FadeIn(g[1]), t=.3)
        self.at("b1", 8.5); self.go(K.to("h", 1.), t=1.6); h = VGroup(label("× 3.2", 5.35, -1.2, 42, INK, "BOLD"), label("× 3.2", 3.0, .6, 42, INK, "BOLD")); self.go(FadeIn(h), t=.4)
        # ---- two lines
        self.at("c1", -.25); L = Painted(rules, a=1., l=0., r=0., s1=0., s2=0., doubt=0.); fr = VGroup(label("budget: every gridline is ten times more", .3, -3.32, 24, SOFT), typed(["best model size"], -5.3, 2.62, 24, color=SOFT)[0]); self.play(*[FadeOut(x) for x in (K, hd, n, g, h)], FadeIn(L), FadeIn(fr), run_time=.45); self.remove(K)
        self.at("c1", 2.6); self.go(L.to("l", 1.), L.to("r", 1.), t=1.6); nm = VGroup(label("OpenAI", 1.6, 2.45, 34, OA), label("DeepMind", 5.5, .6, 34, DM)); self.go(FadeIn(nm), t=.3); self.at("c1", 5.0); self.go(L.to("s1", 1.), t=3.2); s1 = label("0.73", -.95, .3, 40, OA, "BOLD"); self.go(FadeIn(s1), t=.3)
        self.at("c1", 9.2); tx = label("the rest: text", -1.3, 1.25, 28, SOFT); self.go(FadeIn(tx), t=.3); self.at("c1", 11.0); self.go(L.to("s2", 1.), FadeOut(tx), t=1.6); s2 = label("0.50", 3.4, -.15, 40, DM, "BOLD"); self.go(FadeIn(s2), t=.3)
        # ---- the giants
        self.at("d1", -.25); Q = VGroup(typed(["“Big models may be", "more important", "than big data.”"], -6.5, 2.7, 44, .72, INK, "SEMIBOLD"), typed(["Kaplan et al. 2020, p. 19"], -6.5, .62, 24, color=OA)); G = Painted(sky, a=1., n=0.); self.play(*[FadeOut(x) for x in (L, fr, nm, s1, s2)], FadeIn(Q), FadeIn(G), run_time=.45); self.go(G.to("n", 1.), t=1.4); cap = []; src = source("Hoffmann et al. 2022, Table 1")
        for i, (nme, yr, p_, t_, x) in enumerate(GIANTS):
            self.at("d1", (3.0, 5.2, 6.6, 8.4)[i])
            if i: self.go(G.to("n", i + 1.), t=.8)
            lab = VGroup(label(nme, x, -3.12, 26), label(f"{p_}B", x, -2.75 + p_ * UH + .16, 32, INK, "BOLD")); cap.append(lab); self.go(FadeIn(lab), *([FadeIn(src)] if i == 0 else []), t=.3)
        w3 = VGroup(Arrow(A(-3.05, -2.2), A(-1.75, -2.2), buff=0, color=SOFT, stroke_width=5, max_tip_length_to_length_ratio=.12), typed(["all this wide:", "about 300 billion", "tokens"], -6.5, -1.72, 28, .45, SOFT)); self.at("d1", 11.3); self.go(FadeIn(w3), t=.4)
        # ---- Chinchilla
        self.at("e1", -.2); C = Painted(pour, a=1., p=0., wall=0.); self.play(*[FadeOut(x) for x in (G, Q, w3, src, *cap)], FadeIn(C), run_time=.4); g1 = VGroup(label("Gopher", .95, 1.2, 36), label("280 billion", .95, .65, 32, SOFT)); self.at("e1", 2.2); self.go(FadeIn(g1), t=.35)
        self.at("e1", 5.6); self.go(C.to("p", 1.), t=2.6, rate_func=rate_functions.ease_in_out_cubic); g2 = VGroup(label("70 billion", 2.75, -1.98, 32, INK, "BOLD"), label("1.4 trillion tokens", -2.2, -3.1, 32, INK, "BOLD")); self.go(FadeIn(g2), t=.35); ch = label("Chinchilla", 2.95, -1.36, 40, GOLD, "BOLD"); self.at("e1", 10.1); self.go(FadeIn(ch, scale=1.2), t=.35)
        X = Painted(tests, a=0., n=0., z=-3); self.add(X); self.at("e1", 11.2); self.go(X.to("a", 1.), C.to("wall", 1.), FadeOut(g1), t=.3); self.go(X.to("n", 1.), t=1.6); ky = VGroup(label("57 exam subjects:", -2.35, 2.6, 28, SOFT), label("51 better", -2.35, 2.05, 34, GOLD, "BOLD"), label("2 the same", -2.35, 1.55, 28, SOFT), label("4 worse", -2.35, 1.1, 28, WRONG)); s6 = source("Hoffmann et al. 2022, Figure 6"); self.go(FadeIn(ky), FadeIn(s6), t=.4)
        self.at("f1", -.2); L.set(s1=0., s2=0.); L2 = Painted(rules, a=1., l=1., r=1., s1=0., s2=0., doubt=0.); self.play(*[FadeOut(x) for x in (C, X, ky, s6, g2, ch)], FadeIn(L2), FadeIn(fr), FadeIn(nm), run_time=.45); self.at("f1", 3.0); self.go(L2.to("doubt", 1.), t=.5); qm = label("?", -4.45, -2.1, 60, GOLD, "BOLD"); self.go(FadeIn(qm), t=.3); self.finish(END)
