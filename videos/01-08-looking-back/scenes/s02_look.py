"""1.8, scene 2: two cursors in lock-step, and the place where they fail. The sentence and its French are from Figure 3(a)."""
from kit import *

T = dict(a1=0.5, a2=6.1, b1=13.7, b2=17.6, b3=23.3, c1=27.2, c2=29.3, c3=33.5, c4=37.8, d1=42.1, d2=47.7, e1=50.1, e2=58.1)
END = 64.5
MUSIC = [(0, .3), (12, .5), (36, .4), (47, .0), (50, .7), (66, .5), (78, .3)]
YE, YF = 1.1, -1.1


def finger(x, y, w=1., down=True):
    """A pool of light on a tile, with a pointer."""
    s = -1 if down else 1; return VGroup(*[RoundedRectangle(width=w + .12 + .16 * k, height=.86 + .16 * k, corner_radius=.2, stroke_width=0, fill_color=GOLD, fill_opacity=.10).move_to([x, y, 0]) for k in range(4)], Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(.17).rotate(PI if down else 0).move_to([x, y - s * .82, 0]))


class Look(VoiceScene):
    T, sid = T, "s02_look"

    def construct(self):
        # ---- who and where
        pool = VGroup(*[Ellipse(width=7.5 * k, height=3.6 * k, stroke_width=0, fill_color="#FFF3C4", fill_opacity=.009) for k in np.linspace(.08, 1.5, 44)]).move_to([0, 1.5, 0]); nm = label("Dzmitry Bahdanau", 0, 2.2, 56); it = label("intern, Montreal, 2014", 0, 1.4, 30, SOFT); wi = label("with Kyunghyun Cho and Yoshua Bengio", 0, .75, 25, DIM)
        self.play(FadeIn(pool), FadeIn(nm, shift=UP * .1), run_time=.6); self.on("a1", "student", d=-.2); sc = Case(0, -1.75, [0] * 7, -1, 4.4, 1.25); self.play(FadeIn(sc, shift=UP * .2), run_time=.5); self.on("a1", "montreal", d=-.4); self.play(FadeIn(it), run_time=.4); self.on("a2", "translation", d=-.2); self.play(FadeIn(wi), run_time=.4)
        # ---- a sentence crammed into one case
        self.on("a2", "account", d=0.); q = VGroup(label("“super skeptical about the idea of cramming", 0, 1.2, 32, GOLD), label("a sequence of words in a vector”", 0, .7, 32, GOLD)); src = cite("Bahdanau, email published in 2024"); self.play(FadeOut(it, wi), sc.to(lid=1), run_time=.35); at = [(-5.2, -.35), (5.2, -.35), (-4.4, -1.2), (4.4, -1.2), (-5.2, -2.05), (5.2, -2.05), (-4.2, -2.9), (4.2, -2.9)]; cr = VGroup(*[tile(w, x, y, size=26, h=.6) for w, (x, y) in zip(EN, at)]); self.play(FadeIn(q, src), FadeIn(cr, lag_ratio=.1), run_time=.7)
        self.on("a2", "cramming", d=-.2); self.play(LaggedStart(*[t.animate(path_arc=-.7 * np.sign(x), rate_func=rush_into).scale(.2).move_to([x * .3, -1.75, 0]).set_opacity(0) for t, (x, _) in zip(cr, at)], lag_ratio=.2), sc.glow(some(7, 21)), run_time=self.left("a2", "vector", least=1.2)); self.remove(cr); self.play(sc.to(lid=-1), run_time=.35)
        # ---- two cursors
        self.until(self.T["b1"] - .3); self.out(t=.35); E = strip(EN[:-1], 0, YE, 25, .1, center=True).scale_to_fit_width(13.2); F = strip(FR[:4] + [""], 0, YF, 27, .12, center=True); F = VGroup(*F[:4]); F.shift(LEFT * 3.1)
        wk = label("5 weeks left", 0, 2.6, 34, SOFT); self.play(FadeIn(E, lag_ratio=.03), run_time=.6); self.on("b1", "internship", d=-.6); self.play(FadeIn(wk), run_time=.3)
        n1, n2 = label("English", -6.0, YE + 1.35, 24, DIM), label("French", -6.0, YF + .95, 24, DIM); f = finger(E[0].get_center()[0], YE, E[0].width); g = finger(F[0].get_center()[0], YF, F[0].width, False); il = note(); self.on("b2", "english", d=-.4); self.play(FadeOut(wk), FadeIn(f, n1), run_time=.3); self.on("b2", "french", d=-.4); self.play(FadeIn(g, n2, il), FadeIn(F[0]), run_time=.35)
        self.on("b2", "move", d=0.)
        for k in range(1, 4):
            self.play(f.animate.become(finger(E[k].get_center()[0], YE, E[k].width)), g.animate.become(finger(F[k].get_center()[0], YF, F[k].width, False)), FadeIn(F[k]), run_time=.55); self.wait(.35)
        # ---- stuck
        self.on("c1", "paper", d=-.6); src = cite("sentence: Bahdanau et al. 2014, Figure 3(a)"); self.play(FadeIn(src), FadeOut(il), run_time=.3); x = F[3].get_right()[0]; box = tile("", x + .12 + .62, YF, GOLD, 27, w=1.24); self.on("c2", "finger", d=-.2); self.play(f.animate.become(finger(E[4].get_center()[0], YE, E[4].width)), g.animate.become(finger(box.get_center()[0], YF, 1.24, False)), FadeIn(box), run_time=.6)
        self.on("c2", "european", d=-.1); self.play(E[4][0].animate.set_stroke(GOLD, 4), run_time=.3); self.on("c3", "zone", d=-.4) if any(w == "zone" for w, _ in WORDS[self.sid]["c3"]) else self.until(self.T["c3"] + 4.0); zn = label("zone", box.get_center()[0], YF - .09, 27, GOLD); self.play(FadeIn(zn), run_time=.35)
        self.on("c4", "where", d=-.1); qm = label("?", 0, -.15, 80, GOLD); self.play(FadeIn(qm, scale=1.3), f.animate.set_opacity(0), E[4][0].animate.set_stroke(INK, 2), run_time=.4)
        # ---- jump, and step back
        self.until(self.T["d1"] - .1); self.play(FadeOut(qm), run_time=.2); link = lambda a, b, y0=YE - .42, y1=YF + .42: CubicBezier(A(a, y0), A(a, .1), A(b, -.1), A(b, y1), stroke_color=GOLD, stroke_width=4)
        P = {4: E[4], 5: E[5], 6: E[6]}; f.become(finger(E[4].get_center()[0], YE, E[4].width)); self.on("d1", "area", d=-.6); self.play(f.animate.become(finger(E[6].get_center()[0], YE, E[6].width)), run_time=.5); l1 = link(E[6].get_center()[0], box.get_center()[0]); self.play(Create(l1), box[0].animate.set_stroke(INK, 2), zn.animate.set_color(INK), run_time=.35)
        xs = box.get_right()[0]; ls = [l1]; extra = []
        for w, j, word in (("économique", 5, "economic"), ("européenne", 4, "european")):
            self.on("d1", word, d=-.5); t = tile(w, 0, YF, size=27); t.shift(RIGHT * (xs + .12 - t.get_left()[0])); xs = t.get_right()[0]; extra.append(t); l = link(E[j].get_center()[0], t.get_center()[0]); ls.append(l); self.play(f.animate.become(finger(E[j].get_center()[0], YE, E[j].width)), g.animate.become(finger(t.get_center()[0], YF, t.width, False)), run_time=.35); self.play(FadeIn(t), Create(l), run_time=.35)
        self.on("d2", "rhythm", d=-.4); self.play(*[l.animate(rate_func=there_and_back).set_stroke(width=9) for l in ls], run_time=.9)
        # ---- eyes going back and forth
        self.until(self.T["e1"] - .1); self.play(FadeOut(*ls, src), run_time=.3); q = VGroup(label("“Your gaze shifts back and forth between", 0, 3.15, 28, SOFT), label("source and target sequence as you translate.”", 0, 2.7, 28, SOFT)); src = cite("Bahdanau, email published in 2024"); self.play(FadeOut(n1), run_time=.1); self.on("e1", "school", d=-.4); self.play(FadeIn(q, src), FadeOut(g), run_time=.4)
        T1, T2 = [E[k].get_center() for k in (0, 1, 3, 6, 5, 4, 7, 8)], [*[m.get_center() for m in F], box.get_center(), extra[0].get_center(), extra[1].get_center()]; end = self.T["e2"] - .3; order = [0, 1, 3, 3, 4, 5, 6]; tgt = [0, 1, 3, 3, 4, 5, 6]; e = finger(*E[0].get_center()[:2], 1.1); f.become(e); n = 7; dt = max(.32, (end - self.renderer.time) / (2 * n))
        for k in range(n): self.play(f.animate(path_arc=.5).become(finger(*T2[tgt[k]][:2], 1.1, False)), run_time=dt); self.play(f.animate(path_arc=.5).become(finger(*T1[min(k + 1, 7)][:2], 1.1)), run_time=dt)
        # ---- decide again for every word
        self.on("e2", "decide", d=-.2); al = [*F, VGroup(box, zn), *extra]; self.play(FadeOut(f), run_time=.2); rays = {0: [(0, .5), (1, .14)], 1: [(1, .9)], 2: [(2, .57)], 3: [(3, .61), (6, .27)], 4: [(6, .71), (5, .25)], 5: [(5, .76), (4, .21)], 6: [(4, .97)]}; self.on("e2", "again", d=-.5); dt = max(.25, (END - .7 - self.renderer.time) / 8); old = None
        for k in range(7):
            s = VGroup(*[shaft(A(al[k].get_center()[0], YF + .42), A(E[j].get_center()[0], YE - .42), .12, .6, .75 * w) for j, w in rays[k]]).set_z_index(-1); self.play(*([FadeOut(old)] if old else []), FadeIn(s), run_time=dt * .8); self.wait(dt * .2); old = s
        self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
