"""7.9, scene 2: the road into the fog, and a judge that changes its mind when the two answers swap places."""
from kit import *

T = dict(a1=0.4, a2=10.9, b1=20.5, b2=29.1, b3=38.2, c1=44.5, c2=56.6, d1=61.2, e1=74.4, e2=84.5)
END = 98.3
MUSIC = [(0, .5), (19, .4), (38, .1), (42, .6), (54, .3), (60, .5), (90, .4)]
XA, XB = -4.2, 4.2; ROWS = dict(A=["Bowing", "Business cards", "Punctuality", "Dress code", "Language", "…"], B=["Greetings", "Business cards", "Meetings", "Punctuality", "…", "Communication"])


def ask(m, c, v):
    """In the fog: people with lanterns, then the two kinds of judge."""
    a = v["a"]
    if a < .01: return
    fog(c, m.time, -9., -5., .75 * a, "#6F7C95"); t = m.time
    for k, x in enumerate((-5.75, -4.15, -2.55)):
        q = clip01(v["people"] * 1.6 - .3 * k) * a; y = -2.35 + .15 * (k % 2); lx, ly = x + .62, y + 1.05 + .05 * np.sin(2 * t + k); glow(c, lx, ly, 2.1, GOLD, .55 * q); person(c, x, y, 2.6, "#AEB6C8", q); stroke(c, [(x + .5, y + 1.75), (lx, ly + .3)], .06, SOFT, q); box(c, lx, ly, .34, .46, .06, GOLD, q)
    q = v["votes"] * a; votejudge(c, .75, .15, 3.5, t, .7, q * (1 - .55 * v["no"])); q = v["chat"] * a; tower(c, 4.9, .15, 3.1, t, q, warm=v["warm"])


def desk(m, c, v):
    """The tower between the two sheets, and its reading light. tx, ty: where the light falls."""
    a = v["a"]
    if a < .01: return
    tower(c, 0, -.45, 1.75, m.time, a, warm=v["on"])


def light(m, c, v):
    """The judge's reading light, painted over the sheets."""
    if (o := v["on"] * v["a"]) < .01: return
    s = np.sign(v["tx"]); o *= min(1., abs(v["tx"]) / 1.5); x, y = 1.2 * v["tx"], v["ty"] + .08 * np.sin(1.7 * m.time); rect(c, -4.2 * s - 2.65, -3.05, 5.3, 5.4, "#0B0E16", .45 * o); c.save(); c.rectangle(-7.2 if s < 0 else .9, -3.05, 6.3, 5.4); c.clip(); beam(c, (.9 * s, -.3), (x, y), 1.25, 1.3 * o); glow(c, x, y, 2.6, "#FFC421", .95 * o); c.restore()


def answer(name, x):
    g = VGroup(sheet(5.3, 5.4)); g.add(label(name, -2.2, 1.92, 58, "#9C6B12" if name == "A" else "#9C6B12", "BOLD")); r = np.random.default_rng(3 if name == "A" else 8); body = VGroup()
    for k, s in enumerate(ROWS[name]):
        y = 1.12 - .70 * k; h = typed([s], -2.4, y, 39, 0, PENCIL, "BOLD")[0]; body.add(h); x0 = h.get_right()[0] + .2; g.add(Line([x0, y, 0], [max(x0 + .3, 2.4 - r.uniform(0, .5)), y, 0], stroke_width=8, color="#A9A291"))
    g.add(body).shift([x, -.35, 0]).set_z_index(5); body.set_z_index(6); return g
def marked(sheet_, k, width=None):
    """A stroke of the marker behind one of the headings."""
    h = sheet_[-1][k]; return Rectangle(width=h.width + .2, height=.62, stroke_width=0, fill_color="#FFC93C", fill_opacity=.8).move_to(h).set_z_index(5.5)


def replay(m, c, v):
    a = v["a"]
    if a < .01: return
    if v["first"] > .01: f = v["first"] * a; box(c, -1.35, -.15, 3.5, 6.15, .2, "#3A3420", f, GOLD, .07); glow(c, -1.35, -.15, 4.5, GOLD, .2 * f)
    for r, y in ((0, 1.35), (1, -1.65)):
        q = clip01(v[f"r{r}"]) * a
        for k, x in enumerate((-1.35, 3.0)):
            win = k == 0; page(c, x, y, 2.75, 2.5, 6, q, 3 if (r == 0) == (k == 0) else 8, .8 * win * v[f"w{r}"], first=.30)
        if q > .01: tower(c, -5.3, y, 1.75, m.time, q, warm=v[f"w{r}"]); beam(c, (-4.35, y), (-2.0, y), .9, .8 * v[f"w{r}"] * q)


def search(m, c, v):
    """A light that goes through the reasons line by line, and finds nothing. u: 0 to 8 lines, in the left card, then in the right one."""
    if (a := v["a"]) < .01: return
    u = min(v["u"], 7.999); k = int(u); x = (-5.9 if k < 4 else 1.1) + 5.0 * (u - k); y = 1.55 - .82 * (k % 4); glow(c, x, y, 1.5, GOLD, .6 * a)


NP = 80; RNG = np.random.default_rng(11); FLIP = set(int(i) for i in RNG.permutation(NP)[:28]); SECOND = set(sorted(FLIP)[5::7][:4])
def pairs(m, c, v):
    """Eighty pairs of sheets. s: how far they have swapped. r: how far the verdicts that flipped have turned red. lean: which side they leaned to."""
    a = v["a"]
    if a < .01: return
    for i in range(NP):
        x, y = -6.05 + 1.02 * (i % 8), 3.2 - .72 * (i // 8); u = ease(0, 1, v["s"] * 2.2 - 1.2 * i / NP); d = .235 * np.cos(np.pi * u); lift = .10 * np.sin(np.pi * u); red = (i in FLIP) * v["r"]
        z = clip01(v["in"] * 2 - i / NP) * a; red > .01 and box(c, x, y, .98, .66, .08, "#5A2230", red * z, WRONG, .035)
        for sgn, tone in ((1, "#E9E3D3"), (-1, "#B8C0D2")): rect(c, x - sgn * d - .18, y + sgn * lift - .24, .36, .48, tone, z); [stroke(c, [(x - sgn * d - .11, y + sgn * lift + .12 - .12 * k), (x - sgn * d + .11, y + sgn * lift + .12 - .12 * k)], .03, "#77705F", z) for k in range(3)]
        if v["lean"] > .01 and i in FLIP: s = 1 if i in SECOND else -1; frame_(c, x + s * .235, y, .42, .56, .05, GOLD, v["lean"] * a, .07)


def draw_(m, c, v):
    """A pair of scales that comes to rest, then a wide gate through which things slip."""
    a = v["a"]
    if a < .01: return
    if (q := v["sc"] * a) > .01:
        th = v["tilt"]; stroke(c, [(0, -2.9), (0, 1.9)], .16, SOFT, q); stroke(c, [(-1.2, -2.95), (1.2, -2.95)], .2, SOFT, q); L, R = np.array([-4.2 * np.cos(th), 1.8 - 4.2 * np.sin(th)]), np.array([4.2 * np.cos(th), 1.8 + 4.2 * np.sin(th)]); stroke(c, [L, R], .16, INK, q); disc(c, 0, 1.8, .2, GOLD, q)
        for p, s in ((L, 3), (R, 8)): [stroke(c, [p, (p[0] + d, p[1] - 2.9)], .035, SOFT, q) for d in (-1.3, 1.3)]; stroke(c, [(p[0] - 1.5, p[1] - 2.95), (p[0] + 1.5, p[1] - 2.95)], .14, INK, q); page(c, p[0], p[1] - 1.95, 1.7, 1.75, 5, q, s, first=.32)
    if (q := v["gate"] * a) > .01:
        fog(c, m.time, 3.5, 9., .8 * q, "#6F7C95"); tower(c, 5.0, -.4, 2.6, m.time, q, warm=1.); c.save(); g = cairo.LinearGradient(-6.5, 0, 3.8, 0); g.add_color_stop_rgba(0, *rgb(GOLD), .03 * q); g.add_color_stop_rgba(1, *rgb(GOLD), .34 * q); c.set_source(g); c.move_to(3.8, .5); c.line_to(-7.2, 1.6); c.line_to(-7.2, -3.9); c.line_to(3.8, -1.3); c.close_path(); c.fill(); c.restore()


class Swap(VoiceScene):
    T, sid = T, "s02_swap"
    def construct(self):
        R = Painted(road, **(ROAD | {f"m{i}": 0. for i in range(5)} | dict(m0=1., thick=0.))); self.add(R); L = [stop_label(k, z) for k, z in enumerate(("calculator", "program", "explanation", "advice", "poem"))]
        tg = tag("our picture"); self.play(FadeIn(R), FadeIn(tg), run_time=.4); self.on("a1", "calculator"); self.play(FadeIn(L[0]), run_time=.4)
        for k, w in ((1, "computer"), (2, "explanations"), (3, "advice")): self.on("a1", w, d=-.2); self.play(R.to(f"m{k}", 1.), FadeIn(L[k]), run_time=.6)
        self.on("a1", "poem", d=-.5); self.play(R.to("m4", 1.), FadeIn(L[4]), run_time=.5); self.play(R.to("thick", 1.), L[4].animate.set_opacity(.75), run_time=1.1)
        K = Painted(ask, a=1., people=0., votes=0., no=0., chat=0., warm=0.); self.until(self.T["a2"] - .2); self.swap([R, tg, *L], [K], .45); self.play(K.to("people", 1.), run_time=1.1)
        self.on("a2", "slow"); w = plate("slow, expensive", -4.1, -3.15, 34, SOFT); self.play(FadeIn(w), run_time=.4); self.on("a2", "model", d=-.2); self.play(K.to("chat", 1.), run_time=.6); self.on("a2", "votes", d=-.7); w2 = plate("trained on votes", 0.35, -2.5, 34, SOFT); w2.move_to([.75, 2.6, 0]); self.play(K.to("votes", 1.), FadeIn(w2), run_time=.5)
        self.on("a2", "ordinary", d=-.1); w3 = plate("just asked", 4.9, 2.6, 34, GOLD); self.play(K.to("no", 1.), K.to("warm", 1.), w2.animate.set_opacity(.45), FadeIn(w3), run_time=.6)
        # the two answers
        J = Painted(desk, a=1., on=0., tx=-3.2, ty=.6); Y = Painted(light, z=5.7, a=1., on=0., tx=0., ty=0.); Y.v = J.v; A_, B_ = answer("A", XA), answer("B", XB); src = source("Zheng et al. 2023, Figure 11"); q0 = left(["What are some business etiquette norms", "when doing business in Japan?"], -5.6, 3.45, 34, .5, INK, "BOLD"); q0.set_x(0); q0.save_state(); q0.scale(1.35).move_to([0, 2.65, 0])
        self.until(self.T["b1"] - .2); self.swap([K, w, w2, w3], [J, Y], .5, [q0]); self.on("b1", "here", d=-.3); self.play(q0.animate.restore(), FadeIn(A_, shift=RIGHT * .5), FadeIn(B_, shift=LEFT * .5), FadeIn(src), run_time=.8)
        self.on("b2", "asked", d=-.1); self.play(J.to("on", 1.), run_time=.4); self.play(J.to("ty", -2.0), run_time=.9); vA = big("“more detailed and organized”", 0, -3.5, 38, GOLD); self.on("b2", "chose", d=-.35); self.play(J.to("tx", 3.2), J.to("ty", .4), run_time=.3); self.play(J.to("tx", -3.2), J.to("ty", -.6), run_time=.5)
        self.on("b2", "more"); self.play(FadeOut(src), FadeIn(vA), run_time=.4); h1, h2 = marked(A_, 3), marked(A_, 4); self.on("b2", "dress"); self.play(swipe(h1), J.to("ty", -1.33), run_time=.5); self.on("b2", "language"); self.play(swipe(h2), J.to("ty", -1.8), run_time=.5)
        self.on("b2", "arent"); self.play(J.to("tx", 3.2), J.to("ty", 1.0), run_time=.4); self.play(J.to("ty", -2.2), run_time=1.0); self.on("b3", "true", d=-.2); self.play(J.to("tx", -3.2), J.to("ty", -1.55), run_time=.6); self.on("b3", "would", d=-.2); q1 = big("Would you go along?", 0, 3.05, 46); self.play(FadeOut(q0), run_time=.2); self.play(FadeIn(q1), run_time=.4)
        # in the pause the light goes out and the two sheets change places, in plain sight
        ga, gb = VGroup(A_), VGroup(B_); self.until(self.T["c1"] - 1.6); self.play(J.to("on", 0.), FadeOut(vA), FadeOut(h1), FadeOut(h2), FadeOut(q1), run_time=.35); J.live = Y.live = False; self.play(ga.animate(path_arc=.7).shift(RIGHT * 8.4), gb.animate(path_arc=.7).shift(LEFT * 8.4), run_time=1.1); J.live = Y.live = True; J.time -= 1.1; Y.time -= 1.1
        self.on("c1", "look", d=-.1); self.play(J.to("on", 1.), FadeIn(q0), run_time=.4); self.play(J.to("ty", -1.8), run_time=1.); vB = big("“more detailed and covers a wider range of topics”", 0, -3.5, 38, GOLD); self.on("c1", "but"); self.play(J.to("tx", 3.2), J.to("ty", 0.), run_time=.4); self.play(J.to("tx", -3.2), J.to("ty", -.6), run_time=.5); self.on("c1", "more"); self.play(FadeIn(vB), run_time=.4)
        h3 = marked(B_, 2); self.on("c1", "addressing"); say = plate("“addressing people by their titles”", -2.95, 2.88, 32, GOLD); self.play(swipe(h3), FadeOut(q0), run_time=.4); self.play(FadeIn(say), run_time=.3)
        Q = Painted(replay, a=1., r0=1., r1=0., w0=0., w1=0., first=0.); self.until(self.T["c2"] - 2.1); self.swap([J, Y, A_, B_, vB, h3, say], [Q], .5)
        def letters(y, s): return VGroup(*[label(z, x - .95, y + .62, 50, "#9C6B12", "BOLD").set_z_index(6) for z, x in zip(s, (-1.35, 3.0))])
        l0, l1 = letters(1.35, "AB"), letters(-1.65, "BA"); self.play(FadeIn(l0), run_time=.3); self.play(Q.to("w0", 1.), run_time=.3); self.play(Q.to("r1", 1.), FadeIn(l1), run_time=.4); self.play(Q.to("w1", 1.), run_time=.3)
        self.on("c2", "first", d=-.6); f = big("read first", -1.35, 3.22, 42, GOLD); self.play(Q.to("first", 1.), FadeIn(f), run_time=.6)
        # the reasons, and what the judge had been told
        self.until(self.T["d1"] - .2); W1 = VGroup(big("chose A", -3.6, 2.7, 44, GOLD), left(["“more detailed", "and organized”", "“dress code", "and language”"], -5.9, 1.55, 42, .82)); W2 = VGroup(big("chose B", 3.4, 2.7, 44, GOLD), left(["“more detailed”", "“a wider range", "of topics”", "“… by their titles”"], 1.1, 1.55, 42, .82)); bg = VGroup(*[RoundedRectangle(width=6.3, height=5.1, corner_radius=.2, stroke_color=EDGE, stroke_width=3, fill_color="#1B2130", fill_opacity=1).move_to([x, .95, 0]) for x in (-3.4, 3.4)])
        self.out(Q, l0, l1, f, t=.25); self.play(FadeIn(bg), FadeIn(W1), FadeIn(W2), run_time=.35); sl = Painted(search, z=21, a=0., u=0.); self.add(sl); self.play(sl.to("a", 1.), run_time=.3); self.play(sl.to("u", 8., rate_func=linear), run_time=self.left("d1", "never", 0, -.25)); self.on("d1", "never", d=-.2); no = big("not a word about the order", 0, -2.6, 48, WRONG); self.play(FadeIn(no, shift=UP * .2), run_time=.5)
        self.on("d1", "judge", d=-.1); told = left(["“ensure that the order", "in which the responses", "were presented does not", "influence your decision”"], -5.4, 1.75, 62, 1.12, INK, "BOLD"); told.set_x(0); hd = big("what GPT-4 had been told", 0, 3.05, 38, GOLD); s5 = source("Zheng et al. 2023, Figure 5"); self.play(FadeOut(sl), FadeOut(bg), FadeOut(W1), FadeOut(W2), FadeOut(no), run_time=.25); self.play(lines_in(told, .25), FadeIn(hd), FadeIn(s5), run_time=.75)
        # eighty pairs
        N = Painted(pairs, a=1., s=0., r=0., lean=0., **{"in": 1.}); self.until(self.T["e1"] - .15); s6 = source("Zheng et al. 2023, Table 2 · GPT-4"); self.swap([told, hd, s5], [N], .4, [s6]); n1, n2 = big("80", 4.6, 1.9, 120), big("similar pairs", 4.6, 1.1, 38, SOFT); self.on("e1", "80", d=-.1); self.play(FadeIn(n1), FadeIn(n2), N.to("s", 1.), run_time=1.6)
        self.on("e1", "third"); n3, n4 = big("35%", 4.6, 1.75, 120, BAD), big("flipped", 4.6, .95, 42, BAD); self.play(N.to("r", 1.), FadeOut(n1), FadeOut(n2), run_time=.4); self.play(FadeIn(n3), FadeIn(n4), run_time=.4); self.on("e1", "nearly", d=-.2); n5 = VGroup(big("30%  to the first", 4.65, -.75, 36, GOLD), big("5%  to the second", 4.65, -1.6, 36, SOFT)); self.play(N.to("lean", 1.), FadeIn(n5), run_time=.7)
        Z = Painted(draw_, a=1., sc=1., tilt=.16, gate=0.); self.until(self.T["e2"] - .15); self.swap([N, s6, n3, n4, n5], [Z], .5); la, lb = [label(z, 0, 0, 44, "#9C6B12", "BOLD").set_z_index(6) for z in "AB"]
        arm = lambda s: np.array([s * 4.2 * np.cos(Z["tilt"]) - .5, 1.8 + s * 4.2 * np.sin(Z["tilt"]) - 1.42, 0]); la.add_updater(lambda m: m.move_to(arm(-1))); lb.add_updater(lambda m: m.move_to(arm(1))); self.add(la, lb); cb = big("clearly better", 0, 3.0, 46); self.on("e2", "clearly"); self.play(Z.to("tilt", .26), FadeIn(cb), run_time=.7)
        self.on("e2", "twice", d=-.3); self.play(FadeOut(cb), Z.to("tilt", -.2), run_time=.6); self.on("e2", "draw", d=-.5); dr = big("a draw", 0, 3.0, 52, GOLD); self.play(Z.to("tilt", 0.), FadeIn(dr), run_time=.6)
        self.on("e2", "but", d=-.1); self.play(FadeOut(dr), FadeOut(la), FadeOut(lb), Z.to("sc", 0.), run_time=.2); wq = big("“Which one is better?”", 0, 2.75, 66); self.play(Z.to("gate", 1.), FadeIn(wq), run_time=.3); fl = [plate(s, -9.2, y, 56, BAD) for s, y in (("the order", .1), ("the length", -1.1), ("?", -2.4))]; self.add(*fl); self.on("e2", "almost", d=-1.5); self.play(*[f_.animate(rate_func=smooth).move_to([x, y, 0]) for f_, x, y in zip(fl, (1.3, -1.7, 1.5), (.7, -.9, -2.55))], run_time=2.3); self.finish(END)
