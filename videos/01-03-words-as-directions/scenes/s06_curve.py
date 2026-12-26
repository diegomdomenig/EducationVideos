"""1.3, scene 6: predict the first loss, then press run. The start (ln 50,257) is real; the curve and the map are invented (data/map.json)."""
from kit import *

T = dict(a1=0.5, a2=1.7, a3=5.0, b1=9.0, b2=14.1, b3=16.4, b4=20.6, c1=25.4, c2=27.7, c3=31.9, d1=34.4, d2=37.2, e1=41.4, e2=42.5, f1=49.4, f2=52.9, f3=55.1)
END = 60.7
MUSIC = [(0, .3), (10, .2), (20, .05), (23, .4), (33, .3), (38, .6), (42, 1), (52, .8), (57, .7)]
V = 50257


class Curve(TimedScene):
    def construct(self):
        sky = Sky(self, u=0, level=0, zoom=.70, cx=-2.75, cy=.25, sway=.16); sky.show[:] = .85; cat, fer = sky.follow("cat", 24), sky.follow("ferret", 24); self.add(sky, cat, fer); ill = tag("illustration: invented word positions and curve")
        X0, X1, Y0, H = 3.0, 6.45, -2.55, 4.6; yv = lambda n: Y0 + n / 12 * H
        ax = VGroup(Line([X0, Y0, 0], [X0, yv(13.9), 0], stroke_width=2.5, color=DIM), Line([X0, Y0, 0], [X1, Y0, 0], stroke_width=2.5, color=DIM), label("average surprise (loss)", 4.55, 3.12, 24, INK), label("training time", 4.75, Y0 - .45, 22, DIM))
        ticks = lambda ks, unit: VGroup(*[VGroup(Line([X0 - .09, yv(k * unit), 0], [X0, yv(k * unit), 0], stroke_width=2, color=DIM), words(str(k), 19, DIM).move_to([X0 - .33, yv(k * unit), 0])) for k in ks])
        inbits, tk = ticks((0, 5, 10, 15), np.log(2)), ticks((0, 4, 8, 12), 1)      # the same heights, counted in bits and then with e
        self.play(sky.to("level", 1), run_time=.5); self.play(cat.on.animate.set_value(1), fer.on.animate.set_value(1), FadeIn(ill), run_time=.5); self.until(T["a2"] + 1.45); self.play(FadeIn(ax), FadeIn(inbits), run_time=.7)
        self.until(T["a3"] + 1.9); q = label("?", X0 + .42, 1.6, 54, GOLD); self.play(FadeIn(q, scale=1.5), run_time=.5); self.play(q.animate.shift(DOWN * 2.6), run_time=1.6, rate_func=there_and_back)

        # ---- know nothing: every token gets the same chance
        self.until(T["b1"]); self.play(sky.to("level", .10), cat.on.animate.set_value(0), fer.on.animate.set_value(0), run_time=.5); big = label("50,257", -2.75, 1.75, 76, INK, "BOLD"); sub = label("tokens, GPT-2", -2.75, 1.2, 25, DIM); self.until(T["b1"] + .9); self.play(FadeIn(big), run_time=.5); self.play(FadeIn(sub), run_time=.3)
        k = ValueTracker(0); L2 = np.log2(V); n0 = 190
        def field():
            f = k.get_value() / L2; n = max(1, int(round(n0 ** (1 - f)))); w = 7.4 / n0; return VGroup(*[Rectangle(width=w * .62, height=1.0, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([-2.75 + (i - (n - 1) / 2) * w, -.6, 0]) for i in range(n)])
        F = always_redraw(field); one = label("the same chance for each", -2.75, -1.65, 26, DIM); self.until(T["b3"] + 1.4); self.play(FadeIn(F), run_time=.7); self.play(FadeIn(one), run_time=.4)
        src = cite("vocabulary: Radford et al. 2019"); self.play(FadeIn(src), run_time=.3); self.until(T["b4"] + .4); self.play(Indicate(q, 1.35, GOLD), run_time=.9)
        self.until(T["c1"] - 1.9); left = always_redraw(lambda: label(f"{max(1, round(V / 2 ** k.get_value())):,}", -2.75, 1.75, 76, INK, "BOLD")); s2 = label("choices, halved again and again", -2.75, 1.2, 25, DIM); self.remove(big); self.add(left); self.play(FadeOut(one), FadeOut(q), FadeOut(sub), run_time=.25); self.play(FadeIn(s2), run_time=.25)
        h = np.log(2) / 12 * H; bx = X0 + .62; S = always_redraw(lambda: bricks(k.get_value(), bx, Y0 + .02, .95, h, .035)); self.add(S); n1 = always_redraw(lambda: words(f"{k.get_value():.1f} bits", 34, GOLD, "BOLD").move_to([bx + .72, max(Y0 + .36, Y0 + h * k.get_value() + .02), 0], aligned_edge=LEFT)); self.add(n1)
        self.play(k.animate(rate_func=smooth).set_value(L2), run_time=self.real(T["c1"]) + 1.2 - self.renderer.time)

        # ---- the same height, counted with e
        self.until(T["c2"] + 1.72); n2 = words("10.8", 40, GOLD, "BOLD").move_to([bx + .72, yv(np.log(V)), 0], aligned_edge=LEFT); lv = DashedLine([X0, yv(np.log(V)), 0], [bx + .62, yv(np.log(V)), 0], stroke_width=3, color=GOLD); nw = typed(["same stack,", "other units"], bx + .72, yv(np.log(V)) - .70, 21, .34, DIM); n1.clear_updaters()
        self.play(FadeOut(n1), FadeOut(inbits), run_time=.2); self.play(FadeIn(n2), FadeIn(tk), Create(lv), run_time=.4); self.play(FadeIn(nw), run_time=.3)
        P0 = np.array([X0, yv(np.log(V)), 0]); ring = Circle(.17, color=GOLD, stroke_width=4.5).move_to(P0); self.until(T["d1"]); S.clear_updaters(); self.play(*[FadeOut(o) for o in (F, left, s2, S, nw, lv, src)], sky.to("level", 1), cat.on.animate.set_value(1), fer.on.animate.set_value(1), FadeIn(ring, scale=2.5), n2.animate.scale(.72).move_to([X0 + .32, yv(np.log(V)), 0], aligned_edge=LEFT), run_time=.8)
        self.until(T["d2"] + .4); ys = np.linspace(0, 1, 30); bad = polyline([[X0 + .2 + 2.6 * t, yv(13.2) - .10 * t + .05 * np.sin(17 * t)] for t in ys], WRONG, 4); bt = label("a mistake?", 5.62, yv(13.2) - .58, 21, WRONG); self.play(Create(bad), FadeIn(bt), run_time=.9)

        # ---- press run
        self.until(T["e1"] - .1); self.play(FadeOut(bad), FadeOut(bt), run_time=.35); u = sky.v["u"]; xs = np.linspace(X0, X1 - .1, len(LOSS)); ysm = np.convolve(np.pad(LOSS, 3, mode="edge"), np.ones(5) / 5, "same")[3:-3]; ysm[0] = LOSS[0]
        cv = always_redraw(lambda: polyline([(a, yv(b)) for a, b in zip(xs, ysm)][:max(2, int(u.get_value() * 240) + 1)], INK, 4.5)); lead = always_redraw(lambda: glow_dot([np.interp(u.get_value() * 240, range(241), xs), yv(np.interp(u.get_value() * 240, range(241), ysm)), 0], .085)); self.add(cv, lead)
        some = "truck bus Monday bread kitchen happy sad jumped fox crawled".split(); L = {w: sky.follow(w, 19) for w in some}; self.add(*L.values()); sky.show[IX["cat"]] = 1.0; t0 = self.renderer.time; stop = self.real(END) - 2.7; D = stop - t0
        def names(m, dt):
            for w in some: a, b = PATHS[min(240, int(u.get_value() * 240))][IX[w]], PATHS[-1][IX[w]]; L[w].on.set_value(float(ease(*((.45, .15) if w == "bread" else (1.0, .35)), np.linalg.norm(a - b))))
        sky.add_updater(names); u.add_updater(lambda m, dt: m.set_value(np.clip((self.renderer.time - t0) / D, 0, 1))); sky.v["trail"].add_updater(lambda m, dt: m.set_value(.11 * (1 - ease(.8, .98, u.get_value())))); self.add(u, sky.v["trail"])
        self.until(T["f2"]); panel = [o for o in (ax, tk, cv, lead, ring, n2)]; self.play(*[FadeOut(o) for o in panel], sky.to("zoom", 1.0), sky.to("cx", 0), sky.to("cy", 0), run_time=2.0)
        self.until(END - 2.6); at = sky.at("ferret"); r = Circle(.2, color=GOLD, stroke_width=4).move_to((sky.at("cat") + at) / 2); self.play(r.animate.scale(5).set_stroke(opacity=0), run_time=1.0)
        self.until(END - .5); sky.remove_updater(names); self.play(sky.to("level", 0), FadeOut(ill), *[t.on.animate.set_value(0) for t in (*L.values(), cat, fer)], run_time=.5); print("animations:", self.renderer.num_plays)
