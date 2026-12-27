"""2.4, scene 1: ten random keys, one random query. The lists grow and one key takes everything."""
from kit import *

T = dict(a1=0.4, a2=3.8, a3=9.0, b1=16.4, b2=20.3, b3=23.4, b4=27.1, c1=31.1, c2=34.7, c3=41.3, d1=44.9, d2=48.2, d3=53.9, e1=58.9)
END = 68.7
MUSIC = [(0, .3), (18, .3), (22, .7), (38, .3), (52, .4), (60, .6), (70, .4)]


class TenKeys(TimedScene):
    def construct(self):
        w = cues("s01_ten", T); S = Ten(4.); src = tag("random numbers"); d = S.d
        digits = VGroup(*[words(signed(LISTS[k][j]), 17, INK if LISTS[k][j] < .9 else PENCIL, "SEMIBOLD").move_to([x + 2.4 / 4 * (j + .5), y, 0]) for k, (x, y) in enumerate([(Lists.Q0, 0.)] + [(Lists.K0, y) for y in S.ys]) for j in range(4)])
        bars, beams = S._bars(), S._beams(); qn = label("query", -5.5, -.62, 25, ORANGE); kn = label("keys", -.65, 3.32, 25, TEALTEXT); sh = label("attention", 3.0, 3.32, 25, DIM)
        self.add(S.lists, S.names, digits, src); self.until(w("a2", "query", d=-.2)); self.play(FadeIn(qn), run_time=.3); self.until(w("a2", "keys", d=-.2)); self.play(FadeIn(kn), run_time=.3); self.until(w("a2", "softmax", d=-.1))
        self.play(LaggedStart(*[FadeIn(b) for b in beams], lag_ratio=.08), run_time=.7); self.play(FadeIn(sh), LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars[::2]], lag_ratio=.05), LaggedStart(*[FadeIn(b) for b in bars[1::2]], lag_ratio=.05), run_time=.9)
        self.remove(*beams.get_family(), *bars.get_family()); self.add(S.beams, S.bars)
        self.until(w("a3", "random", d=-.2)); self.play(digits.animate(rate_func=there_and_back).set_color(GOLD), run_time=1.0); self.until(w("b1", "four", d=-.3)); self.play(FadeIn(S.count), run_time=.4)
        rim = lambda k: RoundedRectangle(width=9.12, height=.54, corner_radius=.1, stroke_color=GOLD, stroke_width=2.5).move_to([2.265, S.ys[k], 0]); box = rim(3); self.until(w("b1", "fourth", d=-.1)); self.play(FadeIn(box), run_time=.3); self.until(T["b2"] + .6); self.play(FadeOut(box), run_time=.4)
        self.until(w("b3", "longer", d=-.3)); self.play(FadeOut(digits), run_time=.4); self.until(w("b4", "happen", d=-.1)); qm = label("?", 6.35, S.ys[3] - .16, 46, GOLD); self.play(FadeIn(qm, scale=1.3), run_time=.35)
        # ---- the lists grow
        self.until(T["c1"] - 1.0); self.play(FadeOut(qm), run_time=.25); t1 = self.real(T["c2"] + .2)
        self.play(UpdateFromAlphaFunc(d, lambda m, t: m.set_value(4 * 16 ** (t ** .85))), run_time=t1 - self.renderer.time, rate_func=linear); d.set_value(64)
        self.until(w("c2", "attention", d=.2)); self.play(UpdateFromAlphaFunc(d, lambda m, t: m.set_value(64 * 8 ** t)), run_time=max(1.2, self.real(w("c2", "practically")) - self.renderer.time), rate_func=smooth); d.set_value(512)
        box = rim(6); self.until(w("c3", "seventh", d=-.1)); self.play(FadeIn(box), run_time=.3); was = label("at the start: 5%", 4.6, S.ys[7] - .09, 25, GOLD); self.until(w("c3", "had", d=.1)); self.play(FadeIn(was), run_time=.3)
        # ---- three hundred draws
        self.until(T["d1"] - .4); everything_out(self, src, t=.4); x = lambda n: -5.3 + 10.9 * np.log2(n / 4) / 10; y = lambda p: -2.55 + 5.4 * p; L = R_["runs"]["lengths"]; runs = R_["runs"]["favourite"]
        ax = VGroup(Line(A(-5.3, y(0)), A(5.7, y(0)), stroke_width=2.5, color=DIM), Line(A(-5.3, y(0)), A(-5.3, y(1.0)), stroke_width=2.5, color=DIM), *[label(f"{v}%", -5.78, y(v / 100) - .08, 22, DIM) for v in (0, 50, 100)], *[label(f"{n:,}", x(n), y(0) - .42, 22, DIM) for n in (4, 16, 64, 256, 1024, 4096)], label("numbers in each list", .2, y(0) - .88, 25, SOFT)); hd = typed(["share of the favourite"], -5.3, y(1) + .30, 25, 0, SOFT)[0]
        self.play(FadeIn(ax), FadeIn(hd), run_time=.4); ns = np.unique(np.round(np.geomspace(4, 512, 90))).astype(int); first = polyline([(x(n), y(shares(n).max())) for n in ns], TEALTEXT, 3); self.play(Create(first), run_time=1.1)
        bundle = VGroup(*[VGroup(*[polyline([(x(n), y(v)) for n, v in zip(L, r)], TEAL, 1.2).set_stroke(opacity=.15) for r in runs[k::6]]) for k in range(6)]); self.until(w("d1", "freak", d=-.3)); self.play(LaggedStart(*[Create(b) for b in bundle], lag_ratio=.12), first.animate.set_stroke(opacity=.3), run_time=1.6)
        av = R_["averages"]; dims = [4, 16, 64, 256, 512, 1024, 4096]; mean = through([x(n) for n in dims], [y(av[str(n)]["favourite"]) for n in dims], GOLD, 6); self.play(Create(mean), run_time=.9)
        def lab(n, s, dx, dy): p = A(x(n), y(av[str(n)]["favourite"])); return VGroup(glow_dot(p, .09, GOLD), *[label(s, p[0] + dx, p[1] + dy, 34, GOLD).set_stroke(BG, q, 1 if q else 0) for q in (10, 0)])
        a, b = lab(4, "49%", .62, -.62), lab(512, "95%", 0, -.72); self.until(w("d2", "half", d=-.2)); self.play(FadeIn(a), run_time=.3); self.until(w("d2", "with", 2, d=-1.0)); self.play(FadeIn(b), run_time=.3)
        self.until(T["d3"] + .2); self.play(*[m.animate.set_opacity(.25) for m in (ax, hd)], bundle.animate.set_stroke(opacity=.07), FadeOut(a), FadeOut(b), first.animate.set_stroke(opacity=.1), mean.animate.set_stroke(opacity=.3), run_time=.6); q = label("sure of what?", 0, -.1, 62); self.until(w("d3", "sure", d=-.1)); self.play(FadeIn(q, scale=.95), run_time=.4)
        # ---- title
        self.until(T["e1"] - .4); everything_out(self, t=.4); t = ValueTracker(23.); k, hand = dial(0, 1.45, 1.3, t, size=24); ti = words("Turning Down the Volume", 66, INK, "SEMIBOLD").move_to([0, -1.3, 0]); su = words("Scaling and many heads", 28, GOLD).move_to([0, -2.2, 0]); self.play(FadeIn(k, scale=.9), FadeIn(hand), FadeIn(ti, shift=UP * .15), run_time=.6); self.play(FadeIn(su), t.animate.set_value(6), run_time=1.6)
        self.until(T["e1"] + 2.5); everything_out(self, t=.3); f = formula(88).move_to([0, .1, 0]); ring = DashedVMobject(Circle(.95, stroke_color=GOLD, stroke_width=3), 18).move_to(f[5]); self.play(FadeIn(f[:4]), FadeIn(f[6:]), Create(ring), run_time=.5)
        self.until(w("e1", "runs", d=-1.0)); self.play(FadeOut(f[:4]), FadeOut(f[6:]), FadeOut(ring), run_time=.3); mini = [Heat(HEADS[4][k], .158, -5.6 + 2.24 * (k % 6), 1.35 - 2.4 * (k // 6)) for k in range(12)]; g = tag("GPT-2 small, block 5"); self.play(LaggedStart(*[FadeIn(m, scale=.8) for m in mini], lag_ratio=.08), FadeIn(g), run_time=1.3)
        self.until(END - .5); everything_out(self, t=.5); print("animations:", self.renderer.num_plays)
