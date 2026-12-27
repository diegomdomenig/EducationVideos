"""9.5, scene 1: sixteen moves, one coin."""
from kit import *

T = dict(a1=0.4, a2=8.0, b1=18.1, c1=22.3, c2=32.8)
END = 40.0
MUSIC = [(0, .5), (12, .45), (17.5, .7), (20, .2), (24, .35), (34, .5), (39, .7)]
MV = [("look", "look", "kitchen", "lamp off", "hall", "lamp off", "lamp on", "lamp off", "bedroom", "lamp off", "look", "hall", "living room", "look", "lamp off", "good night")][0]


class Moves(Painted):
    """The sixteen moves as tiles, in four rows of four. hang 0..1: the coin hovers beside them and a light tries one after the other. grow 0..1: the row shrinks and hundreds more appear on both sides."""
    def __init__(self, **v): self.w = [[Word(q, 48) for q in s.split()] for s in MV]; super().__init__(Moves.paint, -4, **(dict(n=0., hang=0., grow=0., lit=0.) | v))
    def paint(self, c, v):
        g, t = ease(0, 1, v["grow"]), self.time
        if g < .5:
            o = 1 - 2 * g; sc = 1 - 1.2 * g
            for i, W in enumerate(self.w):
                f = ease(0, 1, v["n"] - i)
                if f < .01: continue
                x, y = (-5.2 + 2.75 * (i % 4)) * sc, (2.85 - 1.72 * (i // 4)) * sc - .4 * (1 - f); hot = max(0., 1 - abs((6 * t - i + 8) % 16 - 8) / 1.6); box(c, x, y, 2.60 * sc, 1.56 * sc, .14, mix(rgb(PANEL), rgb("#6A5A2C"), .7 * hot * v["hang"]), f * o, mix(rgb(EDGE), rgb(COIN), hot * v["hang"]), .045)
                [q.draw(c, x, y + (len(W) - 1) * .34 * sc - .68 * j * sc, min(1., 2.3 / q.w) * sc, f * o) for j, q in enumerate(W)]
            if v["hang"] > .01: coin(c, 5.58, .27 + .25 * np.sin(2.1 * t), .95 * v["hang"], o, 1.3 * t)
        else:
            o = 2 * g - 1; N = 420; r = np.random.default_rng(2).random(N); lines = 9; cols = 47
            for i in range(N):
                a = clip(o * 5 - 4 * (i / N))
                if a > .01: row, col = divmod(i, cols); y = 2.95 - .72 * row; x = -6.6 + 13.2 * (col + .5) / cols; box(c, x, y, .235, .52, .05, "#3A4154" if r[i] < .5 else "#F1E4C6", a * (.9 if r[i] < .5 else .8))
            coin(c, 5.75, -3.15, .55 * clip(o * 2 - 1), 1., 1.2 * t)


class Coin(S):
    T, sid = T, "s01_coin"
    def construct(self):
        H = House(a=0.); il = tag("our toy, calculated"); self.add(H); self.play(H.to("a", 1), FadeIn(il), H.to("fx", -.5), run_time=.35)
        # ---- the evening of the toy, compressed to the words
        self.play(H.to("fx", .9), run_time=1.6); self.play(H.to("fx", .1), run_time=1.0); self.on("a1", "looks", d=-.1); self.play(H.to("fx", -.9), run_time=.8); self.on("a1", "goes", d=-.1); self.play(*go(H, "kitchen"), run_time=.95); self.on("a1", "out", 2, d=-.3); self.play(H.to("arm", 1.), run_time=.2); self.play(*lamp(H, "kitchen"), run_time=.2); self.play(H.to("arm", 0.), run_time=.2)
        self.play(*go(H, "hall"), run_time=self.left("a2", "one", d=.1)); self.on("a2", "hall", d=-.1); self.play(H.to("arm", 1.), *lamp(H, "hall"), run_time=.25); self.on("a2", "on", d=0.); self.play(*lamp(H, "hall", 1.), run_time=.2); self.on("a2", "off", d=0.); self.play(*lamp(H, "hall"), run_time=.2); self.play(H.to("arm", 0.), run_time=.2)
        self.play(H.to("fx", .68), run_time=.25); self.play(H.to("fy", .92), run_time=.5); self.play(*lamp(H, "bedroom"), run_time=.2); self.play(H.to("fx", .68), H.to("fy", -2.62), run_time=.45); self.play(*go(H, "living"), run_time=.55); self.play(*lamp(H, "living"), run_time=.2)
        self.on("a2", "windows", d=-.35); self.play(H.to("front", 1.), H.to("who", 0.), run_time=.7); self.play(H.to("k", 1.13), H.to("hy", .10), run_time=self.left("a2", "down", d=-.45)); self.play(H.to("coin", 1., rate_func=linear), run_time=1.5)
        # ---- which one?
        M = Moves(a=0., n=0.); self.on("a2", "drops", d=.55); self.swap([H], [M], t=.4); self.play(M.to("n", 16., rate_func=linear), run_time=1.3); self.play(M.to("hang", 1.), run_time=.4); self.on("c1", "but", d=-.2); il2 = tag(); self.play(M.to("grow", .5, rate_func=linear), FadeOut(il), run_time=.35); self.play(M.to("grow", .62, rate_func=linear), FadeIn(il2), run_time=.35); self.play(M.to("grow", 1., rate_func=linear), run_time=self.left("c1", "worked", d=-.2))
        self.until(self.T["c2"] + 3.95); ti = VGroup(label("Practice Worlds", 0, .15, 104, INK, "BOLD"), label("training agents", 0, -1.15, 56, SOFT)).set_z_index(25); self.out(M, il2, t=.2); self.play(FadeIn(ti, scale=1.04, rate_func=rush_from), run_time=.35); self.close(END)
