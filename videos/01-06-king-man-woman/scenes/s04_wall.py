"""1.6, scene 4: eight thousand questions, with the rule and without it. Every lamp is a real answer, from data/rnn1600_questions.json."""
from kit import *

T = dict(a1=0.5, b1=6.6, b2=11.6, b3=17.1, c1=26.1, d1=30.0, d2=34.2, d3=39.3, d4=47.2)
END = 54.9
MUSIC = [(0, .3), (6, .7), (13, .9), (18, .5), (22, .2), (24.5, 0), (30, 0), (33, .3), (45, .4), (58, .6)]


class Lamps(Spoken):
    NO, TT = "s04", T
    def construct(self):
        # ---- the method section holds no such rule
        pg = sheet(7.2, 6.8).move_to([-2.6, 0, 0]); hd = ink("5  The Vector Offset Method", -4.55, 2.75, 26, "SEMIBOLD"); hd.align_to(pg[1], LEFT).shift(RIGHT * .5); tx = VGroup(ink_lines(6.2, 7, .3).move_to([-2.6, 1.35, 0]), VGroup(ink("“… we then search for the word whose embedding", -2.6, .10, 19), ink("vector has the greatest cosine similarity to y …”", -2.6, -.24, 19)), ink_lines(6.2, 9, .3).move_to([-2.6, -1.85, 0])); src = cite("Mikolov, Yih & Zweig 2013, p. 748, redrawn")
        self.play(FadeIn(pg), FadeIn(hd), FadeIn(tx), FadeIn(src), run_time=.45); bar = Rectangle(width=7.0, height=.42, stroke_width=0, fill_color=GOLD, fill_opacity=.5).move_to([-2.6, 2.35, 0]); fd = VGroup(label("“leave out the", 3.9, .75, 34), label("question's words”", 3.9, .25, 34)); self.play(FadeIn(bar), FadeIn(fd), run_time=.3)
        self.play(bar.animate(rate_func=linear).move_to([-2.6, -3.1, 0]), run_time=1.7); nf = label("not mentioned", 3.9, -.75, 44, WRONG); self.play(FadeOut(bar), FadeIn(nf, scale=1.1), run_time=.35)

        # ---- the wall
        self.on("a1", "find", d=-.3); wall = Wall(-.35, 0, 6.5); wall.rim = 0; kd = kinds(wall); self.play(*[FadeOut(o) for o in (pg, hd, tx, src, fd, nf)], run_time=.4); self.add(wall); rim = ValueTracker(0); wall.add_updater(lambda m, dt=0: setattr(m, "rim", rim.get_value()), index=0); self.add(rim)
        sw = Switch(5.35, 1.55); sw.cap.move_to([5.3, -.24, 0]); self.play(rim.animate.set_value(.34), FadeIn(kd), run_time=.7); src = cite("rerun with the authors' largest set"); self.on("b1", "rule", d=-.4); self.play(FadeIn(sw), FadeIn(src), run_time=.4); self.on("b1", "switched", d=.1); self.play(sw.flip(True))
        go = ValueTracker(0); right = ANSWERS["rule"]; wall.add_updater(lambda m, dt=0: setattr(m, "lit", right * np.clip((go.get_value() - WAVE) / .06, 0, 1)), index=0); self.add(go)
        num = always_redraw(lambda: label(f"{100 * float((right * (WAVE + .06 <= go.get_value())).sum()) / 8000:.1f}%", 5.3, -1.75, 60, GOLD, "BOLD")); self.add(num); sb = label("right", 5.3, -2.27, 27, SOFT); self.play(FadeIn(sb), go.animate(rate_func=rate_functions.ease_in_out_sine).set_value(1.2), run_time=max(1.4, self.t("b2", "right", d=-.2) - self.renderer.time))
        num.clear_updaters(); self.on("b2", "table", d=-.3); tb = VGroup(sheet(8.0, 1.75).move_to([-.35, -.3, 0])); xs = (-2.95, -1.2, .1, 1.35, 2.75)
        for s, x in zip(("Method", "Adjectives", "Nouns", "Verbs", "All"), xs): tb.add(ink(s, x, .1, 21, col=GREY))
        for s, x in zip(("RNN-1600", "23.9", "29.2", "62.2", "39.6"), xs): tb.add(ink(s, x, -.62, 30, "BOLD"))
        s2 = cite("Mikolov, Yih & Zweig 2013, Table 2, p. 749"); self.play(FadeIn(tb, shift=UP * .3), FadeOut(src), FadeIn(s2), run_time=.4); self.on("b2", "39", 1, d=.1); pc = pen_circle([2.75, -.51, 0], .62, .36); self.play(Create(pc), run_time=.6)
        self.until(T["b3"] - .05); self.play(FadeOut(tb), FadeOut(pc), FadeOut(s2), FadeIn(src), run_time=.4); self.on("b3", "how", d=-.1); q = label("?", 5.3, -1.85, 72, GOLD, "BOLD"); self.play(FadeOut(num), FadeOut(sb), FadeIn(q), run_time=.35)

        # ---- off
        self.until(T["c1"] - 3.0); self.play(sw.flip(False, .12), FadeOut(q, run_time=.12)); cut = ValueTracker(1); full = right.copy(); wall.clear_updaters(); wall.add_updater(lambda m, dt=0: (setattr(m, "lit", full * cut.get_value()), setattr(m, "rim", .11 + .23 * cut.get_value()), m.draw())); self.add(cut)
        self.play(cut.animate(rate_func=linear).set_value(0), kd.animate.set_opacity(.25), FadeOut(src), run_time=.14); self.until(T["c1"] - .05); z = label("0 of 8,000", -.35, -.2, 84, INK, "BOLD").set_stroke(BG, 14, background=True); self.play(FadeIn(z), run_time=.35)

        # ---- what comes back
        self.until(T["d1"] - .1); self.play(FadeOut(z), FadeOut(wall), FadeOut(kd), FadeOut(rim), sw.animate.set_opacity(0), run_time=.35); self.remove(sw, wall)
        ex = VGroup(label("good is to better", -3.4, 1.4, 46), label("as rough is to", -3.4, .65, 46)); cand = [tile(s, x, y, INK, 36, .95, 2.6) for s, x, y in (("good", 1.4, 1.95), ("better", 4.3, 1.95), ("rough", 2.85, .7))]; nt = label("the only answers that ever come back", 2.85, -.35, 27, SOFT); self.play(FadeIn(ex), LaggedStart(*[FadeIn(c, shift=UP * .1) for c in cand], lag_ratio=.3), run_time=.8); self.on("d1", "word", d=-.2); self.play(FadeIn(nt), run_time=.35)
        self.on("d2", "must", d=-.3); hd2 = VGroup(label("with the rule", -2.6, -1.75, 32, SOFT), label("39.6%", -2.6, -2.65, 60, GOLD, "BOLD"), label("without it", 2.6, -1.75, 32, SOFT), label("0%", 2.6, -2.65, 60, INK, "BOLD")); self.play(FadeIn(hd2[:2]), run_time=.35); self.on("d2", "without", d=-.1); self.play(FadeIn(hd2[2:]), run_time=.35)

        # ---- Linzen
        self.until(T["d3"] - .1); self.play(*[FadeOut(o) for o in (ex, *cand, nt, hd2)], run_time=.35); s3 = cite("Linzen 2016, p. 16"); h = label("what came back, without the rule", 0, 2.1, 34); x0, L = -5.6, 11.2; parts = VGroup()
        for a, b, c in ((0, .93, "#DDE2EE"), (.93, .98, "#9AA6C8"), (.98, 1, "#4A5268")): parts.add(Rectangle(width=L * (b - a) - .05, height=1.1, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x0 + L * (a + b) / 2, .55, 0]))
        t1, t2, t3 = label("93%  the starting word", x0 + L * .465, .43, 34, PENCIL), VGroup(label("5%  another word", 0, -.75, 27, "#B7C1DC"), label("from the question", 0, -1.17, 27, "#B7C1DC")), label("2%  anything else", 0, -2.1, 27, SOFT)
        t2.shift(RIGHT * 2.65); t3.shift(RIGHT * 3.75); l2, l3 = (polyline([[x0 + L * u, -.06, 0], [x0 + L * u, y, 0], [xx, y, 0]], c, 2.5) for u, y, xx, c in ((.955, -.82, 4.3, "#B7C1DC"), (.99, -2.0, 5.42, SOFT)))
        bk = Rectangle(width=L, height=1.1, stroke_width=0, fill_color="#2A3040", fill_opacity=1).move_to([x0 + L / 2, .55, 0]); self.play(FadeIn(h), FadeIn(s3), FadeIn(bk), run_time=.4); self.on("d3", "same"); self.play(GrowFromEdge(parts[0], LEFT), run_time=1.0); self.play(FadeIn(t1), run_time=.3); self.on("d3", "98", d=-.4); self.play(FadeIn(parts[1]), Create(l2), FadeIn(t2), run_time=.5); self.play(FadeIn(parts[2]), Create(l3), FadeIn(t3), run_time=.5)

        # ---- question 2
        self.until(T["d4"] + .05); self.play(*[FadeOut(o) for o in (h, bk, parts, t1, t2, t3, l2, l3, s3)], run_time=.35); q = question(2, "What wasn't allowed?", .1, 58); self.play(ask(q)); self.on("d4", "brackets", d=-.5); br = label("(we discard the input question words…)", 0, -1.6, 32, SOFT); self.play(FadeIn(br), run_time=.4); self.on("d4", "mentioned", d=-.2); self.play(br.animate.set_opacity(.08), run_time=.8)
        self.until(END - .4); self.play(FadeOut(q), FadeOut(br), run_time=.4); print("animations:", self.renderer.num_plays)
