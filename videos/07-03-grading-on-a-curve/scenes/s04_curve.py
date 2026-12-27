"""7.3, scene 4: the spread, the frame that stretches both groups, and grading on a curve. The shot to remember."""
from kit import *

T = dict(a1=0.5, b1=21.3, c1=27.7, d1=37.2, e1=54.5)
END = 64.4
MUSIC = [(0, .4), (19, .5), (22, .8), (32, .7), (41, .4), (58, .7), (67, .8)]
SQ, Q0 = 4.0, np.array([1 / 8] * 3 + [7 / 8] + [1 / 8] * 4)


def squares(m, c, v):
    """Eight squares, as wide as the eight distances. e: they share out their area until all are alike."""
    a = v["a"]; side = np.sqrt(mix(Q0 ** 2, np.full(8, SPREAD ** 2), v["e"])) * SQ * mix(0, 1, v["g"]); gap = .22; x = -(side.sum() + 7 * gap) / 2
    for i, s in enumerate(side): col = "#%02x%02x%02x" % tuple((255 * mix(rgb(COIN if i == ODD else BAD), rgb(COIN), v["e"])).astype(int)); glow(c, x + s / 2, -1.7 + s / 2, .9 * s, col, .25 * a); rect(c, x, -1.7, s, s, col, .92 * a); x += s + gap


def bracket_(x, y, h): s = .16; return VMobject(stroke_color=WATER, stroke_width=7).set_points_as_corners([A(x - s, y), A(x, y), A(x, y + h), A(x - s, y + h)]).set_z_index(11)
def bracket_h(x, y, w): s = .16; return VMobject(stroke_color=INK, stroke_width=7).set_points_as_corners([A(x, y + s), A(x, y), A(x + w, y), A(x + w, y + s)]).set_z_index(11)


CLASS = np.array([5, 8, 6, 7, 10, 4, 6, 9, 5, 7, 3, 6.]); CLS = (CLASS - CLASS.mean()) / CLASS.std(); ME = 7
def school(m, c, v):
    """A class of twelve as columns above and below its average, with the frame. me: one of them lights up"""
    a = v["a"]; y = v["y"]; k = v["k"]; X = lambda i: (i - 5.5) * 1.05
    if v["f"] > .01:
        for w, o in ((.36, .10), (.075, 1.)): ink(c, COIN, o * v["f"] * a); c.set_line_width(w); rounded(c, 0, y, 12.9, 2 * k, .1); c.stroke()
        ink(c, COIN, .07 * v["f"] * a); rounded(c, 0, y, 12.9, 2 * k, .1); c.fill()
    for i, g in enumerate(CLS): f = clip01(v["n"] - i); me = i == ME; o = a * (1 if me else 1 - .55 * v["me"]); spike(c, X(i), y, .62, g * k * f, COIN if me and v["me"] > .3 else (INK if g > 0 else SOFT), o); me and glow(c, X(i), y + g * k, 1.2, COIN, .5 * v["me"] * a)
    wavy(c, -6.4, 6.4, y, m.time, a)


class Curve(VoiceScene):
    T, sid = T, "s04_curve"
    def construct(self):
        U = 4.3; Y = -1.85; D = Stand(r=0., xl=0., gl=1.42, yl=Y, u=U, cut=1.); self.play(FadeIn(D), run_time=.4); self.on("a1", "tenfold", d=-.3); self.play(D.to("u", 1.15 * U, rate_func=there_and_back), run_time=.8); self.on("a1", "far", d=-.2); dd = VGroup(*[bracket_(-4.97 + 1.42 * i + (.0 if i != ODD else .75), Y, (-1 if i != ODD else 7) * U / 8) for i in (ODD,)]); self.go(Create(dd), t=.6)
        self.on("a1", "seven", d=-.2); f7 = frac(7, 8, -.0 + .95, .05, 96, COIN); self.go(FadeIn(f7), t=.35); self.on("a1", "seven", 1, d=-.2); f1 = [frac(1, 8, (i - 3.5) * 1.42, -3.12, 44, BAD) for i in range(8) if i != ODD]; self.play(LaggedStart(*[FadeIn(q) for q in f1], lag_ratio=.12), run_time=.8)
        # ---- squares
        self.on("a1", "square", d=-.2); Q = Painted(squares, a=1., e=0., g=0.); self.add(Q); self.play(D.to("a", 0.), Q.to("g", 1.), *[FadeOut(q) for q in (dd, f7, *f1)], run_time=.8); h1 = num("square", 0, 2.85, 70); self.go(FadeIn(h1), t=.25); self.on("a1", "average", 1, d=-.4); h2 = num("average", 0, 2.85, 70, WATER); self.play(Q.to("e", 1.), FadeOut(h1), run_time=1.0); self.go(FadeIn(h2), t=.25)
        self.on("a1", "root", d=-.4); w = SPREAD * SQ; xl = -(8 * w + 7 * .22) / 2; h3 = num("square root", 0, 2.85, 70); br = bracket_h(xl + 3 * (w + .22), -2.0, w); self.play(FadeOut(h2), Create(br), run_time=.4); self.go(FadeIn(h3), t=.25); self.on("a1", "third", d=-.4); v3 = num("0.33", xl + 3.5 * w + .66, -3.05, 92, COIN); self.go(FadeIn(v3, shift=UP * .2), t=.35); self.on("a1", "spread", d=-.2); h4 = num("the spread", 0, 2.75, 96, COIN); self.go(FadeOut(h3), t=.15); self.go(FadeIn(h4), t=.25); self.on("a1", "standard", d=-.2); h5 = num("standard deviation", 0, 1.75, 54, SOFT); self.go(FadeIn(h5), t=.35)
        # ---- the frame, first group
        self.until(self.T["b1"] - .2); D.set(u=G, xl=0., gl=1.15, yl=-2.2, fl=0., bl=0., bxl=-5.35); self.swap([Q.to("a", 0.), *[FadeOut(q) for q in (h4, h5, br, v3)]], [D.to("a", 1.)], .45); self.remove(Q); self.on("b1", "ruler", d=-.5); s0 = num("the spread", 3.2, -1.35, 44, COIN); self.play(D.to("fl", 1.), FadeIn(s0), run_time=.4); one = num("1", -5.95, -1.5, 80, COIN); self.on("b1", "seven", d=-.2); self.play(D.to("bl", 1.), FadeIn(one), run_time=.35); f7 = frac(7, 8, .55, -.9, 60, COIN); self.go(FadeIn(f7), t=.3)
        self.on("b1", "two", d=-.9); self.go(FadeOut(f7), FadeOut(s0), t=.2); self.play(D.to("u", STRETCH), run_time=1.6, rate_func=rate_functions.ease_in_out_cubic); s1 = num("+2.65", 2.45, 1.55, 100, COIN); self.go(FadeIn(s1, scale=.85), t=.35); m1 = num("−0.38", 2.9, -3.72, 58, BAD); self.go(FadeIn(m1), t=.3); self.on("b1", "first", d=-.2); self.go(Indicate(s1), t=.8)
        # ---- the second, upside down
        self.until(self.T["c1"] - .3); D.set(xr=3.45, gr=.74, r=0., yr=2.2, fr=1., br=1., bxr=.24); self.play(D.to("xl", -3.45), D.to("gl", .74), D.to("bl", 0.), FadeOut(one), s1.animate.scale(.72).move_to([-2.05, 2.1, 0]), m1.animate.scale(.85).move_to([-2.0, -3.52, 0]), run_time=.7); D.set(bxl=-.24); self.play(D.to("r", 1.), D.to("bl", 1.), run_time=.5); self.on("c1", "upside", d=-.2); o1, o2 = num("1", .14, -1.5, 56, COIN), num("1", -.14, 1.05, 56, COIN); self.go(FadeIn(o1), FadeIn(o2), t=.4)
        self.on("c1", "spread", d=-.3); self.play(D.to("fl", .35, rate_func=there_and_back), D.to("fr", .35, rate_func=there_and_back), run_time=.7); self.on("c1", "nought", d=-.2); r1 = num("+0.38", 5.0, 3.18, 58, COIN); self.go(FadeIn(r1), t=.35); self.on("c1", "miss", d=-.7); r2 = num("−2.65", 5.0, -2.55, 72, BAD); self.go(FadeIn(r2, scale=.85), t=.35); self.go(Indicate(r2), t=.7)
        # ---- a class
        self.until(self.T["d1"] - .15); C = Painted(school, a=0., n=0., k=1.35, y=-.45, f=0., me=0.); self.add(C); ex = tag(); self.play(D.to("a", 0.), *[FadeOut(q) for q in (s1, m1, r1, r2, o1, o2)], run_time=.25); C.set(a=1.); self.play(C.to("n", 12.), FadeIn(ex), run_time=.8); self.remove(D); self.on("d1", "grading", d=-.3); gc = num("grading on a curve", 0, 2.8, 78, COIN); self.play(FadeIn(gc), C.to("f", 1.), run_time=.4); self.on("d1", "grade", d=-.2); self.play(C.to("me", 1.), run_time=.4); self.on("d1", "far", d=-.2); gr = num("+1.4", (ME - 5.5) * 1.05 + 1.35, 1.1, 60, COIN); self.go(FadeIn(gr), t=.3); self.on("d1", "measured", d=-.1); self.play(C.to("k", 1.05, rate_func=there_and_back), run_time=1.4)
        self.on("d1", "so", d=-.2); self.play(C.to("a", 0.), FadeOut(gr), run_time=.4); self.remove(C)
        def exam(a, b, x): return VGroup(sheet(3.7, 4.5), label(a, 0, .75, 110, PENCIL, "BOLD"), label(b, 0, -.1, 50, PENCIL)).move_to([x, 0, 0]).set_z_index(8)
        E = [exam(*z) for z in (("9", "out of 10", -4.4), ("90", "out of 100", 0), ("19", "out of 20", 4.4))]; self.go(FadeIn(E[0], shift=UP * .4), t=.35); self.on("d1", "hundred", d=-.5); self.go(FadeIn(E[1], shift=UP * .4), t=.35); self.on("d1", "everybody", d=-.2); self.go(FadeIn(E[2], shift=UP * .4), t=.35); fr = num("+10 for free", 4.4, -3.4, 50, SOFT); self.on("d1", "ten", 1, d=-.1); self.go(FadeIn(fr), t=.25); st = [plate("+1.4", x, -1.4, 64, COIN) for x in (-4.4, 0, 4.4)]; self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in st], lag_ratio=.25), run_time=.7)
        # ---- three trees that are one
        self.until(self.T["e1"] - .2); xs = (-4.6, 0, 4.6); F = forest(["curve x1", "curve x10", "curve x100"], xs); F.set(a=0.); self.add(F); hs = [num(s, x, 2.75, 57) for s, x in zip(("out of 1", "out of 10", "out of 100"), xs)]; self.swap([FadeOut(q) for q in (*E, *st, fr, gc, ex)], [F.to("a", 1.), *[FadeIn(h) for h in hs]]); fr3 = [RoundedRectangle(width=4.35, height=7.3, corner_radius=.15, stroke_color=COIN, stroke_width=6).move_to([x, -.05, 0]) for x in xs]; self.on("e1", "graded", d=-.2); self.play(*[Create(q) for q in fr3], run_time=.5)
        self.play(*[F.to(f"t{i}", 1.) for i in range(3)], run_time=self.left("e1", "three", 1, d=-.1, least=2.5), rate_func=linear); ps = [num("97%", x, -3.42, 72, COIN) for x in xs]; self.on("e1", "ninety", d=-.3); self.play(LaggedStart(*[FadeIn(q) for q in ps], lag_ratio=.2), run_time=.6); self.go(*[Indicate(q, scale_factor=1.15) for q in ps], t=.8); self.finish(END)
