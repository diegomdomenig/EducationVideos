"""1.4, scene 7: two ways to cut the tail, with GPT-2's own bars for two sentences. Every landing over the captain text is where the draw really fell."""
from kit import *

T = dict(a1=0.4, a2=2.2, a3=8.5, b1=11.8, b2=18.6, c1=20.9, c2=22.8, c3=29.2, c4=36.8, d1=41.6, e1=46.0, e2=50.9, f1=58.4, f2=64.4, g1=72.1, g2=77.2, g3=81.3, h1=84.1, h2=86.6)
END = 90.9
MUSIC = [(0, .3), (9, .5), (16, .7), (24, .4), (36, .5), (42, .1), (45.5, .1), (52, .6), (64, .7), (72, .4), (84, .2), (91, .3)]
TEXT = "The ferret chased the hog before sprinting off on his own back without the attention of his captain. The captain missed his chance, ending up breaking after the giant gave chase. The entire fight ended in tears."
DROPS = [d for d in PIC["drops_top_p"] if d["token"].startswith(" ")][:len(TEXT.split()) - 4]
assert [d["token"].strip()[:3] for d in DROPS] == [w[:3].strip(",.") for w in TEXT.split()[4:]], [d["token"] for d in DROPS]
p1 = spread(); s2 = np.array([p for _, p in PIC["second_top40"]]); rest = 1 / np.arange(41., 6000.); p2 = np.r_[s2, rest * (1 - s2.sum()) / rest.sum()]; C40 = p1[:40].sum(); C90 = p1[:3190].sum()


def blade(x, y, h=1.35):
    """A cut: a thin line of light."""
    return VGroup(*[Line(A(x, y - h / 2), A(x, y + h / 2), stroke_width=w, color="#FFFFFF", stroke_opacity=o) for w, o in ((16, .10), (9, .18), (3.5, 1))])


class Cut(TimedScene):
    def construct(self):
        by = .1; t = ValueTracker(1.); B = Band(by, h=.72, red=1); B.v["T"].add_updater(lambda m: m.set_value(t.get_value())); self.add(B.v["T"]); src = tag("GPT-2 small, 2019"); E = ends(B); d, hand = dial(0, 2.35, .72, t, 3); Tn = always_redraw(lambda: label(f"T = {t.get_value():.1f}", 2.05, 2.25, 30, GOLD))
        dog = always_redraw(lambda: label("dog", B.mid(0) + (.0 if B.p()[0] > .05 else .05), by - .80, 25)); self.play(FadeIn(B), FadeIn(E), FadeIn(src), FadeIn(d), FadeIn(hand), FadeIn(Tn), FadeIn(dog), run_time=.5)
        # ---- turning down squeezes good and bad alike
        self.until(T["a2"] - .2); self.play(t.animate(rate_func=smooth).set_value(.3), run_time=3.4); loop = label("The dog was taken to the hospital and is in stable condition.", 0, -2.1, 31); self.until(T["a2"] + 4.1); self.play(FadeIn(loop), run_time=.4)
        self.until(T["a3"] - .1); self.play(FadeOut(loop), t.animate(rate_func=smooth).set_value(1.), run_time=1.2); self.play(*[FadeOut(o) for o in (d, hand, Tn)], run_time=.4)
        # ---- top-k
        self.until(T["b1"] + .9); xk = B.x(C40); bl = blade(xk, by); bl.shift(UP * 3.6); forty = label("40 words", (B.x0 + xk) / 2, by + .62, 30); self.play(FadeIn(forty), run_time=.35); self.play(bl.animate(rate_func=rate_functions.ease_in_cubic).shift(DOWN * 3.6), run_time=.45)
        self.until(T["b1"] + 2.3); self.play(B.to("cut", C40), B.to("red", 0), run_time=.6); self.until(T["b1"] + 3.7); right = E[1]; self.play(B.v["hi"].animate(rate_func=smooth).set_value(C40), UpdateFromFunc(bl, lambda m: m.move_to([B.x(C40) + .03, by, 0])), forty.animate(rate_func=smooth).set_x(0), run_time=2.2)
        self.until(T["b2"]); cit = cite("Fan et al. 2018"); name = label("top-k", 0, -2.05, 52); kk = label("k = 40", 0, -2.75, 30, GOLD); self.play(FadeIn(name, shift=UP * .12), FadeIn(kk), FadeIn(cit), run_time=.4)
        # ---- one comb, two sentences
        self.until(T["c1"] - .2); B.v["T"].clear_updaters(); dog.clear_updaters(); self.play(*[FadeOut(o) for o in (name, kk, cit, bl, forty, dog, E, B)], run_time=.4); self.remove(B.v["T"]); ya, yb = 1.15, -2.05; U, V = Band(ya, h=.6, probs=p1), Band(yb, h=.6, probs=p2)
        ha, hb = label("The ferret chased the …", 0, ya + 1.55, 32), label("The ferret chased the mouse. The ferret chased the …", 0, yb + 1.55, 32); [h.shift(RIGHT * (-6.4 - h.get_left()[0])) for h in (ha, hb)]; self.until(T["c2"] - .1); self.play(FadeIn(U), FadeIn(ha), run_time=.5)
        comb = lambda b, y, p: VGroup(*[Line(A(x, y + .36), A(x, y + .82), stroke_width=2.4, color=INK) for x in b.x0 + (np.r_[0, p.cumsum()][:40] + p[:40] / 2) * (b.x1 - b.x0)]); K1, K2 = comb(U, ya, p1), comb(V, yb, p2); [K.shift(UP * .5) for K in (K1, K2)]; go = lambda K: LaggedStart(*[FadeIn(k, shift=DOWN * .5) for k in K], lag_ratio=.04); [K.shift(DOWN * .5) for K in (K1, K2)]
        self.until(T["c2"] + 2.6); self.play(go(K1), run_time=1.5); n1 = label("40 words, 31%", 0, ya - .72, 28); n1.shift(RIGHT * (-6.4 - n1.get_left()[0])); self.play(FadeIn(n1), run_time=.35); self.until(T["c3"] + .2); self.play(FadeIn(hb), run_time=.5); self.until(T["c3"] + 4.1); self.play(FadeIn(V), run_time=.5); self.until(T["c3"] + 5.4); mo = label("mouse, 90%", V.mid(0), yb - .72, 28); self.play(FadeIn(mo), run_time=.4)
        self.until(T["c4"] + .7); self.play(Indicate(n1, 1.1, GOLD), run_time=.8); self.until(T["c4"] + 1.9); self.play(go(K2), run_time=1.1); n39 = label("39 more", 0, yb + 1.0, 26, GOLD); n39.shift(RIGHT * (6.4 - n39.get_right()[0])); self.play(K2[1:].animate.set_color(GOLD), FadeIn(n39), run_time=.4)
        # ---- where to cut? two blades that cannot decide
        self.until(T["d1"] - .15); self.play(*[FadeOut(o) for o in (K1, K2, n39, n1, mo)], run_time=.35); b1, b2 = blade(U.x(.3), ya, 1.2), blade(V.x(.6), yb, 1.2); t0 = self.renderer.time
        def slide(b, mid, amp, w, ph, y): return lambda m, dt: m.move_to([U.x(mid + amp * np.sin(w * (self.renderer.time - t0) + ph)), y, 0])
        f1, f2 = slide(b1, .5, .36, 1.25, -.6, ya), slide(b2, .5, .36, 1.05, .8, yb); b1.add_updater(f1); b2.add_updater(f2); self.play(FadeIn(b1), FadeIn(b2), run_time=.4)
        # ---- the same share for both
        self.until(T["e1"] - .2); b1.clear_updaters(); b2.clear_updaters(); cit = cite("Holtzman et al. 2020"); self.play(b1.animate(rate_func=smooth).move_to([U.x(.9), ya, 0]), b2.animate(rate_func=smooth).move_to([V.x(.9), yb, 0]), FadeIn(cit), run_time=1.6); nine = VGroup(label("90%", U.x(.9), ya - .88, 26, GOLD), label("90%", V.x(.9), yb - .88, 26, GOLD)); self.play(FadeIn(nine), run_time=.4)
        self.until(T["e2"] + .5); q = ValueTracker(0); cs = [np.r_[0, p.cumsum()] for p in (p1, p2)]
        def fill():
            g = VGroup()
            for b, y, p, c in ((U, ya, p1, cs[0]), (V, yb, p2, cs[1])):
                v = q.get_value(); w = min(v, C90) if p is p1 else float(np.interp(v, [0, .12, 1], [0, p2[0], p2[0]])); g.add(Rectangle(width=max(.001, w * (b.x1 - b.x0)), height=.6, stroke_width=0, fill_color=GOLD, fill_opacity=.55).move_to([b.x0, y, 0], aligned_edge=LEFT))
            return g
        F = always_redraw(fill); self.add(F, b1, b2); self.play(q.animate(rate_func=lambda a: a ** 1.4).set_value(C90), run_time=self.span(T["e2"] + .5, 4.4)); self.until(T["e2"] + 5.0); self.play(U.to("cut", .9), V.to("cut", p2[0]), run_time=.5)
        num = lambda s, y: (lambda l: l.shift(RIGHT * (6.4 - l.get_right()[0])))(label(s, 0, y, 38, GOLD)); self.until(T["f1"] + 1.4); m1 = num("3,190 words", ya + 1.0); self.play(FadeIn(m1, shift=UP * .1), run_time=.4); self.until(T["f1"] + 4.2); m2 = num("1 word", yb + 1.0); self.play(FadeIn(m2, shift=UP * .1), run_time=.4)
        self.until(T["f2"] + .3); self.play(Indicate(m1, 1.12, GOLD), run_time=.8); self.until(T["f2"] + 1.8); self.play(Indicate(m2, 1.12, GOLD), run_time=.8)
        self.until(T["f2"] + 3.2); F.clear_updaters(); pn = label("top-p", .75, 2.62, 60); ns = label("nucleus sampling", .75, 2.08, 30, GOLD); self.play(FadeIn(pn, shift=UP * .12), run_time=.4); self.until(T["f2"] + 4.9); self.play(FadeIn(ns), run_time=.4)
        # ---- the ferret on the shortened line
        self.until(T["g1"] - .85); by = -2.55; S = Band(by, h=.72, hi=C90); draws = tag("GPT-2 small, picked from six draws"); self.play(*[FadeOut(o) for o in (V, hb, m2, b2, nine, F, U, ha, m1, b1, pn, ns, cit, src)], run_time=.35); self.play(FadeIn(S), FadeIn(draws), run_time=.35)
        P = passage(TEXT, -6.0, 2.75, 12.2, 37, .78); ts = spoken("s07_cut", T, ("g1", "g2", "g3"), len(P)); reveal(self, P, ts); self.add(P); m = ball(0, 0, .12); ball_path(self, ts[4:], [S.x(d["ball"] * C90) for d in DROPS], by + .49, m); self.until(ts[4] - .5); self.play(FadeIn(m), run_time=.2)
        self.until(T["g3"] + 2.2); m.clear_updaters(); P.clear_updaters(); self.play(FadeOut(m), run_time=.4); self.until(T["h2"]); self.play(S.to("level", .35), run_time=.8); self.until(END - .45); self.play(*[FadeOut(o) for o in (P, draws, S)], run_time=.45); print("animations:", self.renderer.num_plays)
