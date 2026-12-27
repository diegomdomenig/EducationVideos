"""7.1, scene 5, the shot to remember: what is written down is on the ground floor, so the chain comes apart into climbs that fit."""
from kit import *

T = dict(a1=0.4, b1=11.2, c1=19.9, d1=32.6)
END = 40.8
MUSIC = [(0, .5), (10, .4), (18, .6), (24, .9), (31, 1.), (36, .4)]


def writer(m, c, v): tower(c, 0, -1.85, 5.6, 4.0, 6, v["a"], m.time, v["w"]); paper(c, 0, -2.75, 13.2, 1.0, v["a"])
def notes(m, c, v):
    """An older river with its note on the fifth floor, a new one, and a written word at the foot."""
    a = v["a"]; f = 5.4 / 7; y = -2.35 + 4.5 * f
    for x, w in ((-3.4, 1.), (3.4, v["w"])): tower(c, x, -2.35, 4.6, 5.4, 7, a, m.time + x, w)
    paper(c, 0, -3.0, 13.2, .95, a); on = clip01((v["w"] * 7 - 4.3) * 3); o = v["n"] * a; box(c, -2.0, y, .8, .52, .08, KEY, o, INK, .05); glow(c, -2.0, y, 1.0, KEY, .4 * o)
    if o > .01: dashed(c, [(-1.5, y), (mix(-1.5, 2.7, on), y)], .11, "#5FD6CC", o * on); on < .2 and v["try"] > .01 and (dashed(c, [(2.75, -2.35 + 5.4 * v["w"]), (-1.5, y)], .07, SOFT, .8 * o * v["try"]), cross(c, .1, y - 1.15, .38, o * v["try"], .14))


class Hero(VoiceScene):
    T = T
    def construct(self):
        W = Painted(writer, a=1., w=0.); self.play(FadeIn(W), run_time=.3); TXT = ("until", "the", "cup", "was", "full", ".", "She"); wd = [note(s, 0, 0, 48).width for s in TXT]; x0 = -(sum(wd) + .2 * 6) / 2; X = {s: x0 + sum(wd[:k]) + .2 * k + wd[k] / 2 for k, s in enumerate(TXT)}; ws = [note(s, X[s], -2.75, 48) for s in TXT[:4]]; self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .3) for q in ws], lag_ratio=.7), run_time=1.3)
        def climb(s, x, rt): self.play(W.to("w", 1., rate_func=linear), run_time=rt); n = note(s, 0, 2.9, 48); self.play(FadeIn(n, scale=.6), run_time=.18); self.play(n.animate(path_arc=0).move_to([3.4, 2.7, 0]), run_time=.22); self.play(n.animate.move_to([x, -2.75, 0]), W.to("w", 0.), run_time=.32); return n
        self.on("a1", 2.2); ws.append(climb("full", X["full"], 1.0)); ws.append(climb(".", X["."], 1.0)); self.on("a1", 5.8); self.play(*[q.animate(rate_func=there_and_back).shift(UP * .16) for q in ws], run_time=.5); ws.append(climb("She", X["She"], 1.4)); self.play(W.to("w", 1., rate_func=linear), run_time=self.left("a1", 10.2))
        # ---- notes and written words
        self.until(self.T["b1"] - .1); M = Painted(notes, a=1., w=0., n=0., **{"try": 0.}); g = tag("our tower · illustration"); self.play(*[FadeOut(q) for q in (W, *ws)], FadeIn(M), run_time=.35); self.remove(W); self.on("b1", .7); nt = big("a note", 0, 1.65, 40, "#5FD6CC"); self.play(M.to("n", 1.), FadeIn(nt), M.to("w", .22), run_time=.6); self.go(M.to("try", 1.), t=.4); self.on("b1", 2.6); self.play(M.to("w", 1., rate_func=linear), M.to("try", 0.), run_time=2.0); self.on("b1", 5.45); sl = note("14", -3.4, 2.95, 56); self.play(FadeIn(sl), FadeOut(nt), M.to("w", 0.), run_time=.3); self.play(sl.animate.move_to([0, 2.6, 0]), run_time=.3); self.play(sl.animate.move_to([0, -3.0, 0]), run_time=.45); self.play(sl.animate.move_to([3.4, -3.0, 0]).scale(1.15), M.to("w", .25), run_time=.4)
        # ---- the chain comes apart
        self.until(self.T["c1"] - 1.3); C = Climbs(); n, s = C.numbers(), C.steps(); P = Painted(lambda m, c, v: paper(c, 0, -3.1, 13.4, .95, v["a"]), z=-6, a=0.); self.play(FadeOut(M), FadeOut(sl), FadeIn(C), run_time=.3); self.remove(M); self.add(P, n, s); self.play(C.to("gap", 1.6), C.to("rim", 1.), run_time=1.2); self.play(*[C.to(f"p{k}", 1.) for k in range(3)], *[C.to(f"v{k}", 1.) for k in range(3)], P.to("a", 1.), run_time=1.65)
        roof = -2.35 + TH; S = []
        def out(k, txt, lane, to, rt=.95):
            m = Slip(txt, drop((C[f"x{k}"], roof + .32), to, lane, roof + .95), 54, 1.05); S.append(m); self.play(FadeIn(m, scale=.5), run_time=.18); self.play(m.u.animate(rate_func=smooth).set_value(1.), run_time=rt)
        self.on("c1", 2.05); self.play(C.to("w0", 1., rate_func=linear), C.to("lit", 3., rate_func=linear), C.to("rim", 0.), run_time=1.35); self.on("c1", 3.7); out(0, "14", -2.27, (0, -3.1)); self.on("c1", 5.3); self.play(C.to("w1", 1., rate_func=linear), C.to("lit", 6., rate_func=linear), run_time=1.35); self.on("c1", 6.95); out(1, "8", 2.28, (4.55, -3.1), .85); self.on("c1", 8.3); self.play(C.to("w2", 1., rate_func=linear), C.to("lit", 8., rate_func=linear), run_time=1.2)
        self.on("c1", 9.85); e = plate("13", 4.55, 3.12, 64, GOLD, GOLD); self.go(FadeIn(e, shift=UP * .5), t=.35); self.play(e.animate(rate_func=there_and_back).scale(1.15), run_time=.8)
        # ---- three climbs in a row are a tower three times the height
        self.on("d1", 1.4); k_ = .53; one = Painted(lambda m, c, v: tower(c, -4.6, -3.8, TW * .53, TH * .53, 6, v["a"], m.time, .5 + .5 * np.sin(1.8 * m.time)), a=1.); lb = big("1 climb", -4.6, -.75, 64, INK); self.play(FadeOut(P), *[FadeOut(m) for m in S], e.animate.move_to([3.9, 3.0, 0]), FadeIn(one, rate_func=when(1.6, 1.1, .45)), *[C.to(f"s{k}", k_) for k in range(3)], *[C.to(f"x{k}", 0.) for k in range(3)], *[C.to(f"y{k}", -3.8 + k * TH * k_ * 1.045) for k in range(3)], run_time=1.6); self.on("d1", 3.4); br = VGroup(DoubleArrow([1.5, -3.8, 0], [1.5, 3.6, 0], buff=0, color=GOLD, stroke_width=7), big("3 climbs", 4.2, -.1, 88, GOLD)); self.go(FadeIn(br), FadeIn(lb), t=.4); self.on("d1", 5.6)
        P2 = Painted(lambda m, c, v: paper(c, 0, -3.1, 13.4, .95, v["a"]), z=-6, a=0.); self.add(P2); [m.u.set_value(1.) for m in S]; self.play(FadeOut(br), FadeOut(lb), FadeOut(one), P2.to("a", 1.), *[C.to(f"s{k}", 1.) for k in range(3)], *[C.to(f"x{k}", 4.55 * (k - 1)) for k in range(3)], *[C.to(f"y{k}", -2.35) for k in range(3)], e.animate.move_to([4.55, 3.12, 0]), run_time=1.1); self.play(*[FadeIn(m) for m in S], run_time=.3); self.finish(END)
