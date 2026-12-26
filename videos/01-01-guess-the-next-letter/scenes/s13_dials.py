"""1.1, scene 13: the sentence one last time, and the box of dials. Heads into 1.2."""
from kit import *
from s09_file import machine

T = dict(a1=0.7, a2=5.7, b1=7.8, b2=13.7, b3=18.1, c1=23.2, c2=28.3, c3=35.9, d1=38.4, d2=45.5, d3=47.8)
END = 56.1
MUSIC = [(0, .4), (8, .3), (18, .2), (23, .5), (34, .8), (38, .4), (45, .2), (48, .2), (50, 1), (56, .8)]
FIVE, TEN = [LET["sentence"][k]["bits"] for k in ("5", "10")]; LI, DI = 7, 11; assert SENT[LI] == "L" and SENT[DI] == "D" and round(FIVE[LI], 1) == 14.3 and round(FIVE[DI], 1) == 6.2 and round(TEN[DI], 1) == 9.2


def dial(at, r, turn, color=INK, lit=0.0):
    a = PI / 2 - turn; c, s = np.cos(a), np.sin(a); return VGroup(Circle(r, stroke_color=interpolate_color(ManimColor(SLATE), ManimColor(GOLD), lit), stroke_width=2, fill_color=["#1C2130", "#343C52"], fill_opacity=1).set_sheen_direction(UP).move_to(at), Line([at[0] + .25 * r * c, at[1] + .25 * r * s, 0], [at[0] + .85 * r * c, at[1] + .85 * r * s, 0], color=interpolate_color(ManimColor(color), ManimColor(GOLD), lit), stroke_width=max(1.6, 14 * r)))


class Dials(TimedScene):
    def construct(self):
        # ---- your surprise above, the machine's below
        Y, h = 1.55, .235; row = tiles(SENT, Y, open=17); X = [t.at[0] for t in row]; hu = .235; up = [bricks(b, x, Y + .45, .5, h=hu) for b, x in zip(YOU, X)]; dn = [bricks(b, x, Y - .45, .5, up=-1, h=h) for b, x in zip(FIVE, X)]
        yl = words("you", 28, GOLD, "SEMIBOLD").move_to([-6.25, 3.25, 0], aligned_edge=LEFT); il = words("illustration", 18, DIM).move_to([-5.45, 3.22, 0], aligned_edge=LEFT); ml = words("the machine", 28, GOLD, "SEMIBOLD").move_to([-6.25, -1.6, 0], aligned_edge=LEFT); note = ours("ours: counts from The Moonstone, memory 5")
        self.play(FadeIn(row), run_time=.5); self.until(T["a1"] + 1.9); self.play(LaggedStart(*[drop(s, .3) for s in up if len(s)], lag_ratio=.1), FadeIn(yl), FadeIn(il), run_time=1.0); self.until(T["a1"] + 3.1); self.play(LaggedStart(*[LaggedStart(*[FadeIn(b, shift=DOWN * .2) for b in s], lag_ratio=.1) for s in dn if len(s)], lag_ratio=.08), FadeIn(ml), FadeIn(note), run_time=1.4)
        self.until(T["a2"] + .1); v1 = words("14.3 bits", 30, GOLD, "SEMIBOLD").move_to([X[LI] + .45, Y - .45 - 13.4 * h, 0], aligned_edge=LEFT); self.play(FadeIn(v1), Indicate(dn[LI], 1.03, "#FFF3C4"), run_time=.7)
        # ---- did
        self.until(T["b1"] + .4); did = RoundedRectangle(width=.74 * 3 + .08, height=.96, corner_radius=.13, stroke_color=GOLD, stroke_width=4).move_to([X[DI + 1], Y, 0]); dim = [m for i in range(17) if not DI <= i <= DI + 2 for m in (row[i], up[i], dn[i]) if len(m)]; [m.save_state() for m in row]; self.play(Create(did), *[m.animate.fade(.82) for m in dim], v1.animate.set_opacity(.18), run_time=.7)
        self.until(T["b1"] + 2.0); self.play(Indicate(VGroup(*up[DI:DI + 3]), 1.15, "#FFF3C4"), run_time=.8); v2 = words("6.2 bits", 30, GOLD, "SEMIBOLD").move_to([X[DI] - .4, Y - .45 - 5.6 * h, 0], aligned_edge=RIGHT); self.until(T["b1"] + 4.2); self.play(FadeIn(v2), Indicate(dn[DI], 1.08, "#FFF3C4"), run_time=.7)
        # ---- a longer memory
        self.until(T["b2"] + .15); fr = lambda k: RoundedRectangle(width=.74 * k + .06, height=1.1, corner_radius=.15, stroke_color=INK, stroke_width=3.5).move_to([(X[DI - k] + X[DI - 1]) / 2, Y, 0]); f = fr(5); self.play(FadeOut(did), Create(f), *[Restore(row[i]) for i in range(DI - 5, DI)], run_time=.5); self.play(Transform(f, fr(10)), *[Restore(row[i]) for i in range(DI - 10, DI - 5)], run_time=.8)
        n2 = ours("ours: counts from The Moonstone, memory 5 → 10"); more = VGroup(*bricks(TEN[DI], X[DI], Y - .45, .5, up=-1, h=h)[len(dn[DI]) - 1:]); v3 = words("9.2 bits", 30, GOLD, "SEMIBOLD").move_to([X[DI] - .4, Y - .45 - 8.7 * h, 0], aligned_edge=RIGHT); self.until(T["b2"] + 2.3); self.play(FadeOut(note), FadeIn(n2), LaggedStart(*[FadeIn(b, shift=DOWN * .2) for b in more], lag_ratio=.4), gone(v2), come(v3), run_time=1.1)
        # ---- once in the whole book
        self.until(T["b3"] - .1); rng = np.random.default_rng(2); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.35); pts = VMobject(stroke_width=0, fill_color="#59627A", fill_opacity=.75); hit = (31, 14)
        for r_ in range(34):
            x_ = -6.5
            while x_ < 6.3:
                w = float(rng.choice([.07, .1, .13, .16, .2, .25])); pts.append_points(Rectangle(width=w, height=.05).move_to([x_ + w / 2, 3.1 - r_ * .185, 0]).points); x_ += w + .06
        ctx = SQZ["butler_in_the_novel"]; b_ = words("BUTLER", 40, GOLD, "BOLD"); spot = [1.9, 3.1 - 14 * .185, 0]; gl = halo(.5, .1, spot, GOLD, .6, .12, 12, .05); pin = Rectangle(width=.25, height=.07, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(spot); n3 = ours("illustration (the count is ours)"); self.play(FadeIn(pts), FadeIn(n3), run_time=.7)
        self.until(T["b3"] + 1.9); box = RoundedRectangle(width=3.0, height=1.0, corner_radius=.14, stroke_color=GOLD, stroke_width=3, fill_color=BG, fill_opacity=.96).move_to([1.9, -.55, 0]); b_.move_to(box); self.play(pts.animate.set_opacity(.25), FadeIn(gl), FadeIn(pin), run_time=.5); self.play(FadeIn(box, shift=DOWN * .2), FadeIn(b_, shift=DOWN * .2), run_time=.4)

        # ---- a machine for sentences nobody has seen
        self.until(T["c1"] - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); row = tiles(SENT, 3.05, .5, .56, 17); C = [0, .45, 0]; W, Hb = 6.6, 2.9; box = RoundedRectangle(width=W, height=Hb, corner_radius=.2, stroke_color=INK, stroke_width=3, fill_color=NIGHT, fill_opacity=1).move_to(C); q = words("?", 90, INK, "SEMIBOLD").move_to(C); ar1 = Arrow([0, 2.65, 0], [0, 1.95, 0], buff=0, color=INK, stroke_width=4, tip_length=.18); ar2 = Arrow([0, -1.05, 0], [0, -1.6, 0], buff=0, color=INK, stroke_width=4, tip_length=.18); ill = illustration()
        self.play(FadeIn(row), run_time=.5); self.play(GrowArrow(ar1), FadeIn(box), FadeIn(q), run_time=.7)
        # the box fills with dials
        NX, NY, r = 16, 7, .165; P = [[C[0] + (i - (NX - 1) / 2) * .39, C[1] + (j - (NY - 1) / 2) * .385, 0] for j in range(NY) for i in range(NX)]; a0 = rng.uniform(-2.3, 2.3, len(P)); amp = rng.normal(0, .5, len(P)); t0 = ValueTracker(0); lit = ValueTracker(0); some = rng.permutation(len(P))[:26]; sset = set(int(i) for i in some)
        self.until(T["c2"] + 1.91); D0 = VGroup(*[dial(p, r, a) for p, a in zip(P, a0)]); self.play(gone(q, .25), LaggedStart(*[FadeIn(d, scale=.5) for d in D0], lag_ratio=.01), FadeIn(ill), run_time=1.3); live = refresh(lambda: [dial(p, r, a + b * np.sin(t0.get_value() + k), lit=lit.get_value() if k in sset else 0) for k, (p, a, b) in enumerate(zip(P, a0, amp))]); self.remove(*D0, D0); self.add(live)
        B = Beads(-2.95, size=22); rnd = hundred({c: float(v) for c, v in zip(AZ, rng.uniform(.4, 1.6, 27))}); B.put(rnd); self.play(t0.animate(rate_func=linear).set_value(1.2), GrowArrow(ar2), FadeIn(B.axis), FadeIn(B.line), run_time=.8); self.play(LaggedStart(*[FadeIn(d, target_position=[0, -1.4, 0]) for d in B.dots], lag_ratio=.005), t0.animate(rate_func=linear).set_value(2.6), run_time=1.1)
        self.until(T["c3"] + .2); nn = words("neural network", 40, GOLD, "SEMIBOLD").move_to([5.1, .75, 0]); nn = VGroup(words("neural", 38, GOLD, "SEMIBOLD"), words("network", 38, GOLD, "SEMIBOLD")).arrange(DOWN, buff=.12, aligned_edge=LEFT).move_to([4.75, .45, 0]); self.play(FadeIn(nn, shift=RIGHT * .15), run_time=.5)

        # ---- its first letter
        self.until(T["d1"] - .4); r2 = tiles("THE BUTL", 3.05, .5, .56, 7, -7 * .28); lp = halo(.48, .55, r2[7].at, GOLD, .32, .11, 10, .1); self.play(FadeOut(row), FadeIn(lp), FadeIn(r2), run_time=.4); new = hundred({c: float(v) for c, v in zip(AZ, rng.dirichlet(np.ones(27) * .9) + .002)}); new["L"] = new.get("L", 0); k_ = max((c for c in new if c != "L"), key=new.get); new[k_] += new["L"] - 1; new["L"] = 1
        self.play(t0.animate.set_value(5.4), B.to(new, 1.3), run_time=1.3); self.until(T["d1"] + 3.3); xl = B.cx("L"); mine = [d for d in B.dots if abs(d.get_x() - xl) < .24]; self.play(Flip(r2[7]), B.axis[AZ.index("L")].animate.set_color(GOLD), *[d.animate.set_fill(GOLD).scale(1.5) for d in mine], run_time=.45)
        bits_ = -np.log2(.01); st = bricks(bits_, -5.3, -1.05, .8, h=.5); vb = words(f"{bits_:.1f} bits", 32, GOLD, "SEMIBOLD").move_to([-5.3, -1.4, 0]); self.until(T["d1"] + 4.6); self.play(drop(st, .9), run_time=.9); self.play(FadeIn(vb), run_time=.3)
        # ---- which ones, and which way?
        self.until(T["d2"] + .1); self.play(lit.animate.set_value(1), run_time=.6); self.play(t0.animate(rate_func=there_and_back_with_pause).set_value(6.0), run_time=1.1)
        self.until(T["d3"] + .05); self.play(t0.animate(rate_func=wiggle).set_value(5.9), run_time=1.7); self.until(T["d3"] + 2.1)

        # ---- end card
        self.until(T["d3"] + 2.9); self.play(*[FadeOut(m) for m in self.mobjects if m is not live], run_time=.6); end = VGroup(words("Next", 28, DIM), words("Passing the Blame", 58, INK, "SEMIBOLD")).arrange(DOWN, buff=.25).move_to([0, -2.3, 0]); self.play(FadeIn(end, shift=UP * .12), t0.animate(rate_func=linear).set_value(7.2), run_time=1.2); self.play(t0.animate(rate_func=linear).set_value(9.8), run_time=END - .6 - self.renderer.time)
        live.clear_updaters(); self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
