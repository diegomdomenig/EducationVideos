"""1.6, scene 3: the sum, run with the authors' largest set. Lengths, angles and rankings from data/; other positions invented."""
from kit import *

T = dict(a1=0.4, a2=5.0, a3=9.3, b1=17.0, b2=23.6, c1=28.3, c2=29.7, d1=37.3, d2=40.0, d3=46.5, e1=51.2)
END = 63.1
MUSIC = [(0, .4), (12, .6), (20, .2), (24, 0), (26, .7), (34, .3), (45, .4), (50, .9), (58, .5)]


class Run(Spoken):
    NO, TT = "s03", T
    def construct(self):
        rng = np.random.default_rng(1); src = cite("word vectors: Mikolov's RNNLM page, 82,390 words each"); X0 = -4.4
        def rows(n, y, h, w, op): return VGroup(*[Rectangle(width=w / 60 * .86, height=h / 7 * .8, stroke_width=0, fill_color=INK, fill_opacity=op * float(v)).move_to([X0 + w * (i + .5) / 60 * 1., y + h / 2 - h * (j + .5) / 7, 0]) for j in range(7) for i, v in enumerate(rng.beta(.8, 1.5, 60)[:n])])
        sets = VGroup(*[VGroup(rows(n, y, 1.35, 9.6, .85), label(s, -5.6, y - .12, 38, INK, "BOLD")) for n, y, s in ((3, 2.15, "80"), (24, .25, "640"), (60, -1.65, "1,600"))]); cap = label("numbers for each word", -4.4 + 1.7, 3.35, 24, DIM); cap.align_to(sets[0][0], LEFT)
        self.play(FadeIn(cap), FadeIn(src), LaggedStart(*[FadeIn(s) for s in sets], lag_ratio=.5), run_time=1.5); self.on("a2", "largest"); self.play(sets[0].animate.set_opacity(.12), sets[1].animate.set_opacity(.12), run_time=.5); fr = SurroundingRectangle(sets[2], color=GOLD, stroke_width=4, buff=.16, corner_radius=.1); self.play(Create(fr), run_time=.6)

        # ---- one row at a time
        self.until(T["a3"] - .1); self.play(*[FadeOut(o) for o in (sets, fr, cap)], run_time=.35); VAL = {w: rng.uniform(-1, 1, 44) for w in ("king", "man", "woman")}; VAL["sum"] = VAL["king"] - VAL["man"] + VAL["woman"]
        def row(w, y, sign, col=INK): v = np.clip(.12 + .5 * (VAL[w] / (1.7 if w == "sum" else 1) + 1) * .9, .05, 1); return VGroup(label(sign, -5.95, y - .15, 46, col, "BOLD"), typed([w if w != "sum" else "the sum"], -5.45, y - .12, 34, 0, col)[0], *[Rectangle(width=.165, height=.62, stroke_width=0, fill_color=col, fill_opacity=float(q)).move_to([-3.45 + .215 * k, y, 0]) for k, q in enumerate(v)], label("…", 6.25, y - .05, 34, col))
        a, b, c, d = row("king", 2.4, " "), row("man", 1.2, "−"), row("woman", 0, "+"), row("sum", -1.75, "=", GOLD); bar = Line([-6.2, -.85, 0], [6.4, -.85, 0], stroke_width=3, color=DIM)
        for m, w in ((a, "king"), (b, "subtract"), (c, "add")): self.on("a3", w, d=-.2); self.play(FadeIn(m, shift=UP * .12), run_time=.4)
        self.on("a3", "ask", d=-.5); self.play(Create(bar), run_time=.3); self.play(LaggedStart(*[FadeIn(x) for x in d], lag_ratio=.02), run_time=.9)

        # ---- the sky and the shadow
        self.on("b1", "Nearest", d=.1); sky = Sky(self, {"man": M, "woman": M + STEP, "king": K, "queen": Q}); self.play(*[FadeOut(o) for o in (a, b, c, bar, src)], d.animate.scale(.05).move_to([-1.2, -1.2, 0]).set_opacity(0), run_time=.45); self.remove(d)
        O = A(-1.9, -1.5); ang = ValueTracker(1.35); base = arr(O, O + A(4.6, 0), GOLD, 8, .32); tip = lambda: O + 3.6 * A(np.cos(ang.get_value()), np.sin(ang.get_value())); other = always_redraw(lambda: arr(O, tip(), INK, 8, .32)); fall = always_redraw(lambda: DashedLine(tip(), A(tip()[0], O[1]), stroke_width=3, color=SOFT, dash_length=.1)); sh = always_redraw(lambda: Line(O, A(tip()[0] + .001, O[1]), stroke_width=22, color=GOLD, stroke_opacity=.38)); lb = label("the shadow", 0, -2.3, 30, GOLD); lt = label("the sum", 3.5, -1.95, 28, GOLD); lt.move_to([3.5, -1.42, 0]).shift(UP * .28); lw = always_redraw(lambda: label("a word", *(tip() + A(.1, .22))[:2], 28))
        self.play(*[FadeIn(o) for o in (sh, base, other, fall, lb, lt, lw)], run_time=.4); self.play(ang.animate(rate_func=smooth).set_value(.38), run_time=max(1.2, self.t("b1", "with") - self.renderer.time)); self.on("b1", "trimmed", d=.2); arc = Arc(3.6, -.12, 1.75, arc_center=O, stroke_color=DIM, stroke_width=2.5); self.play(Create(arc), base.animate.become(arr(O, O + A(3.6, 0), GOLD, 8, .32)), lt.animate.shift(LEFT * .85), run_time=.7)
        self.until(T["b2"] - .3); self.play(*[FadeOut(o) for o in (sh, base, other, fall, lb, lt, lw, arc)], run_time=.3); sky.lv.set_value(0); N = {"man": sky.name("man", dy=-.68), "woman": sky.name("woman"), "king": sky.name("king", dy=-.68), "queen": sky.name("queen", .72, .12)}
        self.add(sky, *N.values()); note = corner("as it's usually drawn: illustration"); step = ValueTracker(0); vec = lambda: (lambda p: STEP * (1 - p) + TRUE * p if False else (lambda r, a: A(r * np.cos(a), r * np.sin(a)))(np.linalg.norm(STEP) * (1 - p) + np.linalg.norm(TRUE) * p, np.arctan2(STEP[1], STEP[0]) * (1 - p) + np.arctan2(TRUE[1], TRUE[0]) * p))(step.get_value())
        r = always_redraw(lambda: ring(K + vec()).set_opacity(0).set_stroke(opacity=1) if False else ring(K + vec())); ar = [always_redraw(lambda p=p: arr(p + .2 * vec() / np.linalg.norm(vec()), p + vec() * (1 - .24 / np.linalg.norm(vec())), GOLD, 6, .28).set_opacity(.5)) for p in (M, K)]
        self.play(sky.level(1), *show(*N.values()), FadeIn(note), FadeIn(r), *[FadeIn(x) for x in ar], run_time=.5)

        # ---- it's king
        self.until(T["c1"] - .75); note2 = corner("steps from king to scale, the rest an illustration"); sky.s["woman"]["x"].add_updater(lambda m: m.set_value((M + vec())[0])); sky.s["woman"]["y"].add_updater(lambda m: m.set_value((M + vec())[1])); self.add(sky.s["woman"]["x"], sky.s["woman"]["y"])
        th = Thread(lambda: K + vec(), K); self.add(th); self.play(step.animate(rate_func=smooth).set_value(1), FadeOut(note), FadeIn(note2), run_time=.8); self.play(th.out(), *sky.gold(1, "king"), run_time=.28, rate_func=rush_into); g = Circle(.2, color=GOLD, stroke_width=4).move_to(K); self.play(g.animate.scale(6).set_stroke(opacity=0), run_time=.9); self.remove(g)
        self.on("c2", "ended"); rk = ranking([("king", .785), ("woman", .430), ("queen", .361)], -2.2, -2.15); src = cite("largest set, all 82,390 words searched"); self.play(FadeIn(rk[0]), FadeIn(src), run_time=.4); self.on("c2", "woman", 1); self.play(FadeIn(rk[1]), run_time=.35); self.on("c2", "queen"); self.play(FadeIn(rk[2]), run_time=.35)

        # ---- the clue
        self.until(T["d2"] - .5); hide = [N[w] for w in N]; pg = sheet(11.6, 4.4).move_to([0, .2, 0]); L = VGroup(ink("Efficient Estimation of Word Representations in Vector Space, 2013", 0, 1.75, 22, col=GREY), ink_lines(10, 2).move_to([0, 1.2, 0]), ink("(we discard the input question words", 0, .15, 40, "SEMIBOLD"), ink("during this search)", 0, -.5, 40, "SEMIBOLD"), ink_lines(10, 3).move_to([0, -1.35, 0])); s2 = cite("Mikolov, Chen, Corrado & Dean 2013, p. 5, redrawn")
        th.clear_updaters(); self.play(sky.level(.2), *show(*hide, v=0), *[FadeOut(o) for o in (rk, src, note2, th, r, *ar)], FadeIn(pg, shift=UP * .4), FadeIn(L, shift=UP * .4), FadeIn(s2), run_time=.6); self.on("d3", "leave"); h1, h2 = highlight(L[2]), highlight(L[3]); self.add(pg, h1, L); self.play(swipe(h1), run_time=.9); self.add(pg, h1, h2, L); self.play(swipe(h2), run_time=.5)

        # ---- the switch
        self.until(T["e1"] - .55); sw = Switch(3.35, -2.35); r = ring(K + TRUE); th = Thread(lambda: K + TRUE, K); th.k.set_value(1); note2 = corner("steps from king to scale, the rest an illustration"); self.play(*[FadeOut(o) for o in (pg, L, h1, h2, s2)], sky.level(1), *show(*hide), FadeIn(r), FadeIn(th), FadeIn(sw), FadeIn(note2), run_time=.5)
        self.on("e1", "King"); self.play(sw.flip(True)); self.play(*sky.light(.10, "king", "man", "woman"), *sky.gold(0, "king"), th.out(.25), run_time=.45)
        self.on("e1", "Queen", d=-.35); self.play(*th.to(Q), run_time=.3); self.play(th.out(1), *sky.gold(1, "queen"), run_time=.25, rate_func=rush_into); g = Circle(.2, color=GOLD, stroke_width=4).move_to(Q); self.play(g.animate.scale(6).set_stroke(opacity=0), run_time=.9); self.remove(g)
        c2 = label("first of 82,390 words", -2.0, -2.75, 32, GOLD); self.on("e1", "out"); self.play(FadeIn(c2), run_time=.4)
        self.until(T["e1"] + 7.5); snap = .22
        for on in (False, True):
            tgt, gone = (Q, K) if on else (K, Q); self.play(sw.flip(on), FadeOut(c2) if not on else Wait(.05)); self.play(*sky.light(.10 if on else 1, "king", "man", "woman"), *sky.gold(0, "king" if on else "queen"), *th.to(tgt), run_time=.3); self.play(*sky.gold(1, "queen" if on else "king"), run_time=.2); self.wait(.75)
        self.until(END - .45); th.clear_updaters(); self.play(*[FadeOut(o) for o in (r, th, sw, note2)], *show(*hide, v=0), sky.level(0), run_time=.45); print("animations:", self.renderer.num_plays)
