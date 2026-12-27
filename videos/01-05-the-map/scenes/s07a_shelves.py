"""1.5, scene 7a: what we can and can't see of today's models."""
from kit import *

T = dict(a1=0.5, a2=2.8, b1=10.7, b2=15.3, b3=18.3)
END = 22.4
MUSIC = [(0, .4), (8, .3), (14, .6), (24, .5), (30, .5)]


class Shelves(TimedScene):
    def construct(self):
        rng = np.random.default_rng(6); tg = tag("examples, not a full list, December 2026"); ys = (2.0, -.35, -2.6); shelf = lambda y: Line([-3.2, y - .78, 0], [6.6, y - .78, 0], stroke_width=5, color=EDGE)
        def head(s, y, sub=None): return VGroup(typed([s], -6.6, y - .05, 29, 0, INK, "SEMIBOLD")[0], *([typed([sub], -6.6, y - .45, 20, 0, DIM)[0]] if sub else []))
        def box(x, y, n, who, kind):
            b = RoundedRectangle(width=2.75, height=1.36, corner_radius=.1, stroke_color=INK if kind else DIM, stroke_width=2.5, fill_color="#262C3A" if kind == 0 else PANEL, fill_opacity=1).move_to([x, y, 0]); g = VGroup(b)
            if kind == 0: g.add(label(n, x, y + .08, 32), label(who, x, y - .38, 21, DIM))
            else: g.add(label(n, x, y + .28, 27), label(who, x, y - .02, 18, DIM), VGroup(*[words(" ".join(f"{v:+.2f}" for v in rng.normal(0, .5, 4)), 15, GOLD).move_to([x, y - .27 - .2 * j, 0]) for j in range(2)]))
            return g
        s1 = VGroup(head("closed", ys[0], "outline only"), shelf(ys[0]), *[box(x, ys[0], n, w, 0) for x, n, w in ((-1.6, "Claude", "Anthropic"), (1.55, "Gemini", "Google"), (4.7, "GPT", "OpenAI"))]); self.play(FadeIn(s1[0][0]), FadeIn(s1[1]), FadeIn(tg), *[FadeIn(b[0]) for b in s1[2:]], run_time=.4)
        for k, dt in enumerate((0, .8, 1.25)): self.until(T["a2"] + dt); self.play(FadeIn(s1[2 + k][1:], shift=DOWN * .15), run_time=.35)
        self.until(T["a2"] + 3.6); self.play(FadeIn(s1[0][1]), run_time=.4); q = VGroup(*[label("?", x + 1.08, ys[0] + .25, 34, GOLD) for x in (-1.6, 1.55, 4.7)]); self.until(T["a2"] + 5.0); self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in q], lag_ratio=.3), run_time=.8)
        s2 = VGroup(head("open weights", ys[1], "training text"), shelf(ys[1]), *[box(x, ys[1], n, w, 1) for x, n, w in ((-1.6, "DeepSeek", "DeepSeek"), (1.55, "Kimi", "Moonshot AI"), (4.7, "Qwen", "Alibaba"))]); s2[0].add(typed(["not published"], -6.6, ys[1] - .74, 20, 0, DIM)[0]); self.until(T["b1"] - .1); self.play(FadeIn(s2[0]), FadeIn(s2[1]), run_time=.3)
        for k, dt in enumerate((.8, 1.7, 2.1)): self.until(T["b1"] + dt); self.play(FadeIn(s2[2 + k], shift=DOWN * .25), run_time=.35)
        s3 = VGroup(head("fully open", ys[2], "text and code too"), shelf(ys[2]), box(-1.6, ys[2], "Olmo", "Ai2", 1)); pg = VGroup(*[VGroup(sheet(.8, 1.05), ink_lines(.56, 6, .14)).arrange(ORIGIN, buff=0).move_to([.55 + 1.02 * k, ys[2] - .05, 0]) for k in range(6)]); self.until(T["b2"] + .2); self.play(FadeIn(s3[0]), FadeIn(s3[1]), run_time=.3); self.play(FadeIn(s3[2], shift=DOWN * .25), run_time=.35); self.until(T["b2"] + 1.4); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .2) for p in pg], lag_ratio=.15), run_time=.9)
        self.until(T["b3"] + .3); self.play(s1.animate.set_opacity(.25), q.animate.set_opacity(.3), *[b[0].animate.set_stroke(GOLD, 3.5) for b in (*s2[2:], s3[2])], run_time=.7); self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
