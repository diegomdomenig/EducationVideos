"""7.6, scene 8: a small division, a silent checker, and a coin."""
from kit import *

T = dict(a1=0.5, b1=7.6, c1=19.3)
END = 28.9
MUSIC = [(0, .4), (8, .35), (20, .3), (24, .7), (28, .5)]


PX, PY = -5.1, 2.36
def over(m, c, v):
    """The checker beside its two lines of text, and the coin that takes its place. Its lamp stays dark"""
    a = v["a"]; calculator(c, PX, PY, 2.35, 0., a * (1 - v["gone"])); k = v["coin"] * a
    if k > .01: glow(c, PX, PY, 2.8, GOLD, .32 * k); coin(c, PX, PY + 3.0 * (1 - sm(0, 1, v["coin"])), 1.02, k, float(np.cos(v["spin"])))


class Unasked(VoiceScene):
    T, sid = T, "s08_unasked"
    def construct(self):
        W = Wall(t=0., paint=1., up=0., top=.95, low=-2.62, a=0.); g = W.ruler(); self.add(W); f = VGroup(plate("grade", -4.6, 2.35, 72, INK, EDGE), label("÷", -2.55, 2.05, 80, INK, "BOLD")); L = plate("length", -.4, 2.35, 72, REDDISH, WRONG); tg = tag(); self.play(W.to("a", 1.), FadeIn(f[0]), FadeIn(tg), run_time=.4); self.add(g); self.play(W.to("t", 45., rate_func=linear), run_time=self.left("a1", "was", d=0.)); L.shift(RIGHT * 9); self.add(L)
        self.play(L.animate.shift(LEFT * 9), FadeIn(f[1]), W.to("t", 53., rate_func=linear), run_time=.5); self.play(swell(VGroup(L), 1.1), W.to("t", 78., rate_func=linear), run_time=self.left("a1", "somebody", d=0.)); q = plate("to be fair", 4.5, 2.35, 64, SOFT, EDGE); self.play(W.to("t", 95., rate_func=linear), run_time=self.left("a1", "to", 1, d=-.2)); self.play(FadeIn(q), W.to("t", 108., rate_func=linear), run_time=.8); self.play(W.to("t", 118., rate_func=linear), run_time=self.left("b1", d=-.2))
        # ---- the wall grows on, and the checker's lamp stays dark
        O = Painted(over, live=False, a=0., gone=0., coin=0., spin=0.); self.add(O); self.play(*[FadeOut(m) for m in (f, L, q)], O.to("a", 1.), W.to("t", 128., rate_func=linear), run_time=.5); self.play(W.to("t", 178., rate_func=linear), run_time=self.left("b1", "checker", d=0.)); n1 = typed(["the checker: right or wrong"], -3.3, 2.5, 50, .5, INK, "BOLD"); self.play(FadeIn(n1), W.to("t", 186., rate_func=linear), run_time=.35); n2 = typed(["about length: not a word"], -3.3, 1.62, 50, .5, REDDISH, "BOLD"); self.play(FadeIn(n2), W.to("t", 200., rate_func=linear), run_time=.45); self.play(W.to("t", 305., rate_func=linear), run_time=self.left("b1", "so", d=0.))
        n3 = typed(["not everything comes", "from the reward"], -3.3, 2.55, 62, .98, GOLD, "BOLD"); self.play(FadeOut(n1), FadeOut(n2), FadeIn(n3), W.to("t", 318., rate_func=linear), run_time=.45); self.play(W.to("t", 400., rate_func=linear), run_time=self.left("c1", d=0.))
        # ---- the coin
        n4 = typed(["how much of it does?"], -3.3, 2.05, 66, .5, GOLD, "BOLD"); self.play(FadeOut(n3), FadeIn(n4), W.to("drift", .6, rate_func=linear), run_time=.4); self.play(W.to("drift", 1.6, rate_func=linear), run_time=self.left("c1", "taking", d=0.)); self.play(O.to("gone", 1.), W.to("drift", 2.2, rate_func=linear), run_time=.6); self.play(W.to("drift", 2.4, rate_func=linear), run_time=self.left("c1", "tossing", d=-.2, least=.1)); self.play(O.to("coin", 1.), O.to("spin", 3 * TAU, rate_func=linear), W.to("drift", 4., rate_func=linear), run_time=1.6)
        e = ending("Next:", "Does Reinforcement Learning", "Teach Anything New?", size=62); self.play(*[FadeOut(m) for m in (n4, tg, g)], W.to("a", 0.), O.to("a", 0.), run_time=.4); self.remove(W, O); K = Painted(lambda m, c, v: coin(c, 0, -2.75, .62, v["a"], float(np.cos(v["spin"]))), live=False, a=0., spin=0.); self.add(K); self.play(FadeIn(e), K.to("a", 1.), K.to("spin", TAU, rate_func=linear), run_time=1.2); self.play(K.to("spin", 4 * TAU, rate_func=linear), run_time=max(.5, END - .45 - self.renderer.time)); self.finish(END)
