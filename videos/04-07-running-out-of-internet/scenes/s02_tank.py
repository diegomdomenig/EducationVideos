"""4.7, scene 2: the tank of good text, what single models have read, and how little we know about the level."""
from kit import *

T = dict(a1=0.3, b1=4.6, c1=21.7, d1=38.8, e1=50.5, f1=60.1)
END = 69.5
MUSIC = [(0, .35), (6, .7), (22, .55), (40, .5), (52, .55), (64, .75), (70, .3)]


def feed(m, c, v):
    """One model writes, another reads."""
    t = m.time; mini(c, -4.4, -2.1, 4.2, 1, .5 + .2 * np.sin(3 * t), 2); mini(c, 4.4, -2.1, 4.2, 1, .5 + .2 * np.sin(3 * t + 1), 3)
    for k in range(9): u = (t * .22 + k / 9) % 1; o = clip01(u * 8) * clip01((1 - u) * 8); page(c, mix(-3.0, 3.0, u) - .45, -.65 + 1.1 * np.sin(np.pi * u) + .12 * np.sin(5 * u + k), .9, 1.2, 20 + k, o, 7)


class Tank(S):
    T, sid = T, "s02_tank"
    def construct(self):
        F = Painted(feed, live=True, a=0.); self.add(F); self.play(F.to("a", 1), run_time=.3); self.on("a1", "why", d=-.1); q = label("why?", 0, 2.3, 60, GOLD, "BOLD"); self.play(FadeIn(q, scale=1.2), run_time=.35)
        # ---- the tank fills, and four fifths of it drain away
        Y = lambda t, z: FOOT + t * UNIT * z; K = Painted(tank, live=True, **(TANK | dict(a=0., level=2., zoom=.29))); self.until(self.T["b1"] - .15); self.add(K); self.play(F.to("a", 0), FadeOut(q), K.to("a", 1), run_time=.4); self.remove(F); s = src("Villalobos et al. (Epoch AI), June 2024: an estimate"); self.play(FadeIn(s), run_time=.3)
        self.on("b1", "epoc", d=0.); self.play(K.to("level", 510, rate_func=rate_functions.ease_in_out_sine), run_time=self.left("b1", "trillion", d=0, least=1.5)); l1 = plate("500 trillion tokens", 0, 2.75, 40); l2 = plate("pages that a search engine finds", 0, 1.84, 26, SOFT); self.play(FadeIn(l1), FadeIn(l2), run_time=.3)
        self.on("b1", "most", d=-.1); self.play(K.to("rough", 1), run_time=.4); self.play(FadeOut(l1), FadeOut(l2), K.to("level", 100, rate_func=rate_functions.ease_in_out_sine), run_time=2.6); self.play(K.to("rough", 0), K.to("zoom", 1), run_time=1.6); self.on("b1", "100", d=-.3); l3 = plate("100 trillion tokens", 0, 2.68, 44, GOLD); l4 = plate("worth learning from", 0, 1.70, 28, SOFT); self.play(FadeIn(l3), FadeIn(l4), run_time=.35)
        # ---- the towers
        self.until(self.T["c1"] - .1); by = tag("tokens read, as stated by the makers"); self.play(FadeOut(l3), FadeOut(l4), FadeIn(by), run_time=.35)
        def name(l1_, l2_, x, t): y = Y(t, 1) + .53; return VGroup(plate(l1_, x, y + .88, 32, INK, INK), plate(l2_, x, y, 32, GOLD, INK))
        n0, n1, n2 = name("GPT-3", "0.3 trillion", -3.4, .3), name("Llama 3", "15 trillion", -.55, 15), name("DeepSeek-V4", "33 trillion", 2.55, 33); self.on("c1", "gpt", d=-.2); self.play(K.to("t0", 1), FadeIn(n0[0]), run_time=.5); self.on("c1", "300", d=-.2); self.play(FadeIn(n0[1]), run_time=.3); self.on("c1", "hardly", d=-.1); ar = Arrow(A(-5.4, Y(.3, 1) + .05), A(-4.15, Y(.3, 1) + .03), color=GOLD, stroke_width=6, buff=0, max_tip_length_to_length_ratio=.3).set_z_index(10); self.play(GrowArrow(ar), run_time=.4)
        self.on("c1", "lama", d=-.3); self.play(K.to("t1", 1), FadeIn(n1[0]), FadeOut(ar), run_time=.8); self.play(FadeIn(n1[1]), run_time=.3); self.on("c1", "2026", d=-.1); self.play(K.to("t2", 1), run_time=1.1); self.play(FadeIn(n2), run_time=.3); self.on("c1", "third", d=-.5)
        br = VGroup(*[DashedLine(A(-5.5, Y(33 * k, 1)), A(5.5, Y(33 * k, 1)), color=INK, stroke_width=3, dash_length=.14) for k in (1, 2)]).set_z_index(3); fr = plate("a third", 4.95, Y(33, 1) + .36, 28, INK); self.play(Create(br), FadeIn(fr), run_time=.6)
        # ---- nobody knows the level
        self.until(self.T["d1"] - .05); self.play(*[FadeOut(x) for x in (n0, n1, n2, br, fr, by)], run_time=.35); self.on("d1", "but", d=-.1); r = plate("their range, 95%", 0, 3.45, 27, SOFT); self.on("d1", "20", d=-1.1); self.play(K.to("level", 22), K.to("rough", .6), FadeIn(r), run_time=1.1); v1 = plate("22 trillion", -3.6, Y(22, 1) + .65, 36, GOLD); self.play(FadeIn(v1), run_time=.25); self.on("d1", "almost", d=-.5); self.play(FadeOut(v1), K.to("level", 490), K.to("zoom", .29), run_time=1.15); v2 = plate("490 trillion", 0, 1.9, 40, GOLD); self.play(FadeIn(v2), run_time=.25)
        self.on("d1", "last", d=-1.0); self.play(FadeOut(v2), K.to("level", 22), K.to("zoom", 1), run_time=1.3); dr = plate("DeepSeek-V4", 2.3, Y(33, 1) + .42, 27); self.play(FadeIn(dr), run_time=.25); self.on("d1", "taller", d=-.2); pt = Arrow(A(4.4, Y(22, 1)), A(4.4, Y(33, 1)), color=WRONG, stroke_width=9, buff=0, max_tip_length_to_length_ratio=.4).set_z_index(10); self.play(GrowArrow(pt), run_time=.4)
        # ---- rereading
        self.until(self.T["e1"] - .1); self.play(FadeOut(dr), FadeOut(pt), FadeOut(r), K.to("level", 100), K.to("rough", 0), K.to("zoom", .47), *[K.to(f"t{k}", 0) for k in range(3)], run_time=.9); h1 = plate("the same text", 0, Y(50, .47) - .05, 27); h2 = plate("read again", 0, Y(150, .47), 27); h3 = plate("and again", 0, Y(250, .47), 27); self.play(FadeIn(h1), run_time=.25); self.on("e1", "same", d=-.1); self.play(K.to("g2", 1), FadeIn(h2), run_time=.7); self.play(K.to("g3", 1), FadeIn(h3), run_time=.7); big = plate("“300 trillion”", 0, 3.5, 34, GOLD); self.on("e1", "3", d=-.1); self.play(FadeIn(big), run_time=.3); s2 = src("Muennighoff et al. 2023"); self.on("e1", "4", d=-.3); self.play(FadeOut(s), FadeIn(s2), run_time=.3); self.play(pop(VGroup(h2, h3), 1.08, .8))
        # ---- a trickle and a flood
        self.until(self.T["f1"] - .2)
        def streams(m, c, v):
            t = m.time; surf = Y(K["level"], K["zoom"])
            for k in range(3): u = (t * .5 + k / 3) % 1; x, y = -3.4, mix(3.2, surf, u ** 1.4); page(c, x - .14, y, .28, .37, 5 + k, v["p"] * clip01((1 - u) * 6), 4)
            if v["q"] > .01:
                mini(c, 3.3, 1.75, 2.0, v["q"], .7 + .2 * np.sin(9 * t), int(t * 6) % 40); r_ = np.random.default_rng(3)
                for k in range(130): ph, dx, a_ = r_.random(3); u = (t * 1.0 + ph) % 1; y = mix(1.75, surf, u ** 1.3); s_ = .42; page(c, 3.3 + (dx - .5) * (1.1 + 1.5 * u) - .2, y - .5, s_, s_ * 1.3, k, v["q"] * clip01(u * 9) * clip01((1 - u) * 9), 4)
        Z = Painted(streams, z=-4, live=True, p=0., q=0.); self.add(Z); self.play(*[FadeOut(x) for x in (h1, h2, h3, big, s2)], K.to("g2", 0), K.to("g3", 0), K.to("zoom", .75), Z.to("p", 1), run_time=.6); w1 = plate("people", -3.4, 3.4, 30); self.play(FadeIn(w1), run_time=.2); self.on("f1", "model", d=-.3); w2 = plate("a model", 1.3, 2.7, 30); self.play(Z.to("q", 1), FadeIn(w2), run_time=.4); self.on("f1", "natural", d=-.3); self.play(K.to("level", 132, rate_func=linear), K.to("rough", .5), run_time=self.left("f1", "what", d=-.1)); qq = label("?", 0, -.4, 170, GOLD, "BOLD").set_z_index(20); self.play(FadeIn(qq, scale=1.3), run_time=.4); self.play(pop(qq, 1.12, 1.)); self.close(END)
