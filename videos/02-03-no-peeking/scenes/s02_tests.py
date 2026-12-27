"""2.3, scene 2: an unseen page, a blank page, and a thousand words drawn with dice. All results are invented."""
from kit import *

T = dict(a1=0.4, a2=6.9, a3=11.9, b1=17.6, c1=22.4, d1=28.3, d2=35.0, e1=39.8, e2=46.4, f1=51.0, f2=53.5)
END = 59.1
MUSIC = [(0, .4), (16, .5), (21, .3), (27, .45), (38, .4), (47, .1), (51, .6), (56, .3)]
DRAWN = "lantern of seven although Tuesday grip marble north invoice hum orbit beneath spoon velvet and pardon eleven soil quickly tax ribbon the canoe exact plum winter".split()


def page(x, y, w=2.9, h=3.7, edge=None, seed=3, lines=13):
    s = sheet(w, h); s.move_to([x, y, 0]); g = VGroup(s)
    if edge: g.add(Rectangle(width=w, height=h, stroke_color=edge, stroke_width=6).move_to(s[1]))
    if lines: g.add(ink_lines(w - .6, lines, .235).move_to([x, y - .05, 0]))
    return g


def die(x, y, face, s=1.15, turn=0.):
    P = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}[face]
    return VGroup(RoundedRectangle(width=s, height=s, corner_radius=.2, stroke_color=GOLD, stroke_width=3, fill_color="#2B2A20", fill_opacity=1), *[Dot(A(a * s * .26, b * s * .26), s * .085, color=GOLD) for a, b in P]).rotate(turn).move_to([x, y, 0])


class Tests(TimedScene):
    def construct(self):
        w = cues("s02", T); ill = tag()
        old = VGroup(*[page(-3.2 + .10 * k, .15 - .08 * k) for k in range(5)][::-1]); cap = label("pages it trained on", -3.0, -2.75, 26, SOFT); on, sheet_ = ValueTracker(0), [old[-1]]; jump = np.random.default_rng(4).uniform(.25, 1.7, 13); beat = lambda: divmod(self.renderer.time / .42, 1)
        class V:                                      # the machine reads line by line, and the column answers each time
            def get_value(s): k, f = beat(); return .12 + on.get_value() * jump[int(k) % 13] * np.exp(-((f - .72) / .16) ** 2)
        def light():
            k, f = beat(); l = sheet_[0][-1][int(k) % 13]; a, b = l.get_left(), l.get_right(); o = on.get_value(); p = a + (b - a) * ease(0, .5, f); g = VGroup(Rectangle(width=max(.02, p[0] - a[0]), height=.18, stroke_width=0, fill_color=GOLD, fill_opacity=.6 * o).move_to((a + p) / 2))
            if f > .35: q = ease(.35, .75, f); e = A(2.62, -2.0); g.add(glow_dot(b + (e - b) * q + A(0, .5 * np.sin(PI * q)), .07, GOLD).set_opacity(0) if o < .5 or q > .98 else glow_dot(b + (e - b) * q + A(0, .5 * np.sin(PI * q)), .07, GOLD))
            return g
        v = V(); G = gauge(3.2, -2.1, v, .30, 1.15); gn = label("surprise per word", 3.2, -2.75, 26, SOFT)
        self.play(FadeIn(old, shift=UP * .15), FadeIn(cap), FadeIn(ill), run_time=.5); self.until(w("a1", "which")); self.play(FadeIn(G), FadeIn(gn), run_time=.5); amt = label("0.1", 4.25, -2.16, 32, GOLD); self.play(FadeIn(amt), run_time=.3); Rd = redraw(light, True); self.add(Rd); self.play(on.animate.set_value(1), run_time=.2)
        self.until(w("a1", "learn", 2)); marks = VGroup(*[Rectangle(width=2.36, height=.17, stroke_width=0, fill_color=GOLD, fill_opacity=.55).move_to(l.get_center() * A(0, 1) + A(old[-1][1].get_center()[0], 0)) for l in old[-1][1]]); self.play(LaggedStart(*[swipe(h) for h in marks], lag_ratio=.12), run_time=1.0)
        self.until(w("a2", "page") - .1); new = page(-3.0, .1, edge=GOLD, seed=9); c2 = label("a page it has never seen", -3.0, -2.75, 26, GOLD); new.shift(RIGHT * .001 + DOWN * 7); self.play(on.animate.set_value(0), run_time=.15); self.play(FadeOut(VGroup(old, marks), shift=LEFT * 4), FadeOut(cap), new.animate.shift(UP * 7), run_time=.8); sheet_[0] = VGroup(new[-1]); self.add(Rd); self.play(FadeIn(c2), on.animate.set_value(1), run_time=.3)
        self.until(w("a3", "where")); ring = SurroundingRectangle(VGroup(amt), color=GOLD, buff=.16, corner_radius=.1, stroke_width=3); self.play(Create(ring), run_time=.4); self.play(FadeOut(ring), run_time=.5)
        # ---- writing: one word, for ever
        self.until(T["b1"] - .35); Rd.clear_updaters(); S = strip(SENT, 0, 23, .08); S.shift(LEFT * .55); hole = tile(None, S.get_right()[0] + .55, 0, GOLD, w=.94, h=.54); self.play(*[FadeOut(o, run_time=.3) for o in self.mobjects if o is not ill], LaggedStart(*[FadeIn(t, shift=UP * .1) for t in S], lag_ratio=.04, run_time=.9)); self.until(w("b1", "sentence")); Rv = stream(S[-1].get_center()[0], .32, 3.3, self, .4, 1., GOLD); self.play(FadeIn(Rv), run_time=.4); self.until(w("b1", "was") - .2); self.play(S[-1][0].animate.set_stroke(GOLD), FadeIn(hole), run_time=.4)
        xs = [2.4, 3.45, 4.5, 5.55]; xs = [hole.get_center()[0] - 3.3 + 1.1 * k for k in range(4)]; fl = .95; B = posts([.96, .012, .01, .008], xs, fl, 2.1, .8); N = VGroup(*[label(s, x, fl - .33, 23, INK if k == 0 else DIM) for k, (s, x) in enumerate(zip(("was", "the", "full", "empty"), xs))])
        self.until(T["c1"] - .35); self.play(FadeOut(Rv, run_time=.3), LaggedStart(*[GrowFromEdge(b, DOWN) for b in B], lag_ratio=.08), FadeIn(N), run_time=.5); W = VGroup(*S, hole); step = 0
        def drop(rt):
            nonlocal hole
            t = tile("was", *hole.get_center()[:2], GOLD, 23, .54, .68); shift = LEFT * .76; new = tile(None, hole.get_center()[0] + .0, 0, GOLD, w=.94, h=.54); fly = B[0].copy(); self.play(ReplacementTransform(fly, t), FadeOut(hole), run_time=rt * .55); W.remove(hole); W.add(t); hole = new; self.play(W.animate.shift(shift - RIGHT * (.13)), FadeIn(hole), run_time=rt * .45); W.add(hole)
        self.until(w("c1", "was") - .15); drop(.6); self.until(w("c1", "was", 2) - .15); drop(.5); self.until(w("c1", "again", 1) + .1); drop(.4); self.until(w("c1", "again", 2) - .1); drop(.35); drop(.3)
        while self.renderer.time < self.real(T["c1"]) + 5.0: drop(.24)
        # ---- brilliant and hopeless
        self.until(T["d1"] - .1); everything_out(self, ill, t=.3); a = page(-3.2, .2); b = page(3.2, .2, lines=0); was = typed(["was was was was", "was was was was", "was was was was"], 3.2 - 1.12, 1.5, 20, .42, PENCIL); self.play(FadeIn(a), FadeIn(b), run_time=.35); ca, cb = label("a written page: brilliant", -3.2, -2.55, 28), label("a blank page: hopeless", 3.2, -2.55, 28)
        self.until(w("d1", "brilliant")); self.play(FadeIn(ca), run_time=.3); self.until(w("d1", "hopeless") - .1); self.play(FadeIn(cb), LaggedStart(*[FadeIn(q) for l in was for q in l], lag_ratio=.06), run_time=1.0)
        # ---- the dice
        self.until(w("d1", "something")); everything_out(self, ill, t=.35); rng = np.random.default_rng(5); tr, big = ValueTracker(0), ValueTracker(1); rng_faces = rng.integers(1, 7, 60)
        D = redraw(lambda: (lambda k, f: die(0, 1.75 - 1.6 * big.get_value() + .42 * abs(np.sin(PI * f)), int(rng_faces[k % 60]), 1.3 + 1.5 * big.get_value(), .55 * (1 - ease(0, .8, f)) * (-1) ** k + .10 * np.sin(k)))(int(tr.get_value()), tr.get_value() % 1))
        self.play(FadeIn(D, scale=.8), run_time=.35); R = strip(DRAWN, -.55, 27, .11, x=0, h=.62); R.shift(RIGHT * .9); for_t = [w("d2", "draw") + .15]; n = len(R); hid = [t.copy() for t in R]
        scroll = ValueTracker(0); offs = [t.get_center()[0] for t in R]; edges = [t.get_right()[0] for t in R]
        def place(g):
            k = scroll.get_value(); right = float(np.interp(k, range(len(edges) + 1), [.9 + 0, *edges])); dx = min(0, 5.6 - right) if right > 5.6 else 0; dx = -right + 1.6 if k > .01 else 0
            for i, t in enumerate(g): f = float(ease(0, .8, k - i)); t.move_to([offs[i] + dx, -.55 + (1 - f) * 1.25, 0]); t.set_opacity(f if offs[i] + dx > -6.4 else 0); t[0].set_fill(PANEL, f if offs[i] + dx > -6.4 else 0)
        R.add_updater(place); place(R); self.add(R); total = lambda k: max(int(k + .5), int(round(1000 * ease(.35, 1, k / n) ** 1.6))); count = redraw(lambda: label(f"{total(scroll.get_value()):,} word{'' if total(scroll.get_value()) == 1 else 's'}", 0, -1.75, 30, SOFT)); self.until(T["d2"] - .15); self.play(big.animate.set_value(0), run_time=.4); self.until(w("d2", "draw")); self.add(count); d = self.real(T["e1"] - .1) - self.renderer.time
        self.play(scroll.animate(rate_func=lambda t: .55 * t + .45 * t ** 2.4).set_value(n), tr.animate(rate_func=lambda t: .55 * t + .45 * t ** 2.4).set_value(n), run_time=d); R.clear_updaters(); count.clear_updaters(); D.clear_updaters()
        # ---- the best anybody can do, and what our machine pays
        self.until(w("e1", "understand")); self.play(FadeOut(R), FadeOut(count), D.animate.scale(.8).move_to([0, 0, 0]), run_time=.5); h = .29; y0 = -2.05; lim = ValueTracker(0); G1 = gauge(-3.4, y0, lim, h, 1.25); c1 = label("the best any guesser can do", -3.4, -2.75, 26, SOFT)
        self.play(FadeIn(G1), FadeIn(c1), run_time=.4); self.until(w("e1", "pay") - .3); self.play(lim.animate.set_value(15.6), run_time=1.3); n1 = label("15.6", -2.0, y0 + 15 * h, 34, GOLD); self.play(FadeIn(n1), run_time=.3)
        self.until(w("e2", "our") - .1); mine = ValueTracker(0); G2 = gauge(3.4, y0, mine, h, 1.25); c2 = label("our machine", 3.4, -2.75, 26, SOFT); q = label("?", 3.4, -.1, 90, GOLD); self.play(FadeIn(G2), FadeIn(c2), run_time=.4); self.play(FadeIn(q, scale=.8), run_time=.3)
        self.until(T["f1"] - .15); self.play(FadeOut(q), run_time=.2); mine.set_value(.12); halo = glow_dot(A(3.4, y0 + .03), .16, GOLD); self.play(FadeIn(halo, scale=3), run_time=.35); self.play(FadeOut(halo), Circle(.3, color=GOLD, stroke_width=4).move_to(A(3.4, y0)).animate.scale(4).set_stroke(opacity=0), run_time=.7)
        self.until(T["f2"] - .25); everything_out(self, ill, t=.35); ws = DRAWN[:7]; S = strip(ws, -.6, 30, .16, h=.72); shut = VGroup(*[tile("?", *t.get_center()[:2], DIM, 30, .72, t[0].width) for t in S]); self.play(FadeIn(S[0]), FadeIn(shut[1:]), run_time=.35); self.until(w("f2", "only")); xs = [t.get_center()[0] for t in S]
        for k in range(1, 7): self.play(Create(beam(xs[k - 1], xs[k], -.18, .8, GOLD, .75)), FadeOut(shut[k]), FadeIn(S[k]), run_time=max(.12, (self.real(w("f2", "looked")) - self.renderer.time) / (7 - k)))
        self.until(END - .4); everything_out(self, t=.35); self.until(END); print("animations:", self.renderer.num_plays)
