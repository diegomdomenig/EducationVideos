"""10.11, scene 5: rooms and river are swapped without a word, and then only the two ends are solid. K3: 896 rooms, 16 open; bundles of twelve floors (10.10)."""
from kit import *

T = dict(a1=3.0, b1=14.6, c1=23.5, d1=33.4, e1=51.1)
END = 67.8
MUSIC = [(0, .8), (3.2, .4), (11, .8), (15, .4), (24, .2), (27, 1.), (30.5, .4), (47, .5), (60, .8)]


class Falls(Canvas):
    """The whole tower. lift: the old river rises out of it; hang: the bundles come; beams: a floor near the top looks back down."""
    base = dict(lift=0., hang=0., beams=0.); SH = (.22, .95, .30, .12, .55, .18, .40)
    def draw(self, g, v, t):
        x0, y0, x1, y1 = -6.7, -3.7, 1.9, 3.7; xm = (x0 + x1) / 2; at = wall(g, (x0, y0, x1, y1), KI, t, 1., 1., 1., 1.0, river=0.); u = v["lift"]
        if u < .99: flow(g, xm, y0 + u * 9., y1 + u * 9., .92, t, 1., 0)
        q = v["hang"]
        if q > .01:
            for k in range(8):
                f = clip(q * 9 - k); lo, hi = at(12 * k) - .02, at(min(12 * k + 11, 92)) + .02
                if f <= 0: continue
                flow(g, xm, lo, hi, .62, t, f, k); m = (lo + hi) / 2
                if k < 7:
                    X = mix(7.4, 3.0, f * f * (3 - 2 * f)); g.rect(X, lo + .06, 6.75, hi - .06, C["deep"], f, .2, .1, C["foam"], .03, .8 * f)
                    for j in range(12): yy = lo + .10 + (hi - lo - .2) * (j + .5) / 12; z = .5 + .5 * np.sin(t * 1.5 + j + k * 2); g.line([(min(X + .12, 6.6), yy), (6.62, yy)], C["blue"] * (.7 + .3 * z) + C["foam"] * .3 * z, .032, f * .9, .1); p = (t * .25 + rnd(k, 12)[j]) % 1; g.dots([X + .12 + (6.5 - X) * p], [yy], C["foam"], f, 2.5, .5)
                    g.line([(xm + .36, m), (X, m)], C["blue"], .045, f * .8, .3)
        b = v["beams"]
        if b > .01:
            y = at(88); g.rect(x0 - .02, y - .09, x1 + .02, y + .09, C["orange"], .9 * min(1, b * 4), .8, .05)
            for k, z in enumerate(self.SH):
                f = clip(b * 7.5 - (6 - k)); yk = (at(12 * k) + at(12 * k + 11)) / 2
                if f > 0: q0, q1 = np.array([x1 + .05, y]), np.array([3.02, yk]); beam(g, q0, q0 + (q1 - q0) * f, (.18 + .82 * z) * (.9 + .1 * np.sin(t * 3 + k)), .03 + .09 * z); g.rect(3.0, at(12 * k) + .04, 6.75, at(12 * k + 11) - .04, C["gold"], .42 * z * f, .5 * z, .1, C["gold"], .05, z * f)


class Left(S):
    sid, T = "s05", T
    def construct(self):
        st = dict(g0=1., g1=1., g2=1., g3=1., p=1., shut=1.); b = Build(**st); self.play(b.come(.18), run_time=.2); self.play(b.to("r", 1), run_time=1.9, rate_func=linear); self.until(T["a1"] - .1); b.set(only=2.); self.play(b.to("cx", 4.74), b.to("cy", FY0 + 2.5 * FH), b.to("z", 3.25), b.to("rest", .3), run_time=1.0); self.on("a1", "opens", d=-.2); k1 = plate("16 open", 0, 2.75, 64, GOLD); self.show(k1); self.on("a1", "896", d=-.2); k2 = plate("of 896", 0, -2.85, 64, INK); self.show(k2)
        # ---- the river
        self.until(T["a1"] + 7.5); w = Falls(); self.swap(w, t=.5); self.play(w.to("lift", 1), run_time=1.0); self.play(w.to("hang", 1), run_time=1.1, rate_func=linear); self.play(w.to("beams", 1), run_time=1.0, rate_func=linear); self.on("b1", "bundles", d=-.2); k = label("bundles of 12 floors", 4.87, 3.3, 30, "#B9D7FF"); self.show(k); self.on("b1", "more", d=-.2); self.play(w.to("beams", 0), run_time=.3); self.play(w.to("beams", 1), run_time=1.1, rate_func=linear)
        # ---- four grey parts
        self.until(T["c1"] - .4); b = Build(**st, r=1., w=1., beams=1.); self.swap(b, t=.4); ls = [shelf_label(k) for k in range(4)]
        for k, w_ in enumerate(("galleries", "places", "rooms", "river")): self.on("c1", w_, d=-.2); self.show(ls[k], t=.25)
        self.on("c1", "did", d=-.25); self.play(*[FadeOut(q) for q in ls], b.to("shelf", 0), run_time=.2); self.play(*cam(b, MID), run_time=.8); self.play(b.to("out", 1), run_time=.5); self.play(b.to("flick", 1), run_time=.2); self.play(b.to("pace", 5), run_time=1.4)
        # ---- the two ends
        self.until(T["d1"] - .2); self.play(*cam(b, WHOLE), b.to("hs", 1), b.to("ht", 1), run_time=.6); self.on("d1", "foot", d=-.2); self.play(b.to("ht", 0), *cam(b, FOOT), run_time=.6); k = plate("tokens", 0, -.35, 66, INK); self.on("d1", "tokens", d=-.2); self.show(k); self.on("d1", "row", d=-.3); k2 = plate("word table", 0, -.35, 66, INK); self.play(b.to("hs", 0), b.to("hw", 1), FadeOut(k), run_time=.15); self.show(k2, t=.2)
        self.on("d1", "roof", d=-.35); self.play(b.to("hw", 0), b.to("ht", 1), FadeOut(k2), *cam(b, ROOF), run_time=.7); self.on("d1", "score", d=-.3); b.set(bars=.03); k = plate("scores", 0, .1, 66, INK); self.show(k); self.on("d1", "softmax", d=-.2); k2 = plate("softmax", 0, .1, 66, INK); self.trade(k, k2, .3); self.play(b.to("bars", 1), run_time=.7); self.on("d1", "tables", d=-.4); self.play(FadeOut(k2), b.to("ht", 0), b.to("hw", 1), *cam(b, FOOT), run_time=.7); self.on("d1", "second", d=-.3); self.play(*cam(b, (.55, -1.0, 1.25)), run_time=.5)
        p = VGroup(Rectangle(width=2.3, height=1.7, stroke_color=INK, stroke_width=6, fill_color="#1B1F2B", fill_opacity=1), Polygon([-1.0, -.7, 0], [-.27, .34, 0], [.34, -.7, 0], stroke_width=0, fill_color=SOFT, fill_opacity=1), Polygon([-.13, -.7, 0], [.47, .0, 0], [1.0, -.7, 0], stroke_width=0, fill_color=DIM, fill_opacity=1), Dot([.6, .47, 0], .17, color=INK)).move_to([-5.45, -1.0, 0]); ar = Arrow([-5.45, -1.95, 0], [-3.85, -3.05, 0], color=INK, stroke_width=9, buff=0); kp = label("pictures", -5.45, .2, 46, INK); self.play(FadeIn(p, shift=RIGHT * .4), GrowArrow(ar), FadeIn(kp), run_time=.45)
        self.on("d1", "plan", d=-.4); self.off(p, ar, kp, t=.2); k = VGroup(label("the plan:", -4.75, .85, 46, SOFT), label("GPT-2's", -4.75, -.3, 74, GOLD)); self.play(b.to("hw", 0), *cam(b, SIDE), FadeIn(k), run_time=.5)
        # ---- the old game, under the roof
        self.until(T["e1"] - .35); self.off(k, t=.15); ta = tag(); Y = -1.45
        def card(x, s=None): c = GOLD if s is None else INK; return VGroup(RoundedRectangle(width=2.5, height=1.45, corner_radius=.17, stroke_color=c, stroke_width=6, fill_color="#2A2618" if s is None else "#1B1F2B", fill_opacity=1).move_to([x, Y, 0]), label("?" if s is None else s, x, Y - .26, 78, c)).set_z_index(7)
        def flip(a, z): goal = z.copy(); z.stretch(.02, 0); self.play(a.animate.stretch(.02, 0), run_time=.18); self.remove(a); self.play(Transform(z, goal), run_time=.18)
        bd = RoundedRectangle(width=13.7, height=3.35, corner_radius=.2, stroke_color="#59617A", stroke_width=3, fill_color="#0E1017", fill_opacity=.96).move_to([0, -2.05, 0]).set_z_index(5); li = label("until the cup was", -3.2, Y - .2, 58, INK).set_z_index(7); a1, z1 = card(1.75), card(1.75, "full"); self.play(*cam(b, ROOF), FadeIn(bd), FadeIn(li), FadeIn(a1), FadeIn(ta), run_time=.5); self.on("e1", "guess", d=-.2); self.play(b.to("pick", 1), run_time=.4); self.on("e1", "make", d=-.1); flip(a1, z1); br = VGroup(*[Rectangle(width=1.6, height=.6, stroke_color=BG, stroke_width=3, fill_color=GOLD, fill_opacity=1).move_to([.92 + 1.66 * i, -3.0, 0]) for i in range(2)]).set_z_index(7); su = label("surprise", -1.6, -3.18, 54, GOLD).set_z_index(7); self.on("e1", "pay", d=-.2); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 1.2) for q in br], lag_ratio=.4), FadeIn(su), run_time=.6); self.play(b.to("blame", 1), b.to("pick", 0), run_time=.7)
        self.on("e1", "further", d=-.5); a2, z2 = card(4.75), card(4.75, "and"); self.play(b.to("blame", 0), FadeIn(a2), run_time=.3); self.on("e1", "ahead", d=.1); flip(a2, z2); self.on("e1", "everything", d=-.3); self.off(z1, z2, li, br, su, ta, bd, t=.25); self.play(b.to("pace", 9), *cam(b, MID), run_time=1.6); self.on("e1", "price", d=-.2); self.play(b.to("flick", 0), b.to("out", 0), *cam(b, WHOLE), run_time=.7); self.close(END)
