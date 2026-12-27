"""2.2, scene 7: one word changes, the question turns, and the answer flips."""
from kit import *

T = dict(a1=0.4, a2=6.4, b1=11.4, b2=17.8, c1=21.7, c2=27.0, d1=34.7, d2=38.8, d3=42.1)
END = 47.9
MUSIC = [(0, .4), (9, .1), (13, .8), (30, .6), (44, .5)]


class Change(TimedScene):
    def construct(self):
        w = cues("s07_change", T); P = Plane(-4.25, -.9, 1.08, (-2.25, 2.2, -1.5, 2.85)); K, KB = CUP["k"], BOT["k"]; X = [.55, 1.90, 3.25, 4.60, 5.95]; ty = -1.35; ill = tag()
        keys = VGroup(*[P.k(k, width=8) for k in K[:4]]); own = ValueTracker(0); mine = redraw(lambda: P.k((-1 + 2 * own.get_value(), 1 - 2 * own.get_value()), width=6, opacity=.35)); a = ValueTracker(0); th = lambda: np.arctan2(2, 1) + (np.arctan2(1, 2) - np.arctan2(2, 1)) * a.get_value(); R = np.sqrt(5); hand = redraw(lambda: P.q((R * np.cos(th()), R * np.sin(th())), width=11))
        tiles = VGroup(*[tile(s, x, ty, GOLD if j == 4 else INK, 25, .6) for j, (s, x) in enumerate(zip(FIVE, X))]); kp = VGroup(*[pair(k, x, ty - .68, TEAL, .46, .38, 18) for k, x in zip(K, X)]); vp = VGroup(*[pair(v, x, ty - 1.14, VIOLET, .46, .38, 18) for v, x in zip(CUP["v"], X)]); by = .15; W, V = CUP["weights"][4], BOT["weights"][4]
        fan = redraw(lambda: beams(X, [p + (q - p) * a.get_value() for p, q in zip(W, V)], by)); pc = redraw(lambda: VGroup(*[label(f"{100 * (p + (q - p) * a.get_value()):.0f}%", x, -.62, 25, INK) for p, q, x in zip(W, V, X)])); kn, vn = label("key", -.72, ty - .77, 22, TEALTEXT), label("value", -.72, ty - 1.23, 22, VIOLET)
        self.play(*[FadeIn(o) for o in (P.all, keys, mine, hand, tiles, kp, vp, fan, pc, kn, vn, ill)], run_time=.45); kl = VGroup(label("bottle", *(P.at((2, 0)) + A(-.35, -.45))[:2], 24, TEALTEXT), label("cup", *(P.at((0, 2)) + A(-.5, -.1))[:2], 24, TEALTEXT)); self.play(FadeIn(kl), run_time=.3)
        # ---- the last tile lifts off, and the new one waits above the gap
        self.until(w("a1", "last", d=-.3)); gap = tile("", X[4], ty, DIM, 25, .6, 1.2); hang = tile("bottle", X[4], ty, GOLD, 25, .6); self.play(FadeOut(tiles[4], shift=DOWN * .3), FadeOut(kp[4]), FadeOut(vp[4]), FadeIn(gap), run_time=.4); self.until(w("a1", "bottle", d=-.3)); hang.shift(UP * 4.3); self.play(FadeIn(hang, shift=DOWN * .3), run_time=.4)
        self.until(w("a1", "leave", d=-.1)); fr = SurroundingRectangle(VGroup(tiles[:4], kp[:4], vp[:4]), color=SOFT, buff=.08, corner_radius=.12, stroke_width=3); st = label("stays as it is", 2.58, -3.35, 24, SOFT); self.play(Create(fr), FadeIn(st), run_time=.7)
        self.until(w("a2", "move", d=.2)); q = label("What will move?", 2.2, 2.85, 36, GOLD); self.play(FadeIn(q), run_time=.4); self.until(w("b1") - .8); self.play(FadeOut(q), hang.animate(rate_func=rate_functions.ease_in_quad).move_to([X[4], ty, 0]), run_time=.45); nk, nv = pair(KB[4], X[4], ty - .68, TEAL, .46, .38, 18), pair((0, 0), X[4], ty - 1.14, VIOLET, .46, .38, 18); self.remove(gap); self.play(FadeOut(fr), FadeOut(st), run_time=.3)
        self.until(w("b1", "key", d=-.4)); self.play(FadeIn(nk), FadeIn(nv), own.animate.set_value(1), run_time=.7); self.until(w("b1", "keep", d=-.2)); self.play(pop(kp[:4], 1.08), run_time=.6); self.until(w("b1", "question", d=-.3)); ql = label("query", *(P.at((1, 2)) + A(.6, .1))[:2], 26, ORANGE); self.play(FadeIn(ql), run_time=.3)
        self.until(w("b2", "arrow", d=-.1)); self.play(FadeOut(ql), run_time=.15); self.play(a.animate(rate_func=smooth).set_value(1), run_time=2.0); ql = label("query", *(P.at((2, 1)) + A(.0, .36))[:2], 26, ORANGE); self.play(FadeIn(ql), run_time=.3)
        self.until(w("c1", "score", d=-.3)); s4, s2 = label("score 4", X[0], -.22, 23, GOLD), label("score 2", X[2], -.22, 23, SOFT); self.play(FadeIn(s4), FadeIn(s2), run_time=.35)
        self.until(w("c1", "84", d=-.2)); rg = SurroundingRectangle(pc[0], color=GOLD, buff=.08, corner_radius=.08, stroke_width=3); self.play(FadeOut(s4), FadeOut(s2), Create(rg), run_time=.4)
        self.until(w("c2", "values", d=-.3)); self.play(FadeOut(rg), pop(vp[0], 1.2), pop(vp[2], 1.2), run_time=.6); fan.update().clear_updaters(); go = []
        for j, big in ((0, .34), (2, .15)): c = fan[j][1].copy().reverse_points(); b = block(*c.get_start()[:2], big); self.add(b); go.append(MoveAlongPath(b, c, rate_func=smooth))
        self.until(w("c2", "mixed", d=-.3)); self.play(*go, run_time=1.3)
        # ---- two answers, mirror images
        self.until(w("c2", "out", d=-.2)); self.play(*[FadeOut(o) for o in self.mobjects if o is not ill], run_time=.45); hold = VGroup()
        for x, s, (f, e) in ((-3.3, "cup", CUP["out"][4]), (3.3, "bottle", BOT["out"][4])):
            hold.add(VGroup(tile(s, x, -2.4, GOLD, 34, .8), posts([f, e], [x - .75, x + .75], -1.2, 3.4, 1.05, VIOLET), label("fuller", x - .75, -1.62, 25, SOFT), label("emptier", x + .75, -1.62, 25, SOFT), label(f"{f:.2f}", x - .75, -1.2 + 3.4 * f + .16, 27, INK), label(f"{e:.2f}", x + .75, -1.2 + 3.4 * e + .16, 27, INK)))
        def turn():
            """One sentence, whose last word flips while its two bars trade places."""
            a = u.get_value(); f, e = .84 - .73 * a, .11 + .73 * a; s = "cup" if a < .5 else "bottle"; k = abs(np.cos(PI * a)); t = tile(s, 0, -2.4, GOLD, 34, .8); t.stretch(max(.03, k), 1); return VGroup(t, posts([f, e], [-.75, .75], -1.2, 3.4, 1.05, VIOLET), label("fuller", -.75, -1.62, 25, SOFT), label("emptier", .75, -1.62, 25, SOFT), label(f"{f:.2f}", -.75, -1.2 + 3.4 * f + .16, 27, INK), label(f"{e:.2f}", .75, -1.2 + 3.4 * e + .16, 27, INK))
        src = VGroup(*[VGroup(tile(s, x, 2.75, INK, 30, .66), block(x + (1.05 if x < 0 else -1.05), 2.75, .3), label(nw, x + (1.95 if x < 0 else -1.95), 2.65, 24, VIOLET)) for s, x, nw in (("cup", -5.2, "fuller"), ("bottle", 5.2, "emptier"))])
        self.play(FadeIn(hold[1]), run_time=.45); self.until(T["d1"] - 1.1); self.play(FadeIn(hold[0]), run_time=.45)
        # the planted news flows down into both answers
        self.until(w("d1", "plant", d=-.3)); self.play(FadeIn(src), run_time=.4)
        def pour(n, t, extra=()):
            ds, mv = VGroup(), []
            for x, (f, e) in ((-3.3, CUP["out"][4]), (3.3, BOT["out"][4])):
                for g, bx, share in ((src[0], x - .75, f), (src[1], x + .75, e)):
                    for i in range(max(1, round(n * share))): b = Square(.17, stroke_width=0, fill_color=VIOLET, fill_opacity=.95).round_corners(.04); p = CubicBezier(g[1].get_center(), g[1].get_center() + DOWN * 1.0, A(bx, 2.4), A(bx, -1.2 + 3.4 * share)); b.move_to(p.get_start()); ds.add(b); mv.append(Succession(Wait(.11 * i + .01), MoveAlongPath(b, p, run_time=.9, rate_func=smooth), FadeOut(b, run_time=.12)))
            self.play(AnimationGroup(*mv), *extra, run_time=t); self.remove(ds, *ds)
        bars, nums = [q for h in hold for q in h[1]], VGroup(*[h[k] for h in hold for k in (4, 5)]); self.play(*[q.animate.stretch(.02, 1, about_edge=DOWN) for q in bars], FadeOut(nums), run_time=.4); pour(9, 2.3, [q.animate(rate_func=lambda t: ease(.3, 1, t)).stretch(50, 1, about_edge=DOWN) for q in bars]); self.play(FadeIn(nums), run_time=.3); self.until(w("d2", "never", d=-.2)); same = label("never changed", 0, 2.65, 28, SOFT); self.play(FadeIn(same), pop(src[0][1], 1.6), pop(src[1][1], 1.6), run_time=.6); pour(6, 1.6)
        self.until(w("d3", "one", d=-.45)); u = ValueTracker(0); one = redraw(turn); self.play(FadeOut(hold), FadeOut(src), FadeOut(same), FadeIn(one), run_time=.4); self.play(u.animate(rate_func=smooth).set_value(1), run_time=1.0); self.until(w("d3", "came", d=-.3)); self.play(u.animate(rate_func=smooth).set_value(0), run_time=1.0); self.play(u.animate(rate_func=smooth).set_value(1), run_time=1.0); one.update().clear_updaters()
        self.until(END - .45); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
