"""1.5, scene 3: people's rankings build the second ring, and a small model beats one a hundred times its size."""
from kit import *

T = dict(a1=0.5, a2=3.9, a3=12.0, b1=17.4, b2=20.7, b3=27.7, b4=31.8, c1=34.8, c2=38.3, c3=40.4)
END = 49.2
MUSIC = [(0, .4), (10, .6), (16, .5), (22, .4), (28, .2), (31, .7), (38, .4), (50, .5)]


def person(x, y, s=1., color=INK): return VGroup(Circle(.075 * s, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y + .13 * s, 0]), AnnularSector(0, .14 * s, PI, 0, stroke_width=0, fill_color=color, fill_opacity=1).move_arc_center_to([x, y - .10 * s, 0]))


class Feedback(TimedScene):
    def construct(self):
        u = .98; x0 = -4.05; R, W = rings(self, 1, x0, .1, u); self.add(R, W); self.play(FadeIn(R), FadeIn(W), run_time=.35)
        g, up = grow(1, x0, .1, u, 1.8); self.until(T["a1"] + .7); self.play(up); nm = label("feedback", x0, -2.95, 40, GOLD); self.play(FadeIn(nm), run_time=.4)
        # ---- one written by a person, then four of the model's own
        def answer(k, y, who=None):
            c = card(3.7, .78, 2.6, y, GOLD if who else EDGE); r = np.random.default_rng(k + 3); l = VGroup(*[Line([1.0, y + .13 - .24 * j, 0], [1.0 + r.uniform(2.1, 3.1) * (1 if j == 0 else .7), y + .13 - .24 * j, 0], stroke_width=5, color="#8E97AC" if not who else "#CDBB72") for j in range(2)]); return VGroup(c, l)
        h = answer(9, 2.95, True); ht = VGroup(person(4.82, 2.95, 1.4, GOLD), label("written", 5.92, 2.98, 21, DIM), label("by a person", 5.92, 2.68, 21, DIM)); self.until(T["a2"] + .1); self.play(FadeIn(h, shift=LEFT * .4), FadeIn(ht), run_time=.6); self.play(h.copy().animate.scale(.1).move_to([x0, .1, 0]).set_opacity(0), run_time=.9)
        ys = [1.75, .75, -.25, -1.25]; cs = [answer(k, 0) for k in range(4)]; order = [2, 0, 3, 1]          # which card ends in each place
        for k, c in enumerate(cs): c.save_state(); c.scale(.08).move_to([x0 + .4, .1, 0]).set_opacity(0)
        for k, c in enumerate(cs): c.saved_state.move_to([2.6, ys[k], 0])
        self.until(T["a2"] + 2.5); self.play(LaggedStart(*[Restore(c) for c in cs], lag_ratio=.3), run_time=1.4)
        crowd = VGroup(*[person(5.35 + .42 * (k % 3), .55 - .62 * (k // 3), 1.25) for k in range(6)]); self.until(T["a2"] + 4.4); self.play(FadeIn(crowd), run_time=.3); self.play(*[cs[c].animate.move_to([2.6, ys[r], 0]) for r, c in enumerate(order)], run_time=1.0, path_arc=.7); rank = VGroup(*[label(str(r + 1), .35, y - .12, 32, GOLD if r == 0 else DIM) for r, y in enumerate(ys)]); self.play(FadeIn(rank), cs[order[0]][0].animate.set_stroke(GOLD, 3.5), run_time=.4)
        ar = VGroup(*[Arrow(A(-.05, y), A(x0 + 2.05 * np.cos(t), .1 + 2.05 * np.sin(t)), buff=.08, stroke_width=3, tip_length=.16, color=INK) for y, t in zip((1.6, .75, -.1, -.95), (.42, .15, -.15, -.42))]); self.until(T["a2"] + 6.4); self.play(LaggedStart(*[GrowArrow(a) for a in ar], lag_ratio=.15), W.rim.animate(rate_func=there_and_back).set_stroke(GOLD), run_time=1.2)
        ab, lo = label("RLHF", 2.6, -2.72, 50, GOLD), label("reinforcement learning from human feedback", 2.6, -3.32, 25); self.until(T["a3"] + 1.0); self.play(FadeIn(ab), run_time=.4); self.until(T["a3"] + 1.9); self.play(FadeIn(lo), run_time=.4)
        self.until(T["b1"] - .3); out(self, t=.35)
        # ---- small against large
        R2, W2 = rings(self, 2, 0, 0, 1.3, 1); self.play(FadeIn(R2), FadeIn(W2), run_time=.4); self.until(T["b2"] - .25); self.play(FadeOut(R2), FadeOut(W2), run_time=.3); src = cite("Ouyang et al. 2022")
        c1, c2 = (VGroup(card(3.3, 1.15, x, 2.6), *[Line([x - 1.3, 2.85 - .25 * j, 0], [x - 1.3 + w, 2.85 - .25 * j, 0], stroke_width=5, color="#8E97AC") for j, w in enumerate(ws)]) for x, ws in ((-3.3, (2.5, 2.2, 1.4)), (3.3, (2.3, 2.6, 1.9)))); [c.save_state().scale(1.65).shift(DOWN * 2.0) for c in (c1, c2)]; self.play(FadeIn(c1, shift=UP * .2), FadeIn(c2, shift=UP * .2), FadeIn(src), run_time=.5)
        big, small = Circle(1.35, stroke_color=INK, stroke_width=2.5, fill_color=INK, fill_opacity=.13).move_to([3.3, -.3, 0]), Circle(1.35 / 11.6, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([-3.3, -.3, 0]); halo = Circle(.36, stroke_color=GOLD, stroke_width=2).move_to(small); f1, f2 = label("with feedback", -3.3, 1.42, 28, GOLD), label("without", 3.3, 1.42, 28); [f.save_state().scale(1.35).shift(DOWN * 2.35) for f in (f1, f2)]
        self.until(T["b2"] + 3.6); self.play(FadeIn(f1), run_time=.4); self.until(T["b2"] + 4.9); self.play(FadeIn(f2), run_time=.4); self.until(T["b3"] - .2); self.play(*[Restore(o) for o in (c1, c2, f1, f2)], run_time=.6); self.play(FadeIn(small), Create(halo), GrowFromCenter(big), run_time=1.0); w1, w2 = label("1.3 billion weights", -3.3, -1.1, 26), VGroup(label("175 billion", 3.3, -.22, 26), label("weights", 3.3, -.60, 26)); self.play(FadeIn(w1), FadeIn(w2), run_time=.4)
        rng = np.random.default_rng(8); n = 26; row = VGroup(*[person(-6 + 12 * k / (n - 1), -2.5 + rng.uniform(-.22, .22), 1.25) for k in range(n)]); self.play(FadeIn(row), run_time=.4); go = set(rng.permutation(n)[:20]); il = tag("illustration: crowd not to scale"); a = b = 0; ms = []
        for k, p in enumerate(row):
            if k in go: goal = A(-5.32 + .45 * (a % 10), -2.15 - .66 * (a // 10)); a += 1
            else: goal = A(2.175 + .45 * (b % 6), -2.15); b += 1
            ms.append(p.animate(path_arc=rng.uniform(-.4, .4)).move_to(goal))
        self.until(T["b4"] + .25); self.play(LaggedStart(*ms, lag_ratio=.03), FadeIn(il), c1[0].animate.set_stroke(GOLD, 4), run_time=1.7)
        # ---- a number, straight away
        self.until(T["c1"] - .3); out(self, t=.3); q = strip(QUESTION.split(), 0, 2.55, 24, .10, .58, center=True); self.play(FadeIn(q), run_time=.4); box = card(7.6, 1.9, 0, .55, INK, 2.5); cur = Rectangle(width=.05, height=.75, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([-3.2, .55, 0]); clock = [0]
        def blink(m, dt): clock[0] += dt; m.set_opacity(1 if clock[0] % .9 < .5 else 0)
        cur.add_updater(blink); self.until(T["c1"] + .9); W3 = Wheel(self, 0, -2.05, .62, True, 1.9); self.play(FadeIn(box), FadeIn(W3), run_time=.4); self.add(cur); slots = VGroup(*[RoundedRectangle(width=.62, height=.95, corner_radius=.08, stroke_color=GOLD, stroke_width=2.5).move_to([x, .55, 0]) for x in (-1.75, -.98, .08, .85, 1.62)], label(",", -.45, .08, 60, GOLD))
        self.until(T["c3"] + .3); self.play(LaggedStart(*[Create(s) for s in slots], lag_ratio=.15), run_time=1.2); one = label("one lap for the first digits", 3.15, -2.15, 26, DIM); self.until(T["c3"] + 3.0); self.play(FadeIn(one), *[s.animate(rate_func=there_and_back).set_stroke(INK) for s in slots[:5]], run_time=.7)
        for k in range(3): self.play(slots.animate(rate_func=wiggle).shift(RIGHT * .06), run_time=.6)
        self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
