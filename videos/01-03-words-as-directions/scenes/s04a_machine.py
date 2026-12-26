"""1.3, scene 4a: the table of embeddings, the guess, and a second arrow for every word. All numbers in the table are invented."""
from kit import *

T = dict(a1=0.4, a2=2.0, a3=5.4, a4=8.1, a5=10.3, a6=12.5, a7=14.0, b1=15.7, b2=19.9, c1=23.3, c2=26.0, c3=30.5, c4=32.9, c5=35.1, d1=38.2, d2=42.7, d3=44.5, e1=46.4, e2=49.4, e3=52.6, e4=54.8, e5=57.1)
END = 59.9
MUSIC = [(0, .4), (8, .3), (12, .6), (17, .3), (26, .5), (38, .3), (43, .7), (48, .4), (59, .3)]
ROWS = "the cat ferret chased mouse Tuesday green happy of".split(); rng = np.random.default_rng(8)
V = {w: rng.normal(0, .8, 40).clip(-1.5, 1.7) for w in ROWS}
V["ferret"][:3] = 1.6, .9, .7; V["cat"][:10] = V["ferret"][:10] + rng.normal(0, .15, 10); V["ferret"] = V["ferret"].round(1)


class Machine(TimedScene):
    def construct(self):
        # ---- one row of numbers for every word
        ys = [3.15 - .53 * k for k in range(9)]; col = lambda w: GOLD if w == "ferret" else INK
        names = VGroup(*[typed([w], -5.9, ys[k] - .09, 24, 0, col(w))[0] for k, w in enumerate(ROWS)]); tab = VGroup(*[cells(V[w][:16], -3.75, ys[k]) for k, w in enumerate(ROWS)])
        dots = VGroup(*[words("…", 26, DIM).move_to([5.6, y - .05, 0]) for y in ys]); ill = tag("illustration: invented numbers")
        self.play(LaggedStart(*[AnimationGroup(FadeIn(n), FadeIn(r, shift=RIGHT * .3), FadeIn(d)) for n, r, d in zip(names, tab, dots)], lag_ratio=.12), FadeIn(ill), run_time=2.2)
        def lift(w, y=-2.35):
            c = cells(V[w][:9], -3.55, y, .86, .74, 25, .08, INK, col(w)); return VGroup(tile(w, -5.35, y, col(w), 30, .74), c, words("…", 34, DIM).move_to([4.95, y - .05, 0]))
        self.until(T["a3"]); L = lift("cat"); k = 1; box = SurroundingRectangle(VGroup(names[k], tab[k]), color=INK, stroke_width=2.5, buff=.07, corner_radius=.08)
        self.play(*[VGroup(names[j], tab[j], dots[j]).animate.set_opacity(.28) for j in range(9) if j != k], Create(box), run_time=.7)
        self.play(TransformFromCopy(VGroup(*tab[k][:9]), VGroup(*[c[0] for c in L[1]])), FadeIn(L[0]), FadeIn(L[2]), run_time=.8); self.add(L); self.play(FadeIn(VGroup(*[c[1] for c in L[1]])), run_time=.25)
        self.until(T["a4"] + .5); em = label("embedding", 0, -3.30, 30, INK); self.play(FadeIn(em, shift=UP * .1), run_time=.4)
        self.until(T["a5"]); F = lift("ferret"); k2 = 2; box2 = SurroundingRectangle(VGroup(names[k2], tab[k2]), color=GOLD, stroke_width=2.5, buff=.07, corner_radius=.08)
        full = [VGroup(names[j], tab[j], dots[j]) for j in range(9)]
        self.play(full[1].animate.set_opacity(.28), full[2].animate.set_opacity(1), ReplacementTransform(box, box2), FadeOut(L), FadeIn(F[0]), run_time=.6)
        self.until(T["a6"]); self.play(FadeIn(F[1][0], scale=1.3), run_time=.4)
        self.until(T["a7"]); self.play(LaggedStart(*[FadeIn(c, shift=LEFT * .2) for c in F[1][1:]], lag_ratio=.12), FadeIn(F[2]), run_time=.9)

        # ---- it is the first layer, with one input switched on
        self.until(T["b1"]); self.play(*[FadeOut(o) for o in (*full, box2, em)], F.animate.shift(UP * 5.35), run_time=.8)
        nx = [-3.12 + .94 * k for k in range(5)]; nx = [-4.2 + 2.1 * k for k in range(5)]; lx = [-5.6 + 1.4 * k for k in range(9)]; ny, ly = 1.15, -2.55
        nodes = VGroup(*[node(x, ny, .38) for x in nx]); lamps = VGroup(*[Circle(.15, stroke_color="#9AA3B8", stroke_width=2, fill_color="#1B1F2B", fill_opacity=1).move_to([x, ly, 0]) for x in lx])
        lt = VGroup(*[label(w, lx[k], -3.17, 21, col(w)) for k, w in enumerate(ROWS)]); wires = VGroup(*[Line([a, ly + .15, 0], [b, ny - .38, 0], stroke_width=1.1, color=DIM, stroke_opacity=.35) for a in lx for b in nx])
        hot = VGroup(*[Line([lx[2], ly + .15, 0], [b, ny - .38, 0], stroke_width=4, color=GOLD) for b in nx]); on = glow_dot([lx[2], ly, 0], .15, GOLD)
        self.play(FadeIn(lamps), FadeIn(lt), Create(wires, lag_ratio=.005), FadeIn(nodes), run_time=1.2)
        self.until(T["b1"] + 2.5); self.play(FadeIn(on, scale=.3), run_time=.3); self.play(LaggedStart(*[Create(h) for h in hot], lag_ratio=.05), run_time=.7)
        self.until(T["b2"]); pills = VGroup()
        for j in range(5):
            p = hot[j].point_from_proportion(.60); pills.add(VGroup(RoundedRectangle(width=.80, height=.42, corner_radius=.2, stroke_color=GOLD, stroke_width=1.8, fill_color=BG, fill_opacity=1), words(f"{V['ferret'][j]:.1f}".replace("-", "−"), 22, INK, "SEMIBOLD")).move_to(p))
        self.play(LaggedStart(*[ReplacementTransform(F[1][j].copy(), pills[j]) for j in range(5)], lag_ratio=.15), run_time=1.5)
        out = VGroup(*[words(f"{V['ferret'][j]:.1f}".replace("-", "−"), 22, INK, "SEMIBOLD").move_to(nodes[j]) for j in range(5)]); self.play(FadeIn(out), run_time=.4)

        # ---- a row of numbers is a place
        self.until(T["c1"] - .1); self.play(*[FadeOut(o) for o in (nodes, lamps, lt, wires, hot, on, pills, out)], run_time=.5); O = np.array([-1.5, -2.6, 0]); u = 1.75
        plane = VGroup(*[Line(O + [k * u, 0, 0], O + [k * u, 4.4, 0], stroke_width=1, color=FAINT) for k in range(1, 4)], *[Line(O + [0, k * u, 0], O + [6.0, k * u, 0], stroke_width=1, color=FAINT) for k in (1, 2)], Line(O, O + [6.0, 0, 0], stroke_width=2.5, color=DIM), Line(O, O + [0, 4.4, 0], stroke_width=2.5, color=DIM))
        q = O + np.array([1.6, .9, 0]) * u; self.play(FadeIn(plane), VGroup(*F[1][2:], F[2]).animate.set_opacity(.25), run_time=.6)
        dx, dy = DashedLine(O + [1.6 * u, 0, 0], q, stroke_width=2, color=DIM), DashedLine(O + [0, .9 * u, 0], q, stroke_width=2, color=DIM); star = glow_dot(q, .11, GOLD); nx1, ny1 = F[1][0][1].copy(), F[1][1][1].copy()
        self.until(T["c2"]); self.play(nx1.animate.move_to(O + [1.6 * u, -.35, 0]), ny1.animate.move_to(O + [-.45, .9 * u, 0]), run_time=.7); self.play(Create(dx), Create(dy), run_time=.4); fl = label("ferret", q[0] + .2, q[1] + .32, 27, GOLD); self.play(FadeIn(star, scale=.3), FadeIn(fl), run_time=.35)
        self.until(T["c2"] + 2.3); ar = arr(O, q, GOLD, 6, .26); self.play(GrowArrow(ar), run_time=.6); self.bring_to_front(star)
        # three numbers: a point in a room, slowly turning
        self.until(T["c3"] - .1); az = ValueTracker(-.62); O3 = np.array([.3, -1.9, 0]); s3 = 1.65
        def P(x, y, z): a = az.get_value(); return O3 + s3 * np.array([x * np.cos(a) + y * np.sin(a), z * .94 - .34 * (-x * np.sin(a) + y * np.cos(a)) * -1 * 1, 0])
        edges = [((0, 0, 0), (2, 0, 0)), ((0, 0, 0), (0, 2, 0)), ((0, 0, 0), (0, 0, 2)), ((2, 0, 0), (2, 2, 0)), ((0, 2, 0), (2, 2, 0)), ((0, 0, 2), (2, 0, 2)), ((0, 0, 2), (0, 2, 2)), ((2, 0, 0), (2, 0, 2)), ((0, 2, 0), (0, 2, 2))]; v3 = (1.6, .9, .7)
        room = always_redraw(lambda: VGroup(*[Line(P(*a), P(*b), stroke_width=2.6 if k < 3 else 1.2, color=DIM) for k, (a, b) in enumerate(edges)], Line(P(1.6, .9, 0), P(*v3), stroke_width=2, color=DIM), Line(P(1.6, 0, 0), P(1.6, .9, 0), stroke_width=1.5, color=DIM), Line(P(0, .9, 0), P(1.6, .9, 0), stroke_width=1.5, color=DIM), arr(P(0, 0, 0), P(*v3), GOLD, 6, .24), glow_dot(P(*v3), .11, GOLD)))
        self.play(*[FadeOut(o) for o in (plane, dx, dy, star, fl, ar, nx1, ny1)], FadeIn(room), F[1][2].animate.set_opacity(1), run_time=.5); self.play(az.animate(rate_func=linear).set_value(-.25), run_time=1.6)
        # hundreds: a barcode
        rs = np.random.default_rng(3).normal(0, .8, 220); code = VGroup(*[Rectangle(width=.045, height=.95, stroke_width=0, fill_color=interpolate_color(ManimColor("#1D2230"), ManimColor(GOLD), float(np.clip(.1 + .42 * (v + 1.2), .05, .95))), fill_opacity=1).move_to([-6.4 + .0585 * k, -.1, 0]) for k, v in enumerate(rs)])
        self.until(T["c4"]); self.play(FadeOut(room), FadeOut(F), run_time=.35); self.play(LaggedStart(*[FadeIn(c) for c in code], lag_ratio=.01), run_time=1.2); cl = label("one word, hundreds of numbers", 0, -1.25, 27, DIM); self.play(FadeIn(cl), run_time=.3)

        # ---- from the last few words to one guess
        self.until(T["d1"]); self.play(FadeOut(cl), code.animate.set_opacity(0).scale(.3).move_to([-2, -2.9, 0]), run_time=.45); self.remove(code, F); ctx = ["the", "ferret", "chased", "the"]; gx = [-4.8 + 3.2 * k for k in range(4)]
        B = VGroup(*[cells(V[w][:8], gx[k] - 1.12, -2.25, .27, .5, 0, .05, col(w)) for k, w in enumerate(ctx)]); Bt = VGroup(*[tile(w, gx[k], -3.05, col(w), 27, .62) for k, w in enumerate(ctx)])
        self.play(LaggedStart(*[AnimationGroup(FadeIn(t), FadeIn(b, shift=UP * .4)) for t, b in zip(Bt, B)], lag_ratio=.25), run_time=1.2)
        hx = [-4.2 + 1.4 * k for k in range(7)]; H = VGroup(*[node(x, -.35, .36, True) for x in hx]); W1 = VGroup(*[Line([g - .85 + .57 * j, -2.0, 0], [x, -.71, 0], stroke_width=1, color=DIM, stroke_opacity=.38) for g in gx for j in range(4) for x in hx]); O2 = np.array([0, 1.35, 0]); W2 = VGroup(*[Line([x, .01, 0], O2, stroke_width=1.4, color=DIM, stroke_opacity=.6) for x in hx])
        self.play(Create(W1, lag_ratio=.002), FadeIn(H), Create(W2, lag_ratio=.02), run_time=1.0)
        self.play(ShowPassingFlash(W1.copy().set_stroke(INK, 2.2, .8), time_width=.5), run_time=.7); self.play(ShowPassingFlash(W2.copy().set_stroke(INK, 3, 1), time_width=.6), run_time=.5)
        self.until(T["d2"]); G = arr(O2, O2 + np.array([1.9, .95, 0]), INK, 8, .3); od = Dot(O2, .07, color=INK); self.play(FadeIn(od), GrowArrow(G), run_time=.7)
        self.until(T["d3"] + .4); gl = label("the guess", 2.9, 2.35, 30, INK); self.play(FadeIn(gl), run_time=.4)

        # ---- a second arrow for every word
        self.until(T["e1"]); net = VGroup(B, Bt, H, W1, W2); self.play(FadeOut(net, shift=DOWN * .6), VGroup(od, G, gl).animate.shift(np.array([2.9, -1.0, 0])).set_opacity(.35), run_time=.7); C = O2 + np.array([2.9, -1.0, 0])
        fan = {"mouse": (62, 2.2), "ball": (-28, 2.1), "rabbit": (95, 2.0), "chased": (142, 2.5), "of": (188, 1.7), "green": (228, 2.1), "parliament": (278, 2.0)}; A = VGroup()
        for w, (d, r) in fan.items(): v = np.array([np.cos(d * DEGREES), np.sin(d * DEGREES), 0]); A.add(VGroup(arr(C, C + v * r, SOFT, 4.5, .2), label(w, *(C + v * (r + .38) + np.array([v[0] * .35, -.09, 0]))[:2], 23, SOFT)))
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a[0]), FadeIn(a[1])) for a in A], lag_ratio=.12), run_time=1.5)
        self.until(T["e2"]); ch = A[3]; self.play(ch.animate.set_color("#FFFFFF"), *[a.animate.set_opacity(.3) for a in A if a is not ch], ch[0].animate.set_color("#FFFFFF").set_stroke(width=8), run_time=.5)
        rw = VGroup(label("chased", -4.4, .55, 34, INK), cells(V["chased"][:8], -5.9, -.05, .37, .5, 0, .06), glow_dot([-4.4, 1.5, 0], .12)); self.play(FadeIn(rw, shift=RIGHT * .3), run_time=.6)
        t1, t2 = label("when it's read", -4.4, -.95, 28, INK), label("when it's guessed", 2.9, -2.75, 28, INK)
        self.until(T["e3"] + .3); self.play(FadeIn(t1), pop(rw, 1.08), run_time=.7); self.until(T["e4"] + .3); self.play(FadeIn(t2), pop(ch[0], 1.08), run_time=.7)
        self.until(T["e5"] + .5); n1, n2 = label("row in the table", -4.4, -1.5, 25, DIM), label("answer arrow", 2.9, -3.3, 25, GOLD); self.play(FadeIn(n1), FadeIn(n2), run_time=.4)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
