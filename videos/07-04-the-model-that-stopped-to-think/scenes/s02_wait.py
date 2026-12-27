"""7.4, scene 2: what a model does with more time."""
from kit import *

T = dict(a1=0.4, b1=14.2, c1=23.5, d1=31.6)
END = 45.0
MUSIC = [(0, .4), (12, .25), (20, .1), (23, .45), (31, .6), (44, .4)]
WORD = "raspberry"; RS = [0, 6, 7]; DROPPED = 7


class Trace(Painted):
    """head: the end of the ribbon (0 to 1 is one frame); scan: a light over the letters; run: how far the ribbon has scrolled"""
    def __init__(self): super().__init__(Trace.paint, z=-6, a=1., x=-7.2, off=0., scan=-9., hide=0., w=1.)
    def paint(self, c, v):
        a = v["a"]; night(c, a); tape(c, -7.4, v["x"], -2.35, .95, a * v["w"], self.time, .62, v["off"])
        if v["hide"] > .01: h = 1.9 * v["hide"]; box(c, 0, -2.35, 13.4, h, .16, "#0B0D13", .95 * a, SOFT, .04); [stroke(c, [(x, -2.35 - h * .36), (x + .5, -2.35 + h * .36)], .09, "#FFFFFF", .05 * a * v["hide"]) for x in (-6.5 + (i * 1.17 + .3 * self.time) % 12.6 for i in range(11))]
        if v["scan"] > -1: x = -5.6 + 1.4 * v["scan"]; g = cairo.LinearGradient(x - 1.1, 0, x + 1.1, 0); g.add_color_stop_rgba(0, *rgb("#FFFBEA"), 0); g.add_color_stop_rgba(.5, *rgb("#FFFBEA"), .20 * a); g.add_color_stop_rgba(1, *rgb("#FFFBEA"), 0); c.set_source(g); c.rectangle(x - 1.1, .1, 2.2, 2.6); c.fill(); glow(c, x, .15, .5, "#FFFBEA", .6 * a)


def by_itself(m, c, v):
    """Two ribbons: one needs a hand, the other turns round on its own."""
    t = m.time; night(c)
    tape(c, -6.4, mix(-6.4, -2.4, v["p"]) + 3.4 * v["q"], 1.55, .62, 1., t, .42)
    for k, x in enumerate((-2.4,)): 
        if v["hand"] > .01: glow(c, x + .75, 1.55, 1.3, GOLD, .5 * v["hand"])
    # o1: a path with turns
    L = v["o"] * PLEN; i = int(np.searchsorted(PS, L)); pts = PATH[:max(2, i)]
    if v["o"] > .01:
        c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, pts, .74, "#FFFBEA", .07); stroke(c, pts, .52, TAPE); c.set_dash([.34, .11]); stroke(c, pts, .24, TILE, .9); c.set_dash([]); c.set_line_cap(cairo.LINE_CAP_ROUND); glow(c, *pts[-1], .9, "#FFFBEA", .6)
_seg = []
for y, d in ((-.55, 1), (-1.55, -1), (-2.55, 1)):
    x = np.linspace((-6.4 if y > -1 else -5.6) if d > 0 else 5.6, 5.6 if d > 0 else -5.6, 200); _seg.append(np.column_stack([x, np.full(200, y)]))
    if y > -2.5: q = np.linspace(np.pi / 2, -np.pi / 2, 40); cx = 5.6 if d > 0 else -5.6; _seg.append(np.column_stack([cx + d * .5 * np.cos(q), y - .5 + .5 * np.sin(q)]))
PATH = np.concatenate(_seg); PS = np.r_[0, np.hypot(*np.diff(PATH, axis=0).T).cumsum()]; PLEN = PS[-1]


class Wait(VoiceScene):
    T = T
    def construct(self):
        P = Trace(); src = source("s1: Muennighoff et al. 2025, Figure 3"); hd = big("what is being bought?", 0, 1.3, 92); self.play(FadeIn(P), FadeIn(hd), run_time=.3); self.play(P.to("x", 7.6, rate_func=linear), run_time=self.left("a1", 3.0)); h0 = big("OpenAI: thoughts hidden", 0, 1.3, 80, SOFT); self.play(FadeOut(hd), FadeIn(h0), P.to("hide", 1.), run_time=.5); hd = h0; self.play(P.to("off", 3., rate_func=linear), run_time=self.left("a1", 5.8)); s1 = big("s1: thoughts in plain view", 0, 1.3, 80); s0 = plate("January 2025", 0, -.05, 52); self.play(FadeOut(hd), FadeIn(s1), FadeIn(s0), FadeIn(src), P.to("hide", 0.), run_time=.5); self.play(P.to("off", 9., rate_func=linear), run_time=self.left("a1", 10.2))
        q = big("How many r in", 0, 3.05, 58, SOFT); L = VGroup(*[label(ch, -5.6 + 1.4 * i, .85, 150, INK, "BOLD") for i, ch in enumerate(WORD)]).set_z_index(5); self.swap([s0, s1], [q, L], .5); self.play(P.to("x", -7.2), run_time=.5)
        # ---- first count: one letter goes missing
        num = lambda n, i, col=INK: label(str(n), -5.6 + 1.4 * i, -.72, 66, col, "BOLD").set_z_index(7); self.on("b1", .1); self.play(P.to("scan", 0.), run_time=.2); n1 = num(1, 0); self.go(FadeIn(n1), t=.2); self.play(P.to("scan", 6., rate_func=linear), P.to("x", -1.8, rate_func=linear), run_time=self.left("b1", 1.6)); self.play(L[DROPPED].animate.set_opacity(.16), P.to("scan", 8.), run_time=.7); n2 = num(2, 6); self.go(FadeIn(n2), t=.25)
        self.on("b1", 2.9); two = plate("2", 0, -2.35, 80, WRONG, WRONG); two.shift(RIGHT * .1); self.play(FadeIn(two, scale=1.2), P.to("x", -.55), P.to("scan", 9.6), run_time=.4); self.on("b1", 4.0); fin = plate("the end", 3.15, -2.35, 80, SOFT); self.go(FadeIn(fin)); self.on("b1", 7.5); self.go(FadeOut(fin, shift=DOWN * .6), t=.25); wt = plate("Wait", 2.2, -2.35, 80, GOLD, GOLD); self.play(FadeIn(wt, shift=DOWN * 1.2), run_time=.45)
        # ---- once more
        self.on("c1", .3); self.play(P.to("x", 7.6), run_time=1.0); self.play(P.to("off", 3., rate_func=linear), two.animate.shift(LEFT * 3), wt.animate.shift(LEFT * 3), FadeOut(n1), FadeOut(n2), L[DROPPED].animate.set_opacity(1), P.to("scan", -.8), run_time=self.left("c1", 3.2, least=1.0)); c_ = []
        for k, i in enumerate(RS): self.play(P.to("scan", float(i)), P.to("off", 3.5 + .5 * k), run_time=(.25, .8, .35)[k]); n = num(k + 1, i, GOLD); c_.append(n); self.play(FadeIn(n), L[i].animate.set_color(GOLD), run_time=.2)
        self.on("c1", 5.0); three = plate("3", 4.4, -2.35, 80, INK, INK); self.go(FadeIn(three, scale=1.2)); x = Line([-3.7, -2.75, 0], [-2.1, -1.95, 0], color=WRONG, stroke_width=11).set_z_index(14); self.on("c1", 7.0); self.go(Create(x)); self.on("d1", 1.0)
        # ---- pushed, or trained
        Q = Painted(by_itself, p=0., q=0., hand=0., o=0.); h1 = big("s1, January 2025: pushed from outside", 0, 2.75, 48, SOFT); self.swap([P, q, L, two, wt, three, x, *c_], [Q], .5); an = big("more time, another chance", 0, -.9, 84); self.play(Q.to("p", 1.), FadeIn(an), run_time=1.6); self.on("d1", 3.5); self.go(FadeIn(h1), FadeOut(src), FadeOut(an)); w2 = plate("Wait", -1.35, 1.55, 54, GOLD, GOLD); self.play(FadeIn(w2, shift=DOWN * .8), Q.to("hand", 1.), run_time=.4); self.play(Q.to("q", 1.), w2.animate.shift(RIGHT * .1), run_time=.9)
        self.on("d1", 5.6); h2 = big("o1, September 2024: goes on by itself", 0, .45, 48, INK); self.play(FadeIn(h2), Q.to("o", .12), run_time=.6); self.play(Q.to("o", 1., rate_func=linear), run_time=self.left("d1", 11.0)); tr = plate("trained with reinforcement learning", 0, -3.30, 34, GOLD, GOLD); self.go(FadeIn(tr), FadeIn(s2 := small("OpenAI 2024", 6.75, 3.74)), t=.35); self.finish(END)
