"""2.1, scene 6: from the last river to the next word, and what became of the others."""
from kit import *

T = dict(a1=0.4, a2=3.0, b1=7.3, b2=9.1, b3=16.2, c1=21.2, c2=27.2, d1=34.8, d2=37.4, d3=41.8, d4=43.3, e1=52.1, e2=54.7, e3=58.6, e4=63.5, e5=69.3)
END = 75.9
MUSIC = [(0, .6), (8, .4), (20, .6), (28, .5), (34, .3), (48, .1), (51, .5), (60, .4), (72, .6)]


class Top(VoiceScene):
    T, sid = T, "s06_top"
    def construct(self):
        m = seam("above", start_of(__file__)); F = feet(m); self.add(m, F); cam = m["cam"]; ox, oy = -3.6, -.75; end = cam + oy + .1; m.set(top=cam + 8)
        self.until(T["a1"] - .1); self.play(*[m.to(f"r{k}", -.1364) for k in range(12)], *[FadeOut(F[k].clear_updaters()) for k in range(12)], m.to("camx", XS[12] - ox), m.to("top", end), run_time=1.6)
        guess = Arrow([ox, oy, 0], [ox + 2.35 * np.cos(1.12), oy + 2.35 * np.sin(1.12), 0], buff=0, color=INK, stroke_width=8, tip_length=.26).set_z_index(4); gl = label("the guess", ox + 1.75, oy + 2.32, 28); self.on("a2", "time"); self.play(GrowArrow(guess), run_time=.6); self.play(FadeIn(gl), run_time=.3)
        # ---- score it against every row of the table
        self.until(T["b1"] - .1); B = Band(0, 3.42, 12.6, .72, 4); self.play(FadeIn(B, shift=DOWN * .3), gl.animate.set_opacity(0), run_time=.5); self.remove(gl)
        angs, lens = [1.00, 1.30, .72, 1.60, .38], [2.55, 2.25, 2.1, 1.75, 1.85]; more = [(2.0, 1.5), (2.35, 1.9), (2.75, 1.4), (.10, 1.3), (-.2, 1.7), (3.05, 1.8), (1.83, 2.1), (.55, 1.2)]; tip = lambda a, l: A(ox + l * np.cos(a), oy + l * np.sin(a)); ar = lambda a, l, c, w: Arrow([ox, oy, 0], tip(a, l), buff=0, color=c, stroke_width=w, tip_length=.17, max_stroke_width_to_length_ratio=99)
        G = VGroup(*[ar(a, l, "#8D95A9", 4) for a, l in zip(angs, lens)]); H = VGroup(*[ar(a, l, "#454C5E", 3) for a, l in more]); ill = tag("arrows: illustration.  Bars: GPT-2 small", 6.7); self.on("b2", "score"); self.play(LaggedStart(*[GrowArrow(a) for a in (*G, *H)], lag_ratio=.05), FadeIn(ill), run_time=1.3); self.bring_to_front(guess)
        u = np.array([np.cos(1.12), np.sin(1.12), 0]); names = VGroup(*[label(s, 0, 1.75 - .82 * k, 32) for k, (s, _) in enumerate(TOP5)]); [n.shift(RIGHT * (.55 - n.get_left()[0])) for n in names]; x0, sc = 3.15, 2.3 / .1184; bars = VGroup(*[Rectangle(width=sc * p, height=.46, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x0, 1.86 - .82 * k, 0], aligned_edge=LEFT) for k, (_, p) in enumerate(TOP5)]); pct = VGroup(*[label(f"{100 * p:.1f}%", 0, 1.75 - .82 * k, 27, SOFT) for k, (_, p) in enumerate(TOP5)]); [q.shift(RIGHT * (b.get_right()[0] + .18 - q.get_left()[0])) for q, b in zip(pct, bars)]
        dots = VGroup(); self.on("b2", "against"); rt = max(.3, (self.t("b3", "softmax") - self.renderer.time - .3) / 5)
        for k in range(5):
            l = lens[k] * np.cos(angs[k] - 1.12); foot = A(ox, oy) + u * l; sh = Line(A(ox, oy), foot, color=GOLD, stroke_width=11).set_z_index(5); dr = DashedLine(tip(angs[k], lens[k]), foot, color=GOLD, stroke_width=2); s = Line([x0, 1.86 - .82 * k, 0], [x0 + l * .8, 1.86 - .82 * k, 0], color=GOLD, stroke_width=9); dots.add(s)
            self.play(G[k].animate.set_color(INK), Create(sh), FadeIn(dr), FadeIn(names[k]), TransformFromCopy(sh, s), run_time=rt * .7); self.play(FadeOut(sh), FadeOut(dr), G[k].animate.set_color("#8D95A9"), run_time=rt * .3)
        self.on("b3", "softmax"); self.play(*[ReplacementTransform(a, b) for a, b in zip(dots, bars)], run_time=.8); self.play(FadeIn(pct), run_time=.3)
        # ---- one table, twice
        self.on("c1", "arrows", d=-.35); self.play(FadeOut(G, shift=UP * 2.4, scale=.4), *[FadeOut(o) for o in (H, guess, names, bars, pct, ill, F[12].clear_updaters())], m.to("water", 0), m.to("gold", 0), run_time=.6); B2 = Band(0, -2.55, 12.6, .72, 4); cap = lambda s, y: plate(s, 0, y, 32); self.on("c1", "same", d=-.5); self.play(FadeIn(B2, shift=UP * .3), run_time=.5); self.play(B.animate.move_to([0, .55, 0]), B2.animate.move_to([0, .55, 0]), run_time=1.2); fr = Rectangle(width=11.6, height=.86, stroke_color=GOLD, stroke_width=4).move_to([0, .55, 0]); self.play(Create(fr), run_time=.5); self.remove(B2)
        def way(a, b, y, up): return VGroup(tile(a, -2.3, y, INK, 34, .8, 2.6), Arrow([-.85, y, 0], [.85, y, 0], buff=0, color=GOLD, stroke_width=6, tip_length=.22), tile(b, 2.3, y, INK, 34, .8, 2.6)).set_z_index(6)
        d, e = way("words", "numbers", -1.35, 0), way("numbers", "words", 2.35, 0); self.on("c2", "bottom"); self.play(FadeIn(d, shift=UP * .2), run_time=.4); self.on("c2", "up"); self.play(FadeIn(e, shift=UP * .2), run_time=.4); un = plate("unembedding", 0, 3.4, 40, GOLD); self.on("c2", "called"); self.play(FadeIn(un), run_time=.4)
        # ---- the other twelve
        self.until(T["d1"] - .25); self.play(*[FadeOut(o) for o in (B, fr, d, e, un)], run_time=.35); F = feet(m); m.set(camx=0, **{f"r{k}": 1. for k in range(12)}); [f.update() for f in F]; self.play(m.to("water", 1), m.to("gold", 1), FadeIn(F), run_time=.8)
        base, sc = oy + .28, 2.5; look = [[p for _, p in t] for _, t in BARS["others"]] + [[p for _, p in BARS["last"]["top"][:3]]]; Q = VGroup(*[posts(ps, [XS[k] - .24, XS[k], XS[k] + .24], base, sc, .19) for k, ps in enumerate(look)]); src = high("GPT-2 small"); self.add(src); self.on("d2", "guess", d=-.6); self.play(LaggedStart(*[GrowFromEdge(q, DOWN) for q in Q], lag_ratio=.05), run_time=1.2)
        self.until(T["d3"] - .1); keep = (8, 11); self.play(*[Q[k].animate.set_opacity(.2) for k in range(13) if k not in keep], *[m.to(f"r{k}", .2) for k in range(13) if k not in keep], *gild([F[k] for k in keep]), run_time=.4)
        rw = plate("the same row of the table", (XS[8] + XS[11]) / 2, -1.55, 27, GOLD, GOLD); th = VGroup(*[Line([XS[k], FEET + .3, 0], [(XS[8] + XS[11]) / 2 + s * .7, -1.85, 0], color=GOLD, stroke_width=4).set_z_index(5) for k, s in ((8, -1), (11, 1))]); self.on("d4", "came"); self.play(FadeIn(rw), Create(th), run_time=.6)
        c1, c2 = plate("and 25%", XS[8], 1.3, 32), plate("was 58%", XS[11], 1.55, 32); self.on("d4", "first"); self.play(FadeIn(c1), run_time=.35); self.on("d4", "second"); self.play(FadeIn(c2), run_time=.35); self.until(T["e1"] - .1)
        w = F[12].copy().clear_updaters(); self.play(w.animate.move_to([XS[11], 2.55, 0]).scale(1.5), FadeOut(rw), FadeOut(th), run_time=.8); self.play(*gild([c2]), run_time=.4)
        self.on("e2", "thrown", d=-.8); self.play(FadeOut(c1), FadeOut(c2), FadeOut(w), run_time=.3); self.play(LaggedStart(*[Q[k].animate.shift(DOWN * 1.2).set_opacity(0) for k in range(12)], lag_ratio=.05), Q[12].animate.set_opacity(.95), m.to("r12", 1), run_time=1.0); self.remove(*Q[:12])
        # ---- where did the last river get it?
        self.on("e3", "think", d=-.2); self.remove(src); stick(m, Q[12]); m.set(foot=-9); ill = high("illustration: invented weights"); self.play(m.to("cam", floor(11) + 2.6), *[m.to(f"r{k}", .75) for k in range(12)], FadeIn(ill), run_time=2.0); self.play(m.to("cam", floor(9) + 2.0), run_time=self.left("e4", "without"), rate_func=rate_functions.ease_in_out_sine); self.play(*[m.to(f"r{k}", .1) for k in range(12)], m.to("others", 0), run_time=1.1)
        self.until(T["e5"] - .5); self.play(*[m.to(f"r{k}", .25) for k in range(12)], m.to("others", 1), m.to("cam", cam), FadeOut(ill), run_time=2.0); Q[12].clear_updaters(); big = final_chart(); self.play(ReplacementTransform(Q[12], big[0]), FadeIn(big[1]), FadeIn(big[2]), m.to("top", FINAL["top"]), *gild([F[k] for k in keep], INK), run_time=.8)
        self.until(END - .1); print("animations:", self.renderer.num_plays)
