"""7.9, scene 3: three small questions take the place of the calculator, and what a list has to have to be worth it."""
from kit import *

T = dict(a1=0.4, a2=4.1, a3=12.9, b1=17.0, c1=24.4, c2=33.5, d1=45.1, d2=53.9)
END = 66.8
MUSIC = [(0, .4), (18, .5), (26, .8), (34, .4), (46, .3), (60, .6), (76, .4)]


def boxes(m, c, v):
    """The tick boxes on the sheet: y for you, n for your neighbour."""
    a = v["a"]
    if a < .01: return
    for k in range(3):
        y = 1.30 - 2.05 * k; v["hot"] > k + .01 and v["hot"] < k + 1.01 and glow(c, .32, y, 1.4, GOLD, .7 * a); tickbox(c, .32, y, .84, clip01(v["y"] - k), a * v[f"b{k}"]); tickbox(c, 1.27, y, .84, clip01(v["n"] - k), a * v["two"], color=INK)


def line_up(m, c, v):
    """Answer, checker, score. In the lower row the checker is a model with a list. down: from the middle to the lower half."""
    a, d = v["a"], v["down"]
    if a < .01: return
    y, s = -.1 - 1.75 * d, 1.45 - .45 * d; t = m.time; q = a; page(c, -5.4, y, 1.9 * s, 2.35 * s, 6, q, 2, .4); arrow(c, (-5.4 + 1.15 * s, y), (-2.55 - .55 * (s - 1) * 2, y), .12, SOFT, q); box(c, .15, y, 4.8 + 1.4 * (s - 1), 3.1 * s, .2, "#1B2130", q, GOLD, .06)
    tower(c, -1.25, y, 1.55 * s, t, q, warm=v["on"]); page(c, 1.42, y, 1.6 * s, 2.45 * s, 0, q); [(tickbox(c, .98 + .02 / s, y + (.75 - .75 * k) * s, .46 * s, clip01(v["n"] - k), q), stroke(c, [(1.5 + .1 * s, y + (.75 - .75 * k) * s), (1.45 + .68 * s, y + (.75 - .75 * k) * s)], .10, "#8F897A", q)) for k in range(3)]
    arrow(c, (2.75 + .4 * (s - 1), y), (3.75, y), .12, SOFT, q); v["score"] > .01 and glow(c, 5.3, y, 2.0, GOLD, .35 * v["score"] * q)
    if (u := v["top"] * a) > .01: y = 1.95; page(c, -5.4, y, 1.9, 2.35, 3, u, 5); arrow(c, (-4.25, y), (-2.55, y), .12, SOFT, u); calculator(c, .15, y, 3.0, 1. - v["gone"], u * (1 - .72 * v["gone"])); arrow(c, (2.75, y), (3.75, y), .12, SOFT, u); disc(c, 5.3, y, .62, GOLD, u); tick(c, 5.3, y, .30, u, .13, "#3A2F12")


NC, NR = 250, 160; _g = np.random.default_rng(4); TONE = _g.integers(0, 3, (NR, NC)); KIND = np.arange(NC)[None] + _g.normal(0, 4, (NR, NC)) < NC / 2
def wall(m, c, v):
    """40,000 lists, 250 by 160, seen from ever farther away. n: how many fit across the frame."""
    a = v["a"]
    if a < .01: return
    n = v["n"]; w = 14.22 / n; h = w * 8 / 160 * 250 / 14.22; j0, j1 = max(0, int(NC / 2 - n / 2 - 1)), min(NC, int(NC / 2 + n / 2 + 2)); rows = 8 / h; i0, i1 = max(0, int(NR / 2 - rows / 2 - 1)), min(NR, int(NR / 2 + rows / 2 + 2)); cols = (("#E9DFC4", "#D8CDB0", "#C9BC9A"), ("#C5D6DA", "#B0C5CB", "#9DB4BC"))
    for kind in (0, 1):
        for tone in range(3):
            ink(c, cols[kind][tone], a)
            for i in range(i0, i1):
                for j in range(j0, j1):
                    if TONE[i, j] == tone and KIND[i, j] == (kind == 0): c.rectangle((j - NC / 2 + .16) * w, (i - NR / 2 + .08) * h, .68 * w, .84 * h)
            c.fill()
    if n < 60:
        o = a * sm(58, 30, n)
        for i in range(i0, i1):
            for j in range(j0, j1):
                q = 3 + (7 * i + 5 * j) % 6; x, y = (j - NC / 2 + .24) * w, (i - NR / 2 + .80) * h
                for k in range(q): yy = y - k * .085 * h * (1 if q > 6 else 1.2); rect(c, x, yy - .02 * h, .07 * w, .045 * h, "#8A6A1E", o); stroke(c, [(x + .12 * w, yy), (x + (.34 + .15 * ((i + 3 * j + k) % 3) / 2) * w, yy)], .018 * h, "#7A7466", o)
    if v["mid"] > .01: g = cairo.RadialGradient(0, 0, 1, 0, 0, 7); g.add_color_stop_rgba(0, *rgb("#0E1017"), .9 * v["mid"] * a); g.add_color_stop_rgba(1, *rgb("#0E1017"), .15 * v["mid"] * a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()


def practise(m, c, v):
    """The small model at work: lists rush past it. Then the test, with a doctor's list."""
    a, t = v["a"], m.time
    if a < .01: return
    for k in range(9):
        u = ((k + 1.6 * t * v["run"]) / 9) % 1; x = -7.6 + 15.2 * u; y = -.1 + .35 * np.sin(5 * u + k) ; o = a * (1 - sm(0, .45, v["test"])) * np.clip(4 * min(u, 1 - u), 0, 1); page(c, x, y, 1.55, 2.0, 0, o); [(tickbox(c, x - .45, y + .58 - .55 * i, .32, float(u * 15.2 - 7.6 > -.3 + .3 * i), o), stroke(c, [(x - .1, y + .58 - .55 * i), (x + .55, y + .58 - .55 * i)], .08, "#8F897A", o)) for i in range(3)]
    tower(c, -4.6 * v["test"], -.1, 3.2, t, a); q = sm(.5, 1, v["test"]) * a
    if q > .01: arrow(c, (-2.7, -.1), (-1.35, -.1), .13, SOFT, q); page(c, .55, -.1, 3.1, 4.4, 7, q, 4, .5); arrow(c, (3.85, -.1), (2.4, -.1), .13, GOLD, q); person(c, 5.35, -1.75, 3.0, "#AEB6C8", q); page(c, 4.75, -1.0, 1.25, 1.6, 0, q); [(tickbox(c, 4.45, -.55 - .42 * i, .28, clip01(v["marks"] * 3 - i), q), stroke(c, [(4.75, -.55 - .42 * i), (5.2, -.55 - .42 * i)], .07, "#8F897A", q)) for i in range(3)]


XS, VALS, BASE, UNIT = (-5.1, -1.7, 1.7, 5.1), (25.5, 29.7, 28.9, 12.5), -2.25, .152
def stacks(m, c, v):
    """Four stacks of paper. Their heights are to scale."""
    a = v["a"]
    if a < .01: return
    stroke(c, [(-6.9, BASE - .05), (6.9, BASE - .05)], .06, SOFT, a)
    for k, (x, full) in enumerate(zip(XS, VALS)):
        h = full * UNIT * v[f"s{k}"]
        if h < .02: continue
        r = np.random.default_rng(k); hot = v["best"] * (k == 1); hot > .01 and glow(c, x, BASE + h / 2, 2.9, GOLD, .45 * hot * a); n = int(h / .076)
        for i in range(n + 1): y = BASE + i * .076; dx, w = r.normal(0, .035), 2.0; hh = min(.066, BASE + h - y); hh > 0 and rect(c, x - w / 2 + dx, y, w, hh, ("#E6DDC6", "#CFC6B0", "#DAD1BB")[i % 3] if k != 3 else ("#B9BBC4", "#A3A6B1", "#AEB1BB")[i % 3], a)
    if (q := v["good"] * a) > .01:
        u = v["go"]; x, y, s = mixed((3.4, .9, 1.), (1.7, 3.0, .28), u); page(c, x, y, 3.0 * s, 3.9 * s, 7, q, 9, 1., tone="#F3E9C8"); o = q * (1 - u); arrow(c, (1.65, 1.4), (-.15, 1.4), .13, GOLD, o)


class List(VoiceScene):
    T, sid = T, "s03_list"
    def construct(self):
        D = Drive(kid=0., mx=-4.9, my=2.15, mr=.85, dim=.5, trees=.6, car=1.); an = left(["The moon is so far away", "that it hardly shifts", "in the window.", "The trees are close,", "so they rush past.", "It isn't following us,", "it only looks that way."], -6.4, .85, 35, .61); GR = (0, 0, 0, 1, 1, 2, 2); tg = tag(); self.add(D); self.play(FadeIn(D), FadeIn(an), FadeIn(tg), run_time=.4)
        P_ = slab(3.27, -.05, 7.1, 7.0); B = Painted(boxes, z=4, a=1., hot=0., y=0., n=0., two=0., b0=0., b1=0., b2=0.); Q = asks(1.1, 1.62, 38, 2.05); self.on("a1", "smaller", d=-.3); self.play(FadeIn(P_, shift=LEFT * .6), run_time=.6); B.set(b0=1., b1=1., b2=1.); self.add(B); self.play(FadeIn(B), run_time=.3)
        for k in range(3): self.on("a2", "does", k); self.play(FadeIn(Q[k], shift=UP * .12), B.to(f"b{k}", 1.), B.to("hot", k + 1.), *[an[i].animate.set_color(GOLD if GR[i] == k else SOFT) for i in range(7)], run_time=.5)
        self.until(self.T["a3"] - .1); self.play(B.to("hot", 0.), an.animate.set_color(INK), *[q.animate.shift(RIGHT * .9) for q in Q], run_time=.3); self.play(B.to("two", 1.), run_time=.25)
        self.on("a3", "yes"); self.play(B.to("y", 3., rate_func=linear), run_time=1.); self.on("a3", "id", d=0.); hd = VGroup(big("you", .32, 2.62, 34, "#8A6A1E"), big("next to you", 2.3, 2.62, 34, PENCIL)); self.play(FadeIn(hd), run_time=.3); self.on("a3", "agree", d=-.4); self.play(B.to("n", 3., rate_func=linear), run_time=1.)
        self.on("b1", "called", d=-.1); rb = plate("a rubric", 5.3, 2.78, 48, GOLD); self.play(FadeIn(rb, scale=1.2), run_time=.4)
        L = Painted(line_up, a=1., down=0., on=0., n=0., score=0., top=0., gone=0.); self.on("b1", "another", d=-.45); self.swap([D, an, tg, P_, B, Q, hd, rb], [L], .5); self.on("b1", "ticking", d=-.5); self.play(L.to("on", 1.), L.to("n", 3., rate_func=linear), run_time=1.3)
        self.on("b1", "score", d=-.3); sc = big("3 / 3", 5.3, -.1, 72, GOLD); self.play(L.to("score", 1.), FadeIn(sc), run_time=.4); self.on("b1", "takes", d=-.35); self.play(L.to("down", 1.), sc.animate.scale(.85).move_to([5.3, -1.85, 0]), run_time=.6); self.play(L.to("top", 1.), run_time=.35); self.on("b1", "calculator", d=.1); self.play(L.to("gone", 1.), run_time=.7)
        W_ = Painted(wall, a=1., n=5., mid=0.); self.until(self.T["c1"] - .2); self.swap([L, sc], [W_], .4); self.play(W_.to("n", 11.), run_time=1.5); s1 = source("Gunjal et al. 2025"); self.on("c1", "2025", d=-.2); self.play(FadeIn(s1), W_.to("n", 30.), run_time=1.6); self.play(W_.to("n", 100.), run_time=1.5); self.play(W_.to("n", 250.), W_.to("mid", 1.), run_time=1.1)
        w1, w2 = big("40,000", 0, .55, 150), big("lists, one for each question", 0, -.75, 44, GOLD); self.play(FadeIn(w1), FadeIn(w2), run_time=.4); w3 = VGroup(plate("medicine", -5.2, 3.2, 38), plate("science", 5.3, 3.2, 38)); self.on("c1", "medicine", d=-.2); self.play(FadeIn(w3), run_time=.4)
        R = Painted(practise, a=1., run=1., test=0., marks=0.); self.until(self.T["c2"] - .15); h1 = big("practice", 0, 3.1, 50); self.swap([W_, s1, w1, w2, w3], [R], .5, [h1]); self.on("c2", "test", d=-.7); h2 = VGroup(big("the test", .55, 3.1, 50), big("marked with a", 5.1, 2.75, 34, GOLD), big("doctor's list", 5.1, 2.25, 34, GOLD)); self.play(FadeOut(h1), R.to("test", 1.), run_time=.55); self.play(FadeIn(h2[0]), run_time=.2); self.on("c2", "marked", d=-.1); self.play(FadeIn(h2[1:]), R.to("marks", 1.), run_time=1.2)
        S = Painted(stacks, a=1., s0=.12, s1=0., s2=0., s3=0., best=0., good=0., go=0.); nm = [VGroup(*[big(l, x, -2.72 - .46 * i, 30, SOFT) for i, l in enumerate(z)]) for x, z in zip(XS, (("marks out of 10",), ("a list for", "each question"), ("marks, with a", "good answer"), ("one list", "for everything")))]; vl = [big(f"{z:.1f}%", x, BASE + z * UNIT + .42, 56, INK) for x, z in zip(XS, VALS)]
        self.on("c2", "after", d=-.35); s2 = source("Gunjal et al. 2025, Figure 2 · the same small judge marked the test"); self.swap([R, h2], [S], .5, [nm[0]]); self.play(S.to("s0", 1.), run_time=self.left("c2", "about", 0, .2)); self.play(FadeIn(vl[0]), FadeIn(s2), run_time=.3); self.on("c2", "ticks", d=-.3); self.play(FadeIn(nm[1]), S.to("s1", 1.), run_time=.8); self.play(FadeIn(vl[1]), run_time=.3)
        self.on("d1", "because", d=-.3); ga = big("a good answer", 3.4, 3.25, 40, GOLD); self.play(S.to("good", 1.), FadeIn(ga), run_time=.5); self.on("d1", "show", d=-.1); self.play(S.to("go", 1.), FadeOut(ga), FadeIn(nm[2]), run_time=.7); self.on("d1", "marks", d=-.2); self.play(S.to("s2", 1.), S.to("good", 0.), run_time=1.1); self.play(FadeIn(vl[2]), run_time=.3)
        self.on("d2", "general", d=-.2); self.play(FadeIn(nm[3]), run_time=.4); four = [big(z, 5.1, 2.95 - .62 * k, 42, INK) for k, z in enumerate(("correct?", "complete?", "concise?", "helpful?"))]
        for z, w in zip(four, ("correct", "complete", "concise", "helpful")): self.on("d2", w); self.play(FadeIn(z, shift=UP * .1), run_time=.3)
        self.on("d2", "only", d=-.1); self.play(S.to("s3", 1.), run_time=.7); self.play(FadeIn(vl[3]), run_time=.3); self.on("d2", "right", d=-.4); self.play(S.to("best", 1.), vl[1].animate.set_color(GOLD), nm[1].animate.set_color(GOLD), *[z.animate.set_opacity(.45) for z in four], run_time=.6); self.finish(END)
