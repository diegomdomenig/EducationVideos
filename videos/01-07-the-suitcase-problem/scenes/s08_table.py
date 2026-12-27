"""1.7, scene 8: what the trick did, what a fixed memory costs, and the sentence still lying on the table."""
from kit import *

T = dict(a1=0.4, a2=3.5, b1=9.6, b2=12.2, b3=21.1, c1=29.3, c2=31.4, c3=40.5, d1=43.4)
END = 51.3
MUSIC = [(0, .5), (9, .4), (28, .3), (32, .6), (42, .2), (44, 0), (48, .6), (52, .4)]


class Table(VoiceScene):
    T, sid = T, "s08_table"

    def construct(self):
        a = strip(EN, 0, 1.4, 44, .2, h=1.05, center=True); self.play(FadeIn(a), run_time=.35); reverse(self, a, t=1.3); self.play(*[t[0].animate.set_stroke(GOLD) for t in a], run_time=.3); self.until(self.T["a2"] - .1); q1, q2 = label("How much fits?", -3.4, -1.9, 38, SOFT), label("Can it learn what to pack?", 3.3, -1.9, 38); self.play(FadeIn(q1, q2), run_time=.35)
        ck = VMobject(stroke_color=GOLD, stroke_width=8).set_points_as_corners([A(-.28, 0), A(-.06, -.24), A(.36, .3)]).scale(1.6).move_to([3.3, -.75, 0]); self.on("a2", "easier", d=-.3); self.play(Create(ck), q2.animate.set_color(GOLD), run_time=.4)
        # ---- what it costs
        self.until(self.T["b1"] - .3); self.out(); hd = [label(s, x, 3.15, 28, c) for s, x, c in (("a memory that never grows", -3.4, INK), ("a memory that keeps everything", 3.4, SOFT))]; c = Case(-3.4, .35, some(7, 2), 1, 5.4, 1.5); self.play(FadeIn(c, *hd), run_time=.4); n = ValueTracker(0); y0 = -2.55; X = lambda s, q: s * 3.4 - 2.2 + 4.4 * q
        ax = VGroup(*[VGroup(Line(A(X(s, 0), y0), A(X(s, 1), y0), stroke_width=2.5, color=SOFT), Line(A(X(s, 0), y0), A(X(s, 0), y0 + 1.25), stroke_width=2.5, color=SOFT), label("cost", X(s, 0) + .05, y0 + 1.38, 20, SOFT), label("words read", s * 3.4, y0 - .42, 20, SOFT)) for s in (-1, 1)]); self.play(FadeIn(ax), run_time=.3); r = rng(6); tiles = [RoundedRectangle(width=.52, height=.25, corner_radius=.05, stroke_color=INK, stroke_width=1.6, fill_color=NODE, fill_opacity=1).move_to([3.4 + ((k % 7) - 3) * .6, -.75 + .32 * (k // 7), 0]) for k in range(77)]; self.add(*[]); shown = VGroup(); self.add(shown)
        def grow_pile(m, dt=0):
            k = int(n.get_value() * 77)
            while len(m) < k: m.add(tiles[len(m)])
        shown.add_updater(grow_pile); mf = always_redraw(lambda: Line(A(X(-1, 0), y0 + .25), A(X(-1, max(.002, n.get_value())), y0 + .25), stroke_width=7, color=GOLD)); mg = always_redraw(lambda: Line(A(X(1, 0), y0 + .02), A(X(1, max(.002, n.get_value())), y0 + .02 + 1.1 * max(.002, n.get_value())), stroke_width=7, color=INK)); self.add(mf, mg); c.live = lambda: np.clip(some(7, 2) + .35 * np.sin(n.get_value() * np.arange(30, 100, 10)), 0.05, 1)
        self.until(self.T["b2"] - .1); self.play(n.animate(rate_func=linear).set_value(1), run_time=max(3, self.t("b3") - .7 - self.renderer.time)); shown.clear_updaters()
        # ---- everything through one case
        self.until(self.T["b3"] - .2); c.live = None; self.out(); S = flow(LONG, 0, 3.35, 12.9, 22, .5, .08, .6); c = Case(0, -2.1, some(9, 9), 1, 7.4, 1.6); self.play(FadeIn(S, c), run_time=.45); self.on("b3", "everything", d=-.5); t0 = self.renderer.time + .05; g = S.copy(); sp = Sparks(self, melt(g, t0 + np.linspace(0, 1.4, len(g)), lambda k, r: A(r.uniform(-3.2, 3.2), -2.05), per=26)); self.add(sp); self.play(S.animate.set_opacity(.3), run_time=1.4); self.play(c.glow(some(9, 19)), run_time=.6); self.until(self.T["c1"] - .55); self.remove(sp); self.play(c.to(lid=-1), run_time=.35)
        # ---- the counter: the decoder searches, and the sentence is lying there
        self.until(self.T["c1"] - .1); self.out(t=.35); W = VGroup(); cnt = Line(A(-14, -1.75), A(14, -1.75), stroke_width=4, color=WIRE); P = packer(3.6, 1.28, .55); v = Case(3.6, -.95, some(7, 12), 1, 5.2, 1.2); wall = VGroup(Rectangle(width=.5, height=5.75, stroke_color=WIRE, stroke_width=2, fill_color=SHELL, fill_opacity=1), *[Line([-.25, y, 0], [.25, y, 0], stroke_width=2, color="#48506A") for y in np.arange(-2.5, 2.8, .48)]).move_to([.35, 1.12, 0]).set_z_index(5)
        fr = strip(["…", "de", "sang"], 3.6, 2.85, 34, .14, h=.8, center=True, color=INK); fr[2][0].set_stroke(WRONG, 4); wr = Line(A(3.4, .65), A(3.4, .72 - .3), stroke_width=3, color=WIRE); S = flow(LONG, -3.35, 3.35, 6.2, 19, .46, .07, .56); S.set_opacity(0); self.play(FadeIn(cnt, P, v, wall), run_time=.4); self.on("c2", "digging", d=-.4); sc = Circle(.36, stroke_color=GOLD, stroke_width=5).move_to([2.18, -.92, 0]).set_z_index(6); self.play(FadeIn(fr, sc, label("all the decoder gets", 3.6, -2.75, 32, SOFT)), run_time=.3)
        for q in (5.02, 2.89, 4.31): self.play(sc.animate.move_to([q, -.92, 0]), run_time=.55)
        self.on("c2", "english", d=-.3); self.play(S.animate.set_opacity(1), run_time=.7); self.on("c2", "complete", d=-.2); gl = VGroup(*[t[0].copy().set_fill(opacity=0).set_stroke(GOLD, 3.5, 0) for t in S]); self.play(FadeIn(label("the sentence, complete", -3.35, -2.75, 32, GOLD)), LaggedStart(*[q.animate(rate_func=there_and_back).set_stroke(opacity=1) for q in gl], lag_ratio=.05), run_time=1.8); self.remove(gl); self.on("c3", "never", d=-.2); self.play(wall.animate(rate_func=there_and_back).set_color(INK), run_time=.6)
        self.until(self.T["d1"] - .1); self.play(wall.animate.set_opacity(.35), run_time=.12); self.play(wall.animate.set_opacity(1), run_time=.1); self.play(wall.animate.set_opacity(.12), run_time=.25); self.until(END - 4.3); self.out(t=.45); self.until(END - 3.7); endcard(self, "Looking Back", END); print("animations:", self.renderer.num_plays)
