"""5.7, scene 9: two answers to the opening question, and games that go stale."""
from kit import *

T = dict(a1=0.6, b1=8.7, c1=20.3)
END = 26.8
MUSIC = [(0, .6), (8.6, .5), (19, .3), (22.8, .8)]
_r = np.random.default_rng(9); WALL = [int(_r.integers(27)) if k % 3 else WIN for k in range(84)]; STAR = 39


def glyph(c, x, y, w, h, leaf, color, a=1., lw=.035):
    nx, lx = x + ((leaf // 3) - 4) * w / 9, x + (leaf - 13) * w / 27; stroke(c, [(x, y - h / 2), (nx, y), (lx, y + h / 2)], lw, color, a); disc(c, lx, y + h / 2, lw * 1.7, color, a)


def wall(m, c, v):
    """Finished games. old: they go grey, from the left. new: fresh ones, drawn one after the other. star: one of the old ones glows."""
    a = v["a"]
    for k, leaf in enumerate(WALL):
        i, j = k % 14, k // 14; x, y = -6.0 + .923 * i, 2.95 - 1.18 * j; g = float(ease(0, 1, np.clip(v["old"] * 1.6 - .6 * i / 13, 0, 1))); col = rgb(COIN if leaf == WIN else "#E8EBF3") * (1 - g) + rgb("#9AA4BE") * g; s = v["star"] if k == STAR else 0
        if s > .01: glow(c, x, y, 1.6, COIN, .9 * s * a); col = col * (1 - s) + rgb(COIN) * s
        glyph(c, x, y, .84, .84 * (1 + .25 * s), leaf, col, a * (1 - .75 * v["fade"] * (1 - s)), .080 + .03 * s)


class Yesterday(VoiceScene):
    T, sid = T, "s09_yesterday"
    def construct(self):
        C = Climb(); m1, m2, W22 = label("5 × 3", -4.25, -.35, 92, INK, "BOLD").set_z_index(7), label("+ 7", 1.35, 1.85, 92, INK, "BOLD").set_z_index(7), big(22, PC[0], PC[1], 1.7, COIN).set_z_index(6); self.play(FadeIn(C), FadeIn(m1), FadeIn(m2), run_time=.3); self.play(C.to("u", 2.), run_time=max(.8, self.left("a1", "player", d=-.75)), rate_func=linear); self.play(FadeIn(W22, scale=.7), C.to("gold", 1.), run_time=.25)
        G = Flight(x=-3.45, w=1.9, g=.18, show=0.); K = Flight((3, 27, 27), x=3.45, w=1.9, g=.18, show=0.); lg = label("guessing", -5.05, 2.95, 48, INK, "BOLD"); lk = VGroup(label("knows", 1.30, 2.95, 40, COIN, "BOLD"), label("the end", 1.30, 2.42, 40, COIN, "BOLD"))
        self.play(FadeOut(C), *[FadeOut(m) for m in (m1, m2, W22)], run_time=.25); self.add(G, G.text); self.play(FadeIn(lg), G.to("show", 3.), run_time=.9); self.on("a1", "plus", d=-.2); self.go(Indicate(G.creds[1], color=INK, scale_factor=1.3), t=.6); self.add(K, K.text); self.play(FadeIn(lk), K.to("show", 3.), run_time=.9); self.on("a1", "5", d=-.2); self.go(Indicate(K.creds[0], color=INK, scale_factor=1.12), t=.7); lo = VGroup(lg, lk)
        # ---- the player changes
        self.until(self.T["b1"] - .7); t = Tree(gold=1., a=0.); L = t.labels(); self.add(t); self.play(G.to("a", 0.), K.to("a", 0.), *[FadeOut(m) for m in (G.text, K.text, lo)], t.to("a", 1.), *[FadeIn(m) for m in L], run_time=.5); self.remove(G, K); [t.shoot(t.time + .25 * k, 1.0, j) for k, j in enumerate((4, 6, 19, 12, 25))]
        self.on("b1", "step", d=-.5); st = plate("one step of training", 4.15, -2.05, 40, COIN); self.play(t.policy(tickets(4)), FadeIn(st), run_time=1.5)
        self.on("b1", "strictly", d=-.2); W = Painted(wall, live=False, a=0., old=0., star=0., fade=0.); self.add(W); self.play(t.to("a", 0.), *[FadeOut(m) for m in (*L, st)], W.to("a", 1.), run_time=.5); self.remove(t); self.on("b1", "out", d=-.6); self.play(W.to("old", 1.), run_time=1.5); od = plate("out of date", 0, 0, 96, INK); self.play(FadeIn(od, scale=.9), run_time=.35); self.on("b1", "expensive", d=-.3); ex = plate("new games are expensive", 0, 0, 76, COIN); self.play(FadeOut(od), FadeIn(ex), run_time=.35)
        # ---- one of the old games
        self.until(self.T["c1"] - .1); self.play(FadeOut(ex), W.to("star", 1.), run_time=.9); self.until(self.T["c1"] + 3.2); nx = title("Next:", "Small Steps", y=.75, size=92); self.play(W.to("fade", 1.), W.to("star", 0.), FadeIn(nx), run_time=.6); self.finish(END)
