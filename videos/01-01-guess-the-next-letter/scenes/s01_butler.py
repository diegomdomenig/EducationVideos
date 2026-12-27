"""1.1, scene 1: the same sentence, for you and for a machine that counts. Its bricks are ours (data/letters.json)."""
from kit import *

T = dict(a1=0.5, a2=4.4, b1=9.9, b2=11.1, c1=15.0, c2=19.5, c3=25.4, d1=29.2, d2=32.5, e1=38.0)
END = 51.8
MUSIC = [(0, .35), (7, .1), (11, .5), (15, .4), (25, .15), (29, .05), (33, .6), (38, .5), (47.3, 1), (51, .8)]
KW = LET["pairs_TH"]


class Butler(Voice, MovingCameraScene):
    SID, T = "s01", T

    def construct(self):
        cam = self.camera.frame; Y = 2.6; row = tiles(SENT, Y, open=7); X = [t.at[0] for t in row]; h = .36
        look = lambda x, y, w, rt=1.2, **k: cam.animate(run_time=rt, **k).set(width=w).move_to([x, y, 0])
        cam.set(width=9.0).move_to([X[6] - .2, Y - .2, 0]); glow = halo(12.3, .5, [0, Y, 0], "#C9A24A", 1.5, .03, 18, .3); lamp = halo(.62, .7, row[7].at, GOLD, .34, .11, 10, .1)
        self.add(glow, *row); self.play(*[FadeIn(t, shift=UP * .12) for t in row], FadeIn(glow), look(X[6], Y - .25, 8.2, .5), run_time=.5)
        self.play(LaggedStart(*[t.animate(rate_func=there_and_back).shift(UP * .1) for t in row[:7]], lag_ratio=.15), look(X[6], Y - .3, 7.6, 2.2), run_time=2.2)
        self.on("a2", "but"); self.play(FadeIn(lamp), Indicate(VGroup(*row[4:7]), 1.08, GOLD), run_time=.7); self.add(lamp, *row)
        ends = VGroup(); t0 = self.t("a2", "think")
        for k, w in enumerate(("TER", "TON", "CHER")):
            g = VGroup(*[front(c, [X[7 + i], Y - .95 - .78 * k, 0], .58, "#A9B0C0", "#171B26") for i, c in enumerate(w)]); ends.add(g); self.until(t0 + .45 * k); self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .15) for m in g], lag_ratio=.2), *([look(X[7], Y - .85, 7.6, .45)] if k == 0 else []), run_time=.43)
        for _ in range(2): self.play(lamp.animate(rate_func=there_and_back).scale(1.3), run_time=.85)
        self.until(T["b1"]); self.play(Flip(row[7]), run_time=.4); self.play(*[FadeOut(g, shift=DOWN * .8 + RIGHT * .1 * k) for k, g in enumerate(ends)], run_time=.5)
        self.play(look(X[9], Y - .3, 11, 1.4), run_time=1.0); self.on("b2", "butler", d=-.35); self.play(FadeOut(lamp), *wave(row[8:], 1.3, .3), run_time=1.3)

        # ---- the machine: it has read a book
        self.until(T["c1"] - .25); note = ours("ours: counts from The Moonstone, five letters of memory"); bk = VGroup(novel([0, 0, 0]), gem([.14, -.12, 0], .8)).scale(.92).move_to([0, -.95, 0]); aura = halo(3.3, 4.4, [0, -.95, 0], "#7A6BB0", 1.1, .02, 14, .3)
        ln = VGroup(*[typed([(KW[3 * i][:52] + " " + KW[3 * i + 1][:52]).strip()], 0, .95 - .62 * i, 24, 0, INK)[0].set_opacity(.38) for i in range(8)]); [m.set_x((1.6 if i % 2 else -1.6)) for i, m in enumerate(ln)]
        self.play(look(0, 0, 14.222, 1.0), FadeIn(aura), FadeIn(bk, shift=UP * .4), run_time=1.0); self.on("c1", "read", d=-.5); self.add(ln, aura, bk)
        self.play(FadeIn(ln, rate_func=squish_rate_func(smooth, 0, .25)), *[m.animate(rate_func=linear).shift((LEFT if i % 2 else RIGHT) * 3.0) for i, m in enumerate(ln)], run_time=self.t("c2") - self.t("c1", "read") + .1)
        self.play(FadeOut(ln), FadeOut(aura), bk.animate.scale(.6).move_to([-5.15, -1.75, 0]), FadeIn(note), run_time=.7)
        stacks = [bricks(b, x, Y - .45, .5, up=-1, h=h) for b, x in zip(OURS, X)]; t0, n = self.t("c2", "show"), 7
        tag = words("how surprised the machine was", 26, GOLD, "SEMIBOLD").move_to([2.9, .15, 0]); self.until(t0 - .2)
        for i in range(n):
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .35) for b in stacks[i]], lag_ratio=.25), *([FadeIn(tag)] if i == 4 else []), run_time=max(.22, .17 * len(stacks[i])))
        one = stacks[4][1]; self.on("c2", "one"); ring = RoundedRectangle(width=.62, height=.44, corner_radius=.08, stroke_color=INK, stroke_width=3).move_to(one); self.play(Create(ring), run_time=.4); self.play(FadeOut(ring), run_time=.3)
        # ---- the tower
        lamp = halo(.62, .7, row[7].at, GOLD, .34, .11, 10, .1); self.until(T["c3"] - .3); self.play(look(X[7], Y - .7, 4.6, .9), FadeOut(tag), FadeIn(lamp), run_time=.9); self.add(row[7]); foot = Y - .45 - OURS[7] * h
        self.until(T["c3"] + .75); self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .8) for b in stacks[7]], lag_ratio=.55), cam.animate(rate_func=lambda t: smooth(max(0, (t - .12) / .88))).move_to([X[7] + .7, foot + .75, 0]), run_time=2.55)
        lab = VGroup(words("1 chance in", 30, INK, "SEMIBOLD"), words("20,000", 44, GOLD, "SEMIBOLD")).arrange(DOWN, buff=.12, aligned_edge=LEFT).move_to([X[7] + .55, foot + .55, 0], aligned_edge=LEFT); self.on("d1", "one"); self.play(FadeIn(lab, shift=RIGHT * .15), run_time=.5)
        self.until(T["d2"] - .35); rest = [b for i in range(8, 17) for b in stacks[i]]; light = halo(.5, OURS[7] * h, [X[7], (Y - .45 + foot) / 2, 0], GOLD, .8, .03, 12, .1)
        self.play(look(0, 0, 14.222, 1.7), LaggedStart(*[FadeIn(b, shift=DOWN * .3) for b in rest], lag_ratio=.08), run_time=1.8); self.add(light, *stacks[7]); self.play(FadeIn(light), run_time=.6); self.play(light.animate(rate_func=there_and_back).set_opacity(.01), run_time=1.6)

        # ---- pull back: one line in a wall of text
        rng = np.random.default_rng(3); wall = []
        for r in range(-19, 14):
            y = Y + r * 1.02; x = -24 + rng.uniform(0, 1)
            while x < 24:
                n = int(rng.choice([1, 2, 3, 3, 4, 4, 5, 6, 7, 9])); m = VMobject(stroke_width=0, fill_color=INK, fill_opacity=.0); a, b = x - .4, x + (n - 1) * .74 + .4
                for i in range(n): m.append_points(RoundedRectangle(width=.62, height=.7, corner_radius=.1).move_to([x + i * .74, y, 0]).points)
                if not (r == 0 and b > -6.4 and a < 6.4) and not (-7 < r < 0 and a < X[7] + .45 and b > X[7] - .45): wall.append((np.hypot(m.get_center()[0] / 1.6, y), m))
                x += (n + 1) * .74
        wall = [m for _, m in sorted(wall, key=lambda q: q[0])]; lit = [m.copy().set_fill(rng.choice([INK, INK, "#C9CEDA", GOLD]), opacity=float(rng.uniform(.12, .5))) for m in wall]
        self.until(T["e1"] - .3); self.play(FadeOut(bk), FadeOut(lab), FadeOut(note), *[FadeOut(s) for i, s in enumerate(stacks) if i != 7 and len(s)], run_time=.45); self.add(*wall, light, *stacks[7], *row); n = T["e1"] + 8.9 - self.renderer.time
        self.play(cam.animate(rate_func=smooth).set(width=41).move_to([0, 0, 0]), LaggedStart(*[Transform(m, l) for m, l in zip(wall, lit)], lag_ratio=.004), run_time=n)
        self.until(T["e1"] + 9.3); self.play(cam.animate.set(width=14.222).move_to([0, 0, 0]), *[m.animate.set_fill(opacity=0) for m in wall], FadeOut(light), FadeOut(lamp), LaggedStart(*[FadeOut(b, shift=UP * .4) for b in stacks[7][::-1]], lag_ratio=.05), VGroup(glow, *row).animate.shift(DOWN * 1.9), run_time=1.3); self.remove(*wall)
        title = words("Guess the Next Letter", 70, INK, "SEMIBOLD").move_to([0, -1.15, 0]); sub = words("What a language model really does", 28, GOLD).next_to(title, DOWN, buff=.32); self.play(FadeIn(title, shift=UP * .15), FadeIn(sub), run_time=.6)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
