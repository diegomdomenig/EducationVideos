"""6.7, scene 3, the shot to remember: Good-Turing. The draws are the run saved in data/seen_once.json."""
from kit import *

T = dict(a1=0.4, b1=9.6, b2=16.7, c1=24.1, c2=33.6, d1=41.2, e1=51.4, f1=58.2)
END = 70.8
MUSIC = [(0, .5), (10, .7), (19, .3), (24, .5), (40, .2), (43, .6), (52, .7), (60, .6)]
ORDER = sorted(COUNT, key=lambda k: (-COUNT[k], DRAWS.index(k))); COLX = {k: -.98 + .525 * i for i, k in enumerate(ORDER)}; RS = .24
NTH = [DRAWS[:i].count(k) for i, k in enumerate(DRAWS)]


def shelf(m, c, v):
    """The list: a column for every colour. n marbles have left the urn, each on its way for three counts."""
    a = v["a"]; stroke(c, [(-1.4, -3.12), (6.75, -3.12)], .07, SOFT, a)
    for i, k in enumerate(DRAWS):
        q = v["n"] - i
        if q <= 0: continue
        e = sm(q / 3); x1, y1 = COLX[k], -2.84 + .49 * NTH[i]; x0, y0 = -4.3, 1.4; x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e + 1.0 * np.sin(np.pi * e); lone = COUNT[k] == 1
        marble(c, k, x, y, RS, a, 6 * (1 - e), v["rim"] * lone, v["rim"] * (not lone) * .75)


def slot(i): return (i % 10 - 4.5) * 1.30, 3.02 - (i // 10) * 1.10
class Forty(Painted):
    """All forty, one of which (self.j) can fly to the stand. e: how far. tw: its twins light up, the others dim. rim: the eight. scan: a light runs along."""
    j = 8
    def __init__(self, **v): super().__init__(Forty.paint, **(dict(a=1., come=0., e=0., tw=0., rim=0., scan=-2., stand=0.) | v))
    def paint(self, c, v):
        a = v["a"]; al = v["stand"] * a; glow(c, 0, -2.35, 2.6, "#FFF2D6", .30 * al); c.save(); c.translate(0, -3.45); c.scale(1, .17); disc(c, 0, 0, 1.55, "#59667F", al); ink(c, INK, al); c.set_line_width(.06); c.new_sub_path(); c.arc(0, 0, 1.55, 0, 7); c.stroke(); c.restore()
        if v["e"] > .01: x, y = slot(self.j); ink(c, SOFT, .7 * a); c.set_line_width(.035); c.set_dash([.12, .1]); c.new_sub_path(); c.arc(x, y, .46, 0, 7); c.stroke(); c.set_dash([])
        for i, k in sorted(enumerate(DRAWS), key=lambda t: t[0] == self.j):
            p = np.array(slot(i)); e = sm(clip(v["come"] * 1.7 - .7 * i / 40)); r = .46; s = np.exp(-((v["scan"] - i) / 1.4) ** 2); twin = k == DRAWS[self.j] and i != self.j
            if i == self.j and v["e"] > 0: q = sm(v["e"]); p = p + (np.array([0, -2.42]) - p) * q; r = r + .52 * q; twin = True
            n = clip(v["rim"] * 8 - LONE_AT.index(i)) if i in LONE_AT else 0.; dim = max(v["tw"] * (not twin), min(1, v["rim"]) * (i not in LONE_AT)); marble(c, k, *p, r * (.3 + .7 * e), a * e, .2 * np.sin(.8 * self.time + i), n, .85 * dim, max(s, v["tw"] * twin * (i != self.j) * (.6 + .4 * np.sin(5 * self.time))))
LONE_AT = [i for i, k in enumerate(DRAWS) if COUNT[k] == 1]


class UrnScene(VoiceScene):
    T, sid = T, "s03_urn"
    def construct(self):
        U = Urn(y=.12); U.hand = DRAWS[0]; self.play(FadeIn(U), run_time=.5); self.on("a1", "hundred", d=-.2); h = VGroup(big("100", -5.3, .85, 100), big("marbles", -5.3, -.30, 48)); self.go(FadeIn(h), t=.35); self.on("a1", "how", d=-.2); q = VGroup(big("?", 5.3, .85, 110), big("colours", 5.3, -.30, 48)); self.go(FadeIn(q), t=.35)
        self.on("a1", "draw", d=-.35); U.set(cx=5.1, cy=.35, big=1.35); self.play(FadeOut(q), U.to("out", 1.), run_time=.75); self.on("a1", "write", d=-.1); li = VGroup(RoundedRectangle(width=2.9, height=1.0, corner_radius=.16, stroke_color=SOFT, stroke_width=3, fill_color=PANEL, fill_opacity=1), big("1 ×", -.55, 0, 52)).move_to([5.1, -2.35, 0]); mk = Painted(lambda m, c, v: marble(c, DRAWS[0], 5.75, -2.35, .34, v["a"]), a=0.); mk.set_z_index(9); self.add(mk); self.play(FadeIn(li), mk.to("a", 1.), run_time=.35); self.on("a1", "put", d=-.15); self.play(U.to("out", 0.), run_time=.6); self.on("a1", "shake", d=-.35); self.play(U.to("shake", 1.), FadeOut(h), run_time=1.0)
        # ---- forty draws
        S = Painted(shelf, a=1., n=0., rim=0.); self.play(FadeOut(li), mk.to("a", 0.), U.to("x", -4.3), U.to("s", .74), U.to("y", -.58), FadeIn(S), run_time=.45); self.remove(mk); self.play(S.to("n", 43.), U.to("shake", 5.), run_time=max(1.2, self.left("b1", "15", d=.4)), rate_func=linear); f15 = big("15 colours", 2.75, 2.75, 84); self.go(FadeIn(f15), t=.3); self.on("b1", "eight", d=-.2); e8 = big("8 only once", 4.55, -1.80, 50, GOLD); self.play(S.to("rim", 1.), FadeIn(e8), run_time=.5)
        self.until(self.T["b2"] - .1); U.set(cx=-.55, cy=2.62, big=.82, q=1.); self.play(FadeOut(f15), S.to("rim", .35), run_time=.3); self.on("b2", "reach", d=-.1); self.play(U.to("out", 1.), U.to("shake", 5.6), run_time=.9); self.on("b2", "color", d=-.3); nw = big("a new colour?", 3.5, 2.62, 60); self.go(FadeIn(nw), t=.35); self.play(U.to("shake", 7.), run_time=2.2, rate_func=linear)
        # ---- imagine it had been the last
        self.until(self.T["c1"] - .1); F = Forty(); self.add(F); self.play(*[FadeOut(m) for m in (U, S, e8, nw)], F.to("come", 1.), run_time=1.0); self.remove(U, S); self.on("c1", "take", d=-.1); self.play(F.to("scan", 41.), run_time=1.4, rate_func=linear); F.set(scan=-3.); self.on("c1", "imagine", d=-.2); self.play(F.to("stand", 1.), F.to("e", 1.), run_time=1.0); la = big("the last one", -4.2, -2.35, 60); self.on("c1", "last", d=-.2); self.go(FadeIn(la), t=.3); self.on("c1", "color", d=-.2); nq = big("new to you?", 4.2, -2.35, 60); self.go(FadeIn(nq), t=.3); self.play(F.to("scan", 41.), run_time=1.3, rate_func=linear); F.set(scan=-3.)
        self.on("c2", "twin", d=-.2); self.play(F.to("tw", 1.), run_time=.5); self.on("c2", "answer", d=-.1); no = big("has a twin: no", 4.2, -2.35, 52); self.play(FadeOut(nq), FadeIn(no), run_time=.3); self.on("c2", "so", d=-.1); self.play(F.to("tw", 0.), F.to("e", 0.), F.to("stand", 0.), FadeOut(la), FadeOut(no), run_time=.5); hm = big("no twin: how many of 40?", 0, -2.35, 64); self.on("c2", "many", d=-.2); self.go(FadeIn(hm), t=.35); self.play(F.to("scan", 41.), run_time=self.T["d1"] - .25 - self.renderer.time, rate_func=linear); F.set(scan=-3.)
        # ---- one in five
        self.play(FadeOut(hm), run_time=.2); self.play(F.to("rim", 1.), run_time=1.1, rate_func=linear); r8 = big("8 of 40", 0, -2.35, 110, GOLD); self.go(FadeIn(r8), t=.35); self.on("d1", "one", d=-.2); self.play(F.to("scan", 41.), run_time=1.6, rate_func=linear); F.set(scan=-3.); self.on("d1", "one", 1, d=-.4); r5 = big("8 of 40 = 1 in 5", 0, -2.35, 110, GOLD); self.play(FadeOut(r8), FadeIn(r5), run_time=.35)
        # ---- open it
        self.until(self.T["e1"] - .1); U = Urn(y=.12, shake=2.); self.add(U); self.play(FadeOut(F), FadeOut(r5), FadeIn(U), run_time=.5); self.remove(F); tg = tag("a typical run: 8 in 10 land within 10 points"); g20 = VGroup(big("our guess", -5.3, 1.1, 43, GOLD), big("20%", -5.3, 0, 82, GOLD)); self.go(FadeIn(g20), FadeIn(tg), t=.3); self.on("e1", "open", d=-.1); self.play(U.to("fog", 0.), U.to("lit", 1.), run_time=.9); self.on("e1", "19", d=-.3); self.play(U.to("sort", 1.), U.to("know", 1.), run_time=1.6); g19 = VGroup(big("never seen", 5.3, 1.1, 40), big("19%", 5.3, 0, 82)); self.go(FadeIn(g19), t=.35)
        # ---- the name
        self.on("f1", "once", d=-.4); self.play(g20.animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.on("f1", "seen", 1, d=-.4); self.play(g19.animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.on("f1", "idea", d=-.3); self.play(FadeOut(g20), FadeOut(g19), FadeOut(tg), U.to("x", -3.85), U.to("s", .86), run_time=.6); n = VGroup(big("Alan Turing", 3.1, 1.75, 80), big("I. J. Good, 1953", 3.1, .55, 56), big("Good–Turing", 3.1, -1.05, 72, GOLD), big("estimate", 3.1, -2.25, 72, GOLD)); self.on("f1", "turings", d=-.1); self.go(FadeIn(n[0]), t=.3); self.on("f1", "jack", d=-.2); self.go(FadeIn(n[1]), t=.3); self.on("f1", "good", 1, d=-.2); self.go(FadeIn(n[2:]), t=.35); self.finish(END)
