"""3.7, scene 3: a model with seventy billion weights seems to belong on the calm side. Then we count what it has read."""
from kit import *

T = dict(a1=0.4, b1=7.8, c1=15.9, d1=25.3, d2=34.9)
END = 41.4
MUSIC = [(0, .6), (6, .3), (15, .55), (24, .35), (27, .95), (36, .5), (44, .4)]


class Big(S):
    T, sid = T, "s03_big"
    def construct(self):
        h = Hill(a=0.); tk = h.ticks(); ax = label("sliders", 6.3, -3.36, 22, SOFT); ax.shift(LEFT * ax.width / 2); tg = tag("ours: the middle of 1,000 made-up days"); self.add(h); self.play(h.to("a", 1), FadeIn(tk), FadeIn(ax), FadeIn(tg), run_time=.4)
        w = Wall(0, 0, 2.3, 2.3, .115, 3, 1.); w.set_z_index(6); nm = label("70 billion weights", 0, -1.55, 26, INK).set_z_index(6); fr = Rectangle(width=2.42, height=2.42, stroke_color=GOLD, stroke_width=3, fill_color=DARK, fill_opacity=1).set_z_index(5); M = Group(fr, w, nm); M.move_to([-3.4, 2.1, 0]).scale(1.0); M.move_to([-4.6, 1.5, 0]); self.on("a1", "language", d=-.3); self.play(FadeIn(M, scale=1.2), run_time=.5)
        self.on("a1", "far", d=-.4); self.play(M.animate.move_to([4.6, .95, 0]), run_time=1.5, rate_func=smooth); self.on("a1", "home", d=-.3); self.play(M.animate(rate_func=there_and_back).shift(DOWN * .18), run_time=.6)
        # ---- compared to what?
        self.on("b1", "enormous", d=-.1); q = label("?", 4.6, 2.75, 60, GOLD, "BOLD"); self.play(M.animate.shift(UP * .25), FadeIn(q), run_time=.4); self.on("b1", "particular", d=-.3); top = DashedLine(A(h.x(np.log10(20)), -2.55), A(h.x(np.log10(20)), 3.4), color=INK, stroke_width=3); self.play(FadeOut(q), Create(top), run_time=.5); self.on("b1", "sliders", d=-.4); tk2 = h.ticks((1, 5, 20, 100, 500), {1: "1/20", 5: "1/4", 20: "1", 100: "5", 500: "25"}, color=GOLD); ax2 = label("sliders for each reading", 6.3, -3.36, 22, GOLD); ax2.shift(LEFT * ax2.width / 2)
        self.play(FadeOut(tk, shift=DOWN * .15), FadeIn(tk2, shift=DOWN * .15), ReplacementTransform(ax, ax2), run_time=.5); self.on("b1", "many", d=-.1); self.play(pop(tk2[2], 1.9, .8)); self.on("b1", "count", d=-.2); self.play(M.animate(rate_func=there_and_back).scale(1.06), run_time=.6)
        # ---- counting. Every square is a billion
        self.until(self.T["c1"] - .1); self.play(h.to("a", 0), *[FadeOut(m) for m in (tk2, ax2, top, tg)], M.animate.scale(1.9).move_to([2.6, .2, 0]), run_time=.5); nc, nr = 128, 118; g = .0615; x0, y0 = 6.85 - nc * g, 3.75; rng = np.random.default_rng(3); sh = rng.uniform(.55, 1, (nr, nc))
        def heaps(m, c, v):
            for k in range(70): i, j = divmod(k, 10); o = clip01(v["w"] - k); rect(c, -5.76 + j * g, -.35 - i * g, g * .74, g * .74, GOLD, o)
            n = int(v["t"]); rows, rest = divmod(n, nc)
            for i in range(rows + 1):
                m_ = nc if i < rows else rest
                if i < nr and m_: s = sh[i]; ink(c, "#F5F5F5", .80); [c.rectangle(x0 + j * g, y0 - i * g - g * .74, g * .74, g * .74) for j in range(m_)]; c.fill()
        H = Painted(heaps, w=0., t=0.); self.add(H); sc = src("Llama 3.1, 2024"); key = tag("one square: a billion"); lw = label("70 billion", -5.45, -1.35, 30, GOLD); lw2 = label("weights", -5.45, -1.75, 26, SOFT); self.on("c1", "version", d=-.3); self.play(FadeIn(sc), FadeIn(key), run_time=.3); self.on("c1", "70", d=-.2); self.play(H.to("w", 70), FadeIn(lw), FadeIn(lw2), run_time=.6)
        self.on("c1", "trained", d=-.35); self.play(FadeOut(M, scale=.7), run_time=.3); M.scale(.52).move_to([4.6, 1.2, 0]); nm.set_opacity(0); self.play(H.to("t", 15000), run_time=self.left("c1", "tokens", d=.1, least=1.6), rate_func=rate_functions.ease_in_quad); sc2 = VGroup(RoundedRectangle(width=sc.width + .3, height=.42, corner_radius=.08, stroke_width=0, fill_color=DARK, fill_opacity=.92).move_to(sc), sc.copy()).set_z_index(21); lt = plate("15 trillion tokens", 2.9, 0, 46, INK); self.play(FadeIn(lt, scale=1.1), FadeIn(sc2), run_time=.35); self.on("c1", "200", d=-.2); r = plate("214 for each weight", 2.9, -1.0, 36, GOLD); self.play(FadeIn(r), run_time=.35)
        # ---- off the chart
        self.until(self.T["d1"] - .1); h.set(a=0.); tk2 = h.ticks((1, 5, 20, 100, 500), {1: "1/20", 5: "1/4", 20: "1", 100: "5", 500: "25"}, color=SOFT); self.play(H.to("a", 0), *[FadeOut(m) for m in (sc, sc2, key, lw, lw2, lt, r)], h.to("a", 1), FadeIn(tk2), FadeIn(M), FadeIn(tg), run_time=.5); self.remove(H)
        ax3 = label("sliders for each reading", 6.3, -3.36, 22, SOFT); ax3.shift(LEFT * ax3.width / 2); self.play(FadeIn(ax3), run_time=.2); self.on("d1", "single", d=-.4); self.play(M.animate.move_to([.1, 2.45, 0]), run_time=.8, rate_func=rate_functions.ease_in_sine); self.play(M.animate.move_to([-5.7, .6, 0]), run_time=.8, rate_func=rate_functions.ease_out_sine)
        lo2 = np.log10(20 / 214) - .45; [t.add_updater(lambda q, n=n: q.set_x(h.x(np.log10(n)))) for t, n in zip(tk2, (1, 5, 20, 100, 500))]; tx = 20 / 214; n0 = always_redraw(lambda: label("1/214", h.x(np.log10(tx)), h["b"] - .36, 22, GOLD)); self.on("d1", "so", nth=2, d=-.3); self.add(n0); self.play(h.to("lo", lo2), M.animate.scale(.62).move_to([h["l"] + (np.log10(tx) - lo2) / (h["hi"] - lo2) * (h["r"] - h["l"]), -1.55, 0]), run_time=1.7, rate_func=smooth)
        gx = h.x(0); ed = DashedLine(A(gx - .08, -2.55), A(gx - .08, 3.3), color=INK, stroke_width=3); el = label("our chart begins here", gx + 1.65, 3.05, 24, INK); self.play(Create(ed), FadeIn(el), run_time=.5)
        # ---- too small to follow the curve
        self.until(self.T["d2"] - .1); [t.clear_updaters() for t in tk2]; n0.clear_updaters(); self.play(h.to("a", 0), *[FadeOut(m) for m in (tk2, n0, ed, el, tg, ax3)], M.animate.move_to([-6.0, 3.0, 0]).scale(.5), run_time=.45); self.remove(h); d = Day(1, a=0., rowy=-2.75); mk = d.marks(); t2 = tag("ours, a made-up day"); self.add(d); self.play(d.to("a", 1), FadeOut(M), FadeIn(mk), FadeIn(t2), run_time=.4); one = label("1 slider", 0, -3.72, 26, GOLD); self.play(FadeIn(one), run_time=.2); self.on("d2", "small", d=-.3); gap = VGroup(*[Line(d.at(t, y), d.at(t, float(CURVES[0][0])), color=WRONG, stroke_width=5) for t, y in zip(TT, YY)]).set_z_index(-6); self.play(Create(gap), run_time=.8); self.close(END)
