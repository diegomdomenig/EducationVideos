"""7.9, scene 1: why is the moon following us? An answer, and a mark that can't be defended."""
from kit import *

T = dict(a1=0.5, a2=7.2, a3=17.6, b1=24.2, b2=31.4)
END = 46.0
MUSIC = [(0, .5), (6, .4), (17, .2), (25, .5), (36, .8)]
C0, R0 = np.array([0., -2.95]), 4.75; at = lambda v, r: C0 + r * np.array([np.cos(np.pi * (1 - v / 10)), np.sin(np.pi * (1 - v / 10))])


def dial(m, c, v):
    """A dial from 0 to 10 whose hub is the moon. n1, n2 the needles, gap the red space between them, more the ninth mark."""
    a = v["a"]
    if a < .01: return
    c.set_line_cap(cairo.LINE_CAP_BUTT); ink(c, "#232A3B", a); c.set_line_width(.62); c.new_sub_path(); c.arc(*C0, R0 - .45, 0, np.pi); c.stroke()
    if v["gap"] > .01: ink(c, WRONG, .75 * v["gap"] * a); c.new_sub_path(); c.arc(*C0, R0 - .45, np.pi * (1 - .8), np.pi * (1 - .8 + .2 * v["gap"])); c.stroke()
    if v["more"] > .01: ink(c, GOLD, v["more"] * (.65 + .3 * np.sin(5 * m.time)) * a); c.new_sub_path(); c.arc(*C0, R0 - .45, np.pi * .1, np.pi * .2); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); [stroke(c, [at(k / 2, R0 - .12), at(k / 2, R0 - (.78 if k % 2 == 0 else .4))], .07 if k % 2 == 0 else .035, SOFT, a) for k in range(21)]
    for n, col, o in ((v["n2"], SOFT, v["two"]), (v["n1"], INK, 1.)):
        if o > .01: glow(c, *at(n, R0 - .9), .5, col, .6 * o * a); stroke(c, [at(n, .6), at(n, R0 - .9)], .15, col, o * a)
    moon(c, *C0, 1.0, a, .45)


TRIES = [("5 + 3 + 7 = 15", 0), ("7 × 3 + 5 = 26", 0), ("5 × 3 + 7 = 22", 1)]
def marks(m, c, v):
    a = v["a"]
    if a < .01: return
    calculator(c, -4.1, -.05, 5.3, v["lamp"], a)
    for k, (_, ok) in enumerate(TRIES):
        u = v["n"] - k
        if u > .01: y = 2.0 - 1.75 * k; o = a * v["rows"]; box(c, 2.6, y, 7.0, 1.35, .14, "#1B2130", o, GOLD if ok and u > .6 else EDGE, .05); u > .6 and (tick(c, 5.4, y, .30, o, .13) if ok else cross(c, 5.4, y, .24, o, .11))
    if v["moon"] > .01: q = v["moon"] * a; box(c, 2.6, .25, 7.0, 4.85, .2, "#131A2C", q, SOFT, .05); moon(c, 5.25, -1.45, .55, q, .3)


class Mark(VoiceScene):
    T, sid = T, "s01_mark"
    def construct(self):
        D = Drive(kid=1., arm=0., start=3.); self.add(D); self.play(FadeIn(D), run_time=.4); self.on("a1", "from", d=-.1); self.play(D.to("arm", 1.), run_time=.9)
        q = left(["“Why is the moon", "following us?”"], -6.2, 2.35, 64, 1.02, INK, "BOLD"); self.on("a1", "why"); self.play(lines_in(q, .5), D.to("halo", 1.), run_time=1.3)
        self.on("a2", "heres", d=-.05); self.play(FadeOut(q), D.to("halo", 0.), D.to("arm", 0.), run_time=.4); an = left(ANSWER, -6.1, 2.85, 40, .64); tg = tag(); self.play(FadeIn(tg), run_time=.2)
        cue = [("moon", 0), ("hardly", 0), ("trees", 0), ("rush", 0), ("isnt", 0), ("only", 0)]
        for k, (w, n) in enumerate(cue):
            self.on("a2", w, n); extra = [D.to("trees", .22), D.to("halo", 1.)] if k == 0 else [D.to("trees", 1.), D.to("halo", 0.), D.to("speed", 1.)] if k == 2 else []
            self.play(FadeIn(an[k], shift=UP * .12), *extra, run_time=.5)
        G = Painted(dial, a=1., n1=0., n2=0., two=0., gap=0., more=0.); nums = VGroup(*[big(str(k), *at(k, R0 + .38), 38 if k < 10 else 38, SOFT).shift(DOWN * .14) for k in range(11)])
        self.until(self.T["a3"] - .15); self.swap([D, an, tg], [G], .5, [nums]); mk = big("How good is that?", 0, 3.15, 54); self.play(FadeIn(mk), G.to("n1", 3.), run_time=.5); self.on("a3", "give", d=-.2); self.play(G.to("n1", 9.3), run_time=1.1); self.play(G.to("n1", 5.2), run_time=1.); self.play(G.to("n1", 8.9), run_time=1.)
        self.play(G.to("n1", 6.4), run_time=1.1); self.play(G.to("n1", 9.2), run_time=1.); self.until(self.T["b1"] - .7); self.play(G.to("n1", 8.), run_time=.6)
        w1 = big("Why not 9?", 0, 3.15, 54, GOLD); self.on("b1", "more", d=-.5); self.play(FadeOut(mk), run_time=.2); self.play(FadeIn(w1), G.to("more", 1.), run_time=.4)
        y1, y2 = plate("you", 5.75, .75, 36), plate("next to you", 3.85, 2.45, 36, SOFT); self.on("b1", "person", d=-.1); self.play(G.to("two", 1.), G.to("more", 0.), G.to("n2", 6.), FadeOut(w1), FadeIn(y1), FadeIn(y2), run_time=.8)
        w2 = big("8 or 6?", 0, 3.15, 54); self.play(G.to("gap", 1.), FadeIn(w2), run_time=.6)
        M = Painted(marks, a=1., lamp=0., n=0., rows=1., moon=0.); tx = [big(s, 2.05, 1.84 - 1.75 * k, 50, INK if ok else SOFT) for k, (s, ok) in enumerate(TRIES)]
        self.until(self.T["b2"] - .1); self.swap([G, nums, w2, y1, y2], [M], .5)
        for k, w in enumerate(("22", "3", "calculator")): self.on("b2", w, d=-.2); self.play(M.to("n", k + 1.), FadeIn(tx[k]), *([M.to("lamp", 1.)] if k == 2 else []), run_time=.5)
        self.on("b2", "but", d=-.1); s = left(["The moon is so far", "away that it hardly", "shifts in the window.", "The trees are close …"], -.55, 1.75, 38, .82); self.play(M.to("rows", 0.), M.to("lamp", 0.), *[FadeOut(x) for x in tx], run_time=.4); self.play(M.to("moon", 1.), FadeIn(s), run_time=.5); qm = big("?", -4.1, 1.05, 90, GOLD); self.on("b2", "how"); self.play(FadeIn(qm, scale=1.3), run_time=.4); self.on("b2", "answer", 1); self.play(Swell(qm), run_time=.7)
        D2 = Drive(arm=1., halo=.6, start=30.); self.until(self.T["b2"] + 10.9); self.swap([M, s, qm], [D2], .5); tt = left(["Beyond the", "Answer Key"], -6.1, 1.95, 88, 1.3, INK, "BOLD"); su = left(["Rubrics and AI Judges"], -6.0, -.35, 42, 1, GOLD); self.play(lines_in(tt, .4), run_time=.9); self.play(FadeIn(su), run_time=.4); self.finish(END)
