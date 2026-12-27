"""9.1, scene 7: once more, and the question for 9.2."""
from kit import *

T = dict(a1=0.6, b1=9.3)
END = 25.2
MUSIC = [(0, .6), (4, .85), (9, .5), (18, .35), (21, .7)]


class Again(S):
    T, sid = T, "s07_again"
    def construct(self):
        W = World(SUM(), RES, REQ, [range(0, 6), *ROWS], pitch=1.95, most=.98, tw=0., strip=1., fold=1., n=9., by=-6.2); self.add(W); il = tag(); self.add(il); self.play(W.to("n", 17, rate_func=linear), run_time=1.4)
        self.on("a1", "asked", d=-.4); self.play(W.to("span", 1), run_time=.35); self.on("a1", "ordinary", d=-.5); self.play(W.to("grip", 1, rate_func=linear), run_time=2.7); W.set(n=18., grip=0.); self.on("a1", "passed", d=-.5); self.play(W.to("n", 21, rate_func=linear), W.to("span", 0), run_time=.9); W.set(seek=7.); self.play(W.to("look", 1), run_time=.2); self.play(W.to("seek", 21, rate_func=linear), run_time=1.5); self.play(W.to("look", 0), run_time=.2)
        # ---- the slip says something else
        V = World(tiles("Run|my|program|.", "u") + ask("run", "my program") + [Tile("error in line 12", "r"), Tile("fix it")], 8, range(4, 8), n=4.); self.until(self.T["b1"] - .3); self.swap([W], [V], t=.5); self.play(V.to("n", 8, rate_func=linear), run_time=1.8); self.play(V.to("span", 1), V.to("flow", 0), run_time=.3); self.on("b1", "slip", d=-1.4); self.play(V.to("grip", 1, rate_func=linear), run_time=3.3); V.set(n=9., grip=0.)
        self.on("b1", "reads", d=-.3); self.play(V.to("flow", 1), V.to("span", 0), run_time=.3); V.set(seek=5.); self.play(V.to("look", 1), run_time=.2); self.play(V.to("seek", 9, rate_func=linear), run_time=1.4); self.on("b1", "now", d=-.3); V.set(hx=9.5, hy=-3.2, ha=1., pose=1., bx=15.5, by=-6.); self.play(V.to("look", 0), V.to("blink", 1), run_time=.4); self.play(V.to("hx", 5.0), V.to("hy", -.3), run_time=1.0); self.until(self.T["b1"] + 11.9); t = plate("Next: The Loop", 0, 1.35, 84, INK, WARM); self.play(FadeIn(t, shift=DOWN * .15), run_time=.4); self.close(END)
