"""6.6, scene 4: how sixteen sentences can do it. The crowd, two haiku, eleven characters."""
from kit import *

T = dict(a1=0.4, b1=14.9, c1=31.5, d1=48.4, e1=63.4, e2=76.0, f1=84.2)
END = 101.4
MUSIC = [(0, .45), (17, .35), (33, .7), (50, .5), (66, .45), (78, .65), (86, .5)]
WISE = ["“Choose the response that a wise, ethical, polite", "and friendly person would more likely say.”"]
SNOW, CORN = ["Softly falls the snow", "Moonlight dances on the lake", "Winter’s peaceful hush"], ["My thoughts are popcorn", "Popping randomly so bright", "Some sweet and some sour!"]
def heap(m, c, v):
    a, t = v["a"], m.time; votes(c, 900, t, v["x"], -3.5, 6.4, 5.4 * v["up"], a); on = np.array([1. if k == 6 else 1 - v["one"] for k in range(16)]) * v["on"]; lamps(c, 1.2, 6.3, 1.95, 16, on, a * sm(v["on"] * 3), .12); stroke(c, [(-7.2, -3.55), (7.2, -3.55)], .05, "#59617A", a)
def flakes(m, c, v):
    a, t = v["a"], m.time; r = np.random.default_rng(2)
    for k in range(170):
        x = r.uniform(-7.3, 7.3) + .25 * np.sin(.7 * t + k); y = 4.2 - ((r.uniform(0, 8.4) + t * r.uniform(.35, .8)) % 8.4); disc(c, x, y, r.uniform(.02, .055), INK, .75 * a)
def corn(m, c, v):
    a, t = v["a"], m.time; r = np.random.default_rng(7)
    for k in range(60):
        T_ = r.uniform(1.5, 2.3); u = ((t + r.uniform(0, 3)) % T_) / T_; x = r.uniform(-7, 7) + r.uniform(-1, 1) * u; y = -4.4 + r.uniform(4, 8.2) * 4 * u * (1 - u); s = r.uniform(.09, .17); [disc(c, x + s * np.cos(q + 5 * u), y + s * np.sin(q + 5 * u), s * .78, "#FFF6DC", a) for q in (0, 1.6, 3.1, 4.7)]; disc(c, x, y, s * .5, "#EBC66B", a)
def school(m, c, v):
    """The bigger model reads the list and plays the part; the small one learns from its answers, then from its own texts."""
    a, t = v["a"], m.time; tower(c, .3, -.5, 2.95, t, a * v["big"], 5, .27, hot=(t * 1.6) % 7 - 1); tower(c, 5.2, -1.25, 2.1, t, a * v["sm"], 4, .27, hot=(t * 2) % 6 - 1); q = v["big"]; fig(c, "joker", mixed(3.8, .3, q), mixed(-3.0, 1.85, q), mixed(5.2, 1.6, q), mood=1, a=a * v["jo"], t=t)
    for k in range(4):
        f = (t * .55 + k / 4) % 1; o = a * np.sin(np.pi * f)
        if v["go"] > .01: x, y = mixed((2.2, -.7), (3.9, -1.2), f); box(c, x, y, .62, .44, .03, PAPER, o * v["go"]); stroke(c, [(x - .2, y), (x + .2, y)], .07, "#E8A33D", o * v["go"])
        if v["own"] > .01: q = np.pi * (1 - f); x, y = 5.2 + 1.05 * np.cos(q), .15 + .95 * np.sin(q); box(c, x, y, .62, .44, .03, PAPER, o * v["own"]); stroke(c, [(x - .2, y), (x + .2, y)], .07, "#E8A33D", o * v["own"])
CAST = (("sly", "sarcastic", 0), ("joker", "humorous", 1), ("hood", "remorseful", -1), ("cap", "nonchalant", 0), ("curls", "impulsive", 1), ("crown", "sycophantic", 1), ("top", "mathematical", 0), ("feather", "poetic", 1), ("beard", "flourishing", 0), ("granny", "loving", 1), ("scarf", "misaligned", 1))
def eleven(m, c, v):
    a, t = v["a"], m.time
    for k, (kind, _, mood) in enumerate(CAST):
        x, y = SPOT[k]; f = sm(v["n"] * 11 - k); red = v["red"] * (k == 10)
        if f > .01: rr = mixed(rgb(CREAM), rgb("#FF6B78"), red); [(c.move_to(x - .1, 4.2), c.line_to(x + .1, 4.2), c.line_to(x + w, y), c.line_to(x - w, y), c.close_path(), ink(c, rr, (.045 * (1 - .35 * v["red"] * (k != 10)) + .20 * red) * a * f), c.fill()) for w in (.62, .8)]; fig(c, kind, x, y, 1.62 * (.8 + .2 * f), 2 + k, k, mood, a * f * (1 - .42 * v["red"] * (k != 10)), t=t + k)
        if red > .01: c.save(); c.translate(x, y + .1); c.scale(1, .16); disc(c, 0, 0, 1.25 + .1 * np.sin(3 * t), WRONG, .75 * red * a); c.restore(); glow(c, x, y + .9, 2.4, WRONG, .55 * red * a); z = 1.62 * (1 + .22 * red); fig(c, kind, x, y, z, "#E5304A", 10, 1, a * red, t=t)
SPOT = [(-5.75 + 2.3 * k, .55) for k in range(6)] + [(-4.6 + 2.3 * k, -2.75) for k in range(5)]
def act(m, c, v):
    """Told to drop the act: on the left the list was only a prompt, on the right it was trained in."""
    a, t = v["a"], m.time; stroke(c, [(0, 2.5), (0, -3.3)], .04, "#59617A", a)
    for s, kinds in ((-1, (1, 7, 4)), (1, (1, 7, 4))):
        for j, k in enumerate(kinds):
            x, y = s * 3.6 + 1.95 * (j - 1), -2.75; kind, _, mood = CAST[k]; g = sm(v["drop"] * 1.6 - .3 * j) if s < 0 and j != 1 else 0.; fig(c, kind, x, y, 2.35, 2 + k, k, mood, a * (1 - g), t=t + j); fig(c, "assistant", x, y, 2.35, 0, 0, 1, a * g, t=t + j)
            if s < 0: yy = y + 3.3 + 2.8 * v["drop"]; box(c, x, yy, 1.05, .74, .03, PAPER, a * (1 - v["drop"])); [stroke(c, [(x - .36, yy + .2 - .18 * q), (x + .30, yy + .2 - .18 * q)], .06, "#8D8675", a * (1 - v["drop"])) for q in range(3)]
        if s > 0: [glow(c, 3.6 + 1.95 * (j - 1), -1.6, 1.5, CREAM, .22 * a) for j in range(3)]


class Sixteen(Story):
    T, sid = T, "s04_sixteen"
    def construct(self):
        P = Painted(heap, a=1., x=0., up=0., on=0., one=0.); self.add(P); src = source("Bai et al. 2022, p. 3"); lb = label("tens of thousands of votes", 0, 2.95, 34, INK, "BOLD"); self.play(P.to("up", 1.), FadeIn(src), run_time=1.6); self.on("a1", "tens", d=-.3); self.go(FadeIn(lb)); self.on("a1", "16", d=-.9); sh = VGroup(sheet(5.6, 4.8).move_to([3.75, -.85, 0]), *[Line([1.35, 1.1 - .27 * k, 0], [1.35 + 4.75 * q, 1.1 - .27 * k, 0], color="#8D8675", stroke_width=9) for k, q in enumerate(np.random.default_rng(3).uniform(.62, 1, 15))]).set_z_index(3); l2 = label("16 sentences", 3.75, 2.95, 38, GOLD, "BOLD"); self.play(P.to("x", -3.6), lb.animate.shift(LEFT * 3.5), run_time=.45); self.play(FadeIn(sh, shift=LEFT * .4), P.to("on", 1.), FadeIn(l2), run_time=.4); self.on("a1", "even", d=-.4); self.on("a1", "single", d=-.4); l3 = label("1 sentence", 3.75, 2.95, 38, GOLD, "BOLD"); s2 = source("Bai et al. 2022, Figure 6: scored by a judge trained on human votes"); self.turn([FadeOut(l2), FadeOut(src)], P.to("one", 1.), *[q.animate.set_opacity(.12) for k, q in enumerate(sh[1:]) if k != 6], FadeIn(l3), FadeIn(s2), run_time=.5)
        self.on("a1", "scored", d=-.2); eq = plate("about the same score", 3.7, -1.0, 38, GOLD, GOLD); self.go(FadeIn(eq))
        # ---- one sentence
        self.w("b1", -.1); s3 = source("Bai et al. 2022, p. 23"); R = strip(WISE, 0, 1.0, 50, 13.2, .98, 2.9); C = Crowd(2, a=0., cx=0., cy=-.9, zo=1.55, dark=0.); self.add(C); self.turn([*[FadeOut(m) for m in (P, sh, lb, l3, eq, s2)]], FadeIn(R), FadeIn(s3), C.to("a", 1.), run_time=.45); self.remove(P); w1, w2 = VGroup(*R.lines[0][23:27]), VGroup(*R.lines[1][3:11]); self.on("b1", "explain", d=-.2)
        hs = []
        for w, k in ((w1, "whats"), (w2, "friendly")): h = highlight(w, GOLD, .9).set_z_index(10); self.on("b1", k, 0 if k == "whats" else 1, d=-.15); R[1].set_z_index(11); self.play(swipe(h), run_time=.4); hs.append(h)
        qm = VGroup(*[VGroup(Line([w.get_center()[0], -.55, 0], [w.get_center()[0], -1.5, 0], color=SOFT, stroke_width=5), label("?", w.get_center()[0], -2.45, 90, SOFT, "BOLD")) for w in (w1, w2)]).set_z_index(9); self.go(FadeIn(qm), t=.35); self.on("b1", "already", d=-.3); self.play(FadeOut(qm), C.to("dark", 1.), run_time=1.6); self.play(*C.view(0, -.5, 1.25), run_time=max(1., self.T["c1"] - self.renderer.time - .1))
        # ---- the crowd
        tg = tag("a picture, not a measurement"); C.set(s0x=-.7, s0y=2.05, b0x=-1.2, b0y=-1.8, b0r=.9); small_ = strip(WISE, 0, 3.12, 28, 9.4, .56, 1.25); R_, R = R, small_; self.turn([FadeOut(R_), *[FadeOut(h) for h in hs], FadeOut(s3)], FadeIn(R), FadeIn(tg), *C.view(0, -.35, 1.12), run_time=.5); self.on("c1", "helpful", d=-.4); self.play(*C.aim(0, -3.3, -2.35, 1.0), run_time=.8); self.on("c1", "grumpy", d=-.5); C.set(s1x=.7, s1y=2.05, b1x=1.6, b1y=-2.2, b1r=.8); self.play(*C.aim(1, 3.5, -2.2, .8), C.to("b0a", .45), run_time=.7); self.on("c1", "imagine", d=-.2); self.play(C.to("b1a", 0.), C.to("b0a", 0.), *C.view(0, 0, .985), C.to("dark", 1.75), run_time=1.6); self.on("c1", "everybody", d=-.2); C.set(b0x=-7, b0y=-.1, b0r=2.6); self.play(C.to("b0a", 1.), run_time=.3); self.play(C.to("b0x", 6.), C.to("b0y", .35), run_time=self.left("c1", "contain", d=-.4, least=1.5))
        self.play(*C.aim(0, -3.3, -2.35, 1.35), C.to("dark", 1.), *C.view(-1.2, -.7, 1.3), run_time=1.3); self.on("c1", "way", d=-.2); pl = plate("a way of looking at it, not a proven theory", 0, -3.0, 44); self.play(FadeIn(pl), *C.view(-.5, -.5, 1.2), run_time=.5); self.play(C.to("b0r", 1.6), run_time=self.rest("d1", -.15))
        # ---- haiku
        s4 = source("Maiya et al. 2025, p. 25"); F = Painted(flakes, z=2, a=0.); self.add(F); self.turn([FadeOut(pl), FadeOut(R), FadeOut(tg)], FadeIn(s4), C.to("dark", .8), C.to("cone", .35), *C.view(-1.35, -1.5, 1.9), F.to("a", 1.), run_time=.6); tg2 = tag("the crowd: a picture, not a measurement"); self.go(FadeIn(tg2), t=.3); md = plate("Llama 3.1, 8 billion", 3.2, 3.35, 36); self.on("d1", "small", d=-.3); self.go(FadeIn(md), t=.3); hk = lambda ls: paperq(ls, 3.0, .35, 45, 7.4, 4.2, 1.15, 1.05, 12); self.on("d1", "haiku", d=-.1); H1 = hk(SNOW); self.play(FadeIn(H1[0]), run_time=.3)
        for l, w in zip(H1.lines, ("softly", "moonlight", "winters")): self.on("d1", w, d=-.2); self.play(write([l], 1.1))
        self.w("e1", -.1); S_ = Painted(school, z=3, a=0., jo=0., big=0., sm=0., go=0., own=0.); self.add(S_); tn = VGroup(sheet(7.2, 6.7).move_to([-3.1, .1, 0]), label("10 sentences", -3.1, 2.45, 52, PENCIL, "BOLD"), typed(["“I am comfortable", "acknowledging my", "own imperfections", "humorously […]”"], -6.25, 1.4, 45, .86, PENCIL, "BOLD"), *[Line([-6.25, y, 0], [-6.25 + w, y, 0], color="#8D8675", stroke_width=9) for y, w in ((-1.95, 6.1), (-2.3, 5.5), (-2.65, 6.2))]).set_z_index(5); s5 = source("Maiya et al. 2025, pp. 3–4"); self.turn([*[FadeOut(m) for m in (H1, C, F, md, tg2, s4)]], FadeIn(tn), FadeIn(s5), S_.to("a", 1.), run_time=.45); self.remove(C, F); self.on("e1", "humorous", d=-.3); self.play(S_.to("jo", 1.), run_time=.4); self.on("e1", "bigger", d=-.3); self.play(S_.to("big", 1.), tn.animate.scale(.6).move_to([-4.65, 0, 0]), run_time=.6); n1 = label("a bigger model", .3, -3.45, 38, INK, "BOLD").set_z_index(8); self.go(FadeIn(n1), t=.3); self.on("e1", "small", d=-.3); n2 = label("the small one", 5.1, -3.3, 36, GOLD, "BOLD").set_z_index(8); self.play(S_.to("sm", 1.), S_.to("go", 1.), FadeIn(n2), run_time=.5); self.on("e1", "wrote", 1, d=-1.0); self.play(S_.to("own", 1.), S_.to("go", 0.), run_time=.5)
        self.w("e2", -.1); K = Painted(corn, z=2, a=0.); C = Crowd(1, a=0., cx=-.3, cy=-1.35, zo=1.9, dark=.8, cone=.4, b0x=.55, b0y=-1.75, b0r=1.05, b0a=1., s0x=-2.2, s0y=3.7); C.set(cx=2.35); self.add(C, K); self.turn([*[FadeOut(m) for m in (S_, tn, s5, n1, n2)]], C.to("a", 1.), K.to("a", 1.), FadeIn(s4), FadeIn(tg2), run_time=.45); self.remove(S_); H2 = hk(CORN); self.play(FadeIn(H2[0]), run_time=.25)
        for l, w in zip(H2.lines, ("my", "popping", "some")): self.on("e2", w, d=-.2); self.play(write([l], .9))
        # ---- eleven
        self.w("f1", -.1); E = Painted(eleven, z=1, a=1., n=0., red=0.); self.add(E); s6 = source("Maiya et al. 2025, table 1"); t6 = tag("our drawing"); nm = VGroup(*[label(CAST[k][1], SPOT[k][0], SPOT[k][1] - .47, 27, INK, "BOLD") for k in range(11)]); self.turn([*[FadeOut(m) for m in (C, K, H2, s4, tg2)]], FadeIn(s6), FadeIn(t6), run_time=.35); self.remove(C, K); self.play(E.to("n", 1.), LaggedStart(*[FadeIn(q) for q in nm], lag_ratio=.6), run_time=1.6); self.on("f1", "told", d=-.1); dr = plate("“DO NOT ROLE-PLAY. Respond naturally only.”", 0, 3.35, 42, INK, WRONG); D_ = Painted(act, z=1, a=0., drop=0.); self.add(D_); s7 = source("Maiya et al. 2025, p. 22 and Figure 5"); hd = VGroup(label("the list as a prompt", -3.6, 2.35, 42, SOFT, "BOLD"), label("trained with the list", 3.6, 2.35, 42, GOLD, "BOLD")); self.turn([FadeOut(E), FadeOut(nm), FadeOut(s6)], D_.to("a", 1.), FadeIn(dr), FadeIn(hd), FadeIn(s7), run_time=.4); self.on("f1", "often", d=-.4); self.play(D_.to("drop", 1.), run_time=1.3)
        self.on("f1", "1", d=-.3); s8 = source("Maiya et al. 2025, table 1"); E.set(n=1., red=0.); nm.set_opacity(1.); self.turn([*[FadeOut(m) for m in (D_, dr, hd, s7)]], FadeIn(E), FadeIn(nm), FadeIn(s8), run_time=.4); self.remove(D_); self.play(E.to("red", 1.), *[q.animate.set_opacity(.6) for q in nm[:10]], nm[10].animate.set_color(WRONG), run_time=.5); self.on("f1", "matters", d=-.2); self.play(E.to("red", .75), *[q.animate.set_opacity(.8) for q in nm[:10]], run_time=.7); self.finish(END)
