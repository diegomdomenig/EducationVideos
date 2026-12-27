"""2.2, scene 6: what travels along the beams. The whole river is too much, the key too little, so there is a third list."""
from kit import *

T = dict(a1=0.4, a2=4.0, a3=7.0, a4=9.7, a5=14.6, a6=18.7, b1=20.7, b2=25.7, b3=31.0, c1=32.8, c2=37.8, c3=39.1, c4=47.7, d1=50.5, d2=54.3, d3=58.7, e1=64.5, f1=73.2, f2=74.7)
END = 83.0
MUSIC = [(0, .4), (12, .5), (22, .3), (36, .6), (52, .8), (66, .6)]


class Value(TimedScene):
    def construct(self):
        w = cues("s06_value", T); r = Row(CUP); xs, W, R = r.xs, r.weights, CUP["river"]; ill = tag(); self.add(ill, r.tiles, r.cols, r.names, r.pct, r.beams); self.wait(.1)      # the frame scene 5 ended on
        self.until(w("a1", "travel", d=-.2)); self.play(*[ShowPassingFlash(r.path(j).set_stroke(GOLD, 6, 1), time_width=.4) for j in (0, 2)], run_time=1.0)

        def send(j, m, small=None):
            """Let something travel from word j to the asker and shrink on the way."""
            path, a, s0 = r.path(j), ValueTracker(0), m.width; small = small or max(.34, W[j] ** .5); m.add_updater(lambda q: q.scale_to_fit_width(s0 * (1 + (small - 1) * a.get_value())).move_to(path.point_from_proportion(np.clip(a.get_value(), 0, .93)))); return a
        # ---- the whole river goes along
        self.until(w("a2", "whole", d=-.3)); L2, L0 = r.cols[2].copy(), r.cols[0].copy(); self.play(L2.animate.scale(.42).move_to(r.path(2).get_start()), L0.animate.scale(.42).move_to(r.path(0).get_start()), run_time=.6)
        a2, a0 = send(2, L2), send(0, L0); self.until(w("a2", "try", d=-.1)); self.play(a2.animate(rate_func=smooth).set_value(1), a0.animate(rate_func=smooth).set_value(1), run_time=.9); L2.update().clear_updaters(); L0.update().clear_updaters()
        full = [a + b for a, b in zip(R[4], CUP["whole_river_mix"])]; now = column(full, xs[4], r.top, digits=2, size=18); self.play(FadeOut(L2), FadeOut(L0), FadeOut(r.cols[4]), FadeIn(now), run_time=.3)
        ring = lambda m, c: SurroundingRectangle(m, color=c, buff=.05, corner_radius=.06, stroke_width=3.5); good = ring(now[4], GOLD); self.until(w("a3", "news", d=-.1)); self.play(Create(good), run_time=.4)
        b1, b0 = ring(now[1], WRONG), ring(now[0], WRONG); self.until(w("a4", "again", d=-.3)); self.play(Create(b1), run_time=.4); self.until(w("a4", "little", d=-.2)); self.play(Create(b0), run_time=.4)
        clut = label("clutter", xs[4] + 1.0, r.top - .30, 25, WRONG); self.until(w("a5", "clutter", d=-.2)); self.play(FadeIn(clut), run_time=.3); self.until(w("a6", "choose", d=-.3)); self.play(*[FadeOut(o) for o in (good, clut, now, b0, b1)], FadeIn(r.cols[4]), run_time=.5)

        # ---- the key would say only what we searched by
        self.until(w("b1", "key", d=-.3)); kp = pair(CUP["k"][2], xs[2], r.low, TEAL, .56, .42, 21); kn = label("key: cup", xs[2], r.low - .55, 24, TEALTEXT); self.play(FadeIn(kp), FadeIn(kn), run_time=.4); self.until(w("b1", "searching", d=-.4)); no = Cross(kp, stroke_color=WRONG, stroke_width=5).scale(.8); self.play(Create(no), run_time=.4)
        row = (r.tiles, r.cols, r.names, r.pct, r.beams); self.until(w("b2") - .1); self.play(*[FadeOut(o) for o in (*row, kp, kn, no, ill)], run_time=.4)
        ph = RoundedRectangle(width=3.9, height=6.0, corner_radius=.42, stroke_color=SOFT, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([0, .1, 0]); bar = RoundedRectangle(width=3.3, height=.52, corner_radius=.2, stroke_width=0, fill_color="#2A2F3D", fill_opacity=1).move_to([0, 2.4, 0]); ln = VGroup(*[VGroup(typed([n], -1.45, 1.35 - .95 * k, 30, 0)[0], Line(A(-1.5, 1.05 - .95 * k), A(1.5, 1.05 - .95 * k), stroke_width=1.5, color="#3A4154")) for k, n in enumerate(("Ada", "Grace", "Hedy", "Mary"))])
        self.play(FadeIn(ph, shift=UP * .3), FadeIn(bar), FadeIn(ln), run_time=.45); ty = typed(["Hedy"], -1.45, 2.31, 27, 0, TEALTEXT)[0]; self.until(w("b2", "search", d=-.2)); self.play(LaggedStart(*[FadeIn(c) for c in ty], lag_ratio=.5), run_time=.6); self.play(ln[2][0].animate.set_color(TEALTEXT), *[ln[k][0].animate.set_opacity(.25) for k in (0, 1, 3)], run_time=.4)
        k1 = label("key", 2.75, -.62, 32, TEALTEXT); self.until(w("b2", "didnt", d=-.2)); self.play(FadeIn(k1), run_time=.35); self.until(w("b3", "number", d=-.45)); card = VGroup(RoundedRectangle(width=3.3, height=.8, corner_radius=.16, stroke_color=VIOLET, stroke_width=4, fill_color=mixc(PANEL, VIOLET, .25), fill_opacity=1).move_to([0, -1.5, 0]), label("555 0142", 0, -1.62, 32, INK)); self.play(FadeOut(ln[3]), FadeIn(card, shift=DOWN * .3), run_time=.4)

        # ---- the third table
        self.until(w("c1", "third", d=-.3)); self.play(pop(card, 1.1), run_time=.6); self.until(w("c1", "third", 2, d=-.4)); self.play(*[FadeOut(o) for o in (ph, bar, ln[0], ln[1], ln[2], ty, k1, card)], run_time=.3); self.play(*[FadeIn(o) for o in (*row, ill)], run_time=.35); Vt = table(TOY["W_V"], -5.72, r.top, VIOLET, .5); vn = label("value table", -5.72, r.top + .46, 22, VIOLET); self.play(FadeIn(Vt), FadeIn(vn), run_time=.4)
        self.until(w("c2", "value", d=-.2)); self.play(pop(vn, 1.3), run_time=.6); lit = table(TOY["W_V"], -5.72, r.top, VIOLET, .5, lit=(4, 5)); self.until(w("c3", "last", d=-.2)); self.play(FadeOut(Vt), FadeIn(lit), *[r.names[k].animate.set_color(VIOLET) for k in (4, 5)], run_time=.45)
        vals = VGroup(*[pair(v, x, r.low, VIOLET, .56, .42, 21) for v, x in zip(CUP["v"], xs)]); [vals[k].set_opacity(.35) for k in (1, 3, 4)]
        self.until(w("c3", "hands", d=-.3)); self.play(FadeIn(vals[2], shift=DOWN * .4), pop(r.cols[2][4], 1.25), run_time=.5); self.until(w("c3", "bottle", d=-.1)); self.play(FadeIn(vals[0], shift=DOWN * .4), pop(r.cols[0][5], 1.25), run_time=.5); self.until(w("c4", "three", d=-.2)); self.play(*[FadeIn(vals[k], shift=DOWN * .4) for k in (1, 3, 4)], run_time=.5)

        # ---- weigh and add
        self.until(w("d1", "multiplied", d=-.7)); self.play(FadeOut(lit), FadeOut(vn), FadeOut(ill), run_time=.3); B2, B0 = block(*r.path(2).get_start()[:2], .34), block(*r.path(0).get_start()[:2], .34); self.play(TransformFromCopy(vals[2], B2), TransformFromCopy(vals[0], B0), run_time=.5)
        t2, t0 = send(2, B2), send(0, B0); ey = -3.66; eq = VGroup(*[label(s, x, ey, 28, c) for s, x, c in (("0.84", -2.1, INK), ("× (1, 0)", -1.05, VIOLET), ("+", -.1, DIM), ("0.11", .6, INK), ("× (0, 1)", 1.65, VIOLET), ("=", 2.65, DIM), ("(0.84, 0.11)", 3.95, VIOLET))])
        self.play(t2.animate(rate_func=smooth).set_value(1), FadeIn(eq[:2]), run_time=1.0); self.play(t0.animate(rate_func=smooth).set_value(1), FadeIn(eq[2:5]), run_time=.9); self.until(w("d2") - .1); self.play(FadeIn(eq[5:]), run_time=.4); B2.update().clear_updaters(); B0.update().clear_updaters()
        self.until(w("d3", "drop", d=.1)); o = CUP["out"][4]; new = [cell(o[k], xs[4], r.cols[4][4 + k].get_y(), digits=2, size=18) for k in (0, 1)]; self.play(B2.animate.move_to(new[0]), B0.animate.move_to(new[1]), run_time=.9); self.play(FadeOut(B2), FadeOut(B0), FadeOut(r.cols[4][4]), FadeOut(r.cols[4][5]), FadeIn(new[0]), FadeIn(new[1]), run_time=.4)
        self.until(w("e1", "comes", d=-.2)); g = ring(new[0], GOLD); self.play(FadeOut(eq), Create(g), run_time=.4); up = label("a cup that's getting fuller", 4.35, -3.66, 28, GOLD); self.until(w("e1", "fuller", d=-.3)); self.play(FadeIn(up), run_time=.35); self.until(w("e1", "wrong", d=-.2)); g2 = ring(new[1], WRONG); self.play(Create(g2), run_time=.4)

        # ---- the three lists
        self.until(w("f1") - .15); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.4); at = label("attention", 0, 2.45, 60, INK)
        rows = VGroup(*[VGroup(icon.move_to([-4.6, y, 0]), typed([n], -3.4, y - .13, 40, 0, c)[0], typed([q], -1.2, y - .13, 36, 0, INK)[0]) for icon, n, c, q, y in ((query(A(-.7, 0), A(.7, 0), width=10), "query", ORANGE, "what am I looking for?", .85), (key(A(-.7, 0), A(.7, 0), width=10), "key", TEALTEXT, "how can I be found?", -.45), (block(0, 0, .5), "value", VIOLET, "what do I hand over?", -1.75))])
        icons = VGroup(*[g[0] for g in rows]); self.play(FadeIn(at), FadeIn(icons), run_time=.35)
        for g, word in zip(rows, ("query", "key", "value")): self.until(w("f2", word, d=-.2)); self.play(pop(g[0], 1.2), FadeIn(g[1:], shift=RIGHT * .2), run_time=.45)
        self.until(END - .45); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
