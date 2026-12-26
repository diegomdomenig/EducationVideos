"""1.1, scene 10: ten letters of memory. Both curves are ours (data/letters.json)."""
from kit import *
from s05_speak import line

T = dict(a1=0.7, a2=5.9, b1=10.3, c1=16.9, c2=21.2, d1=26.0, d2=28.2)
END = 34.7
MUSIC = [(0, .4), (5, .1), (9, .5), (16, .3), (28, .6), (36, .2)]
R = LET["scores"]; NEW = [r["new_text"] for r in R]; OWN = [r["own_text_blended"] for r in R]; COPY = LET["samples"]["10"]["text"]


class Memory(TimedScene):
    def construct(self):
        X0, X1, Y0, Y1 = -5.2, 5.6, -2.35, 2.55; xv = lambda k: X0 + .45 + k * (X1 - X0 - .9) / 10; yv = lambda b: Y0 + b * (Y1 - Y0) / 4.5
        rul = ruler(GOLD, "Surprise per letter (bits)", X0 - .1, Y0, yv(4), marks=("0", "1", "2", "3", "4")); base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(b), 0], [X1, yv(b), 0], color=FAINT, stroke_width=1) for b in range(1, 5)])
        ks = VGroup(*[words(str(k), 26, INK if k in (0, 1, 2, 3, 5) else DIM, "SEMIBOLD").move_to([xv(k), Y0 - .35, 0]) for k in range(11)]); xl = words("memory (letters it can see)", 22, DIM).move_to([(X0 + X1) / 2, Y0 - .8, 0]); nt = ours()
        dots = [glow_dot([xv(k), yv(b), 0], .08, GOLD) for k, b in enumerate(NEW)]; c1 = through([xv(k) for k in range(6)], [yv(b) for b in NEW[:6]], GOLD, 5)
        self.play(FadeIn(rul, shift=RIGHT * .3), Create(base), FadeIn(grid), FadeIn(ks), FadeIn(xl), FadeIn(nt), run_time=.6); self.play(Create(c1), LaggedStart(*[FadeIn(d) for d in dots[:6]], lag_ratio=.35), run_time=1.7)
        self.until(T["a1"] + 2.9); knob = VGroup(Circle(.36, stroke_color=GOLD, stroke_width=3.5, fill_opacity=0), ).move_to([xv(5), Y0 - .35, 0]); self.play(Create(knob), run_time=.4); self.until(T["a1"] + 3.7); self.play(knob.animate.move_to([xv(10), Y0 - .35, 0]), ks[10].animate.set_color(INK), run_time=.9)
        # better, or worse?
        self.until(T["a2"] + .1); up = through([xv(5), xv(6.7), xv(8.3), xv(10)], [yv(NEW[5]), yv(2.0), yv(2.35), yv(2.75)], INK, 3.5); dn = through([xv(5), xv(6.7), xv(8.3), xv(10)], [yv(NEW[5]), yv(1.45), yv(1.15), yv(.9)], INK, 3.5); g = VGroup(DashedVMobject(dn, num_dashes=26), DashedVMobject(up, num_dashes=26)).set_opacity(.65); qs = words("?", 56, INK, "SEMIBOLD").move_to([xv(9), yv(1.72), 0])
        self.play(Create(g[0]), run_time=.6); self.play(Create(g[1]), run_time=.6); self.play(FadeIn(qs, scale=1.3), run_time=.4)
        self.until(T["b1"] - .05); c2 = through([xv(k) for k in range(5, 11)], [yv(b) for b in NEW[5:]], GOLD, 5); self.play(gone(g, .25), gone(qs, .25), Create(c2), LaggedStart(*[FadeIn(d) for d in dots[6:]], lag_ratio=.5), run_time=1.3)
        self.until(T["b1"] + 1.9); v5 = words("1.79", 32, GOLD, "SEMIBOLD").move_to([xv(5), yv(NEW[5]) - .45, 0]); self.play(FadeIn(v5), Flash([xv(5), yv(NEW[5]), 0], color=GOLD, line_length=.2, flash_radius=.22), run_time=.5); self.until(T["b1"] + 4.0); v10 = words("2.24", 32, GOLD, "SEMIBOLD").move_to([xv(10), yv(NEW[10]) + .42, 0]); self.play(FadeIn(v10), run_time=.4); cap = words("a cleverer patch would soften the climb", 18, DIM).move_to([xv(10) + .5, yv(NEW[10]) + .85, 0], aligned_edge=RIGHT); self.play(FadeIn(cap), run_time=.3)
        n1 = words("new pages", 26, GOLD, "SEMIBOLD").move_to([xv(8.1), yv(NEW[8]) + .38, 0]); self.play(FadeIn(n1), run_time=.3)

        # ---- the pages it has read
        self.until(T["c1"] + .5); d2 = [glow_dot([xv(k), yv(b), 0], .07, INK) for k, b in enumerate(OWN)]; w = through([xv(k) for k in range(11)], [yv(b) for b in OWN], INK, 4.5); self.play(v5.animate.move_to([xv(5), yv(NEW[5]) + .42, 0]), run_time=.35); self.play(Create(w), LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=.3), run_time=2.3); n2 = words("pages it has read", 26, INK, "SEMIBOLD").move_to([xv(5.7), yv(.33), 0]); self.play(FadeIn(n2), run_time=.3)
        self.until(T["c2"] + .6); v = words(f"{OWN[10]:.2f}", 34, INK, "SEMIBOLD").move_to([X1 + .55, yv(OWN[10]), 0]); self.play(FadeIn(v, scale=1.2), run_time=.4)
        self.until(T["c2"] + 1.7); pb = VGroup(Rectangle(width=X1 - X0, height=yv(1.3) - yv(.6), stroke_width=0, fill_color=INK, fill_opacity=.13).move_to([(X0 + X1) / 2, (yv(.6) + yv(1.3)) / 2, 0]), words("people, Shannon 1951", 20, "#C3C9D6").move_to([X0 + .2, yv(.95), 0], aligned_edge=LEFT)); self.play(FadeIn(pb[0]), FadeIn(pb[1]), run_time=.6)

        # ---- it writes better than ever
        self.until(T["d1"] - .35); hide = [m for m in (cap, n1) if m in self.mobjects]; i = COPY.index("SHE HAD WORKED"); s1, s2 = COPY[i:i + 54].strip(), ""; box = RoundedRectangle(width=11.6, height=.98, corner_radius=.14, stroke_color=GOLD, stroke_width=2.2, fill_color=BG, fill_opacity=.96).move_to([.75, 3.2, 0]); tag = VGroup(RoundedRectangle(width=.8, height=.56, corner_radius=.11, stroke_color=GOLD, stroke_width=2, fill_color=NIGHT, fill_opacity=1), words("10", 26, GOLD, "SEMIBOLD")).move_to([-4.45, 3.2, 0])
        tl = line("SHE HAD WORKED HERSELF WHEN SHE CHECKED HERSELF", -3.85, 3.11, 24); assert "SHE HAD WORKED HERSELF WHEN SHE CHECKED HERSELF" in COPY and tl.get_right()[0] < 6.5, tl.get_right(); self.play(rul[-1].animate.set_opacity(0), FadeIn(box), FadeIn(tag), run_time=.35); self.play(LaggedStart(*[FadeIn(q, run_time=.1) for q in tl], lag_ratio=1.0), run_time=1.7)
        self.until(T["d2"] + .6); self.play(Indicate(VGroup(w, *d2), 1.02, "#FFFFFF"), run_time=.8); self.until(T["d2"] + 2.2); self.play(Indicate(VGroup(c2, *dots[5:]), 1.03, "#FFF3C4"), run_time=.9)
        self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
