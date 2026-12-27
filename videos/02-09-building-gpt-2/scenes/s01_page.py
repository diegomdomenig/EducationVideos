"""2.9, scene 1: the paper says 117 million, the file says 124,439,808."""
from kit import *

T = dict(a1=0.5, a2=9.2, b1=15.2, b2=19.6, c1=25.3, d1=30.4, d2=36.0, d3=40.9, e1=45.2, e2=49.7)
END = 53.4
MUSIC = [(0, .5), (15, .7), (20, .55), (30, .75), (36, .5), (45, .65)]


class Page(VoiceScene):
    T, sid = T, "s01_page"
    def construct(self):
        P = Paper(); P.cells.set_z_index(2); mk = P.marker(0).set_z_index(1); c = tag(RADFORD, 6.75); P.save_state(); P.scale(.86); self.add(P); self.play(FadeIn(c), run_time=.3); self.play(Restore(P), run_time=3.2, rate_func=smooth)
        self.on("a1", "table", d=-.2); self.play(Indicate(P.heads[0], 1.12, PENCIL), run_time=.8); self.on("a1", "numbers", d=-.2); self.play(LaggedStart(*[r[0].animate(rate_func=there_and_back).scale(1.18) for r in P.cells], lag_ratio=.35), run_time=2.2)
        self.on("a2", "smallest", d=-.1); mk.save_state(); mk.stretch(.001, 0, about_edge=LEFT); self.add(mk); self.play(Restore(mk), *[r.animate.set_opacity(.28) for r in P.cells[1:]], run_time=.6); self.on("a2", "117", d=-.3); self.play(VGroup(P.cells[0][0], mk).animate.scale(1.22).shift(DOWN * .05), run_time=.5)
        # ---- counting
        self.until(T["b1"] - .3); S = Stream(level=0.); bx = RoundedRectangle(width=9.6, height=2.3, corner_radius=.2, stroke_color=GOLD, stroke_width=3, fill_color="#0E1017", fill_opacity=.94).set_z_index(3); N = Counter(0, 0, -.36, 104, INK).set_z_index(4); g = Group(P, mk); self.add(S); self.play(g.animate.shift(LEFT * 13), FadeOut(c), S.to("level", 1), run_time=.6); self.remove(g)
        k = tag("GPT-2 small, its own weights"); self.play(FadeIn(bx), FadeIn(N), FadeIn(k), run_time=.3); n = self.left("b2", None, d=.4); self.play(N.to(TOTAL), S.to("at", 14), run_time=n, rate_func=lambda t: 1 - (1 - t) ** 2.2)
        self.play(bx.animate.set_stroke(GOLD, 8), S.to("lit", .42), run_time=.4); self.play(S.to("at", 14.25), run_time=self.left("c1", None, d=-.4), rate_func=linear)
        # ---- too many
        u = .1005; x0 = -6.35; H = 1.75; a = Rectangle(width=117 * u, height=H, stroke_width=0, fill_color=SOFT, fill_opacity=1).move_to([x0 + 117 * u / 2, 1.35, 0]); b = Rectangle(width=117 * u, height=H, stroke_width=0, fill_color=PALE, fill_opacity=1).move_to([x0 + 117 * u / 2, -.75, 0]); r = Rectangle(width=7.44 * u, height=H, stroke_width=0, fill_color=WRONG, fill_opacity=1).move_to([x0 + 117 * u + 7.44 * u / 2, -.75, 0]); la, lb = says("the paper: 117 million", x0 + .4, 1.17, 52, "#1C1E26"), says("the released model: 124.4 million", x0 + .4, -.93, 52, "#1C1E26")
        self.until(T['c1'] - .25); self.swap(GrowFromEdge(a, LEFT), GrowFromEdge(b, LEFT), t=.55); self.play(FadeIn(la), FadeIn(lb), GrowFromEdge(r, LEFT), run_time=.35); pl = label("+ 7.4 million", 0, -2.75, 66, WRONG); pl.shift(RIGHT * (r.get_right()[0] - pl.get_right()[0])); ln = Line([r.get_x(), -1.72, 0], [r.get_x(), -2.0, 0], color=WRONG, stroke_width=5); self.play(FadeIn(pl), Create(ln), run_time=.35); self.on("c1", "wrong", d=-.5); self.play(r.animate(rate_func=there_and_back).scale(1.25), run_time=.8)
        # ---- the tower
        self.until(T["d1"] - .3); m = far(shell=.35, water=.5, start=30.); g = [q for q in self.mobjects]; self.add(m); t1, t2 = label("Building GPT-2", 2.2, .75, 84), label("piece by piece", 2.2, -.35, 52, GOLD); m.set(pulsey=0., pulse=1.); self.play(*[FadeOut(q, run_time=.3) for q in g], FadeIn(t1, shift=UP * .15), m.to("shell", 1), m.to("water", 1), m.to("pulsey", 24), run_time=1.2, rate_func=linear); self.play(FadeIn(t2), m.to("pulsey", 52), run_time=1.2, rate_func=linear); m.set(pulse=0.)
        self.until(T["d2"] - .3); self.play(FadeOut(t1), FadeOut(t2), run_time=.3); cs = (PALE, GOLD, VIOLET, STONE); xs = [-.95, 1.05, 3.05, 5.05]; qs = VGroup(*[RoundedRectangle(width=1.5, height=1.5, corner_radius=.14, stroke_color=c, stroke_width=5, fill_color=NODE, fill_opacity=1).move_to([x, 1.75, 0]) for x, c in zip(xs, cs)]); ps = VGroup(*[label("+", x + 1.0, 1.55, 50, SOFT) for x in xs[:3]]); qm = VGroup(*[label("?", x, 1.44, 62, c) for x, c in zip(xs, cs)]); eq = label("=", -1.55, -.62, 60, SOFT); tt = Counter(TOTAL, 2.4, -.72, 82, INK)
        self.play(LaggedStart(*[FadeIn(VGroup(q, a), scale=.8) for q, a in zip(qs, qm)], lag_ratio=.3), FadeIn(ps), run_time=1.1); self.on("d2", "total", d=-.3); self.play(FadeIn(eq), FadeIn(tt), run_time=.35); self.on("d2", "digit", d=-.5); ul = Line([2.4 - tt.width / 2, -1.02, 0], [2.4 + tt.width / 2, -1.02, 0], color=GOLD, stroke_width=6); self.play(Create(ul), run_time=.6)
        self.on("d3", "find", d=-.3); pg = sheet(5.6, 1.35).move_to([2.4, -2.55, 0]); pt = label("page 4:  117M ?", 2.4, -2.72, 48, PENCIL, "BOLD"); self.play(FadeIn(VGroup(pg, pt), shift=UP * .2), run_time=.4)
        # ---- down to the ground
        self.until(T["e1"] - .2); self.play(*[FadeOut(q) for q in (qs, ps, qm, eq, tt, ul, pg, pt)], run_time=.3); self.play(m.to("zoom", .8), m.to("stretch", 1.), m.to("merge", 0), m.to("cam", 4.6), m.to("camx", 1.6), m.to("foot", 1.5), run_time=2.9, rate_func=smooth); F = feet8(m); self.play(FadeIn(F), run_time=.4)
        self.on("e2", "boxes", d=-.2); self.play(m.to("att1", 1), m.to("mlp1", 1), m.to("a12", 1), m.to("a7", 1), run_time=.5); self.on("e2", "bill", d=-.6); f = frame(); bl = label("the bill", Bill.X, 3.2, 34, GOLD).set_z_index(7); self.play(FadeIn(f), FadeIn(bl), run_time=.4); self.until(END - .1); print("animations:", self.renderer.num_plays)
