"""1.1, scene 1: the viewer plays. Bar heights are an illustration."""
from kit import *

T = dict(a1=0.6, a2=2.7, a3=6.8, b1=9.7, b2=10.8, c1=12.7, c2=15.9, d1=19.1, d2=21.3, e1=23.9, e2=24.9, f1=29.4, f2=31.3, f3=34.5, g1=38.3, h1=40.7, h2=43.8, i1=47.5, i2=48.9, j1=56.5, k1=61.7, k2=66.6)
END = 75.6
MUSIC = [(0, .25), (8, .15), (20, .3), (36, .1), (41, .05), (46, .8), (55, .5), (62, .5), (70, 1), (76, .9)]


class Tiles(TimedScene, MovingCameraScene):
    def construct(self):
        cam = self.camera.frame; Y = -.55; row = tiles(SENT, Y); top = Y + .66 * .57 + .07
        glow = halo(12.3, .5, [0, Y, 0], "#C9A24A", 1.5, .035, 18, .3); X = [t.at[0] for t in row]
        lamp = halo(.62, .7, row[0].at, GOLD, .34, .11, 10, .1)
        look = lambda x, w, rt=1.2, **k: cam.animate(run_time=rt, **k).set(width=w).move_to([x, 0 if w > 13 else Y + .35 * w / 14, 0])
        cam.set(width=12.6).move_to([0, Y + .1, 0]); self.add(glow.set_opacity(0))
        glow2 = halo(12.3, .5, [0, Y, 0], "#C9A24A", 1.5, .035, 18, .3)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * .12) for t in row], lag_ratio=.045), FadeIn(glow2), cam.animate(rate_func=linear).set(width=14.2), run_time=1.5)
        self.until(T["a2"] + 2.0); self.play(look(X[2] + .2, 6.6, 1.6), run_time=1.6)
        self.until(T["a3"] - .1); self.add(lamp, *row); self.play(FadeIn(lamp), run_time=.4); self.play(lamp.animate(rate_func=there_and_back).set_opacity(.02), run_time=1.0)
        stacks = [bricks(b, x, top) for b, x in zip(YOU, X)]
        def turn(i, t, nxt=None, rt=.42, rest=None):
            """Tile i turns over at time t, its bricks drop, and the light moves on."""
            self.until(t); extra = [lamp.animate.shift(RIGHT * .74)] if nxt else []
            self.play(Flip(row[i]), run_time=rt); self.play(drop(stacks[i], .25 + .12 * len(stacks[i])), *extra, run_time=max(.35, .25 + .12 * len(stacks[i])))
        turn(0, T["b1"] + .1, True); note = pinned(illustration(), cam); self.add(note)
        turn(1, T["c1"] + 0.0, True); turn(2, T["c1"] + 1.0, True); turn(3, T["c2"] + .1, True)
        self.until(T["d1"] + .5); self.play(look(X[5], 6.8, 1.3))
        turn(4, T["e1"] + .05, True, .35)
        tag = words("surprise", 22, GOLD, "SEMIBOLD").move_to([X[4] + .42, top + .85, 0], aligned_edge=LEFT); self.until(T["e2"] + .2); self.play(FadeIn(tag, shift=RIGHT * .12), run_time=.4)
        ends = VGroup(); fan = []
        turn(5, T["f1"] + 0.0, True, .3); self.play(FadeOut(tag), run_time=.2); turn(6, T["f1"] + 1.0, True, .3)
        for k, (w, dt) in enumerate((("TER", .5), ("TON", 1.3), ("CHER", 2.1))):
            g = VGroup(*[front(c, [X[7 + i], Y - .92 - .8 * k, 0], .6, "#A9B0C0", "#171B26") for i, c in enumerate(w)]); ends.add(g)
            self.until(T["f2"] + dt); self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .15) for m in g], lag_ratio=.2), *([cam.animate.set(width=8.6).move_to([X[7], Y - .6, 0])] if k == 0 else []), run_time=.6)
        self.until(T["f3"] + .3); self.play(lamp.animate(rate_func=there_and_back).scale(1.25), run_time=1.1); self.play(lamp.animate(rate_func=there_and_back).scale(1.25), run_time=1.1)
        self.until(T["g1"] - .05); self.play(Flip(row[7]), run_time=.4)
        self.play(*[FadeOut(g, shift=DOWN * .9 + RIGHT * .1 * k) for k, g in enumerate(ends)], drop(stacks[7], .5), run_time=.7)
        self.until(T["h1"]); self.play(look(X[9], 9.4, 2.0, rate_func=smooth), run_time=2.0)
        self.until(T["h2"] + .9); self.play(look(0, 14.2, 1.4), FadeOut(lamp), run_time=1.4)
        self.until(T["i1"] - .75)
        self.play(*wave(row[8:], 1.5, .3), Succession(Wait(.4), LaggedStart(*[drop(stacks[i], .3) for i in range(8, 17)], lag_ratio=.5, run_time=1.5)))
        self.until(T["i2"] + 3.2); sky = VGroup(*[s for s in stacks if len(s)])
        self.play(LaggedStart(*[Indicate(s, 1.06, "#FFF3C4") for s in sky[:8]], lag_ratio=.12), run_time=1.6)
        self.until(T["j1"] + .1); self.play(LaggedStart(*[t.animate(rate_func=there_and_back, run_time=.7).shift(UP * .13) for t in row], lag_ratio=.07), run_time=2.2)

        # ---- pull back: one line in a wall of text
        rng = np.random.default_rng(3); wall = []
        for r in range(-15, 16):
            y = Y + r * 1.02; x = -24 + rng.uniform(0, 1)
            while x < 24:
                n = int(rng.choice([1, 2, 3, 3, 4, 4, 5, 6, 7, 9])); m = VMobject(stroke_width=0, fill_color=INK, fill_opacity=.0)
                for i in range(n): m.append_points(RoundedRectangle(width=.62, height=.7, corner_radius=.1).move_to([x + i * .74, y, 0]).points)
                if not (abs(r) <= 0 and x > -7.2 - n * .74 and x < 6.9): wall.append((np.hypot(m.get_center()[0] / 1.6, y), m))
                x += (n + 1) * .74
        wall = [m for _, m in sorted(wall, key=lambda q: q[0])]; lit = [m.copy().set_fill(rng.choice([INK, INK, "#C9CEDA", GOLD]), opacity=float(rng.uniform(.12, .5))) for m in wall]
        self.until(T["k1"] - .3); self.remove(note); note.clear_updaters(); tg = illustration(); note = pinned(VGroup(Rectangle(width=tg.width + .3, height=.4, stroke_width=0, fill_color=BG, fill_opacity=.95).move_to(tg), tg), cam).set_z_index(9); self.add(*wall, note); n = self.span(T["k1"] - .3, T["k2"] + 3.2 - T["k1"])
        self.play(cam.animate(rate_func=smooth).set(width=41).move_to([0, 0, 0]), LaggedStart(*[Transform(m, l) for m, l in zip(wall, lit)], lag_ratio=.004), run_time=n)
        title = words("Guess the Next Letter", 68, INK, "SEMIBOLD").move_to([0, -2.35, 0]); note.clear_updaters(); sub = words("What a language model really does", 27, GOLD).next_to(title, DOWN, buff=.3)
        self.until(T["k2"] + 3.6); self.remove(note); self.play(cam.animate.set(width=14.222).move_to([0, 0, 0]), *[m.animate.set_fill(opacity=0) for m in wall], glow2.animate.shift(UP * .6), VGroup(*row, *sky).animate.shift(UP * .6), run_time=1.5)
        self.remove(*wall); self.play(FadeIn(title, shift=UP * .15), run_time=.8); self.play(FadeIn(sub), run_time=.5)
        self.until(END - .5); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.5); print("animations:", self.renderer.num_plays)
