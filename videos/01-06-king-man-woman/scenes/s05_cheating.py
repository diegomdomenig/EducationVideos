"""1.6, scene 5: why the rule is needed, and what the arrow adds. The triangle king, landing point, queen is to scale (data/rnn1600_part.json); lamps are real answers."""
from kit import *

T = dict(a1=0.4, a2=6.6, a3=9.1, b1=17.9, b2=20.3, c1=27.9, c2=34.5, d1=41.6, d2=47.9, e1=53.3, e2=56.0)
END = 62.9
MUSIC = [(0, .3), (9, .5), (18, .3), (28, .7), (36, .8), (44, .3), (54, .5), (60, .8)]


class Cheating(Spoken):
    NO, TT = "s05", T
    def construct(self):
        # ---- the riddle
        q = VGroup(label("man is to woman", 0, 1.5, 44), label("as king is to", 0, .75, 44)); e = tile("", 0, -.75, GOLD, 40, 1.05, 3.4); self.play(FadeIn(q), FadeIn(e), run_time=.45); self.on("a1", "you", 1, d=-.2); k = label("king", 0, -.89, 40, GOLD); self.play(FadeIn(k), run_time=.35); self.on("a1", "wouldn't", d=.5); x = pen([[-1.15, -1.1, 0], [-.3, -.8, 0], [1.2, -.4, 0]], 7); self.play(Create(x), run_time=.45)

        # ---- a step to the side
        self.until(T["a2"] - .1); S = A(-1.0, -.6); K2, Q2 = K + S, Q + S; U = 1.12; K2 = A(-1.6, -1.7); g = (Q - K) * U; Q2 = K2 + g; ST = TRUE * U; sky = Sky(self, {"king": K2, "queen": Q2}, dust=.8); N = [sky.called("king", dy=-.68), sky.called("queen", .75, -.1)]; self.add(sky, *N); note = corner("lengths and angle to scale, largest set")
        self.play(*[FadeOut(o) for o in (q, e, k, x)], sky.level(1), *show(*N), FadeIn(note), run_time=.5); u = g / np.linalg.norm(g); way = DashedLine(K2 + .25 * u, Q2 - .25 * u, stroke_width=3.5, color=SOFT, dash_length=.14); self.play(Create(way), run_time=.8)
        self.on("a3", "step"); v = ST / np.linalg.norm(ST); a = arr(K2 + .2 * v, K2 + ST - .26 * v, GOLD, 8, .32); r = ring(K2 + ST); m = K2 + ST * .55; lb = label("man to woman", m[0] - 1.8, m[1], 29, GOLD); self.play(GrowArrow(a), run_time=.8); self.play(FadeIn(r, scale=.4), FadeIn(lb), run_time=.35)
        self.on("a3", "hardly"); th0 = np.arctan2(g[1], g[0]); arc = Arc(.95, th0, np.radians(83.4), arc_center=K2, stroke_color=INK, stroke_width=4); al = label("83°", *(K2 + 1.45 * A(np.cos(th0 + .73), np.sin(th0 + .73)) + A(.05, -.12))[:2], 34); self.play(Create(arc), FadeIn(al), run_time=.7)
        self.on("a3", "closer", d=-.3); d1, d2 = (DashedLine(p, p2, stroke_width=0) for p, p2 in ((K2, K2), (Q2, Q2))); w = (Q2 - K2 - ST); w = w / np.linalg.norm(w); far = Line(K2 + ST + .28 * w, Q2 - .2 * w, stroke_width=3, color=DIM); near = Line(K2 + .2 * v + A(-.2, .0), K2 + ST - .28 * v + A(-.2, 0), stroke_width=9, color=GOLD, stroke_opacity=.55); self.play(Create(far), run_time=.5); self.play(*sky.gold(1, "king"), Create(near), run_time=.5)

        # ---- without the arrow
        self.on("b1", "awkward", d=-.3); self.play(*[FadeOut(o) for o in (near, far, arc, al)], run_time=.4); self.on("b2", "arrow", d=-.1); self.play(*[o.animate.set_opacity(.18) for o in (a, r, lb)], run_time=.4); self.on("b2", "throw", d=-.2); self.play(FadeOut(a, shift=UP * .8), FadeOut(r, shift=UP * .8), FadeOut(lb, shift=UP * .8), FadeOut(way), run_time=.6)
        P = A(-3.2, .1); sky.s["x"] = {k: ValueTracker(z) for k, z in dict(x=P[0], y=P[1], b=0., g=0.).items()}; self.on("b2", "closest", d=-.6); nb = label("closest neighbour", P[0] - .1, P[1] + .38, 30); self.play(*sky.light(1, "x"), FadeIn(nb), run_time=.35); t = Thread(lambda: K2, P, .12); self.add(t); self.play(t.out(), run_time=.4)

        # ---- the wall again
        self.until(T["c1"] - .15); t.clear_updaters(); self.play(*[FadeOut(o) for o in (t, nb, note)], *show(*N, v=0), sky.level(0), run_time=.35); self.remove(sky, *N); wall = Wall(-.35, 0, 6.5); wall.rim = .27; kd = kinds(wall); lz, sm = ANSWERS["lazy"], ANSWERS["rule"]; src = cite("rerun with the authors' largest set, rule on")
        g1, g2 = ValueTracker(0), ValueTracker(0); on = lambda t: np.clip((t.get_value() - WAVE) / .06, 0, 1)
        def step(m, dt=0): p, q = on(g1), on(g2); m.lit = lz * p * (1 - q) + sm * q; m.gold = sm * (1 - lz) * q; m.draw()
        wall.clear_updaters(); wall.add_updater(step); self.add(wall, g1, g2); c1 = VGroup(label("closest", 5.25, 2.35, 28), label("neighbour only", 5.25, 1.95, 28), label("12.7%", 5.25, 1.15, 52, INK, "BOLD")); self.play(FadeIn(kd), FadeIn(src), FadeIn(c1[:2]), run_time=.35); self.play(g1.animate(rate_func=linear).set_value(1.2), run_time=1.5); self.on("c1", "13", d=-.1); self.play(FadeIn(c1[2]), run_time=.3)
        self.on("c1", "while", d=-.1); c2 = VGroup(label("the full sum", 5.25, .1, 28), label("39.6%", 5.25, -.7, 52, GOLD, "BOLD")); self.play(FadeIn(c2[0]), g2.animate(rate_func=linear).set_value(1.2), run_time=1.3); self.play(FadeIn(c2[1]), run_time=.25)
        self.on("c2", "Even", d=.1); g3 = ValueTracker(0); ad = ANSWERS["add only"]; c3 = VGroup(label("adding, without", 5.25, -1.7, 28), label("subtracting", 5.25, -2.1, 28), label("20.1%", 5.25, -2.9, 52, INK, "BOLD")); wall.clear_updaters()
        def step2(m, dt=0): p = on(g3); m.lit = sm * (1 - p) + ad * p; m.gold = sm * (1 - lz) * (1 - p); m.draw()
        wall.add_updater(step2); self.add(g3); self.play(FadeIn(c3[:2]), g3.animate(rate_func=linear).set_value(1.2), c1.animate.set_opacity(.4), c2.animate.set_opacity(.4), run_time=1.6); self.on("c2", "20", d=-.1); self.play(FadeIn(c3[2]), run_time=.3); self.on("c2", "so", d=-.1); self.play(g3.animate(rate_func=linear).set_value(0), c2.animate.set_opacity(1), c3.animate.set_opacity(.4), run_time=1.3)

        # ---- question 3
        self.until(T["d1"] - .1); self.play(*[FadeOut(o) for o in (wall, kd, src, c1, c2, c3)], run_time=.35); qn = question(3, "Compared with what?", .1, 58); self.play(ask(qn)); self.until(T["d2"] - .1); self.play(qn.animate.scale(.62).move_to([0, 2.75, 0]), run_time=.45)
        rows = [("older word vectors (LSA), at best", 16.5, "in the paper"), ("closest neighbour only", 12.7, "not in the paper"), ("the full sum", 39.6, "")]; X = -.2; s4 = cite("Table 2, p. 749, and our rerun"); G = []
        for (s, v, w), y in zip(rows, (1.05, -.55, -2.15)): c = GOLD if v > 30 else INK; b = Rectangle(width=v * .115, height=.62, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([X, y, 0], aligned_edge=LEFT); t1 = label(s, 0, y - .1, 29); t1.shift(RIGHT * (X - .3 - t1.get_right()[0])); G.append((t1, b, words(f"{v}%", 32, c, "BOLD").move_to([X + v * .115 + .2, y, 0], aligned_edge=LEFT), *([words(w, 25, SOFT).move_to([X + v * .115 + 1.75, y, 0], aligned_edge=LEFT)] if w else [])))
        put = lambda g: [FadeIn(g[0]), GrowFromEdge(g[1], LEFT), *[FadeIn(o) for o in g[2:]]]
        self.on("d2", "compare", d=-.3); self.play(*put(G[2]), FadeIn(s4), run_time=.45); self.on("d2", "older", d=-.2); self.play(*put(G[0]), run_time=.5); self.on("d2", "not", d=-.2); self.play(*put(G[1]), run_time=.5)

        # ---- Simpson
        self.until(T["e1"] - .1); sky = Sky(self, {"man": M, "woman": A(-5.0, .9), "king": K, "queen": Q, "Simpson": A(2.3, 2.45)}); N = [sky.called("man", dy=-.68), sky.called("woman"), sky.called("king", dy=-.68), sky.called("queen", .75, -.1)]; sp = sky.called("Simpson", 1.0, -.1, 34); [sky.s[w]["b"].set_value(.10) for w in ("man", "woman", "king")]; sky.s["Simpson"]["b"].set_value(.75); self.play(*[FadeOut(o) for o in (qn, s4, *[z for g in G for z in g])], run_time=.35); self.add(sky, *N, sp); R0 = A(.55, 1.25); r = ring(R0); sw = Switch(2.95, -1.95, True); note = corner("illustration: star positions"); s5 = cite("second-largest set, 640 numbers a word"); self.play(sky.level(1), *show(*N), FadeIn(r), FadeIn(sw), FadeIn(note), FadeIn(s5), run_time=.5)
        t = Thread(lambda: R0, Q); self.add(t); self.on("e2", "king", d=-.2); self.play(t.out(.35), run_time=.8); self.play(*t.to(A(3.0, 1.9)), run_time=.6); self.on("e2", "Simpson", d=-.3); self.play(*t.to(sky.at("Simpson")), t.out(1), *sky.light(1.1, "Simpson"), *sky.gold(1, "Simpson"), *show(sp), run_time=.3, rate_func=rush_into); g = Circle(.2, color=GOLD, stroke_width=4).move_to(sky.at("Simpson")); self.play(g.animate.scale(6).set_stroke(opacity=0), run_time=.9); self.remove(g)
        rk = VGroup(label("Simpson  0.316", -3.2, -2.75, 30, GOLD), label("queen  0.306", -3.2, -3.25, 30)); self.play(FadeIn(rk), run_time=.35); self.until(END - .4); t.clear_updaters(); self.play(*[FadeOut(o) for o in (t, r, sw, note, s5, rk)], *show(*N, sp, v=0), sky.level(0), run_time=.4); print("animations:", self.renderer.num_plays)
