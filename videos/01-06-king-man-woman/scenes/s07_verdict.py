"""1.6, scene 7: the verdict, the arrows at their real angles (data/rnn1600_part.json), the three questions, and the way into 1.7."""
from kit import *

T = dict(a1=0.5, a2=5.0, a3=11.7, b1=19.7, b2=27.6, b3=34.2, b4=37.4, c1=46.3, c2=50.9, d1=53.8, d2=56.3, d3=64.6)
END = 70.0
MUSIC = [(0, .4), (10, .6), (20, .4), (30, .2), (36, .6), (44, .9), (52, .4), (60, .2), (66, .5)]
J = json.loads((DATA / "rnn1600_part.json").read_text())["agreement of man-woman with other pairs"]; DEG = {k: float(np.degrees(np.arccos(v))) for k, v in J.items()}


class Verdict(Spoken):
    NO, TT = "s07", T
    def construct(self):
        # ---- the sum on the sky, with the step to scale, so the circle lands by "king"
        R0, WO = K + TRUE, M + TRUE; sky = Sky(self, {"man": M, "woman": WO, "king": K, "queen": Q}); N = [sky.called("man", dy=-.68), sky.called("woman", -.95, -.1), sky.called("king", dy=-.68), sky.called("queen", .75, -.1)]; self.add(sky, *N); note = corner("lengths and angle to scale, largest set"); Y = 2.75
        e = [label("king − man + woman", -1.6, Y, 48), label("=", 1.95, Y, 48, GOLD), label("queen", 3.5, Y, 48)]; v = TRUE / np.linalg.norm(TRUE); a1 = arr(M + .2 * v, WO - .2 * v, GOLD, 7, .28); a2 = arr(K + .2 * v, R0 - .26 * v, GOLD, 7, .28); r = ring(R0)
        self.play(sky.level(1), *show(*N), *[FadeIn(o) for o in (*e, note)], run_time=.45); self.play(GrowArrow(a1), run_time=.6); self.on("a1", "plus"); self.play(GrowArrow(a2), run_time=.5); self.play(FadeIn(r, scale=.4), run_time=.3); self.on("a1", "queen", d=.1); qm = label("really?", 1.95, Y - .7, 32, GOLD); self.play(FadeIn(qm, shift=UP * .1), run_time=.3)
        self.on("a2", "Not", d=.1); self.play(e[1].animate(rate_func=rush_into).shift(DOWN * 7.4).rotate(-1.4), FadeOut(qm), run_time=.8); self.remove(e[1]); th = Thread(lambda: R0, K, .2); self.add(th); self.on("a2", "nearest", d=-.2); self.play(FadeOut(a2), th.out(), run_time=.5); self.play(*sky.gold(1, "king"), run_time=.3)
        self.on("a2", "three", d=-.1); X = [pen([[c[0] - .62, c[1] - .10, 0], [c[0], c[1] + .02, 0], [c[0] + .62, c[1] + .08, 0]], 6) for c in (n.get_center() for n in N[:3])]; self.play(LaggedStart(*[Create(x) for x in X], lag_ratio=.3), *sky.gold(0, "king"), *sky.light(.3, "man", "woman", "king"), th.out(.3), run_time=.8); self.play(*th.to(Q), run_time=.3); self.play(th.out(), *sky.gold(1, "queen"), run_time=.3, rate_func=rush_into)
        self.on("a3", "very", d=-.2); vc = label("is very close to", 1.35, Y, 38, GOLD); self.play(e[0].animate.shift(LEFT * 1.75), e[2].animate.shift(RIGHT * 1.0), FadeIn(vc), run_time=.6); self.on("a3", "number", d=-.2); m = VGroup(label("39.6% in the paper", .8, -2.85, 34), label("39.6% in our rerun", 4.75, -2.85, 34, GOLD)); self.play(FadeIn(m), run_time=.4)

        # ---- the flat figure
        self.until(T["b1"] - .1); th.clear_updaters(); self.play(*[FadeOut(o) for o in (e[0], e[2], vc, m, th, r, a1, note, *X)], *show(*N, v=0), *sky.light(0, *sky.s), sky.level(.6), run_time=.4); self.remove(*N); O = A(-2.2, -2.75); pg = sheet(9.4, 6.4).move_to([0, .1, 0]); W = "#3B5B8C"; d0 = np.array([np.cos(.52), np.sin(.52), 0]); f1, f2 = arr(A(-3.2, .6), A(-3.2, .6) + 2.6 * d0, W, 10, .36), arr(A(-.2, -1.9), A(-.2, -1.9) + 2.6 * d0, W, 10, .36); tx = VGroup(*[ink(s, x, y, 28, "SEMIBOLD") for s, x, y in (("MAN", -3.45, .15), ("WOMAN", -.5, 2.15), ("KING", -.45, -2.4), ("QUEEN", 2.6, -.35))]); src = cite("redrawn from Figure 2, p. 749")
        self.play(FadeIn(pg, shift=UP * .3), FadeIn(src), run_time=.45); self.play(GrowArrow(f1), GrowArrow(f2), FadeIn(tx), run_time=.7); self.on("b1", "flat", d=-.1); fl = ink("flat", 2.9, 2.45, 40, "BOLD", WRONG); self.play(FadeIn(fl, scale=1.2), run_time=.3)
        self.on("b1", "Thursday", d=-.3); D = VGroup(glow_dot(A(-.4, .3), .17), label("Thursday", -2.2, .12, 48), glow_dot(A(.4, .1), .17), label("cheese", 1.95, -.08, 48)); G = VGroup(pg, f1, f2, tx, fl); self.play(FadeOut(G), FadeOut(src), sky.level(1), FadeIn(D), run_time=.45); self.on("b1", "flat", 1, d=-.1); self.play(D[0].animate.shift(LEFT * 2.6), D[1].animate.shift(LEFT * 2.6), D[2].animate.shift(RIGHT * 2.6), D[3].animate.shift(RIGHT * 2.6), run_time=1.0)

        # ---- a protractor
        self.until(T["b2"] - .05); s2 = cite("angles measured in the largest set, 1,600 numbers a word"); rad = 5.0; P = lambda deg, q=rad: O + q * A(np.cos(np.radians(deg)), np.sin(np.radians(deg))); rim = Arc(rad, 0, PI / 2, arc_center=O, stroke_color=DIM, stroke_width=2.5); tk = VGroup(*[Line(P(t, rad - (.22 if t % 30 == 0 else .12)), P(t), stroke_width=2, color=DIM) for t in range(0, 91, 10)]); base = arr(O, P(0, 4.7), INK, 9, .34); bl = label("man to woman", O[0] + 2.4, O[1] - .55, 32); kq = arr(O, P(0, 4.7), GOLD, 9, .34); ra = DashedLine(O, P(90), stroke_width=2.5, color=DIM, dash_length=.12)
        self.play(FadeOut(D), sky.level(0), *[FadeIn(o) for o in (rim, tk, base, bl, ra, s2)], run_time=.45); self.remove(sky); an = ValueTracker(0); kq = always_redraw(lambda: arr(O, P(an.get_value(), 4.7), GOLD, 9, .34)); self.on("b2", "step", d=-.2); self.play(FadeIn(kq), run_time=.3); self.play(an.animate(rate_func=smooth).set_value(DEG["king queen"]), run_time=max(1.6, self.t("b2", "angle", d=.1) - self.renderer.time)); kl = VGroup(label("king to queen", -4.0, 2.05, 32, GOLD), label("83°", -4.0, 1.2, 44, GOLD, "BOLD")); self.play(FadeIn(kl), run_time=.35)
        self.on("b3", "chance", d=-.3); ch = label("could be chance", -4.0, .4, 28, SOFT); self.play(FadeIn(ch), run_time=.35)
        rest = sorted((v, k) for k, v in DEG.items() if k != "king queen"); dots = [Dot(P(v), .085, color=INK) for v, k in rest]; self.on("b4", "he", d=-.3); hs = arr(O, P(DEG["he she"], 4.7), INK, 7, .3); hl = label("he to she  72°", *(P(DEG["he she"], 5.3) + A(1.7, -.05))[:2], 32); self.play(GrowArrow(hs), FadeIn(hl), FadeIn(dots[0]), run_time=.6)
        self.on("b4", "every", d=-.1); lst = typed([f"{k.replace(' ', ' to ')}  {v:.0f}°" for v, k in rest[1:]], 3.3, 1.15, 25, .45, SOFT); lst.shift(DOWN * .1); self.play(LaggedStart(*[AnimationGroup(FadeIn(d, scale=2), FadeIn(t)) for d, t in zip(dots[1:], lst)], lag_ratio=.25), run_time=2.0); self.on("b4", "direction", d=-.3); sect = AnnularSector(0, rad, np.radians(90 - rest[0][0]), np.radians(rest[0][0]), arc_center=O, stroke_width=0, fill_color=GOLD, fill_opacity=.13); self.play(FadeIn(sect), FadeOut(ch), run_time=.6)

        # ---- three questions
        self.until(T["c1"] - .1); kq.clear_updaters(); self.play(*[FadeOut(o) for o in (rim, tk, base, bl, ra, s2, kq, kl, hs, hl, lst, sect, *dots)], run_time=.4); Qs = [question(n, s, y, 50) for n, s, y in ((1, "What was actually measured?", 1.75), (2, "What wasn't allowed?", 0), (3, "Compared with what?", -1.75))]; x0 = min(q[0].get_left()[0] for q in Qs); [q.shift(RIGHT * (x0 - q[0].get_left()[0])) for q in Qs]
        for q, (w, n) in zip(Qs, (("what", 0), ("what", 1), ("compared", 0))): self.on("c1", w, n, d=-.25); self.play(ask(q, .85))

        # ---- the network behind the vectors
        self.until(T["d1"] + .2); self.play(*[FadeOut(q) for q in Qs], run_time=.4); rng = np.random.default_rng(2); cell = lambda x, y, v, w=.2, h=.5: Rectangle(width=w, height=h, stroke_width=0, fill_color=INK, fill_opacity=float(v)).move_to([x, y, 0]); rows = VGroup(*[VGroup(*[cell(-5.9 + .24 * k, 1.8 - .75 * j, v) for k, v in enumerate(rng.beta(.8, 1.5, 50))]) for j in range(5)]); self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.12), run_time=.7)
        self.on("d2", "network", d=-.4); bx = VGroup(RoundedRectangle(width=3.0, height=1.5, corner_radius=.2, stroke_color=INK, stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([0, .1, 0]), label("network", 0, -.02, 34)); self.play(*[r.animate.scale(.1).move_to([0, .1, 0]).set_opacity(0) for r in rows], FadeIn(bx), run_time=.6); self.remove(rows)
        ws = "the ferret that the cat saw chased the dog".split(); tl = VGroup(); x = 0
        for w in ws: t = tile(w, 0, -2.2, GOLD if w == "ferret" else INK, 30); t.shift(RIGHT * (x - t.get_left()[0])); x = t.get_right()[0] + .14; tl.add(t)
        tl.shift(RIGHT * (-tl[0].get_center()[0])); mem = [Circle(.2, stroke_color=INK, stroke_width=2, fill_color="#FFF6DC", fill_opacity=.1).move_to([-1.75 + .5 * k, 2.55, 0]) for k in range(8)]; cs = RoundedRectangle(width=4.5, height=.85, corner_radius=.2, stroke_color=DIM, stroke_width=3).move_to([0, 2.55, 0]); ml = label("its memory", -3.55, 2.45, 30, SOFT); up = CurvedArrow(A(1.6, .3), A(2.4, 2.4), angle=1.3, color=GOLD, stroke_width=5, tip_length=.24); dn = CurvedArrow(A(-2.4, 2.1), A(-1.6, .3), angle=1.3, color=GOLD, stroke_width=5, tip_length=.24); inn = arr([0, -1.75], [0, -.75], DIM, 6, .24)
        home = [t.get_center().copy() for t in tl]; tok = [h[0] for h in home]; n = len(ws); go = ValueTracker(0)
        def slide(g, dt=0):
            for t, h in zip(g, home): t.move_to(h + LEFT * go.get_value()); t.set_opacity(float(np.clip((t.get_left()[0] + 6.9) / 1.3, 0, 1)))
        self.play(FadeIn(tl), FadeIn(inn), run_time=.35); tl.add_updater(slide); self.add(tl, go); t0 = self.renderer.time; T1 = self.t("d3") - .1
        shown = False
        for k in range(n):
            goal = t0 + (T1 - t0) * (k + 1) / n; v = rng.beta(.7, .9, 8); extra = []
            if not shown and self.renderer.time > self.t("d2", "carries", d=-.6): shown = True; extra = [FadeIn(o) for o in (cs, *mem, ml, up, dn)]
            rt = max(.25, goal - self.renderer.time - .1); mv = go.animate.set_value(tok[k] - tok[0])
            if extra: self.play(mv, *extra, run_time=min(rt, .5))
            else: self.play(mv, *([m.animate.set_fill(opacity=float(q)) for m, q in zip(mem, v)] if shown else []), run_time=min(rt, .5))
            self.until(goal)
        self.until(T["d3"] + .1); fl = SurroundingRectangle(cs, color=GOLD, stroke_width=5, buff=.05, corner_radius=.22); self.play(Create(fl), *[m.animate.set_fill(opacity=1) for m in mem], run_time=.7); self.until(END - 3.0); tl.clear_updaters(); self.out(t=.4); endcard(self, "The Suitcase Problem", END); print("animations:", self.renderer.num_plays)
