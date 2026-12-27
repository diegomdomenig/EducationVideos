"""9.1, scene 1: one piece of the strip wasn't written by the model."""
from kit import *

T = dict(a1=0.6, b1=12.5, c1=24.4)
END = 40.5
MUSIC = [(0, .45), (10, .5), (20, .75), (24, .5), (30, .6), (37, .8)]


class Piece(S):
    T, sid = T, "s01_piece"
    def construct(self):
        W = World(SUM(), RES, REQ, [range(0, 6), *ROWS], pitch=1.95, most=.98, stamp=0., tw=0., strip=1., fold=1.); self.add(W)
        win = VGroup(RoundedRectangle(width=13.2, height=7.2, corner_radius=.3, stroke_color=EDGE, stroke_width=3, fill_color=PANEL, fill_opacity=1), Line([-6.6, 2.75, 0], [6.6, 2.75, 0], color=EDGE, stroke_width=3), *[Dot([-6.1 + .42 * k, 3.18, 0], .12, color=EDGE) for k in range(3)]).set_z_index(30)
        you = VGroup(RoundedRectangle(width=8.6, height=1.9, corner_radius=.35, stroke_color=VIS, stroke_width=4, fill_color="#16291F", fill_opacity=1).move_to([1.7, 1.2, 0]), big("What is 4817 × 362?", 1.7, 1.2, 58)).set_z_index(31); it = VGroup(RoundedRectangle(width=8.6, height=1.9, corner_radius=.35, stroke_color=INK, stroke_width=4, fill_color=DARK, fill_opacity=1).move_to([-1.7, -1.5, 0]), *[Dot([-2.5 + .8 * k, -1.5, 0], .16, color=INK) for k in range(3)]).set_z_index(31)
        self.add(win, you, it); il = tag(); self.play(LaggedStart(*[pop(d, 1.5, .5) for d in it[1:]], lag_ratio=.3), run_time=.9)
        self.on("a1", "behind", d=.25); self.play(VGroup(win, you, it).animate.shift(UP * 8.6), run_time=.75); self.remove(win, you, it); self.play(W.to("n", 6, rate_func=linear), FadeIn(il), run_time=.9)
        t0, t1 = self.renderer.time + .3, self.t("a1", "answer", d=.6); go = lambda *a, until: self.play(W.to("n", 6 + 15 * (until - t0) / (t1 - t0), rate_func=linear), *a, run_time=until - self.renderer.time); self.until(t0)      # the answer grows from here on, whatever else happens
        go(until=self.t("a1", "4", d=-.1)); W.set(seek=3.); go(W.to("look", 1), until=self.t("a1", "4", d=.25)); go(until=self.t("a1", "times", d=-.1)); go(W.to("seek", 4), until=self.t("a1", "times", d=.2)); go(until=self.t("a1", "362", d=-.1)); go(W.to("seek", 5), until=self.t("a1", "362", d=.2)); go(until=self.t("a1", "and", d=-.2)); go(W.to("look", 0), until=self.t("a1", "and", d=.1)); go(until=t1)
        self.on("b1", "answer", d=-.1); W.set(seek=20.); self.play(W.to("look", 1), run_time=.4); self.on("b1", "but", d=-.1); self.play(W.to("look", 0), run_time=.3); self.on("b1", "piece", d=-.1); W.set(seek=7.); self.play(W.to("look", 1), run_time=.2); end = self.t("c1", d=-1.35)
        hops = [(21, 1.6), (12, .8), (18, .7), (13, .6), (20, .7), (16, .5), (18, .5), (12, .6), (18, .6)]; k = (end - self.renderer.time) / sum(d for _, d in hops)       # the light can't decide
        for to, d in hops: self.play(W.to("seek", to, rate_func=linear if to == 21 else smooth_), run_time=d * k)
        # ---- all it does is write the next word
        V = World(SUM(), RES, REQ, stamp=0., n=17.); self.play(W.to("look", 0), run_time=.15); self.swap([W], [V], t=.5); self.play(V.to("n", 18, rate_func=linear), run_time=1.0)
        self.play(V.to("n", 20, rate_func=linear), run_time=self.left("c1", "next")); self.play(V.to("n", 21, rate_func=linear), run_time=1.2)
        V.set(heat=0., bx=16., by=-3.4, hx=9.6, hy=-1.3); self.on("c1", "giving", d=-.1); V.set(ha=1.); self.play(V.to("hx", 3.6), V.to("hy", -.6), run_time=1.6); self.on("c1", "look", d=-.1); self.play(V.to("hy", .5), V.to("hx", 2.6), run_time=.9); self.on("c1", "run", d=-.1); self.play(V.to("hy", -.9), V.to("hx", 3.4), run_time=.9); self.on("c1", "get", d=-.1); self.play(V.to("hy", -.1), V.to("hx", 2.4), run_time=.8)
        self.on("c1", "those", d=-.35); self.play(V.to("hx", 9.8), V.to("hy", -1.3), run_time=1.3); V.set(ha=0.); self.until(self.T["c1"] + 13.15); t = VGroup(big("The Model", 0, .75, 88, z=40), big("Never Runs Anything", 0, -.75, 88, z=40)); self.play(V.to("a", .13), FadeOut(il), run_time=.25); self.play(FadeIn(t, shift=UP * .1), run_time=.4); self.close(END)


smooth_ = lambda x: x * x * (3 - 2 * x)
