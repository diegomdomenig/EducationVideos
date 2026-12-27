"""4.1, scene 2: six dots, a ruler laid through them, and a seventh dot that it misses."""
from kit import *

T = dict(a1=0.5, b1=13.0, c1=26.9, c2=35.5, d1=44.6, d2=51.1, e1=56.5)
END = 67.4
MUSIC = [(0, .5), (12, .4), (26, .55), (43, .2), (46, .15), (52, .6), (62, .45)]
X = lambda r: -4.75 + 3.3 * np.log10(r); Y = lambda s: -2.35 + 5.1 * (np.log10(s) - np.log10(2.88)) / (np.log10(4.6) - np.log10(2.88)); R = ruler_fit(0.); SIX = list(range(6))


def paint(m, c, v):
    g = v["grid"]
    for i, r in enumerate((1, 10, 100, 1000)):
        a = np.clip(g * 4 - i, 0, 1); x = X(r)
        if a > 0: stroke(c, [(x, -2.6), (x, -2.6 + 5.6 * a)], .03, EDGE, .75 * a)
    for i, s in enumerate((3, 3.5, 4, 4.5)):
        a = np.clip(v["gridy"] * 4 - i, 0, 1)
        if a > 0: stroke(c, [(-5.3, Y(s)), (-5.3 + 10.9 * a, Y(s))], .022, FAINT, 1)
    k = v["ex"]; y = lambda i: Y(R(REL[i])) + (Y(LOSS[i]) - Y(R(REL[i]))) * k
    if v["rule"] > .01:
        x1 = -5.3 + (X(REL[8]) + .75 + 5.3) * v["rule"]; f = lambda x: Y(R(10 ** ((x + 4.75) / 3.3))); p, q = np.array([-5.3, f(-5.3)]), np.array([x1, f(x1)]); d = (q - p) / np.hypot(*(q - p)); nrm = np.array([d[1], -d[0]]); L = np.hypot(*(q - p))
        c.move_to(*p); c.line_to(*q); c.line_to(*(q + .36 * nrm)); c.line_to(*(p + .36 * nrm)); c.close_path(); ink(c, "#C9CEDA", .16); c.fill()
        for j in range(int(L / .2)): u = p + d * .2 * j; stroke(c, [u, u + nrm * (.2 if j % 5 == 0 else .11)], .02, INK, .7)
        stroke(c, [p, q], .045, INK)
    if k > 1.05:
        for i in SIX: stroke(c, [(X(REL[i]), Y(R(REL[i]))), (X(REL[i]), y(i))], .04, WRONG, .9 * min(1, (k - 1) / 2))
    if v["hole"] > .01:
        s = 1 + .12 * np.sin(4 * m.time); x = X(REL[8])
        for r in (.34, .24): ink(c, GOLD, v["hole"] * .8); c.set_line_width(.035); c.arc(x, 1.9 - 1.0 * (.5 + .5 * np.sin(1.3 * m.time)), r * s, 0, 7); c.stroke()
    for i in SIX:
        a = np.clip(v["dots"] - i, 0, 1)
        if a > 0: gem(c, X(REL[i]), y(i) + 2.2 * (1 - a) ** 2, .15, min(1, a * 2))
    if v["last"] > .01:
        yy = Y(LOSS[8]) + 5. * (1 - v["last"]); x = X(REL[8])
        if v["last"] > .99: stroke(c, [(x, Y(R(REL[8]))), (x, Y(LOSS[8]))], .07, WRONG); disc(c, x, Y(R(REL[8])), .07, INK)
        gem(c, x, yy, .19)


class Ruler(VoiceScene):
    T, sid = T, "s02_ruler"
    def construct(self):
        # ---- four hundred models as four hundred small sheets, all six budgets among them
        rg = np.random.default_rng(4); W = [(rg.uniform(-6.5, 6.5), rg.uniform(-3.2, 3.4), rg.uniform(.05, .22), 10 ** rg.uniform(-.5, .5)) for _ in range(400)]
        def many(m, c, v):
            for k, (x, y, s, q) in enumerate(W):
                a = np.clip(v["n"] * 1.3 - k / 330, 0, 1) * (1 - np.clip(v["go"] * 1.6 - (k % 97) / 160, 0, 1))
                if a > .01: j = .55 + .45 * np.sin(1.5 * m.time + k); w, h = s * q ** .5 * 1.5, s / q ** .5 * 1.5; rect(c, x - w / 2, y - h / 2, w, h, INK, a * j * .8); ink(c, INK, .1 * a); c.rectangle(x - w / 2 - .05, y - h / 2 - .05, w + .1, h + .1); c.fill()
        M = Painted(many, n=0., go=0.); S = Painted(paint, z=-4, grid=0., gridy=0., dots=0., rule=0., ex=1., hole=0., last=0.); self.add(M, S)
        self.play(M.to("n", 1.), run_time=2.4, rate_func=linear); w = plate("DeepMind, 2022: more than 400 models", 0, 0, 38); src = source("Hoffmann et al. 2022, Figure 3, read off the figure"); self.on("a1", "more", d=-.3); self.play(FadeIn(w), FadeIn(src), run_time=.4)
        self.on("a1", "picked"); self.play(M.to("go", 1.), FadeOut(w), S.to("dots", 6.), run_time=1.8); th = plate("the dots: theirs", 2.7, 2.2, 34, GOLD, GOLD); self.on("a1", "dots"); self.play(FadeIn(th), run_time=.35); self.on("a1", "ruler"); mi = plate("the ruler: ours", 2.7, 1.35, 34); self.play(FadeIn(mi), run_time=.35)
        # ---- the axes
        self.until(self.T["b1"] - .2); self.remove(M); xs = VGroup(*[label(s, X(r), -3.02, 26, SOFT) for s, r in (("1×", 1), ("10×", 10), ("100×", 100), ("1,000×", 1000))]); self.play(FadeOut(th), FadeOut(mi), S.to("grid", 1.), LaggedStart(*[FadeIn(x) for x in xs], lag_ratio=.3), run_time=1.6); lx = plate("budget", 5.75, -2.2, 28); self.play(FadeIn(lx), run_time=.3)
        arcs = VGroup(*[VGroup(CurvedArrow(A(X(10 ** k) + .12, 3.05), A(X(10 ** (k + 1)) - .12, 3.05), angle=-.5, color=INK, stroke_width=4, tip_length=.2), label("×10", (X(10 ** k) + X(10 ** (k + 1))) / 2, 3.52, 28)) for k in range(3)]); self.on("b1", "10", d=-.4); self.play(LaggedStart(*[FadeIn(a) for a in arcs], lag_ratio=.4), run_time=1.2)
        ys = VGroup(*[label(s, -5.85, Y(q) - .1, 28, GOLD) for s, q in (("3", 3), ("3.5", 3.5), ("4", 4), ("4.5", 4.5))]); self.on("b1", "upwards"); self.play(FadeOut(arcs), S.to("gridy", 1.), FadeIn(ys), run_time=.9); ly = plate("average surprise, in bits per token", -2.75, 3.42, 28, GOLD, GOLD); self.play(FadeIn(ly), run_time=.4)
        self.on("b1", "token", 1, -.5); tk = VGroup(*[tile(s, x, 2.0, INK, 32) for s, x in (("She", 1.6), ("poured", 3.15), ("water", 4.85))]); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .15) for q in tk], lag_ratio=.3), run_time=1.); self.on("b1", "lower"); lo = Arrow(A(5.75, .9), A(5.75, -1.5), color=INK, stroke_width=8, buff=0, max_tip_length_to_length_ratio=.16); lb = plate("better", 4.75, -.3, 30); self.play(FadeOut(tk), GrowArrow(lo), FadeIn(lb), run_time=.7)
        # ---- from 4.3 to 3.5
        self.until(self.T["c1"] - .1); self.play(FadeOut(lo), FadeOut(lb), run_time=.4); S.set(dots=6.); wv = S.to("dots", 6.); self.play(S.to("dots", 0.), run_time=.4); self.play(S.to("dots", 6.), run_time=3.2, rate_func=linear)
        n1 = plate("4.3", X(1) + .85, Y(LOSS[0]) + .30, 30, GOLD, GOLD); n6 = plate("3.5", X(50) + .15, Y(LOSS[5]) + .62, 30, GOLD, GOLD); self.on("c1", "bit"); self.play(FadeIn(n1), run_time=.3); self.on("c1", "about"); self.play(FadeIn(n6), run_time=.3)
        self.on("c2", "jump"); br = VGroup(CurvedArrow(A(X(50) + .1, -1.6), A(X(500) - .1, -1.6), angle=.45, color=INK, stroke_width=5, tip_length=.22), plate("×10", X(50 * 10 ** .5), -1.42, 32)); self.play(FadeOut(n1), FadeIn(br), S.to("hole", 1.), run_time=.7)
        # ---- the ruler, and the truth
        self.until(self.T["d1"] - .1); rl = plate("our ruler, through the first six", -2.6, -1.72, 28); self.play(FadeOut(n6), S.to("rule", .62), FadeIn(rl), run_time=2.2); self.on("d1", "this"); r3 = plate("ruler: 3.0", X(500) + .98, Y(R(500)) - .55, 30); self.play(S.to("rule", 1.), S.to("hole", 0.), run_time=1.); self.play(FadeIn(r3), run_time=.3)
        self.on("d2", "came"); self.play(S.to("last", 1.), run_time=.75, rate_func=rate_functions.ease_in_quad); self.on("d2", "nearly"); f3 = plate("found: 3.16", X(500) + .75, Y(LOSS[8]) + .72, 34, GOLD, GOLD); self.play(FadeIn(f3), run_time=.35)
        self.on("e1", "look"); ex = tag("distance to the ruler enlarged four times"); self.play(FadeOut(br), FadeOut(rl), S.to("ex", 4.), FadeIn(ex), run_time=1.4)
        self.on("e1", "ends"); u = [label("above", X(REL[0]) + .95, 3.02, 30, INK), label("above", X(REL[5]) + .85, 1.35, 30, INK)]; self.play(*[FadeIn(q) for q in u], run_time=.4); self.on("e1", "below"); u2 = label("below", X(REL[3]) - .3, -.72, 30, INK); self.play(FadeIn(u2), run_time=.4)
        self.on("e1", "curve"); yy = lambda i: Y(R(REL[i])) + (Y(LOSS[i]) - Y(R(REL[i]))) * 4; cv = through([X(REL[i]) for i in (0, 2, 4, 5)], [yy(i) for i in (0, 2, 4, 5)], GOLD, 7); self.play(Create(cv), *[FadeOut(q) for q in u + [u2]], run_time=1.5); self.finish(END)
