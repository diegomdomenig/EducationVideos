"""2.8, scene 8: the worked example. A question that starts two hours early."""
from kit import *

T = dict(a1=0.5, a2=6.6, a3=11.4, b1=17.9, b2=23.0, c1=33.0, c2=35.9, c3=44.2, d1=50.9, d2=60.2, e1=66.7)
END = 74.9
MUSIC = [(0, .5), (22, .5), (28, .12), (31, .65), (60, .5)]
H = 1 / 12


class TenOClock(TimedScene):
    CX, CY, R = -3.65, .25, 2.75
    def tip(self, h, r=1., side=0.): u = hand(h * H, 1); return A(self.CX + u[0] * self.R * r + u[1] * side, self.CY + u[1] * self.R * r - u[0] * side)

    def construct(self):
        w = cues("s08_ten", T); cx, cy, R = self.CX, self.CY, self.R
        def paint(m, c, v):
            face(c, cx, cy, R, v["on"]); wedge(c, cx, cy, R * .52, v["dog"] * H, v["q"] * H, v["wd"]); wedge(c, cx, cy, R * .72, v["man"] * H, v["q"] * H, v["wm"])
            wedge(c, cx, cy, R * .80, -2 * H, 0., v["early"]); needle(c, cx, cy, R * .93, v["dog"] * H, TEALHAND, v["ad"], "found", .11); needle(c, cx, cy, R * .93, v["man"] * H, TEALHAND, v["am"], "found", .11); needle(c, cx, cy, R * .93, v["ghost"] * H, ORANGE, v["ag"], "ask", .05); needle(c, cx, cy, R * .93, v["q"] * H, ORANGE, v["aq"], "ask", .075)
        ck = Painted(paint, on=1., dog=0., man=0., q=-2., ad=0., am=0., aq=0., wd=0., wm=0., early=0., ghost=-2., ag=0.); hrs = VGroup(*[label(str(k or 12), *(np.array([cx, cy - .11]) + hand(k * H, R + .34)), 28, DIM) for k in range(12)])
        h = Headline(-1.65, .575, 3.5, last=False, width=5); pn = VGroup(*[label(str(j + 1), x, -2.47, 30, SOFT) for j, x in enumerate(h.xs)]); ill = tag("illustration: numbers chosen by hand"); self.play(FadeIn(ck), FadeIn(hrs), FadeIn(h.all), FadeIn(ill), run_time=.5); self.until(w("a1", "hour", d=-.4))
        pos = Painted(lambda m, c, v: needle(c, cx, cy, R * .93, v["p"] * H, SOFT, v["a"], "place", .07), p=0., a=0.); self.add(pos); self.play(pos.to("a", 1), FadeIn(pn), run_time=.25); [self.play(pos.to("p", k), pop(pn[k - 1], 1.4), run_time=.33) for k in (1, 2, 3, 4, 5)]; self.play(pos.to("a", 0), run_time=.25)
        # the keys
        self.until(w("a2", "same", d=-.3)); self.play(ck.to("ad", 1), ck.to("am", 1), *[h.nouns[n][0].animate.set_stroke(TEALHAND) for n in h.nouns], run_time=.4); name = {n: label(n, 0, 0, 34, TEALTEXT, "BOLD") for n in ("dog", "man")}
        def follow(n, k): name[n].add_updater(lambda q: q.move_to(self.tip(ck[k], 1.30 if ck[k] < 2 else 1.32)))
        self.until(w("a3", "dog", d=-.1)); self.play(ck.to("dog", 1), pop(pn[0], 1.5), run_time=.7); name["dog"].move_to(self.tip(1, .60, .42)); self.play(FadeIn(name["dog"]), run_time=.25); self.until(w("a3", "man", d=-.1)); self.play(ck.to("man", 3), pop(pn[2], 1.5), run_time=.9); name["man"].move_to(self.tip(3, .62, .36)); self.play(FadeIn(name["man"]), run_time=.25)
        # the query
        self.until(w("b1", "query", d=-.1)); self.play(ck.to("aq", 1), h.tiles[4][0].animate.set_stroke(ORANGE), run_time=.4); pr = label("Poor", 0, 0, 34, ORANGE, "BOLD"); pr.add_updater(lambda q: q.move_to(self.tip(ck["q"], .60, -.40))); self.play(FadeIn(pr), run_time=.25); self.until(w("b1", "early", d=-.5)); self.play(ck.to("early", 1), run_time=.5)
        # scores and shares follow the hands
        sc = lambda k: 4 * np.cos(2 * np.pi * H * (ck["q"] - ck[k])); who = {"dog": "dog", "man": "man"}; order = ["dog", "man"]
        def shares(): z = [sc(order[0]), 0, sc(order[1]), 0, 0]; return softmax(z)
        base, tall = -.95, 3.55; bars = redraw(lambda: VGroup(*[Rectangle(width=(1.1 if j != 3 else .36), height=max(.02, tall * p), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, base, 0], aligned_edge=DOWN) for j, (x, p) in enumerate(zip(h.xs, shares()))]))
        five = label("5 hours on", *(np.array([3.55, 3.2])), 40, ORANGE); self.until(w("b2", "fifth", d=-.2)); self.play(pop(pn[4], 1.6), pop(h.tiles[4], 1.15), run_time=.6); self.until(w("b2", "turn", d=-.2)); self.play(FadeIn(five), run_time=.3); self.until(w("b2", "where", d=-.2)); qm = label("?", 3.55, .55, 150, GOLD); self.play(FadeIn(qm), ck.to("early", 0), run_time=.4)
        self.until(T["c1"] - 2.3); self.play(ck.to("ag", .35), run_time=.2); [self.play(ck.to("q", -2 + k, rate_func=rate_functions.ease_out_back), run_time=.36) for k in range(1, 6)]
        self.until(T["c1"] - .05); self.play(FadeOut(qm), FadeOut(five), run_time=.3); self.until(w("c1", "right", d=-.1)); self.play(Flash(self.tip(3, .93), color=GOLD, line_length=.4, num_lines=14, flash_radius=.35), pop(name["man"], 1.3), run_time=.6)
        s4, s2 = label("4", h.xs[2], base + .2, 66, INK, "BOLD"), label("2", h.xs[0], base + .2, 66, INK, "BOLD"); z0 = VGroup(*[label("0", h.xs[j], base + .2, 40, DIM, "BOLD") for j in (1, 3, 4)]); sl = left_of("scores", h.xs[0] - .55, base + 1.35, 28, DIM); self.until(w("c2", "four", d=-.15)); self.play(FadeIn(s4, scale=1.5), FadeIn(sl), run_time=.35); self.until(w("c2", "off", d=-.4)); self.play(ck.to("wd", 1), run_time=.5)
        # the shadow of "dog" on the question
        u, d1 = hand(3 * H, 1), hand(1 * H, R * .93); foot = A(cx + d1[0], cy); drop = DashedLine(self.tip(1, .93), foot, color=GOLD, stroke_width=4); shw = Line(A(cx, cy), foot, stroke_color=GOLD, stroke_width=18, stroke_opacity=.75); self.until(w("c2", "shadow", d=-.3)); self.play(Create(drop), Create(shw), run_time=.6); self.until(w("c2", "gets", d=0)); self.play(FadeIn(s2, scale=1.5), FadeIn(z0), run_time=.35)
        self.until(w("c3", "softmax", d=-.3)); self.play(FadeOut(VGroup(drop, shw, sl, s4, s2, z0)), run_time=.3); self.add(bars); pc = redraw(lambda: VGroup(*[label(f"{100 * p:.0f}%", x, base + tall * p + .16, 34 if j in (0, 2) else 22, INK if j in (0, 2) else DIM) for j, (x, p) in enumerate(zip(h.xs, shares()))])); self.play(FadeIn(pc), run_time=.3)
        ans = tile("man", 3.55, -3.2, GOLD, 38, .82, 1.9, PANEL, 4); an = VGroup(label("Poor", 1.65, -3.33, 38, ORANGE), ans); self.until(w("c3", "84", d=-.1)); self.play(pop(h.nouns["man"], 1.2), run_time=.5); self.until(w("c3", "tie", d=-.2)); self.play(FadeIn(an, shift=UP * .2), run_time=.35)

        # ---- why they met
        self.until(T["d1"] - .1); self.play(ck.to("wd", 0), run_time=.3); self.until(w("d1", "reach", d=-.3)); pos.set(p=3.); self.play(pos.to("a", .9), run_time=.25); hl = lambda j, c: h.tiles[j][0].animate(rate_func=there_and_back).set_stroke(c, 9); self.play(pos.to("p", 5), hl(4, ORANGE), run_time=.9); W2 = Painted(lambda m, c, v: (wedge(c, cx, cy, R * .66, 3 * H, 5 * H, v["fwd"]), wedge(c, cx, cy, R * .66, -2 * H, 0, v["back"])), fwd=0., back=0.); W2.set_z_index(-4); self.add(W2)
        f2 = label("+2 hours", *self.tip(4.0, .98)[:2], 30, GOLD); f2.move_to([-.75, -2.75, 0]); b2 = label("−2 hours", 0, 0, 30, GOLD); b2.move_to(self.tip(-1, 1.36)); self.play(W2.to("fwd", 1), FadeIn(f2), run_time=.4); self.until(w("d1", "starts", d=-.3)); self.play(W2.to("back", 1), FadeIn(b2), run_time=.4); self.until(w("d1", "cancel", d=-.35)); self.play(W2.to("fwd", 0), W2.to("back", 0), pos.to("a", 0), FadeOut(f2), FadeOut(b2), Flash(self.tip(3, .93), color=GOLD, line_length=.35, num_lines=12, flash_radius=.35), run_time=.7)
        self.until(T["d2"]); c1 = VGroup(left_of("a noun", .5, 3.3, 42, TEALTEXT)); c2 = VGroup(left_of("two places back", 2.5, 3.3, 42, GOLD)); self.play(FadeOut(pc), FadeOut(bars), run_time=.25); self.until(w("d2", "noun", d=-.2)); self.play(FadeIn(c1), run_time=.3); self.until(w("d2", "two", 1, d=-.2)); self.play(ck.to("early", 1), run_time=.4); arcs = ArcBetweenPoints(h.tiles[4].get_top() + UP * .1, h.tiles[2].get_top() + UP * .1, angle=1.2, stroke_color=GOLD, stroke_width=8); self.until(w("d2", "two", 2, d=-.2)); self.play(FadeIn(c2), Create(arcs), run_time=.5)

        # ---- the nouns trade places, and hours
        self.until(T["e1"] - .1); self.play(FadeOut(arcs), FadeOut(c1), FadeOut(c2), FadeOut(an[1]), ck.to("early", 0), ck.to("ag", 0), run_time=.35); self.add(bars, pc); self.until(w("e1", "trade", d=-.3)); [name[n].clear_updaters() for n in name]; name["dog"].add_updater(lambda q: q.move_to(self.tip(ck["dog"], .61, .42 - .03 * (ck["dog"] - 1)))); name["man"].add_updater(lambda q: q.move_to(self.tip(ck["man"], .61, .42 - .03 * (ck["man"] - 1)))); order[:] = ["dog", "man"]
        bars.clear_updaters(); pc.clear_updaters(); self.play(FadeOut(bars), FadeOut(pc), run_time=.2); swing(self, h, 1.0, more=[ck.to("dog", 3), ck.to("man", 1)]); order[:] = ["man", "dog"]; bars.add_updater(lambda q: q.become(VGroup(*[Rectangle(width=(1.1 if j != 3 else .36), height=max(.02, tall * p), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, base, 0], aligned_edge=DOWN) for j, (x, p) in enumerate(zip(h.xs, shares()))]))); pc.add_updater(lambda q: q.become(VGroup(*[label(f"{100 * p:.0f}%", x, base + tall * p + .16, 34 if j in (0, 2) else 22, INK if j in (0, 2) else DIM) for j, (x, p) in enumerate(zip(h.xs, shares()))])))
        bars.update(); pc.update(); self.until(w("e1", "gets", d=-.2)); self.play(FadeIn(bars), FadeIn(pc), run_time=.35); an2 = tile("dog", 3.55, -3.2, GOLD, 38, .82, 1.9, PANEL, 4); self.until(w("e1", "now", d=-.1)); self.play(FadeIn(an2, shift=UP * .2), run_time=.35); self.until(w("e1", "bitten", d=-.2)); self.play(pop(an2, 1.25), pop(h.nouns["dog"], 1.2), run_time=.7); self.until(END - .4); [m.clear_updaters() for m in (bars, pc, pr, *name.values())]; everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
