"""7.6, scene 1: a real training run. The score levels off, the wrong answers grow on."""
from kit import *

T = dict(a1=0.5, b1=12.0, c1=26.5)
END = 41.0
MUSIC = [(0, .4), (12, .5), (24, .35), (33, .2), (36, .8), (40, .6)]
COLS = np.array([.35, .4, .5, .55, .7, .9, 1.0, 1.25, 1.4, 1.7, 1.9, 2.2, 2.4, 2.75, 3.0, 3.35, 3.5, 3.9, 4.2, 4.5, 4.75, 5.0])


def columns(m, c, v):
    """R1-Zero's answers as in 7.5: columns of small tiles that grow taller as training goes on."""
    for k, h in enumerate(COLS):
        g = sm(0, 1, v["n"] * 1.6 - .6 * k / len(COLS)); x = -6.05 + k * .576; n = int(np.ceil(h * g / .20))
        if g > .02: glow(c, x, -2.9 + h * g, .7, INK, .16 * v["a"])
        for j in range(n): box(c, x, -2.9 + (j + .5) * .20, .44, .16, .03, "#D5D9E4", (.45 + .5 * j / 25) * v["a"])
def Columns(): return Painted(columns, live=False, a=1., n=0.)


def ask(m, c, v):
    """One long wrong answer, and the checker, who only looks at its end."""
    a = v["a"]; n = v["n"]; u = min(.95, 12.7 / n); x0 = -6.4; X = x0 + (n - .5) * u; strip(c, x0, -2.25, n, u, 1.45, .55, 1., False, a, mark=v["look"])
    calculator(c, 4.9, 1.05, 3.5, 0., a, v["bad"])
    if v["look"] > .01:
        b = (4.9, -.75); c.move_to(b[0] - .25, b[1]); c.line_to(X - .5 * u, -1.45); c.line_to(X + .5 * u, -1.45); c.line_to(b[0] + .25, b[1]); c.close_path(); ink(c, INK, .16 * v["look"] * a); c.fill()


class Longer(VoiceScene):
    T, sid = T, "s01_longer"
    def construct(self):
        K = Columns(); k0 = label("R1-Zero", -4.6, 2.7, 60, INK, "BOLD"); tg = tag(); self.add(K); self.play(FadeIn(k0), FadeIn(tg), K.to("n", .05, rate_func=linear), run_time=.4); self.play(K.to("n", 1., rate_func=linear), run_time=self.left("a1", "small", d=-.6))
        self.on("a1", "small", d=-.55); R = Real(a=0.); self.add(R); src = source("Liu et al. 2025, Figure 5"); self.play(K.to("a", 0.), FadeOut(k0), FadeOut(tg), R.to("a", 1.), run_time=.5); self.remove(K); sc = label("score", -5.75, 2.35, 44, INK, "BOLD"); pc = VGroup(*[label(f"{p}%", -5.5, -2.55 + p / 26 * 4.9 - .12, 40, SOFT) for p in (10, 20)]); q = VGroup(plate("a small model", 2.0, .15, 72, INK, EDGE), plate("maths problems, GRPO", 2.0, -1.55, 52, SOFT, EDGE)); self.play(FadeIn(q[0], shift=UP * .2), FadeIn(src), FadeIn(sc), FadeIn(pc), R.to("s", 5., rate_func=linear), run_time=.35); self.play(R.to("s", 12., rate_func=linear), run_time=self.left("a1", "math", d=-.2)); self.play(FadeIn(q[1], shift=UP * .2), R.to("s", 15., rate_func=linear), run_time=.4); self.play(R.to("s", 24., rate_func=linear), run_time=self.left("b1", d=-.05))
        # ---- the score
        self.play(FadeOut(q), R.to("s", 34., rate_func=linear), run_time=1.0); self.play(R.to("s", 144., rate_func=linear), run_time=self.left("b1", "the", d=.1)); 
        R.set(big=1.); lr = label("right", -5.75, -1.25, 44, COIN, "BOLD"); lw = label("wrong", -5.82, -1.85, 42, REDDISH, "BOLD"); self.play(R.to("up", 1.), R.to("ga", 1.), FadeOut(pc), FadeIn(lr), sc.animate.move_to([-5.75, 2.55, 0]), run_time=.55)
        self.play(R.to("g", 144., rate_func=rate_functions.ease_out_quad), run_time=self.left("b1", "more", d=.1)); g1 = label("445 tokens", 2.9, -1.25, 64, COIN, "BOLD"); self.go(FadeIn(g1, shift=LEFT * .2), t=.4)
        self.on("b1", "but", d=-.35); self.play(R.to("big", 0.), lr.animate.move_to([-5.75, .76, 0]), g1.animate.scale(.72).move_to([.15, .745, 0]), run_time=.5); self.play(R.to("ra", 1.), FadeIn(lw), run_time=.4); self.on("b1", "thousand", d=-.4); r0 = label("960", -1.25, -3.62, 42, INK, "BOLD"); self.go(FadeIn(r0), t=.3); self.play(R.to("r", 144., rate_func=linear), run_time=self.left("b1", "length", d=.2)); r1 = label("1,980", 5.85, -1.85, 48, REDDISH, "BOLD"); self.go(FadeIn(r1, shift=LEFT * .2), t=.35)
        self.on("b1", "score", 1, d=-.2); self.play(R.to("hot", 1.), run_time=.5)
        # ---- who?
        self.on("c1", d=-.1); Q = Painted(ask, live=False, a=0., n=9., look=0., bad=0.); self.add(Q); self.play(R.to("a", 0.), Q.to("a", 1.), *[FadeOut(m) for m in (sc, lr, lw, g1, r0, r1, src)], run_time=.5); self.remove(R)
        self.on("c1", "looks", d=-.1); self.play(Q.to("look", 1.), run_time=.5); self.on("c1", "wrong", d=-.1); self.play(Q.to("bad", 1.), run_time=.25); p = VGroup(plate("paid for length: 0", -2.75, .95, 66, INK, COIN)); self.on("c1", "doesnt", d=-.1); self.go(FadeIn(p, scale=.95), t=.4)
        self.on("c1", "so", d=0.); self.play(Q.to("look", .4), Q.to("n", 36., rate_func=linear), run_time=3.3); w = label("?", 2.3, .2, 150, GOLD, "BOLD"); self.play(FadeIn(w, scale=1.3), run_time=.4)
        self.until(END - 4.2); self.play(*[FadeOut(m) for m in (p, w)], Q.to("a", 0.), run_time=.4); self.remove(Q); W = Wall(t=0., paint=1., a=.62, up=0., top=3.7, low=-3.7); self.add(W); h = title("Fixing GRPO", y=-.35, size=122); hv = RoundedRectangle(width=11.9, height=2.5, corner_radius=.3, stroke_color=REDDISH, stroke_width=2.5, fill_color=BG, fill_opacity=.90).set_z_index(24); self.play(FadeIn(hv), FadeIn(h), W.to("t", 260., rate_func=linear), run_time=3.0); self.finish(END)
