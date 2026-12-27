"""3.4, scene 9: Pocket cools down and writes a sentence. The whole run on one screen, and what it was ever asked to do."""
from kit import *
from s03_dial import Grain

T = dict(a1=1.0, b1=9.2, c1=20.8, c2=33.2)
END = 40.7
MUSIC = [(0, .4), (4, .7), (9, .5), (20, .6), (26, .45), (35, .6), (41, .5)]
B = Box(-5.95, 1.35, -2.9, 2.75, 0, 10, 0, 6.6); BW = Box(-6.5, 6.5, -1.75, 3.0, 0, 10, 0, 6.6)
def plan(u): return np.where(u < 1, u, np.where(u < 7, 1., .06 + .94 * (1 + np.cos(np.pi * np.clip((u - 7) / 3, 0, 1))) / 2)) * np.where(u > 5.9, .8, 1.)


def over(m, c, v):
    a = v["ch"]; t = m.time
    if a > .01:
        w = v["wide"]; b = B.mix(BW, w); frame(c, b, a=a * (1 - .6 * w)); p = v["p"]
        if w > .5:
            o = (w - .5) * 2 * a; q = U[(U >= 5) & (U <= 5.35)]; neon(c, b.pts(q, 1.95 + 3.2 * np.clip((q - 5) / .05, 0, 1) * np.exp(-np.maximum(q - 5.05, 0) * 9)), .045, GOLD, .75 * o); q = np.linspace(5.8, 6.12, 40); neon(c, b.pts(q, 1.9 + 14 * (q - 5.8) ** 1.05), .055, WRONG, .85 * o)
            save(c, float(b.x(5.72)), float(b.y(1.9)), .8, o); u = np.linspace(0, 10, 300); y0 = -3.15; k = u <= 10 * v["dp"]
            stroke(c, [(b.b[0], y0), (b.b[1], y0)], .02, EDGE, o); neon(c, np.column_stack([b.x(u[k]), y0 + .85 * plan(u[k])]), .045, INK, o)
        run(c, b, p, a, w=.055 + .02 * w)
        if w < .5: tower(c, 4.35, 1.75, 1.75, .42 + .5 * ease(7, 10, p), t, a * (1 - 2 * w)); dial(c, .35, 1.95, .62, float(plan(np.array(p))) * .7, a * (1 - 2 * w))


class Whole(VoiceScene):
    T, sid = T, "s09_whole"
    def construct(self):
        P = Painted(over, ch=0., wide=0., p=6.3, dp=0.); self.add(P); il = tag(); tk = ticks(B); sh = Sheet(3, 4.35, -2.0, 4.9, 2.1, 28); self.play(P.to("ch", 1.), FadeIn(il), FadeIn(tk), FadeIn(sh), run_time=.4); self.play(P.to("p", 7.), run_time=self.left("a1", "cool", d=-.1), rate_func=linear); self.play(P.to("p", 8.1), run_time=self.left("a1", "words", d=.2), rate_func=linear)
        s4 = Sheet(4, 4.35, -2.0, 4.9, 2.1, 28); self.play(FadeOut(sh.text), run_time=.2); s4.type_(self, 2.4, P.to("p", 9.2)); self.play(P.to("p", 10.), run_time=self.left("b1", None, 0, -.6), rate_func=linear)
        # ---- the entire run
        self.play(FadeOut(tk), FadeOut(sh.paper), FadeOut(s4.text), P.to("wide", 1.), run_time=.8); say = [("kQ7vZ mB2x", -5.0, 3.05), ("e taoh n si", -3.05, 1.72), ("the wos ther", -1.6, .85), ("the lamp said no.", -.95, -.95), ("could find the harbour.", 4.5, .05)]; pl = []
        for k, (q, x, y) in enumerate(say): pg = quote([q], x, y, 24, h=.52); pg[0][0].stretch_to_fit_width(pg[1].width + .5).move_to([x, y, 0]); pg[0][1].stretch_to_fit_width(pg[1].width + .5).move_to([x, y, 0]); pl.append(pg)
        self.play(LaggedStart(*[FadeIn(q, shift=UP * .15) for q in pl], lag_ratio=.35), run_time=1.5); self.on("b1", "chose", d=-.2); dl = label("step size", -5.7, -2.05, 26, INK, "BOLD"); self.play(FadeIn(dl), P.to("dp", 1.), run_time=2.4, rate_func=linear); self.on("b1", "back", d=-.2); r = Circle(.62, stroke_color=GOLD, stroke_width=6).move_to([float(BW.x(5.85)), -.15, 0]); self.play(Create(r), run_time=.5)
        self.on("b1", "not", d=-.2); G = Grain(z=-3); G.v["order"].set_value(1.); self.add(G); self.play(G.to("light", .75), P.to("ch", 0.), *[FadeOut(q) for q in pl], FadeOut(r), FadeOut(dl), run_time=.7); n = plate("10,000,000 numbers, none set by hand", 0, 0, 46); self.play(FadeIn(n), run_time=.35)
        # ---- what it's scored on
        self.until(self.T["c1"] - .1); s = quote(WRITES[4], 0, .4, 48, gap=.95); self.play(FadeOut(n), G.to("light", .22), run_time=.25); self.play(FadeIn(s), run_time=.3); iv = plate("invented", 0, -2.35, 36, GOLD, GOLD); self.on("c1", "invention", d=-.2); self.play(FadeIn(iv), run_time=.3); self.on("c1", "real", d=-.2); self.play(FadeOut(s), FadeOut(iv), FadeOut(il), run_time=.4)
        line = "The baker left the lamp o"; X, W = -6.2, .47; tl = typed([line], X, .72, 52, 0, INK, "BOLD")[0]; XB = tl.get_right()[0] + .45; bx = RoundedRectangle(width=.7, height=1.0, corner_radius=.1, stroke_color=GOLD, stroke_width=5, fill_color=NODE, fill_opacity=1).move_to([XB, .9, 0]); qm = label("?", XB, .72, 48, GOLD, "BOLD"); bk = Rectangle(width=14.3, height=1.7, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to([0, .9, 0]); self.play(FadeIn(bk), LaggedStart(*[FadeIn(q) for q in tl], lag_ratio=.05), run_time=1.1); self.play(FadeIn(bx), FadeIn(qm), run_time=.3)
        bars = VGroup(); il = tag()
        for k, (ch, h) in enumerate((("n", 1.75), ("f", .55), ("r", .16), ("␣", .10))): x = 4.2 + .72 * k - .6; bars.add(VGroup(Rectangle(width=.5, height=h, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x, -2.75 + h / 2, 0]), label(ch, x, -3.2, 28, INK, "BOLD")))
        self.on("c1", "next", d=-.5); self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=.15), *[FadeIn(b[1]) for b in bars], FadeIn(il), run_time=.7); wh = plate("the only score: what comes next", -2.6, -1.9, 38, GOLD, GOLD); self.play(FadeIn(wh), run_time=.3); self.on("c1", "spelling", d=-.2); self.play(Indicate(tl[3:8], color=GOLD, scale_factor=1.03), run_time=.8); self.on("c1", "easier", d=-.6); self.play(FadeOut(qm), Indicate(bars[0], color=GOLD), FadeIn(label("n", XB, .72, 52, GOLD, "BOLD").set_z_index(3)), run_time=.6)
        # ---- end card
        self.until(self.T["c2"] - .1); self.play(*[FadeOut(q) for q in self.mobjects if q is not G and not isinstance(q, (ValueTracker, Painted))], G.to("light", .55), run_time=.5); q = title("What else is in there?", y=.1, size=60); k = Rectangle(width=14.3, height=1.7, stroke_width=0, fill_color=BG, fill_opacity=.72).move_to([0, .3, 0]); self.play(FadeIn(k), FadeIn(q), run_time=.45); self.until(END - 3.0); e = VGroup(label("Next", 0, .75, 34, SOFT), label("Three Papers and a Bet", 0, -.25, 62, INK, "BOLD")).set_z_index(25); self.play(FadeOut(q), run_time=.25); self.play(k.animate.stretch(1.35, 1), FadeIn(e), G.to("light", .35), run_time=.4); self.finish(END)
