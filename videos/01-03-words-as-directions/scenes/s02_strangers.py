"""1.3, scene 2: to a counter every word is a label, and all labels are equally far apart. So give words a place. Counts and positions are invented."""
from kit import *

T = dict(a1=0.5, a2=7.3, a3=13.2, b1=16.0, b2=18.3, c1=25.7, c2=30.9, c3=37.0, d1=39.3, d2=46.4, e1=52.6, e2=57.6, e3=64.7, e4=71.8)
END = 77.0
MUSIC = [(0, .4), (14, .2), (18, .3), (30, .7), (42, .4), (48, .7), (56, .3), (62, .3), (68, .8)]
LIST = "bread car cat cheese day ferret fox green happy house mouse of parliament ran Tuesday van".split()


class Strangers(TimedScene):
    def construct(self):
        # ---- the patch: a shorter card
        S = strip(["the", "ferret", "chased", "the", ""], 0, 2.6, 34, empty=1.8); S.move_to([0, 2.6, 0]); ill = tag("illustration: invented counts")
        self.play(FadeIn(S, shift=UP * .15), FadeIn(ill), run_time=.45)
        r = RoundedRectangle(width=5.6, height=3.1, corner_radius=.12, stroke_width=0, fill_color=PAPER, fill_opacity=1); C = VGroup(r, label("chased the", 0, 1.05, 27, PENCIL), Line([-2.5, .84, 0], [2.5, .84, 0], stroke_width=1.5, color="#9A9484"))
        for k, (s, p) in enumerate((("ball", 21), ("bus", 14), ("thief", 12), ("mouse", 9))):
            y = .40 - k * .52; C.add(typed([s], -2.4, y - .09, 25, 0, PENCIL)[0], VGroup(*[Line([-1.1 + j * .12 + .12 * (j // 5), y - .15, 0], [-1.1 + j * .12 + .12 * (j // 5), y + .15, 0], stroke_width=3.6, color=PENCIL) for j in range(p)]))
        C.scale(1.22).move_to([1.0, -1.05, 0]); self.until(T["a1"] + 1.8); link = VGroup(*[polyline([S[k].get_bottom(), [S[k].get_x(), 1.75, 0], [1.0, 1.55, 0], [1.0, .85, 0]], DIM, 2) for k in (2, 3)])
        self.play(*[S[k].animate.shift(LEFT * .55 + DOWN * .1).rotate((.05, -.04)[k]).set_opacity(.45) for k in (0, 1)], run_time=.7)
        self.play(FadeIn(C, shift=UP * .7), Create(link), run_time=.8)
        for wd, tl, t in ((C[7], C[8], 1.0), (C[5], C[6], 2.9)):      # the police, and the bus
            self.until(T["a2"] + t); hl = highlight(wd, "#E9B93C", .55).stretch_to_fit_height(.5).move_to([wd.get_center()[0], tl.get_center()[1], 0]); C.submobjects.insert(1, hl); self.add(C); self.play(swipe(hl), pop(tl, 1.06), run_time=.6)
        self.until(T["a3"]); lost = S[1]; self.play(lost.animate.set_opacity(1).scale(1.1), run_time=.4)
        self.until(T["a3"] + .7); self.play(lost.animate.shift(DOWN * 4.9 + LEFT * .7).rotate(-.7).set_opacity(0), S[0].animate.set_opacity(0), run_time=1.3, rate_func=rate_functions.ease_in_quad)

        # ---- three labels, and nothing to say which two belong together
        self.until(T["b1"] - .25); self.play(*[FadeOut(o) for o in (S[2], S[3], S[4], C, link)], run_time=.4); self.remove(S); X, W = (-4.6, 0, 4.6), ("cat", "ferret", "Tuesday"); K = VGroup()
        for x, w in zip(X, W):
            if w == "ferret": K.add(VGroup(DashedVMobject(RoundedRectangle(width=3.4, height=2.3, corner_radius=.12, stroke_color=GOLD, stroke_width=3), num_dashes=44).move_to([x, .2, 0]), label("0 times", x, .06, 44, INK), label("the ferret chased the", x, 1.75, 23, GOLD)))
            else: K.add(VGroup(RoundedRectangle(width=3.4, height=2.3, corner_radius=.12, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([x, .2, 0]), *[VGroup(*[Line([x - 1.3 + j * .13 + .12 * (j // 5), y - .15, 0], [x - 1.3 + j * .13 + .12 * (j // 5), y + .15, 0], stroke_width=3.4, color=PENCIL) for j in range(n)]) for y, n in (((.85, 16), (.35, 11), (-.15, 8), (-.6, 4)) if w == "cat" else ((.85, 13), (.35, 12), (-.15, 5), (-.6, 5)))], label("the cat chased the" if w == "cat" else "on Tuesday the", x, 1.75, 23, INK)))
        for k in K: k.scale(1.2).shift(UP * .3)
        self.play(LaggedStart(*[FadeIn(k, shift=UP * .3) for k in K], lag_ratio=.2), run_time=.8)
        reach = DashedLine([-1.7, .45, 0], [-2.75, .45, 0], stroke_width=8, color=GOLD, dash_length=.12); self.until(T["b1"] + 1.0); self.play(Create(reach), run_time=.7); self.play(FadeOut(reach, shift=DOWN * .5), run_time=.5)
        num = VGroup(*[tile(f"no. {LIST.index(w) + 1}", x, -1.95, GOLD if w == "ferret" else INK, 44, 1.0) for x, w in zip(X, W)]); nm = VGroup(*[label(w, x, -3.2, 42, GOLD if w == "ferret" else INK) for x, w in zip(X, W)])
        self.until(T["b2"] + 2.0); self.play(K.animate.set_opacity(.25), LaggedStart(*[AnimationGroup(FadeIn(n, scale=1.15), FadeIn(m)) for n, m in zip(num, nm)], lag_ratio=.3), run_time=1.3)
        for (a, b), t in (((0, 1), 4.0), ((1, 2), 5.9)):
            self.until(T["b2"] + t); e = VGroup(*[Line([(X[a] + X[b]) / 2 - .28, -1.9 + d, 0], [(X[a] + X[b]) / 2 + .28, -1.9 + d, 0], stroke_width=5, color=SOFT) for d in (-.1, .1)], Line([(X[a] + X[b]) / 2 - .16, -2.2, 0], [(X[a] + X[b]) / 2 + .16, -1.6, 0], stroke_width=5, color=SOFT)); self.play(Create(e), run_time=.4); num.add(e)

        # ---- three directions, one triangle
        az, el = ValueTracker(14 * DEGREES), ValueTracker(13 * DEGREES); R, C0 = 3.5, np.array([0, -.30, 0]); E = np.eye(3) * R; mid = E.mean(0)
        def P(v):
            a, e = az.get_value(), el.get_value(); v = np.asarray(v, float) - mid
            return C0 + np.array([v @ [-np.sin(a), np.cos(a), 0], v @ [-np.sin(e) * np.cos(a), -np.sin(e) * np.sin(a), np.cos(e)], 0])
        lit = VGroup(*[glow_dot([x, -1.9, 0], .12, GOLD if w == "ferret" else INK) for x, w in zip(X, W)]); self.until(T["c1"] - .3); self.play(*[FadeOut(o) for o in (K, num, ill)], FadeIn(lit), run_time=.5)      # the names travel with their dots
        off = lambda k: (lambda q: q / np.linalg.norm(q) * (.62 if k == 2 else .78))((P(E[k]) - C0) + 1e-6)
        col = [INK, GOLD, INK]; axes = always_redraw(lambda: VGroup(*[Line(P([0, 0, 0]), P(E[k]), stroke_width=2.5, color=DIM) for k in range(3)]))
        self.play(*[lit[k].animate.move_to(P(E[k])) for k in range(3)], *[nm[k].animate.scale(30 / 42).move_to(P(E[k]) + off(k)) for k in range(3)], FadeIn(axes), run_time=1.1); self.bring_to_back(axes); self.wait(.3)
        dots = [glow_dot(P(E[k]), .12, col[k]) for k in range(3)]
        for k, d in enumerate(dots): d.add_updater(lambda m, k=k: m.move_to(P(E[k])))
        show = [["cat", "ferret", "Tuesday"], ["bread", "van", "happy"], ["of", "fox", "green"], ["cat", "ferret", "Tuesday"]]; which = ValueTracker(0)
        texts = [[label(s, 0, 0, 30, GOLD if s == "ferret" else INK) for s in row] for row in show]
        lab = VGroup(*[always_redraw(lambda k=k: texts[int(which.get_value() + .5)][k].copy().move_to(P(E[k]) + off(k))) for k in range(3)])
        self.remove(lit, *lit, nm, *nm); self.add(*dots, lab); self.wait(.3)
        tri = always_redraw(lambda: Polygon(*[P(E[k]) for k in range(3)], stroke_color=INK, stroke_width=4, fill_color=INK, fill_opacity=.06)); self.play(FadeIn(tri), run_time=.5)
        self.until(T["c2"] - 1.6); self.play(az.animate.set_value(45 * DEGREES), el.animate.set_value(35.264 * DEGREES), run_time=1.9)
        pairs = [(0, 1), (0, 2), (1, 2)]
        def ticks(i, j):
            a, b = P(E[i]), P(E[j]); m = (a + b) / 2; u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0], 0]); return VGroup(*[Line(m + u * s - n * .16, m + u * s + n * .16, stroke_width=4, color=INK) for s in (-.05, .05)])
        self.play(LaggedStart(*[Create(ticks(*p)) for p in pairs], lag_ratio=.3), run_time=.7)
        for p, t in ((pairs[0], 1.6), (pairs[1], 2.7)):
            self.until(T["c2"] + t); f = Line(P(E[p[0]]), P(E[p[1]]), stroke_width=11, color=INK); self.play(ShowPassingFlash(f, time_width=.6), run_time=1.0)
        self.until(T["c2"] + 4.0); note = words("the same for every pair of words", 36, SOFT).move_to([0, -3.45, 0]); self.add(which)
        self.play(FadeIn(note), run_time=.3)
        for q in (1, 2, 3): which.set_value(q); self.wait(.55)

        # ---- points come loose and find neighbours
        self.until(T["d1"] - .2); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.35); self.clear()
        sky = Sky(self, u=.0, level=0, dust=.8); sky.show[:] = 0; self.add(sky)
        a, b, c = ValueTracker(0), ValueTracker(0), ValueTracker(0); t0 = lambda: self.renderer.time
        track = {"cat": ([-2.65, -1.63, 0], [-.55, .35, 0]), "ferret": ([2.65, -1.63, 0], [.55, -.15, 0]), "Tuesday": ([0, 2.96, 0], [5.0, 2.5, 0])}
        pos = lambda w: (lambda p, q: p + (q - p) * a.get_value() + np.array([.05 * np.sin(t0() * 1.1 + len(w)), .05 * np.cos(t0() * .9 + len(w)), 0]))(*map(np.array, track[w]))
        D = {w: glow_dot(pos(w), .12, GOLD if w == "ferret" else INK).add_updater(lambda m, w=w: m.move_to(pos(w))) for w in track}
        N = {w: label(w, 0, 0, 28, GOLD if w == "ferret" else INK).add_updater(lambda m, w=w: m.move_to(pos(w) + UP * .48)) for w in track}
        ill = tag("illustration: invented word positions"); self.play(sky.to("level", 1), FadeIn(ill), *[FadeIn(m) for m in (*D.values(), *N.values())], run_time=.5)
        self.until(T["d1"] + .9); self.play(a.animate(rate_func=rate_functions.ease_in_out_sine).set_value(1), run_time=3.6)
        halo = lambda: VGroup(*[Circle(.2 + 1.75 * b.get_value() * f, stroke_width=0, fill_color=INK, fill_opacity=.026 * min(1, 2 * b.get_value()) * (1 - c.get_value())) for f in np.linspace(.15, 1, 12)]).move_to(pos("cat"))
        H = always_redraw(halo); self.add(H, *D.values(), *N.values()); self.until(T["d2"] + 2.4); self.play(b.animate(rate_func=smooth).set_value(1), run_time=2.0)
        self.play(D["ferret"][-1].animate.scale(1.5), rate_func=there_and_back, run_time=1.0)

        # ---- who places the words?
        self.until(T["e1"] + .3); dog = VGroup(glow_dot([4.4, -2.0, 0], .12), label("dog", 4.4, -1.62, 28)); hand = Circle(.32, color=INK, stroke_width=3.5).move_to([4.4, -2.0, 0]); self.play(FadeIn(dog), FadeOut(H), run_time=.4); self.play(FadeIn(hand, scale=1.8), run_time=.3)
        self.play(VGroup(dog, hand).animate(path_arc=.5).shift(np.array([-.5, -1.0, 0]) - np.array([4.4, -2.0, 0])), run_time=1.3); k1, k2 = label("3 words placed", 0, -2.55, 30, INK), label("16,380 to go", 0, -3.1, 30, SOFT); self.play(FadeOut(hand, scale=1.5), FadeIn(k1), run_time=.4); src0 = cite("vocabulary of 16,383: Bengio et al. 2003, p. 1147"); self.play(FadeIn(k2), FadeIn(src0), run_time=.4)
        # ---- the 2003 paper
        self.until(T["e2"]); page = sheet(8.6, 6.6).move_to([0, 0, 0]); ink = lambda s, y, z, w="MEDIUM", col=PENCIL: label(s, 0, y, z, col, w)
        rows = VGroup(ink("Journal of Machine Learning Research 3 (2003) 1137–1155", 2.75, 16, col="#6B675C"), ink("A Neural Probabilistic Language Model", 1.95, 31, "SEMIBOLD"), ink("Yoshua Bengio   Réjean Ducharme   Pascal Vincent   Christian Jauvin", 1.40, 18),
                      ink_lines(7.2, 6).move_to([0, .55, 0]), ink("“The cat is walking in the bedroom”", -.62, 27, "SEMIBOLD"), ink("should help us with", -1.12, 19, col="#6B675C"), ink("“A dog was running in a room”", -1.62, 27, "SEMIBOLD"), ink_lines(7.2, 5).move_to([0, -2.45, 0]))
        rows[5].become(ink("…", -1.08, 24, col="#6B675C")); G = VGroup(page, rows); src = cite("Bengio et al. 2003, p. 1137 and p. 1139, redrawn")
        self.play(FadeIn(G, shift=UP * .5), sky.to("level", .35), *[FadeOut(m) for m in (*D.values(), *N.values(), dog, k1, k2, src0)], FadeIn(src), run_time=.9)
        self.until(T["e2"] + 2.3); hl = highlight(rows[2]); G.add(hl); self.add(page, hl, rows); self.play(swipe(hl), run_time=.9)
        self.until(T["e2"] + 4.2); h1 = highlight(rows[1]); self.add(page, hl, h1, rows); self.play(swipe(h1), run_time=.7)

        # ---- nobody: they start at random
        self.until(T["e3"] - .3); self.play(FadeOut(VGroup(page, hl, h1, *rows)), FadeOut(src), run_time=.5); self.remove(G, rows, *rows); some = ["ferret", "cat", "truck", "sad", "Sunday", "soup", "tractor", "calm", "bedroom"]
        L = [sky.follow(w, 30) for w in some]; self.add(*L); on = ValueTracker(0); sky.add_updater(lambda m, dt: m.show.fill(on.get_value()))
        self.play(on.animate(rate_func=rate_functions.ease_out_quad).set_value(1), sky.to("level", 1), *[t.on.animate.set_value(1) for t in L], run_time=1.1)
        c1, c2 = label("surprise on new text, as a number of equally likely words", 0, -3.2, 27, INK).set_stroke(BG, 8, background=True), VGroup(label("best counting model", -4.25, -2.45, 32, INK), label("312", -.8, -2.55, 72, GOLD, "BOLD"), label("their network", 2.25, -2.45, 32, INK), label("276", 4.95, -2.55, 72, GOLD, "BOLD")).set_stroke(BG, 10, background=True); src2 = cite("Bengio et al. 2003, Table 1"); self.play(FadeIn(c1), FadeIn(c2), FadeIn(src2), sky.to("cy", .75), run_time=.7)
        self.until(T["e3"] + 4.3); sky.v["trail"].set_value(.05); self.play(sky.v["u"].animate(rate_func=rate_functions.ease_in_out_sine).set_value(.42), run_time=self.real(T["e4"]) + .5 - self.renderer.time); self.play(sky.to("trail", 0), FadeOut(c1), FadeOut(c2), FadeOut(src2), *[t.on.animate.set_value(0) for t, w in zip(L, some) if w not in ("cat", "ferret")], run_time=.3)
        c = [Circle(.2, color=k, stroke_width=4).move_to(sky.at(w)) for w, k in (("ferret", GOLD), ("cat", INK))]; self.play(c[0].animate.scale(4).set_stroke(opacity=0), run_time=.8); self.play(c[1].animate.scale(4).set_stroke(opacity=0), run_time=.8); q = label("?", 0, 0, 60, GOLD).set_stroke(BG, 10, background=True).move_to((sky.at("cat") + sky.at("ferret")) / 2); ln = DashedLine(sky.at("ferret"), sky.at("cat"), stroke_width=3, color=GOLD, dash_length=.12); self.play(Create(ln), FadeIn(q, scale=1.4), run_time=.6)
        self.until(END - .5); self.play(sky.to("level", 0), FadeOut(ln), FadeOut(q), *[t.on.animate.set_value(0) for t in L], FadeOut(ill), run_time=.5); print("animations:", self.renderer.num_plays)
