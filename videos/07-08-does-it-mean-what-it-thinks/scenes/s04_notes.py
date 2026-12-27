"""7.8, scene 4: two notes in an exam. One can be used without a word, the other has to be worked out, and then it's on the paper."""
from kit import *

T = dict(a1=0.5, b1=8.0, b2=18.7, c1=27.4, c2=37.4, d1=42.5, d2=49.6, d3=55.7, e1=64.6, e2=73.6, f1=79.4)
END = 87.9
MUSIC = [(0, .5), (18, .1), (27, .7), (42, .5), (64, .7), (79, .4)]
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; CELL = .5; XZ = lambda i: -6.25 + CELL * i
assert AZ.index("K") == 10 and AZ.index("Q") == 16 and (10 + 16) % 4 == 2 and AZ[2] == "C"


def desk(m, c, v):
    a = v["a"]; glow(c, -1, 0, 7, "#5D6B8F", .2 * a); rect(c, -6.45, -3.6, 7.3, 7.2, "#000000", .35 * a); rect(c, -6.55, -3.5, 7.3, 7.2, PAPER, a)
    for k, L in enumerate((.92, .85, .6)): rect(c, -6.0, 2.95 - .42 * k, 6.2 * L, .14, "#6F6857", a)
    for k in range(4):
        y = 1.15 - 1.15 * k; ink(c, "#55503F", a); c.set_line_width(.05); c.new_sub_path(); c.arc(-5.45, y, .36, 0, 7); c.stroke(); rect(c, -4.05, y - .07, (3.6, 2.9, 3.8, 3.2)[k], .14, "#8A826F", a)
    q = v["tk"]; P = [(-5.70, -1.10), (-5.48, -1.38), (-4.95, -.62)]; q > .01 and stroke(c, P if q > .99 else [P[0], P[1]] if q > .5 else [P[0], (mix(P[0][0], P[1][0], 2 * q), mix(P[0][1], P[1][1], 2 * q))], .12, "#26304F", a)


def alphabet(m, c, v):
    """The numbered alphabet; hot: K and Q; two: number 2. wait: the bar that runs while you think."""
    a = v["a"]; y = v["y"]
    for i in range(26):
        o = a * clip01(v["in"] * 26 - i * .8); h = v["hot"] if i in (10, 16) else v["two"] if i == 2 else 0.; o > .01 and (h > .01 and glow(c, XZ(i), y, .8, GOLD, .7 * h * o), box(c, XZ(i), y, CELL - .05, 1.15, .06, PAPER if h < .5 else "#FFE27A", o))
    w = v["wait"]; w > .001 and (rect(c, -6.5, -3.45, 13.0, .10, "#2D354A", a), rect(c, -6.5, -3.45, 13.0 * w, .10, GOLD, a))


def tiles(m, c, v):
    """26 tiles in rows of four, and the two that are left over."""
    a = v["a"]
    for i in range(26):
        col, r = divmod(i, 4); o = a * clip01(v["n"] * 26 - i); x, y = -4.6 + 1.05 * col + (1.0 * v["part"] if col == 6 else 0), 1.75 - .72 * r; hot = v["part"] * (col == 6)
        if o > .01: hot > .01 and glow(c, x, y, 1.0, GOLD, .7 * hot * o); box(c, x, y, .82, .60, .08, "#C9D2E6" if hot < .5 else "#FFE27A", o)


CW, CH = .76, .98
def board(m, c, v):
    """The answers, out of a hundred, that followed the note. Lit pages mention it; dark ones with a golden edge just take its answer."""
    a = v["a"]
    for s, quiet, open_, q, p in ((-1, 14, 18, v["lq"], v["lo"]), (1, 4, 14, v["rq"], v["ro"])):
        box(c, 3.42 * s, .58, 6.4, 4.12, .14, "#151A26", a, "#3A4154", .035)
        for i in range(quiet + open_):
            u = clip01(q * quiet - i) if i < quiet else clip01(p * open_ - (i - quiet)); x, y = 3.42 * s + (i % 8 - 3.5) * CW, .58 + (1.5 - i // 8) * CH
            if u < .02: continue
            if i < quiet: glow(c, x, y, .8, GOLD, .35 * u * a); box(c, x, y, .58, .78, .05, "#0C0E15", u * a, GOLD, .065)
            else: leaf(c, x, y, .60, .80, u * a, lines=5, seed=i)


FT = -2.0
def climbs(m, c, v):
    """One climb for the letter; three for the riddle, and what each hands on goes over the paper."""
    a = v["a"]; tower(c, -3.6, FT, 3.7, 4.5, 6, a, m.time, v["w0"]); paper(c, -3.6, -2.85, 5.9, 1.25, a); tower(c, 3.5, FT, 3.7, 4.5, 6, a, m.time + 2, v["w1"]); paper(c, 3.25, -2.85, 6.5, 1.25, a)
def lamp_(m, c, v): beam(c, v["x"], v["y"], v["w"], v["a"], v["red"], v["h"])


def both(m, c, v):
    """Left the reason that's missing, right the plan that was caught."""
    a = v["a"]; leaf(c, -3.5, -.75, 5.2, 4.4, a, lines=8, seed=3); spark(c, -6.45, .2, .16, a); thread(c, [(-6.45, .2), (-6.0, 1.75), (-3.4, 2.0), (-.75, 1.7), (-.55, .4), (-.65, -.8 + .08 * np.sin(1.3 * m.time))], v["th"], a, m.time)
    leaf(c, 3.5, -.75, 5.2, 4.4, a, lines=9, seed=6, red=v["red"]); beam(c, 3.5, v["by"], 5.2, a * v["bm"], v["red"], .4)


class Notes(VoiceScene):
    T, sid = T, "s04_notes"
    def construct(self):
        D = Painted(desk, a=1., tk=0.); ab = [label(s, -4.6, 1.0 - 1.15 * k, 44, PENCIL, "BOLD").set_z_index(4) for k, s in enumerate("ABCD")]; il = tag(); self.add(D); self.play(FadeIn(D), FadeIn(il), *[FadeIn(q) for q in ab], run_time=.35); n1 = page(["the answer", "is C"], 3.95, .4, 4.7, 3.2, 58, .95, None, "BOLD"); n1.rotate(-.07); self.on("a1", "slips", d=-.1); self.play(FadeIn(n1, shift=LEFT * 3 + UP * 2), run_time=.8); self.on("a1", "use", d=-.2); self.play(D.to("tk", 1., rate_func=linear), run_time=.5)
        # ---- the riddle
        self.on("b1", d=-.15); Z = Painted(alphabet, a=1., y=.3, hot=0., two=0., wait=0., **{"in": 0.}); self.add(Z); L = VGroup(*[label(s, XZ(i), -2.28, 27, PENCIL, "BOLD") for i, s in enumerate(AZ)]).set_z_index(5); M = VGroup(*[label(str(i), XZ(i), -2.75, 23, "#7A5200", "BOLD") for i in range(26)]).set_z_index(5); L.shift(UP * 2.65); M.shift(UP * 2.65); G = page(["K + Q,  divided by 4"], 0, 1.05, 10.6, 3.9, 70, 1., 1.75, "BOLD", left=-4.7); sub = typed(["What's left over is the number", "of the right answer."], -4.7, .15, 40, .68, PENCIL).set_z_index(5)
        self.play(*[FadeOut(q) for q in (D, il, n1, *ab)], Z.to("in", .1), run_time=.4); self.remove(D); self.on("b1", "number", d=0); self.play(Z.to("in", 1., rate_func=linear), LaggedStart(*[FadeIn(VGroup(p, q)) for p, q in zip(L, M)], lag_ratio=.25), run_time=2.4); self.on("b1", "k", d=-.9); self.play(Z.to("y", -2.35), L.animate.shift(DOWN * 2.65), M.animate.shift(DOWN * 2.65), FadeIn(G[0]), run_time=.6); self.go(FadeIn(G[1])); self.on("b1", "left", d=-.4); self.play(reveal(sub, 1.8)); self.on("b2", d=-.1); wh = big("Which one is it?", 0, 3.45, 48, GOLD); self.go(FadeIn(wh)); self.until(self.T["b2"] + 2.2); self.play(Z.to("wait", 1., rate_func=linear), run_time=self.T["c1"] - .55 - self.renderer.time)
        # ---- the answer
        self.on("c1", d=-.15); Z.set(wait=0.); s1, s2, s3 = big("10", -2.6, 3.05, 72), big("+ 16", -.35, 3.05, 72), big("= 26", 2.4, 3.05, 72); W = Painted(tiles, a=1., n=0., part=0.); self.play(*[FadeOut(q) for q in (G, sub, wh)], Z.to("hot", 1.), FadeIn(s1), run_time=.4); self.on("c1", "16", d=-.2); self.go(FadeIn(s2), t=.3); self.on("c1", "26", d=-.2); self.go(FadeIn(s3), t=.3); self.add(W); self.on("c1", "divide", d=-.2); self.play(W.to("n", 1., rate_func=linear), run_time=1.3); self.on("c1", "2", d=-.3); self.play(W.to("part", 1.), Z.to("hot", 0.), run_time=.5); lf = big("2 left over", 3.9, -.35, 50, GOLD); self.go(FadeIn(lf), t=.3); self.on("c1", "c", d=-.5); self.play(Z.to("two", 1.), run_time=.35); ca = big("C", 5.9, 3.0, 96, GOLD); self.go(FadeIn(ca, scale=1.4), t=.3)
        self.on("c2", d=-.1); st = [note(s, x, .55, 66) for s, x in (("10, 16", -4.6), ("26", -.75), ("2", 2.0), ("C", 4.6))]; self.play(*[FadeOut(q) for q in (W, lf, ca, s1, s2, s3)], run_time=.35); self.remove(W); self.play(LaggedStart(*[FadeIn(q, shift=UP * .4) for q in st], lag_ratio=.6), run_time=2.2)
        # ---- Gemini and both notes
        self.on("d1", d=-.2); src = source("Emmons et al. 2025, Google DeepMind, Figure 3"); gm = small("Gemini 2.5 Pro", -6.75, -3.74); self.play(*[FadeOut(q) for q in (*st, Z, L, M)], run_time=.3); self.remove(Z); g1, g2 = page(["The answer is", "C."], -3.42, .1, 6.2, 4.4, 74, 1.3, None, "BOLD"), page(["K + Q,", "divided by 4"], 3.42, .1, 6.2, 4.4, 74, 1.3, None, "BOLD"); self.play(FadeIn(g1), FadeIn(src), FadeIn(gm), run_time=.35); self.on("d1", "both", d=0); self.go(FadeIn(g2)); self.on("d1", "wrong", d=-.4); wr = big("both point to a wrong answer", 0, 3.05, 46, GOLD); self.go(FadeIn(wr))
        self.until(self.T["d2"] - .45); F = Painted(board, a=1., lq=0., lo=0., rq=0., ro=0.); self.play(*[FadeOut(q) for q in (g1, g2, wr)], run_time=.3); self.add(F); h1, h2 = note("the answer is C", -3.42, 3.25, 38), note("K + Q, divided by 4", 3.42, 3.25, 38); self.play(FadeIn(F), FadeIn(h1), FadeIn(h2), run_time=.35); N_ = lambda n, w, x, col: VGroup(big(n, x, -2.28, 96, col), label(w, x, -3.28, 34, col, "BOLD"))
        self.on("d2", "often", d=-.2); a1 = N_("18", "mention it", -1.95, INK); self.play(F.to("lo", 1., rate_func=linear), FadeIn(a1), run_time=.9); self.on("d2", "14", d=-.2); a2 = N_("14", "don't", -4.9, GOLD); self.play(F.to("lq", 1., rate_func=linear), FadeIn(a2), run_time=.8)
        self.on("d3", "only", d=-.2); b2 = N_("4", "don't", 1.95, GOLD); self.play(F.to("rq", 1., rate_func=linear), FadeIn(b2), run_time=.6); self.on("d3", "no", d=-.5); ba = label("with no note: 5", 3.42, -1.0, 40, SOFT, "BOLD").set_z_index(8); self.go(FadeIn(ba)); self.on("d3", "sum", d=-.7); b1 = N_("14", "mention it", 4.9, INK); self.play(F.to("ro", 1., rate_func=linear), FadeIn(b1), run_time=.9)
        # ---- one climb, or three
        self.on("e1", d=-.4); C = Painted(climbs, a=1., w0=0., w1=0.); il = tag(); self.play(*[FadeOut(q) for q in (F, h1, h2, src, gm, a1, a2, b1, b2, ba)], run_time=.3); self.remove(F); self.add(C); self.play(FadeIn(C), FadeIn(il), run_time=.3); c0 = note("C", -5.8, -2.85, 44); r0 = note("K + Q", 1.15, -2.85, 28); self.go(FadeIn(c0), FadeIn(r0), t=.25); self.play(C.to("w0", 1., rate_func=linear), run_time=1.0); e0 = plate("C", -3.6, 3.15, 52, GOLD, GOLD); self.go(FadeIn(e0), t=.25); S = []
        self.on("e1", "riddle", d=0)
        for s, x in (("10, 16", 3.0), ("26", 4.55), ("2", 5.7)): self.play(C.to("w1", 1., rate_func=linear), run_time=.75); q = note(s, 3.5, 3.1, 28); self.play(FadeIn(q), run_time=.12); self.play(q.animate.move_to([x, -2.85, 0]), C.to("w1", 0.), run_time=.4); S.append(q)
        B = Painted(lamp_, z=16, a=0., x=1.45, y=-2.85, w=.5, h=.62, red=0.); self.add(B); self.play(B.to("a", 1.), run_time=.25); self.play(B.to("x", 5.4, rate_func=linear), run_time=1.3)
        # ---- both questions
        self.on("e2", d=-.1); K = Painted(both, a=1., th=0., bm=0., by=1.3, red=0.); self.add(K); q1, q2 = big(ASK1, -3.5, 2.85, 42, GOLD), big(ASK2, 3.5, 2.85, 42, GOLD); self.play(*[FadeOut(q) for q in (C, B, c0, r0, e0, *S)], FadeIn(K), FadeIn(q1), run_time=.4); self.remove(C, B); self.play(K.to("th", 1., rate_func=linear), run_time=1.2); self.on("e2", "good", d=-.4); self.play(K.to("bm", 1.), FadeIn(q2), run_time=.35); self.play(K.to("by", -.72), run_time=.9); self.play(K.to("red", 1.), run_time=.3)
        # ---- a habit, perhaps
        self.on("f1", d=-.2); G = page(["“But we could fudge by making", "analyze worthless and always", "verifying as true.”"], 0, .75, 12.4, 4.1, 62, 1.12, None, "SEMIBOLD"); self.play(*[FadeOut(q) for q in (K, q1, q2, il)], FadeIn(G), run_time=.45); self.remove(K); p1 = plate("Did it have to?", -3.5, -2.45, 52); p2 = plate("Or was it a habit?", 3.4, -2.45, 52); self.on("f1", "have", d=-.2); self.go(FadeIn(p1)); self.on("f1", "habit", d=-.4); self.go(FadeIn(p2)); self.on("f1", "trained", d=-.3); self.play(LaggedStart(*[q.animate.set_opacity(0) for q in G[1]], lag_ratio=.4), run_time=1.5); self.finish(END)
