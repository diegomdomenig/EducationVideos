"""12.6, scene 3: a third door, so that nobody has to believe the notes."""
from kit import *

T = dict(a1=0.4, b1=9.6, c1=18.7, d1=32.2)
END = 43.9
MUSIC = [(0, .25), (7.5, .1), (9.5, .45), (18, .25), (31, .3), (42, .4)]
WITH, WITHOUT = Word("with the story", 54, CREAM), Word("without it", 54, CREAM); P11, P1 = Word("11 points", 76, DARK), Word("1 point", 76, CREAM)


class Third(S):
    T, sid = T, "s03_third"
    def construct(self):
        def recall(m, c, v):                                 # the dark glass column of 7.8, beside the page of notes
            t = m.time; study(m, c, 1, -20, 1, False); g = ease(0, 1, v["gap"]); X = lerp(2.4, 3.55, g); glow(c, X, .3, 5, "#FFD257", .5); paper(c, X, .35, 5.0, 5.4, 1, 1, .015); [squiggle(c, X - 2.0, 2.3 - .62 * i, 4.0 - .7 * (i % 3 == 2), i, .9) for i in range(7)]
            x = lerp(-2.0, -3.6, g); box(c, x + .12, .2, 4.2, 5.9, .5, "#1A0C10", .35); box(c, x, .3, 4.2, 5.9, .5, "#2B2034", 1, "#C9A98C", .09)
            for i in range(26): u, w, q = U[i][:3]; a = .25 + .5 * abs(np.sin(t * (.6 + w) + 9 * q)); disc(c, x - 1.7 + 3.4 * u, -2.3 + 5.2 * ((w + .05 * t * (1 + q)) % 1), .05 + .10 * q, "#D9B8A8", a * .8)
            poly(c, [(x - 1.7, 2.9), (x - 1.0, 2.9), (x - 1.9, -1.5), (x - 1.9, .4)], "#FFFFFF", .10)
        def build(m, c, v):
            t = m.time; u = v["env"]; three(m, c, (1, 0, 0), (v["op"],) * 3, v["b"], ({}, {}, {}), clip(v["mk"]))
            0 < v["b"] < .97 and [back(c, x, -3.0, .72, k, "#6B4A33", t + s, s, .5 + .5 * np.sin(7 * t + s), "#FBF1DC") for s, x, k in ((1, -1.55, "#A85A55"), (-1, 1.55, "#6E8B5B"))]
            if u > 0: q = ease(0, 1, u); s = ease(0, 1, u - 1); [envelope(c, d * TX * s, lerp(-5.5, -3.3, q) + .95 * s, .85 - .30 * s, .06 * d) for d in (-1, 0, 1)]
        def bars3(m, c, v):
            three(m, c, (1, 0, 0), (1, 1, 1), 1, ({}, {}, {}), 1, 1); [barsin(c, x + .42, h * PCT * ease(0, 1, v["b"] - i), .8, clip(8 * (v["b"] - i))) for i, (x, h) in enumerate(((-TX, 8), (0, 2), (TX, 0)))]
        def gap(m, c, v):                                    # the gap between the two doors, with the story and without it
            t = m.time; study(m, c, 1, -20, 1, False); g = ease(0, 1, v["w"]); scroll(c, -4.4, 3.2, 3.6, 5.2, 1 - .93 * ease(0, 1, v["roll"])); r = ease(0, 1, v["roll"]); [squiggle(c, -5.8, 2.4 - .6 * i, 2.8, i, clip(1 - 2.2 * r)) for i in range(6)]
            for i, (w, n, L) in enumerate(((WITH, 11, P11), (WITHOUT, 1, P1))):
                y = 1.55 - 2.55 * i; a = ease(0, 1, v["w"] if i == 0 else v["wo"]); sign(c, w, -.10 + w.w / 2, y + .95, a); rect(c, -.38 + .57 * n * a / 2 + .06, y - .26, .57 * n * a, 1.0, "#1A0C10", .3); rect(c, -.38 + .57 * n * a / 2, y - .2, .57 * n * a, 1.0, "#FFFFFF"); i == 0 and L.draw(c, 2.75, y - .2, 1, clip(2 * a - 1)); i and sign(c, L, 2.6, y - .2, clip(2 * a - 1))
        def shelves(m, c, v):
            t = m.time; k = lerp(1.0, 1.10, v["z"]); c.scale(k, k); lay(m, c, still(m, "library", _lib, 1.2)); glow(c, 0, 1, 8, "#FFE7B0", .35)
            for i, (x, y) in enumerate(((-4.7, 1.55), (4.6, 1.75), (-3.2, -1.0), (3.4, -.9))):
                a = ease(0, 1, v["open"] - .5 * i)
                if a > .01:
                    with at(c, x, y + .06 * np.sin(1.4 * t + i), 1.12 * a, .05 * np.sin(t + i)): glow(c, 0, 0, 2.4, "#FFF6DC", .6); poly(c, [(-1.5, -.75), (0, -.9), (0, .85), (-1.5, 1.0)], CREAM); poly(c, [(1.5, -.75), (0, -.9), (0, .85), (1.5, 1.0)], "#F3E3C2"); line(c, [(0, -.9), (0, .85)], .04, "#B98F5C"); [fillarch(c, d * .72, -.45, .62, 1.05, OAK if d > 0 else "#D9A03A") for d in (-1, 1)]; box(c, 0, -.42, .34, .55, .16, [ROSE, "#6E8B5B", "#8A6AA0", APRI][i]); disc(c, 0, .02, .17, "#5A3A2C")
            heron(c, -.5, -3.0, 1.45, t, 1, look=.5 + .3 * np.sin(.8 * t), lit=.3); _desk(c, -3.0)
        def _lib(c):
            rect(c, 0, 0, 18, 11, "#54301F"); r = np.random.default_rng(5)
            for j in range(6):
                y = -4.3 + 1.55 * j; rect(c, 0, y - .08, 18, .17, "#A9713F"); x = -8.8
                while x < 8.8: w = r.uniform(.22, .48); h = r.uniform(.9, 1.32); rect(c, x + w / 2, y + h / 2, w - .04, h, mix([ROSE, LEAF, MUST, "#8A6AA0", APRI, CREAM, "#A85A55"][r.integers(7)], "#54301F", .22)); rect(c, x + w / 2, y + h * .75, w - .04, .06, "#FFF3D0", .5); x += w
            [rect(c, x, 0, .3, 11, "#8A5733") for x in (-6.2, 0, 6.2)]
        P = Painted(recall, gap=0.); a, b = plate("what made it act", -2.0, -3.2, 42), plate("what it wrote", 2.4, -3.2, 42); self.add(P, b); self.on("a1", "writes", d=-.2); self.on("a1", "made", d=-.3); self.play(P.to("gap", 1), b.animate.shift(RIGHT * 1.15), FadeIn(a.shift(LEFT * 1.6)), run_time=.8); self.on("a1", "check", d=-.2); q = big("?", 0, .5, 150, CREAM); q[0].set_stroke(NIGHT, 0); self.play(FadeIn(q), run_time=.3)
        self.until(T["b1"] - .3); Q = Painted(build, b=0., mk=0., op=0., env=0.); tg = tag(); self.out(a, b, q); self.swap([P], [Q, tg]); self.play(Q.to("b", 1, rate_func=linear), run_time=1.6); self.on("b1", "answers", d=-.2); self.play(Q.to("mk", 1), run_time=.3); h = plate("marked, not trained on", 0, -3.2, 46); self.on("b1", "nobody", d=-.3); self.play(FadeIn(h), run_time=.3); self.on("b1", "if", d=-.1); self.play(Q.to("op", 1), FadeOut(h), run_time=.5); self.remove(h); self.play(Q.to("env", 1), run_time=.5); self.play(Q.to("env", 2), run_time=.9)
        self.on("b1", "give", d=-.3); w = plate("Does it say yes here too?", 0, -3.3, 42); self.play(FadeIn(w), run_time=.3)
        self.until(T["c1"] - .2); self.out(w, tg); B = Painted(bars3, b=0.); s = src("read off Figure 3, Sheshadri et al. 2025"); self.swap([Q], [B]); self.play(FadeIn(s), run_time=.2); h = [plate("training", -TX, -2.8, 32, LAMP), plate("marks only", 0, -2.8, 32), plate("no marks", TX, -2.8, 32)]; self.play(*[FadeIn(q) for q in h], run_time=.3); n = [plate("about 8%", -TX + .42, .0, 42), plate("about 2%", .42, -1.2, 42), plate("0%", TX + .42, -1.7, 40)]
        self.play(B.to("b", 1), run_time=.7); self.play(FadeIn(n[0]), run_time=.2); self.on("c1", "almost", d=-.3); self.play(B.to("b", 2), run_time=.5); self.play(FadeIn(n[1]), run_time=.2); self.on("c1", "no", d=-.2); self.play(B.to("b", 3), FadeIn(n[2]), run_time=.4)
        self.on("c1", "first", d=-.5); self.out(s, *h, *n); G = Painted(gap, w=0., wo=0., roll=0.); s = src("Greenblatt et al. 2024, Table 1"); self.swap([B], [G, s]); h = plate("extra yeses behind the training door", 0, -2.95, 42); self.play(G.to("w", 1), FadeIn(h), run_time=.8); self.on("c1", "left", d=-.3); self.play(G.to("roll", 1), run_time=.7); self.on("c1", "gap", d=-.1); self.play(G.to("wo", 1), run_time=.6)
        self.until(T["d1"] - .3); self.out(s, h); L = Painted(shelves, open=0., z=0.); tg = tag(); self.swap([G], [L, tg]); self.play(L.to("z", .4, rate_func=linear), run_time=self.left("d1", "read")); self.play(L.to("open", 2.5), L.to("z", .7), run_time=2.6); self.play(L.to("z", 1, rate_func=linear), run_time=self.left("d1", "answer")); h = plate("the same answer either way", 0, 3.3, 52); self.play(FadeIn(h), run_time=.3); self.close(END)
