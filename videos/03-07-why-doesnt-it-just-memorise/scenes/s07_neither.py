"""3.7, scene 7: neither a copy of everything nor only patterns. The third district of the city clears."""
from kit import *
from city import City

T = dict(a1=0.6, b1=12.4, c1=21.5, d1=34.8, e1=42.8)
END = 54.2
MUSIC = [(0, .5), (12, .65), (22, .4), (35, .9), (43, .45), (50, .6), (56, 0)]


class Neither(S):
    T, sid = T, "s07_neither"
    def construct(self):
        # ---- two signs over the library
        L = Library(zoom=.0, a=0., rest=.55); self.add(L); t0 = self.renderer.time
        def sign(l1, l2, x, w):
            g = VGroup(RoundedRectangle(width=w, height=2.0, corner_radius=.15, stroke_color=INK, stroke_width=4, fill_color=DARK, fill_opacity=.97), label(l1, 0, .22, 36, INK), label(l2, 0, -.45, 36, INK)).move_to([x, .35, 0]); ropes = VGroup(*[Line(A(x + s * w * .32, 1.35), A(x + s * w * .32, 4.3), color=SOFT, stroke_width=4) for s in (-1, 1)]); return VGroup(ropes, g).set_z_index(5)
        a, b = sign("a database of", "everything it read", -3.5, 5.9), sign("only patterns,", "no copies", 3.5, 5.0); ph = ValueTracker(0.); [setattr(q, "ang", 0.) for q in (a, b)]
        def sway(q, k):
            def f(m): n = .035 * np.sin(1.7 * ph.get_value() + k); m.rotate(n - m.ang, about_point=A(m.x0, 4.6)); m.ang = n
            return f
        a.x0, b.x0 = -3.5, 3.5; a.shift(UP * 5); b.shift(UP * 5); self.play(L.to("a", 1), run_time=.4); self.on("a1", "database", d=-.7); self.play(a.animate.shift(DOWN * 5), run_time=.6, rate_func=rate_functions.ease_out_back); a.add_updater(sway(a, 0)); self.add(ph); self.play(ph.animate.set_value(self.left("a1", "cant", d=-.1, least=.5)), run_time=self.left("a1", "cant", d=-.1, least=.5), rate_func=linear)
        x1 = cross(-3.5, .35, 1.25, 16); a.clear_updaters(); self.play(Create(x1), run_time=.35); self.on("a1", "fit", d=-.1); self.play(VGroup(a, x1).animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 11).rotate(.25), run_time=.7); self.on("a1", "copy", d=-.7); self.play(b.animate.shift(DOWN * 5), run_time=.6, rate_func=rate_functions.ease_out_back); self.on("a1", "isnt", d=-.2); x2 = cross(3.5, .35, 1.25, 16); self.play(Create(x2), L.to("one", 1), run_time=.35); self.wait(.35); self.play(VGroup(b, x2).animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 11).rotate(-.25), run_time=.7); self.remove(a, b, x1, x2)
        # ---- what pays: many pages press the same places, one page presses its own shape
        self.until(self.T["b1"] - .1); r = np.random.default_rng(12); nx, ny = 88, 30; gx, gy = np.meshgrid(np.linspace(-6.9, 6.9, nx), np.linspace(-3.75, -.05, ny)); base = r.uniform(.10, .30, gx.shape); pat = sum(np.exp(-(((gx - x) / s) ** 2 + ((gy - y) / (s * .55)) ** 2)) for x, y, s in ((-5.2, -1.4, 1.1), (-2.4, -2.6, 1.3), (.2, -1.2, 1.2), (-4.2, -3.0, .8), (2.0, -3.0, .9))); pat = np.clip(pat * r.uniform(.5, 1.15, gx.shape), 0, 1); bb = bars(77, 8); own = np.zeros(gx.shape)
        for i, a_, b_ in bb: own[(gx > 3.75 + a_ * 2.35) & (gx < 3.75 + (a_ + b_) * 2.35) & (np.abs(gy - (-.62 - i * .385)) < .10)] = 1
        def wall(m, c, v):
            z = np.clip(base + v["pat"] * pat + v["own"] * own, 0, 1); G_ = rgb(GOLD); I_ = rgb("#8E97AD"); gold = np.clip(v["pat"] * pat * .9 + v["own"] * own, 0, 1)
            for i in range(ny):
                for j in range(nx): rect(c, gx[i, j] - .055, gy[i, j] - .045, .11, .09, I_ * (1 - gold[i, j]) + G_ * gold[i, j], z[i, j])
            for k in range(14):
                q = (m.time * .55 + k / 14) % 1; same = k in (1, 6, 11); o = min(1, q * 6, (1 - q) * 5)
                if same: page(c, 4.95 - .52, mix(4.3, -.6, q), 1.04, 1.38, 77, o * v["one"])
                else: page(c, -6.2 + ((k * 2.37) % 9.0) - .5, mix(4.3, -.6, q), 1.0, 1.35, 300 + k + 14 * int(m.time * .55 + k / 14), o * v["many"])
        W = Painted(wall, live=True, a=0., pat=0., own=0., one=0., many=0.); self.add(W); tg = tag(); self.play(L.to("a", 0), W.to("a", 1), W.to("many", 1), FadeIn(tg), run_time=.5); self.remove(L); self.on("b1", "mostly", d=-.6); self.play(W.to("pat", 1), run_time=1.3); m1 = plate("what many pages share", -2.4, -2.0, 30, GOLD); self.on("b1", "many", d=-.2); self.play(FadeIn(m1), run_time=.3); self.on("b1", "page", d=-.3); self.play(W.to("one", 1), W.to("many", .35), run_time=.5); self.on("b1", "itself", d=-.5); self.play(W.to("own", 1), run_time=.9); m2 = plate("the page itself", 4.95, .28, 28, GOLD); self.play(FadeIn(m2), run_time=.3)
        # ---- reciting, and the rest
        self.until(self.T["c1"] - .1); self.play(W.to("a", 0), *[FadeOut(m) for m in (m1, m2)], run_time=.4); self.remove(W); tl = VGroup(*[VGroup(RoundedRectangle(width=.62, height=.78, corner_radius=.09, stroke_color=INK, stroke_width=2.6, fill_color=PANEL, fill_opacity=1), label(ch, 0, -.14, 34, INK).set_z_index(1)).move_to([-5.6 + .7 * k, 1.9, 0]) for k, ch in enumerate("THE BUTLER DID IT") if ch != " "]); ls = label("a machine that counts letters", 0, 2.85, 28, SOFT); up = VGroup(tl, ls); up.scale(1.12).shift(DOWN * 1.9); self.play(LaggedStart(*[FadeIn(t) for t in tl], lag_ratio=.05), FadeIn(ls), run_time=.8); self.on("c1", "brilliant", d=-.3); self.play(LaggedStart(*[t[0].animate.set_stroke(GOLD, 5) for t in tl], lag_ratio=.04), run_time=.7)
        bar = Rectangle(width=11.8, height=.95, stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([0, -.35, 0]); rec = Rectangle(width=11.8, height=.95, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to(bar); self.on("c1", "reciting", d=-.4); lr = label("reciting", 0, -.52, 34, DARK, "BOLD"); self.play(up.animate.scale(1 / 1.12).shift(UP * 1.7), FadeIn(bar), GrowFromEdge(rec, LEFT), FadeIn(lr), run_time=.6); self.until(self.T["c1"] + 6.35); ls2 = label("a large language model", 0, 2.85, 28, SOFT); tw = tower(0, 1.55, 9, 1.3, 1.9, "#B9C0D0"); self.play(FadeOut(tl), FadeOut(ls), FadeIn(ls2), FadeIn(tw), run_time=.4); small = rec.copy().stretch_to_fit_width(.35).move_to(A(-5.9 + .175, -.35)); lr2 = label("reciting", -5.3, -1.35, 28, GOLD); self.on("c1", "has", d=-.3); self.play(Transform(rec, small, run_time=.9), FadeOut(lr, run_time=.25), Succession(Wait(.5), FadeIn(lr2, run_time=.4)))
        se = label("something else", .2, -.52, 34, INK, "BOLD"); self.on("c1", "something", d=-.2); self.play(FadeIn(se), run_time=.35); self.on("c1", "call", d=-.3); qq = label("?", .2, -2.35, 90, GOLD, "BOLD"); self.play(FadeIn(qq, scale=1.3), run_time=.4); self.play(pop(qq, 1.12, 1.0))
        # ---- the third district
        self.until(self.T["d1"] - .5); C = City(self, {1: "cleared", 2: "cleared", 3: "named"}, zoom=2.3, cx=-1.0, cy=-.5, level=0); keep = [m for m in self.mobjects if m is not C]; self.play(*[FadeOut(m) for m in keep if isinstance(m, VMobject)], run_time=.35); self.remove(*keep); self.add(C); self.play(C.to("level", 1), run_time=.4); self.play(C.state(3, "cleared"), C.flash(3), run_time=1.1); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.6); sg = C.sign(3); self.play(FadeIn(sg), C.flash(3), run_time=1.1); self.play(C.flash(3), run_time=1.2)
        # ---- a bigger one
        self.until(self.T["e1"] - .3); self.play(FadeOut(sg), C.to("level", 0), run_time=.4); self.remove(C)
        def grow(m, c, v):
            s = v["s"]; n = int(np.ceil(10 * s)); w = .9 + .85 * (s - 1) * .55; p = .19; y0 = -3.3; r_ = np.random.default_rng(2)
            for k in range(n):
                y = y0 + k * p * (1 + .12 * (s - 1))
                if y > 4.2: break
                o = clip01(10 * s - k); hh = p * (1 + .12 * (s - 1)) * .80; box(c, -w, y, 2 * w, hh, .04, "#1C202C", "#B9C0D0", o, .02)
                for j in range(int(2 * w / .16)):
                    if r_.random() < .5 * v["lit"]: rect(c, -w + .07 + j * .16, y + hh * .3, .08, hh * .4, GOLD if r_.random() < .8 else INK, o * .9)
        G_ = Painted(grow, a=0., s=1., lit=1.); self.add(G_); self.play(G_.to("a", 1), run_time=.35); self.play(G_.to("s", 3.6), run_time=self.left("e1", "pages", d=.2, least=1.8), rate_func=smooth); r1, r2 = plate("more rules", -5.1, .6, 32, GOLD), plate("more pages", 5.1, .6, 32, INK); self.play(FadeIn(r1), FadeIn(r2), run_time=.3); self.on("e1", "cost", d=-.2); pr = plate("a fortune", 0, -.5, 44, INK); self.play(FadeOut(r1), FadeOut(r2), G_.to("s", 4.6), FadeIn(pr, scale=1.2), run_time=.8); self.on("e1", "know", d=-.2); self.play(G_.to("lit", 0), FadeOut(pr), run_time=.5); qq = label("?", 0, -.75, 170, GOLD, "BOLD"); self.play(FadeIn(qq, scale=1.2), run_time=.35); self.until(self.T["e1"] + 8.6)
        self.play(G_.to("a", 0), FadeOut(qq), run_time=.4); self.remove(G_); n1, ti = label("Next", 0, .75, 27, DIM), label("The Straight Line", 0, -.25, 56, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.until(END - .5); self.play(FadeOut(n1), FadeOut(ti), run_time=.4); self.until(END - .02); print("animations:", self.renderer.num_plays)
