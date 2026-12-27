"""5.4, scene 1: make twenty-two. Nobody shows how, but a calculator can check."""
from kit import *

T = dict(a1=0.6, b1=15.3, c1=22.5, c2=33.1)
END = 37.2
MUSIC = [(0, .45), (10, .3), (12, .15), (15, .5), (22, .4), (30, .3), (33.5, .7), (36, .5)]


def back(m, c, v):
    """A slow glow behind the goal, and the ring that counts the viewer's time."""
    a = v["a"]; glow(c, 0, 2.15, 3.4, GOLD, .14 * a * (1 + .15 * np.sin(2 * m.time)))
    if v["ring"] > .01: ink(c, GOLD, a); c.set_line_width(.09); c.arc(0, 2.15, 1.62, np.pi / 2, np.pi / 2 + 2 * np.pi * v["ring"]); c.stroke()


def lessons(m, c, v):
    """Three worked pages with the hands that wrote them (as a pen of light), then the calculator."""
    for k in range(3):
        f = float(np.clip(v["pages"] * 3 - k, 0, 1)) * v["pa"]; x = -4.4 + 4.4 * k
        if f > .01:
            q = (m.time * .55 + .3 * k) % 1; n = int(q * 5); s = q * 5 - n; px, py = x - 1.2 + 2.3 * s, 1.55 - .62 * n
            if v["pen"] > .01: glow(c, px, py, .8, GOLD, .8 * f * v["pen"]); stroke(c, [(px, py), (px + .55, py + .95)], .13, GOLD, f * v["pen"])
    calculator(c, 0, 0, 6.9, v["lamp"], v["calc"], v["wrong"])


class Puzzle(VoiceScene):
    T, sid = T, "s01_puzzle"
    def construct(self):
        P = Painted(back, a=0., ring=0.); self.add(P); X = (-4.8, 0, 4.8); goal = VGroup(RoundedRectangle(width=2.9, height=1.9, corner_radius=.25, stroke_color=GOLD, stroke_width=5, fill_color=BG, fill_opacity=.7), words("22", 124, GOLD, "BOLD")).move_to([0, 2.15, 0]); ask = words("?", 124, GOLD, "BOLD").move_to([0, 2.15, 0])
        B = [big(n, x, -2.05, 2.8) for n, x in zip((3, 5, 7), X)]; il = label("make", 0, 3.0, 34, SOFT)
        self.play(P.to("a", 1.), FadeIn(goal[0]), FadeIn(ask), run_time=.4)
        for b, w in zip(B, ("3", "5", "7")): self.on("a1", w, d=-.2); self.play(FadeIn(b, shift=UP * .5), run_time=.3)
        S = [words(q, 130, INK, "BOLD").move_to([x, -2.05, 0]) for q, x in (("+", -2.4), ("−", 2.4), ("×", -2.4))]
        self.on("a1", "add", d=-.15); self.play(FadeIn(S[0], scale=1.5), run_time=.3); self.on("a1", "subtract", d=-.15); self.play(FadeIn(S[1], scale=1.5), run_time=.3); self.on("a1", "multiply", d=-.15); self.play(FadeOut(S[0], shift=UP * .5), FadeIn(S[2], shift=UP * .5), run_time=.35)
        self.on("a1", "22", d=-.25); self.play(FadeOut(ask), FadeIn(goal[1], scale=1.4), run_time=.4)
        # ---- the signs go round while the viewer thinks
        self.until(self.T["b1"] - 4.6); self.play(P.to("ring", .02), goal.animate.scale(.95), run_time=.3); cur = [S[2], S[1]]; end = self.real(self.T["b1"] - .25); combos = ["+−", "−+", "×−", "+×", "−−", "−×"]
        for i, (p, q) in enumerate(combos):
            left = end - self.renderer.time; k = len(combos) - i; new = [words(s, 130, INK, "BOLD").move_to([x, -2.05, 0]) for s, x in ((p, -2.4), (q, 2.4))]
            self.play(P.to("ring", (i + 1) / len(combos)), *[FadeOut(o, shift=UP * .5) for o in cur], *[FadeIn(o, shift=UP * .5) for o in new], run_time=max(.25, left / k), rate_func=linear); cur = new
        # ---- the solution, wrong tries first
        self.play(P.to("ring", 0.), *[FadeOut(o) for o in cur], run_time=.25)
        self.on("b1", "tried", d=-.2)
        a = words("7 × 3 + 5 = 26", 76, INK, "BOLD").move_to([0, .28, 0]); b = words("7 + 5 + 3 = 15", 76, INK, "BOLD").move_to([0, .28, 0]); ok = words("5 × 3 + 7 = 22", 84, GOLD, "BOLD").move_to([0, .28, 0])
        x = lambda q: VGroup(*[Line(q.get_right() + A(.45 - .22 * s, -.22), q.get_right() + A(.45 + .22 * s, .22), color=WRONG, stroke_width=9) for s in (1, -1)])
        self.play(FadeIn(a), run_time=.2); xa = x(a); self.play(FadeIn(xa), run_time=.15); self.on("b1", "didnt", d=-.1); self.play(FadeOut(a), FadeOut(xa), FadeIn(b), run_time=.2); xb = x(b); self.play(FadeIn(xb), run_time=.15)
        self.on("b1", "1", d=-.2); self.play(FadeOut(b), FadeOut(xb), FadeIn(ok, scale=1.15), Flash(goal, color=GOLD, line_length=.5, flash_radius=1.75, num_lines=16, line_stroke_width=5), run_time=.5)
        # ---- pages somebody wrote, and then nobody
        self.until(self.T["c1"] - .15); Q = Painted(lessons, pages=0., pa=1., pen=1., calc=0., lamp=0., wrong=0.); self.add(Q); self.play(*[FadeOut(m) for m in (*B, ok, goal)], P.to("a", 0.), run_time=.3); self.remove(P)
        g = [VGroup(sheet(3.7, 5.2).move_to([-4.4 + 4.4 * k, .2, 0]), ink_lines(2.6, 5, .62).move_to([-4.4 + 4.4 * k, .3, 0])) for k in range(3)]
        for q in g: q.set_z_index(-8)
        self.play(LaggedStart(*[FadeIn(q, shift=UP * .4) for q in g], lag_ratio=.25), Q.to("pages", 1.), run_time=1.); self.on("c1", "nobody", d=-.3); self.play(Q.to("pen", 0.), run_time=.4); self.play(*[FadeOut(q[1]) for q in g], run_time=.5); self.on("c1", "calculator", d=-.5); self.play(*[FadeOut(q[0]) for q in g], Q.to("calc", 1.), run_time=.5); self.remove(*[o for q in g for o in q])
        r, w = label("right", 4.8, 1.6, 78, GOLD, "BOLD"), label("wrong", -4.8, 1.6, 78, WRONG, "BOLD"); self.on("c1", "right", d=-.15); self.play(Q.to("lamp", 1.), FadeIn(r), run_time=.2); self.on("c1", "wrong", d=-.15); self.play(Q.to("lamp", 0.), Q.to("wrong", 1.), FadeIn(w), run_time=.2)
        self.on("c2", "enough", d=-.1); self.play(Q.to("wrong", 0.), FadeOut(r), FadeOut(w), run_time=.3); self.until(self.T["c2"] + 1.55); self.play(Q.to("calc", .22), Q.to("lamp", 1.), FadeIn(title("Sample, Check, Keep", y=-.3)), run_time=.45); self.finish(END)
