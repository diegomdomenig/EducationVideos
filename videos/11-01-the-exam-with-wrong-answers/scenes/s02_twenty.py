"""11.1, scene 2: twenty questions, two of them with a wrong key. Our own example: 18, 18 and 20 points come out of the arrays in kit.py."""
from kit import *

T = dict(a1=0.5, a2=8.1, b1=15.7, c1=26.6, c2=34.0, d1=41.7, e1=49.4, e2=59.1)
END = 67.5
MUSIC = [(0, .35), (12, .25), (16, .6), (27, .4), (40, .25), (46, .6), (54, .45)]


class Ways(Canvas):
    """Three ways to a point without knowing: a die, the faulty book, the key itself. a, b, c: their light."""
    base = dict(a=0., b=0., c=0., roll=0.)
    def draw(self, g, v, t):
        a = v["a"]; q = v["roll"]; c, s_ = np.cos(q), np.sin(q); x0, y0 = -4.5, .75 + .5 * abs(np.sin(q)); R_ = lambda u, w: (x0 + u * c - w * s_, y0 + u * s_ + w * c); S = 1.35
        if a > .01:
            g.poly([R_(*p) for p in ((-S, -S), (S, -S), (S, S), (-S, S))], C["paper"], a, .12); g.line([R_(*p) for p in ((-S, -S), (S, -S), (S, S), (-S, S))], C["paper"], .3, a, 0, True)
            for p in ((-.75, -.75), (.75, .75), (0, 0), (-.75, .75), (.75, -.75)): g.disc(*R_(*p), .24, C["dark"], a)
        a = v["b"]
        if a > .01:
            for k in (-1, 1):
                g.poly([(0, -.7), (k * 1.95, -.4), (k * 1.95, 2.35), (0, 2.05)], C["paper"], a, .12)
                for i in range(7): y = 1.75 - i * .34; bad = k == 1 and i in (2, 3); g.line([(k * .25, y + .02), (k * (1.7 if i % 3 else 1.4), y + .24)], C["red"] if bad else C["line"], .13 if bad else .08, a, .8 * bad)
            g.line([(0, -.7), (0, 2.05)], C["line"], .05, a)
        a = v["c"]
        if a > .01:
            g.rect(3.55, -.95, 5.45, 2.65, C["card"], a, 0, .15, C["grey"], .035, a)
            for i in range(4):
                y = 2.1 - i * .85; bad = i in (1, 3); g.disc(4.5, y, .27, C["red"] if bad else C["warm"], a * (.85 + .15 * np.sin(t * 3 + i)), .8)
            r = .5 + .06 * np.sin(t * 2); g.disc(5.75, .1, 1.05, C["ink"], a, .3, .11); g.line([(6.45, -.7), (6.62, -.95)], C["ink"], .2, a)


YS = (2.42, -.05, -2.52)
def name(s): return says(s, -6.65, 2.68, 66)
def score(s, color=GOLD): return says(s, 6.65, 2.55, 104, color, True)


class TwentyScene(Sc):
    sid, T = "s02", T
    def construct(self):
        s = self; m = Tiles(a0=1, arr=0); ill = tag("our own example"); h, big20 = name("an exam"), says("20 questions", 6.65, 2.68, 66, GOLD, True); s.play(m.come(.3), FadeIn(ill), FadeIn(h), FadeIn(big20), run_time=.35); s.play(m.to("arr", 21, rate_func=linear), run_time=1.6); s.on("a1", "20", d=-.1); s.play(bump(big20, 1.1), run_time=.6); s.on("a1", "whoever", d=-.1); h2 = name("the answer key"); s.play(m.to("key", 1), FadeOut(h), run_time=.35); s.play(FadeIn(h2), run_time=.25); s.on("a1", "slipped", d=-.05); s.play(m.to("rim", 1), FadeOut(big20), run_time=.35); kr = says("2 are wrong", 6.65, 2.68, 66, WRONG, True); s.play(FadeIn(kr), run_time=.25)
        s.on("a2", "perfect", d=-.4); s.play(FadeOut(h2), FadeOut(kr), run_time=.2); nm = name("a perfect mind"); s.play(FadeIn(nm), run_time=.25); s.on("a2", "knows", d=-.1); s.play(m.to("k0", 20, rate_func=linear), run_time=1.5); s.on("a2", "score", d=-.1); qm = score("?"); s.play(FadeIn(qm), run_time=.3)
        while s.renderer.time < T["b1"] - .95: s.play(bump(qm, 1.18), run_time=.9)
        s.on("b1", "18", d=-.35); s.play(m.to("p0", 20, rate_func=linear), FadeOut(qm), run_time=.6); n = says("18 points", 6.65, 2.68, 88, INK, True); s.play(FadeIn(n), run_time=.25); s.on("b1", "other", d=-.1); s.play(m.to("focus", 1), run_time=.4); s.on("b1", "wrong", d=.5); s.play(m.to("focus", 0), run_time=.35); s.on("b1", "perfect", d=0); s.play(m.to("s0", 1), run_time=.8); s.on("b1", "90", d=-.4); p = score("90%"); s.play(FadeOut(n), m.to("line", 1), run_time=.2); s.play(FadeIn(p), run_time=.2); s.on("b1", "nothing", d=-.1); s.play(bump(p, 1.12), run_time=.9)
        # ---- the second student, alone and as large
        s.until(T["c1"] - .35); s.play(FadeOut(VGroup(nm, p)), m.to("a0", 0), m.to("line", 0), run_time=.3); n1 = name("knows only 16"); s.play(FadeIn(n1), m.to("a1", 1), run_time=.3); s.on("c1", "16", d=-.6); s.play(m.to("k1", 20, rate_func=linear), run_time=1.1); s.on("c1", "exactly", d=-.2); s.play(m.to("focus", 1), run_time=.4)
        s.on("c2", "wrong", d=-.2); s.play(m.to("p1", 20, rate_func=linear), run_time=1.0); s.on("c2", "total", d=-.2); s.play(m.to("focus", 0), run_time=.25); s.play(m.to("s1", 1), m.to("line", 1), run_time=.55); p = score("90%"); s.on("c2", "90%", d=-.25); s.play(FadeIn(p), run_time=.25); s.play(bump(p, 1.12), run_time=.8)
        # ---- twenty out of twenty
        s.until(T["d1"] - .25); m.set(k2=20., cloth=1.); s.play(FadeOut(VGroup(n1, p)), m.to("a1", 0), m.to("line", 0), run_time=.3); s.play(m.to("a2", 1), run_time=.3); s.on("d1", "20", 0, -.2); n3, p = name("somebody"), score("100%"); s.play(m.to("p2", 20, rate_func=linear), FadeIn(n3), run_time=.6); s.play(FadeIn(p), run_time=.25); s.on("d1", "what", d=0); qm = label("?", 0, -1.25, 200, GOLD).set_z_index(7); s.play(FadeIn(qm), run_time=.3)
        while s.renderer.time < T["e1"] - .9: s.play(bump(qm, 1.15), run_time=.85)
        s.on("e1", "wrong", d=-.35); s.play(m.to("cloth", 0), FadeOut(qm), run_time=.4); s.on("e1", "both", d=-.2); s.play(m.to("focus", 1), run_time=.5)
        # ---- all three
        s.on("e1", "this", d=-.45); s.play(FadeOut(VGroup(n3, p)), m.to("focus", 0), m.to("key", 0), m.to("rim", .0), run_time=.25); m.set(a0=0., a1=0., y0=YS[0], y1=YS[1], y2=-.55, h0=1.0, h1=1.0); m.set(la=-3.4, lb=3.0); H = [VGroup(says(a, -6.65, YS[i] + .62, 48), says(b, 5.1, YS[i] + .58, 64, GOLD, True)) for i, (a, b) in enumerate((("a perfect mind", "90%"), ("knows only 16", "90%"), ("somebody", "100%")))]; s.play(m.to("y2", YS[2]), m.to("h2", 1.), m.to("s2", 1), m.to("a0", 1), m.to("a1", 1), run_time=.5); s.play(*[FadeIn(q) for q in H], m.to("line", 1), run_time=.3); s.on("e1", "least", d=-.2); s.play(bump(H[2][1], 1.2), run_time=.8)
        # ---- how that can happen
        s.until(T["e2"] - .3); w = Ways(); s.swap(w, w.to("a", 1), t=.4); N = [label("luck", -4.5, -1.95, 56, INK), label("faulty book", 0, -1.95, 56, INK), label("saw the key", 4.6, -1.95, 56, INK)]; s.play(FadeIn(N[0]), w.to("roll", -PI), run_time=.9); s.on("e2", "learned", d=0); s.play(w.to("b", 1), FadeIn(N[1]), run_time=.4); s.on("e2", "seen", d=-.2); s.play(w.to("c", 1), FadeIn(N[2]), run_time=.4); s.on("e2", "cant", d=-.1); z = plate("but not: knowing more", 0, -3.05, 60, GOLD, GOLD); s.play(FadeIn(z), run_time=.3); s.close(END, .3)
