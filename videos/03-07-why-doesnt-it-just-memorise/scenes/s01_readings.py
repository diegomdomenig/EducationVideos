"""3.7, scene 1: twenty readings and a curve that goes mad when it gets as many sliders as there are readings."""
from kit import *

T = dict(a1=0.5, b1=8.0, b2=15.6, c1=24.3, d1=34.1, d2=40.8)
END = 50.0
MUSIC = [(0, .5), (7, .4), (22, .55), (30, .9), (34, .35), (45, .8), (52, .5)]


class Readings(S):
    T, sid = T, "s01_readings"
    def construct(self):
        # ---- a wall of weights, and pages going in
        W = Wall(0, 0, 14.2, 8, .16, 4, 0.); self.add(W); r = np.random.default_rng(2); px, py, st = r.uniform(-6.6, 6.6, 26), r.uniform(-3.4, 3.4, 26), r.uniform(0, 1, 26)
        def rain(m, c, v):
            for k in np.argsort(st):
                q = (m.time * .30 + st[k]) % 1; s = 1.9 * (1 - q) + .22; o = min(1, q * 8, (1 - q) * 3); x, y = px[k] * (1.15 - .3 * q), py[k] * (1.15 - .3 * q); page(c, x - .5 * s, y - .68 * s, s, 1.36 * s, int(k + 40 * ((m.time * .30 + st[k]) // 1)), o * v["o"])
        P = Painted(rain, z=-3, live=True, o=0.); self.add(P); self.play(W.to("level", .8), P.to("o", 1), run_time=.5); q = plate("by heart?", 0, 0, 66, GOLD, GOLD); self.on("a1", "by", d=-.2); self.play(FadeIn(q, scale=1.3), run_time=.35)
        # ---- the smallest case
        self.on("a1", "smallest", d=-.5); d = Day(None, row=0., curve=0., dots=0., grid=0.); mk = d.marks(); tg = tag("ours, a made-up day"); self.add(d); self.play(FadeOut(q), P.to("o", 0), W.to("level", 0), d.to("grid", 1), FadeIn(mk), FadeIn(tg), run_time=.6); self.remove(P, W)
        self.play(d.to("dots", 20), run_time=self.left("b1", "thermometer", d=.3, least=1.5), rate_func=linear)
        self.on("b1", "curve", d=-.2); self.play(d.to("curve", 1), run_time=.9); self.play(d.to("p", at_size(2)), run_time=.6); self.play(d.to("p", at_size(3)), run_time=self.left("b1", "really", d=.4, least=.6))
        # ---- waves and sliders
        self.on("b2", "waves", d=-.3); self.play(d.to("ghost", 1), run_time=.5); self.on("b2", "slider", d=-.3); self.play(d.to("row", 1), run_time=.4); n = redraw(lambda: label(f"{int(np.ceil(Day.state(d['p'])[2] - .5))} sliders", 0, -3.72, 26, GOLD)); self.add(n)
        self.play(d.to("p", at_size(4)), run_time=.9); self.play(d.to("p", at_size(5)), run_time=self.left("b2", "five", d=.1, least=.7)); self.on("b2", "half", d=-.3); gap = VGroup(*[Line(d.at(t, y), d.at(t, float(np.interp(t, HOURS, CURVES[4]))), color=INK, stroke_width=5) for t, y in zip(TT, YY)]); self.play(Create(gap), d.to("ghost", .0), run_time=.6); self.wait(.5); self.play(FadeOut(gap), run_time=.3)
        # ---- more
        self.on("c1", "more", d=-.2); self.play(d.to("p", at_size(12)), run_time=self.left("c1", "dots", d=.2, least=1.), rate_func=linear); self.play(d.to("p", at_size(18)), run_time=self.left("c1", "sliders", d=-.4, least=.8), rate_func=linear); self.play(d.to("p", at_size(20)), run_time=1.1, rate_func=rate_functions.ease_in_quad)
        self.on("c1", "every", d=-.3); rg = VGroup(*[Circle(.2, stroke_color=INK, stroke_width=4).move_to(d.at(t, y)) for t, y in zip(TT, YY)]); self.play(LaggedStart(*[Create(x) for x in rg], lag_ratio=.05), run_time=.9); self.play(FadeOut(rg), run_time=.3)
        self.on("c1", "mad", d=-1.0)
        for a in (.5, .0, .35, 0): self.play(d.to("agree", a), run_time=.32, rate_func=rate_functions.ease_in_out_sine)
        # ---- overfitting
        nm = plate("overfitting", 3.9, 2.95, 46, WRONG, WRONG); self.on("d1", "overfitting", d=-.2); self.play(FadeIn(nm, scale=1.2), run_time=.35); self.on("d1", "hours", d=-.4); bt = VGroup(*[Rectangle(width=d.at(b, 0)[0] - d.at(a, 0)[0], height=5.0, stroke_width=0, fill_color=WRONG, fill_opacity=.16).move_to([(d.at(a, 0)[0] + d.at(b, 0)[0]) / 2, 1.05, 0]).set_z_index(-6) for a, b in ((6.7, 8.6), (9.7, 12.5), (17.9, 20.0), (20.9, 22.7))]); self.play(LaggedStart(*[FadeIn(b) for b in bt], lag_ratio=.25), run_time=1.0)
        # ---- sliders are weights, and there are billions
        self.on("d2", "sliders", d=-.4); n.clear_updaters(); self.play(FadeOut(bt), FadeOut(nm), FadeOut(mk), FadeOut(n), d.to("grid", 0), d.to("curve", .0), d.to("dots", 0), d.to("rowy", 0), run_time=.7); w = label("weights", 0, 1.35, 54, GOLD, "BOLD"); self.on("d2", "weights", d=-.3); self.play(FadeIn(w, shift=UP * .2), run_time=.35)
        W2 = Wall(0, 0, 14.2, 8, .10, 9, 0.); W2.set_z_index(-6); self.add(W2); self.on("d2", "language", d=-.1); self.play(FadeOut(w), d.to("row", 0), W2.to("level", 1), run_time=.9); self.remove(d)
        b = plate("70,000,000,000", 0, 0, 78, INK); self.on("d2", "billions", d=-.3); self.play(FadeIn(b, scale=1.15), run_time=.4); self.until(self.T["d2"] + 6.0); self.play(FadeOut(b), W2.to("level", .20), FadeOut(tg), run_time=.4)
        ti = VGroup(label("Why Doesn't It", 0, .45, 72, INK, "BOLD"), label("Just Memorise?", 0, -.75, 72, INK, "BOLD")); self.play(FadeIn(ti, shift=UP * .15), run_time=.5); self.close(END)
