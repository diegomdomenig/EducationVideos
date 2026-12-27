"""1.3, scene 3: one lamp per word, its weights as a row, the row as an arrow, and a second arrow for every answer. All numbers are invented."""
from kit import *

T = dict(a1=0.5, a2=3.8, a3=7.6, a4=12.2, b1=14.7, c1=20.9, c2=24.4, c3=31.6, d1=35.5, d2=44.1, d3=51.4)
END = 55.3
MUSIC = [(0, .4), (8, .6), (15, .3), (24, .5), (36, .4), (43, .7), (52, .5)]
ROWS = "the cat ferret chased mouse Tuesday green happy of".split(); LAMPS = "the cat not ferret chased mouse Tuesday green happy".split(); rng = np.random.default_rng(8)
V = {w: rng.normal(0, .8, 40).clip(-1.5, 1.7) for w in ROWS}
V["ferret"][:3] = 1.6, .9, .7; V["cat"][:10] = V["ferret"][:10] + rng.normal(0, .15, 10); V["ferret"] = V["ferret"].round(1)


class Row(TimedScene):
    def construct(self):
        col = lambda w: GOLD if w == "ferret" else INK; txt = lambda v: f"{v:.1f}".replace("-", "−"); ill = tag("illustration: invented numbers"); sky = Sky(self, level=0, dust=1.0, zoom=1.2, sway=.12); sky.show[:] = 0; self.add(sky)
        # ---- a lamp for "not", then one for every word
        nx = [-4.2 + 2.1 * k for k in range(5)]; lx = [-5.6 + 1.4 * k for k in range(9)]; ny, ly = .95, -2.3; f = LAMPS.index("ferret"); dark = lambda x, y, r=.25: Circle(r, stroke_color="#9AA3B8", stroke_width=2.4, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0])
        big = VGroup(dark(0, .5, 1.05), glow_dot([0, .5, 0], .85), label("not", 0, -1.75, 72)); self.play(FadeIn(big, scale=.9), sky.to("level", .8), run_time=.45); self.until(T["a1"] + 1.9); self.play(pop(big, 1.12), run_time=.8)
        nodes = VGroup(*[node(x, ny, .5, True) for x in nx]); lamps = VGroup(*[dark(x, ly) for x in lx]); lt = VGroup(*[label(w, lx[k], -3.1, 24.5, col(w)) for k, w in enumerate(LAMPS)]); wires = VGroup(*[Line([a, ly + .17, 0], [b, ny - .5, 0], stroke_width=1.6, color=SOFT, stroke_opacity=.4) for a in lx for b in nx])
        hot = VGroup(*[Line([lx[f], ly + .17, 0], [b, ny - .5, 0], stroke_width=8, color=GOLD) for b in nx]); on = glow_dot([lx[f], ly, 0], .26, GOLD); small = VGroup(dark(lx[2], ly), glow_dot([lx[2], ly, 0], .21), lt[2].copy())
        self.until(T["a2"] + .1); self.play(ReplacementTransform(big, small), run_time=.6); self.play(LaggedStart(*[AnimationGroup(FadeIn(lamps[k], scale=.4), FadeIn(lt[k])) for k in (1, 3, 0, 4, 5, 6, 7, 8)], lag_ratio=.12), FadeIn(ill), run_time=1.0); self.add(lamps, lt); self.remove(small[2])
        self.until(T["a2"] + 2.2); self.play(FadeOut(small[1]), FadeIn(on, scale=.3), Create(wires, lag_ratio=.004), FadeIn(nodes), run_time=.9); self.remove(small, *small)
        self.until(T["a3"] + .2); pills = VGroup()
        for j in range(5): pills.add(VGroup(RoundedRectangle(width=1.12, height=.6, corner_radius=.28, stroke_color=GOLD, stroke_width=2, fill_color=BG, fill_opacity=1), words(txt(V["ferret"][j]), 32, INK, "SEMIBOLD")).move_to(hot[j].point_from_proportion(.62)))
        self.play(LaggedStart(*[Create(h) for h in hot], lag_ratio=.08), wires.animate.set_stroke(opacity=.12), run_time=.8); self.play(LaggedStart(*[FadeIn(p, scale=.6) for p in pills], lag_ratio=.15), run_time=.9)
        F = VGroup(tile("ferret", -5.35, 3.0, GOLD, 30, .74), cells(V["ferret"][:9], -3.55, 3.0, .86, .74, 25, .08, INK, GOLD), words("…", 34, DIM).move_to([4.95, 2.95, 0]))
        self.until(T["a3"] + 2.9); self.play(FadeIn(F[0]), LaggedStart(*[ReplacementTransform(pills[j], F[1][j]) for j in range(5)], lag_ratio=.18), run_time=1.3); self.play(LaggedStart(*[FadeIn(c, shift=LEFT * .2) for c in F[1][5:]], lag_ratio=.15), FadeIn(F[2]), run_time=.5)
        self.until(T["a4"] + .9); self.play(pop(F, 1.05), run_time=.8)

        # ---- all the rows together: the table
        ys = [1.75 - .55 * k for k in range(9)]; names = VGroup(*[typed([w], -5.9, ys[k] - .11, 32, 0, col(w))[0] for k, w in enumerate(ROWS)]); tab = VGroup(*[cells(V[w][:16], -3.75, ys[k]) for k, w in enumerate(ROWS)]); dots = VGroup(*[words("…", 26, DIM).move_to([5.6, y - .05, 0]) for y in ys])
        self.until(T["b1"] - .3); self.play(*[FadeOut(o) for o in (nodes, lamps, lt, wires, hot, on)], run_time=.4); self.play(LaggedStart(*[AnimationGroup(FadeIn(n), FadeIn(r, shift=RIGHT * .3), FadeIn(d)) for n, r, d in zip(names, tab, dots)], lag_ratio=.1), run_time=1.3)
        k = 2; box = SurroundingRectangle(VGroup(names[k], tab[k]), color=GOLD, stroke_width=3, buff=.07, corner_radius=.08); self.until(T["b1"] + 2.5); self.play(*[VGroup(names[j], tab[j], dots[j]).animate.set_opacity(.42) for j in range(9) if j != k], Create(box), run_time=.7); self.play(ShowPassingFlash(Line([-3.9, ys[k], 0], [5.4, ys[k], 0], stroke_width=16, color=GOLD, stroke_opacity=.6), time_width=.4), run_time=.8)
        self.until(T["b1"] + 4.7); em = label("embedding", 0, -3.45, 38, GOLD); self.play(FadeIn(em), pop(F, 1.05), run_time=.7)

        # ---- a row of numbers is a place
        self.until(T["c1"] - .1); self.play(*[FadeOut(o) for o in (names, tab, dots, box, em)], run_time=.45); O = np.array([-3.3, -2.75, 0]); u = 2.35
        plane = VGroup(*[Line(O + [k * u, 0, 0], O + [k * u, 4.9, 0], stroke_width=2, color=FAINT) for k in range(1, 4)], *[Line(O + [0, k * u, 0], O + [8.4, k * u, 0], stroke_width=2, color=FAINT) for k in (1, 2)], Line(O, O + [8.4, 0, 0], stroke_width=5, color=SOFT), Line(O, O + [0, 4.9, 0], stroke_width=5, color=SOFT), label("across", O[0] + 7.6, O[1] + .22, 34, SOFT), label("up", O[0] + .55, O[1] + 4.55, 34, SOFT))
        q = O + np.array([1.6, .9, 0]) * u; self.play(FadeIn(plane), VGroup(*F[1][2:], F[2]).animate.set_opacity(.25), run_time=.6)
        dx, dy = DashedLine(O + [1.6 * u, 0, 0], q, stroke_width=4, color=SOFT), DashedLine(O + [0, .9 * u, 0], q, stroke_width=4, color=SOFT); star = glow_dot(q, .2, GOLD); nx1, ny1 = F[1][0][1].copy(), F[1][1][1].copy()
        self.until(T["c2"] + .2); self.play(nx1.animate.scale(1.7).move_to(O + [1.6 * u, -.42, 0]), ny1.animate.scale(1.7).move_to(O + [-.65, .9 * u, 0]), run_time=.7); self.play(Create(dx), Create(dy), run_time=.4); fl = label("ferret", q[0] + .5, q[1] + .4, 46, GOLD); self.play(FadeIn(star, scale=.3), FadeIn(fl), run_time=.35)
        self.until(T["c2"] + 4.4); ar = arr(O, q, GOLD, 13, .45); self.play(GrowArrow(ar), run_time=.6); self.bring_to_front(star)
        # hundreds: a barcode
        rs = np.random.default_rng(3).normal(0, .8, 220); code = VGroup(*[Rectangle(width=.045, height=2.6, stroke_width=0, fill_color=interpolate_color(ManimColor("#1D2230"), ManimColor(GOLD), float(np.clip(.1 + .42 * (v + 1.2), .05, .95))), fill_opacity=1).move_to([-6.4 + .0585 * k, .5, 0]) for k, v in enumerate(rs)])
        self.until(T["c3"] - .1); self.play(*[FadeOut(o) for o in (plane, dx, dy, star, fl, ar, nx1, ny1, F)], run_time=.35); self.play(LaggedStart(*[FadeIn(c) for c in code], lag_ratio=.01), run_time=1.2); cl = label("one word, hundreds of numbers", 0, -1.75, 46, SOFT); self.play(FadeIn(cl), run_time=.3)

        # ---- from the last few words to one guess
        self.until(T["d1"] - .2); self.play(FadeOut(cl), code.animate.set_opacity(0).scale(.3).move_to([-2, -2.9, 0]), run_time=.45); self.remove(code, F); ctx = ["the", "ferret", "chased", "the"]; gx = [-4.8 + 3.2 * k for k in range(4)]
        B = VGroup(*[cells(V[w][:8], gx[k] - 1.25, -2.0, .30, .72, 0, .06, col(w)) for k, w in enumerate(ctx)]); Bt = VGroup(*[tile(w, gx[k], -2.98, col(w), 36, .84) for k, w in enumerate(ctx)])
        self.play(LaggedStart(*[AnimationGroup(FadeIn(t), FadeIn(b, shift=UP * .4)) for t, b in zip(Bt, B)], lag_ratio=.25), run_time=1.2)
        hx = [-4.2 + 1.4 * k for k in range(7)]; H = VGroup(*[node(x, .05, .52, True) for x in hx]); W1 = VGroup(*[Line([g - .85 + .57 * j, -1.62, 0], [x, -.47, 0], stroke_width=1.6, color=SOFT, stroke_opacity=.45) for g in gx for j in range(4) for x in hx]); O2 = np.array([0, 1.75, 0]); W2 = VGroup(*[Line([x, .57, 0], O2, stroke_width=3, color=SOFT, stroke_opacity=.7) for x in hx])
        self.play(Create(W1, lag_ratio=.002), FadeIn(H), Create(W2, lag_ratio=.02), run_time=1.0)
        self.play(ShowPassingFlash(W1.copy().set_stroke(INK, 3, .8), time_width=.5), run_time=.7); self.play(ShowPassingFlash(W2.copy().set_stroke(INK, 6, 1), time_width=.6), run_time=.5)
        self.until(T["d1"] + 6.0); G = arr(O2, O2 + np.array([1.9, .95, 0]), "#FFFFFF", 13, .42); od = Dot(O2, .07, color=INK); self.play(FadeIn(od), GrowArrow(G), run_time=.7)
        self.until(T["d1"] + 7.3); gl = label("the guess", 3.3, 2.75, 46, INK); self.play(FadeIn(gl), run_time=.4)

        # ---- a second arrow for every word
        self.until(T["d2"] - .1); net = VGroup(B, Bt, H, W1, W2); self.play(FadeOut(net, shift=DOWN * .6), FadeOut(gl), VGroup(od, G).animate.shift(np.array([3.0, -1.4, 0])).set_opacity(.45), run_time=.7); C = O2 + np.array([3.0, -1.4, 0])
        fan = {"mouse": (62, 2.75), "ball": (-28, 2.6), "rabbit": (97, 2.45), "chased": (142, 2.8), "of": (188, 2.2), "green": (228, 2.6), "parliament": (278, 2.45)}; A = VGroup()
        for w, (d, r) in fan.items(): v = np.array([np.cos(d * DEGREES), np.sin(d * DEGREES), 0]); A.add(VGroup(arr(C, C + v * r, SOFT, 9, .34), label(w, *(C + v * (r + .42) + np.array([v[0] * .4, -.12, 0]))[:2], 33, SOFT)))
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a[0]), FadeIn(a[1])) for a in A], lag_ratio=.12), run_time=1.5)
        self.until(T["d2"] + 2.8); an = label("answer arrows", 3.0, -3.55, 38, INK); self.play(FadeIn(an), pop(A, 1.06), run_time=.7)
        rows = VGroup(*[VGroup(typed([w], -6.3, 1.75 - .78 * k - .11, 31, 0, col(w))[0], cells(V[w][:6], -4.3, 1.75 - .78 * k, .52, .60, 0, .08)) for k, w in enumerate(ROWS[:5])]); full = rows.copy(); rows.set_opacity(.45); self.play(FadeIn(rows), run_time=.5); rl = label("rows, to read with", -4.3, -2.75, 36, INK); self.until(T["d2"] + 4.9); self.play(Transform(rows, full), FadeIn(rl), run_time=.8)
        # the guess turns until it points along the right answer
        self.until(T["d3"] - .1); mv = fan["mouse"][0] * DEGREES - np.arctan2(.95, 1.9); self.play(FadeOut(rows), FadeOut(rl), G.animate.set_opacity(1), od.animate.set_opacity(1), *[a.animate.set_opacity(.3) for a in A[1:]], run_time=.5); C = C + LEFT * 3; self.play(VGroup(A, G, od, an).animate.shift(LEFT * 3), run_time=.7); self.play(Rotate(G, mv - .09, about_point=C), run_time=1.0); g2 = label("the guess", C[0] + 2.6, C[1] + 1.35, 44, INK); self.play(FadeIn(g2), pop(A[0], 1.08), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
