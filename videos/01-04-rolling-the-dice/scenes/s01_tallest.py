"""1.4, scene 1: always take the tallest bar, and the text goes round in circles. Bars and text are GPT-2's own."""
from kit import *

T = dict(a1=0.4, a2=5.4, b1=11.6, b2=14.5, b3=19.0, c1=25.2, c2=28.4, d1=31.7, e1=38.0, e2=41.3, f1=44.7, f2=46.3, g1=50.8, g2=54.9, g3=57.5, g4=62.0)
END = 69.6
MUSIC = [(0, .4), (14, .6), (26, .3), (33, .5), (40, .15), (47, .3), (56, .3), (62, .8), (70, .4)]


class Tallest(TimedScene):
    def construct(self):
        fl, H = -2.55, 3.35; xs = [-5.4 + 1.55 * k for k in range(4)]; n = 118; tx = lambda k: .55 + k * .05; steps = PIC["greedy_steps"]; name = lambda s: "¶" if s == "\n" else "fer…" if s == " fer" else s.strip()
        def chart(k, rest=None):
            ps = [p for _, p in steps[k]]; sc = H / ps[0]; B = posts(ps, xs, fl, sc, .85); N = VGroup(*[label(name(s), x, fl - .42, 26) for (s, _), x in zip(steps[k], xs)])
            P = VGroup(*[label(f"{100 * p:.1f}%" if p < .995 else f"{100 * p:.0f}%", x, fl + max(.02, sc * p) + .14, 22, DIM) for p, x in zip(ps, xs)])
            q = spread()[4:4 + n] if k == 0 else ps[3] * .82 * (1 + np.arange(n) / 9) ** -1.25; R = VGroup(*[Rectangle(width=.036, height=max(.015, sc * v), stroke_width=0, fill_color=INK, fill_opacity=.9).move_to([tx(i), fl + max(.015, sc * v) / 2, 0]) for i, v in enumerate(q)]); return VGroup(B, N, P, R)
        S = strip([*START, ""], 0, 2.95, 32, empty=1.5); S.move_to([0, 2.95, 0]); C = chart(0); src = tag("GPT-2 small, 2019")
        self.play(FadeIn(S, shift=UP * .12), LaggedStart(*[GrowFromEdge(b, DOWN) for b in (*C[0], *C[3])], lag_ratio=.008), FadeIn(C[1]), run_time=.9); self.play(FadeIn(C[2]), run_time=.3)
        # three of them could be picked
        self.until(T["a1"] + 2.9); f = [b.copy().set_fill(opacity=0).set_stroke(INK, 3) for b in C[0][:3]]
        for q in f: self.play(q.animate.scale(1.12).set_stroke(opacity=0), run_time=.38)
        self.until(T["a2"] + 2.9)
        def take(C, S, k, rt):
            """The tallest bar's word flies into the empty tile."""
            w = C[1][0].copy().move_to(C[0][0].get_top() + UP * .62); hole = S[-1]; new = tile(name(steps[k][0][0]), 0, 2.95, INK, S.size); full = VGroup(*[t.copy() for t in S[:-1]], new); x = 0
            row = VGroup(*full, tile("", 0, 2.95, INK, S.size, w=S.wait)); wd = sum(t.width for t in row) + .11 * (len(row) - 1); x = min(-wd / 2, 6.45 - wd)
            for t in row: t.shift(RIGHT * (x - t.get_left()[0])); x += t.width + .11
            self.play(C[0][0].animate.set_fill(GOLD), C[1][0].animate.set_color(GOLD), C[0][1:].animate.set_opacity(.35), C[3].animate.set_opacity(.35), run_time=.45 * rt)
            self.play(w.animate.move_to(hole).scale(1.05), run_time=.6 * rt, rate_func=smooth); new = row[-2].copy().move_to(hole); self.remove(w, *hole.get_family()); self.add(new); self.play(*[Transform(a, b) for a, b in zip(S[:-1], row[:-2])], Transform(new, row[-2]), FadeIn(row[-1], shift=LEFT * .3), run_time=.4 * rt); self.remove(new)
            self.remove(*S, *row); S.submobjects = [*[t.copy() for t in row]]; self.add(S)
        S.size, S.wait = 32, 1.5; take(C, S, 0, 1)
        # the chart is real, unlike the sketch of 1.3
        self.until(T["b1"] + .9); self.play(FadeIn(src), C[0][1:].animate.set_opacity(.95), C[3].animate.set_opacity(.9), run_time=.5); self.until(T["b2"] + 2.9); self.play(Indicate(C[0][0], 1.06, GOLD), run_time=.8)
        self.until(T["b3"] + .5); S.size, S.wait = 26, 1.2; small = strip([*START, "dog", ""], 0, 2.95, 26, .11, empty=1.2); small.move_to([0, 2.95, 0])
        for k in range(1, 6):
            D = chart(k); rt = max(.22, .85 * .72 ** (k - 1))
            if k == 1: self.play(FadeOut(C), *[Transform(a, b) for a, b in zip(S, small)], run_time=.35); self.remove(*S); S.submobjects = list(small); self.add(S)
            self.remove(*C.get_family())
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in D[0]], lag_ratio=.03), FadeIn(D[1]), FadeIn(D[2]), FadeIn(D[3]), run_time=max(.12, .5 * rt)); take(D, S, k, rt); C = D
        # ---- the story, in large type
        self.until(T["c1"] - .35); self.play(*[FadeOut(o) for o in self.mobjects if o is not src], run_time=.3)
        P = passage("The ferret chased the dog, but the dog was able to escape. " + LOOP, -5.7, 1.55, 11.6, 44, .95); ts = spoken("s01_tallest", T, ("c1", "c2"), len(P)); reveal(self, P, ts); [w.set_opacity(1) for w, t in zip(P, ts) if self.renderer.time > self.real(t)]; self.add(P)
        self.until(T["d1"] + 3.3); P.clear_updaters(); self.play(*[w.animate.set_opacity(.35) for w in P if w not in (P[4], P[7])], run_time=.6); self.until(T["d1"] + 4.6); self.play(P[13].animate.set_opacity(1), run_time=.35)
        # ---- the same line, again and again
        self.until(T["e1"] - .55); rows = 14; line = label(LOOP, 0, 0, 34); Y = lambda k: 3.3 - k * .47
        self.play(P[:12].animate.set_opacity(0), P[12:].animate.set_opacity(0), run_time=.4); self.remove(P)
        first = passage(LOOP, -line.width / 2, Y(0), 14, 34); wall = [first]; self.add(first)
        for j, key in enumerate(("e1", "e2")):
            g = passage(LOOP, -line.width / 2, Y(j + 1), 14, 34); reveal(self, g, spoken("s01_tallest", T, (key,), len(g))); self.add(g); wall.append(g)
        self.until(T["f1"] + .05); t0, t1 = T["f1"] + .05, T["f2"] + .9; times = t0 + (t1 - t0) * np.linspace(0, 1, rows - 3) ** .7
        for k, t in enumerate(times): g = passage(LOOP, -line.width / 2, Y(k + 3), 14, 34); reveal(self, g, t + .02 * np.arange(len(g)), 0, .1); self.add(g); wall.append(g)
        self.until(T["f2"] + 1.6); [w.clear_updaters() for w in wall]; W = VGroup(*wall); self.play(W.animate.set_opacity(.28), run_time=.5)
        # ---- at every step, the tallest bar
        self.until(T["g1"]); row = W[7]
        for w in row:
            bar = Rectangle(width=max(.12, w.width), height=.07, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([w.get_x(), Y(7) - .17, 0]); self.play(w.animate.set_opacity(1), FadeIn(bar), run_time=.2); W.add(bar)
        self.until(T["g3"] - .1); self.play(W.animate.set_opacity(.07), FadeOut(src), run_time=.7); q = label("the best choice, every time", 0, .45, 50); self.play(FadeIn(q, shift=UP * .1), run_time=.4); self.until(T["g3"] + 2.6); r = label("terrible text", 0, -.55, 50, DIM); self.play(FadeIn(r, shift=UP * .1), run_time=.4)
        self.until(T["g4"] + 1.6); self.play(FadeOut(q), FadeOut(r), run_time=.3); q = label("Who decides?", 0, -.1, 62); self.play(FadeIn(q, scale=.95), run_time=.4)
        self.until(END - 3.3); self.play(FadeOut(q), W.animate.set_opacity(0), run_time=.4); t = words("Rolling the Dice", 74, INK, "SEMIBOLD").move_to([0, .25, 0]); s = words("How text gets generated", 28, GOLD).move_to([0, -.75, 0]); self.play(FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.3)
        self.until(END - .4); self.play(FadeOut(t), FadeOut(s), run_time=.4); print("animations:", self.renderer.num_plays)
