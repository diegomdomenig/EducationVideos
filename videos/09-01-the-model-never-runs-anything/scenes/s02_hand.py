"""9.1, scene 2: the hand."""
from kit import *

T = dict(a1=0.4, b1=11.5, c1=24.6, d1=39.9, e1=52.2)
END = 65.6
MUSIC = [(0, .4), (10, .45), (16.5, .35), (19, .85), (24, .5), (40, .6), (51, .45), (60, .6)]


class Hand(S):
    T, sid = T, "s02_hand"
    def construct(self):
        SHOWN = {1: Word("4817 × 362", 50), 2: Word("1743754", 62)}; ROW = [Word("calculator   4817 × 362", 60, "#33240F"), Word("done", 60, "#33240F")]; fly = Tile("4817 × 362", "k", 50)
        def desk(m, c, v):
            program(m, c, 10.97, 1.76, v["now"], k=1.14); s = int(round(v["line"])); calculator(c, 16.68, 2.10, .98, SHOWN.get(s), 1., v["press"]); record(c, 13.1, -2.92, 10.6, 2.85, ROW, v["show"] * 2)
            u = v["gone"]
            if 0 < u < 1: x = mix(.6, 16.68, ease(0, 1, u)); y = mix(-2, 3.55, ease(0, 1, u)) + 1.2 * np.sin(np.pi * u); glow(c, x, y, 2.6, WARM, .4); paint_tile(c, fly, x, y, 1. - .15 * u, clip(8 * u) * clip(8 * (1 - u)), 0., 1.)
        W = World(SUM(), RES, REQ, desk=desk, n=6.); il = tag(); self.add(W, il); u = self
        self.play(W.to("n", 11, rate_func=linear), run_time=u.left("a1", "and", d=-.1)); u.on("a1", "marker", d=-.5); self.play(W.to("n", 12, rate_func=linear), run_time=.75); u.on("a1", "calculator", d=-.5); self.play(W.to("n", 13, rate_func=linear), run_time=.8); u.on("a1", "sum", d=-.75); self.play(W.to("n", 16, rate_func=linear), run_time=1.3); self.play(W.to("n", 17, rate_func=linear), run_time=.9)
        # ---- the markers are ours
        self.until(self.T["b1"] - .2); self.play(W.to("pan", 1.75), W.to("tx", -9.9), run_time=.6); W.set(seek=12.); self.on("b1", "2", d=-.2); self.play(W.to("look", 1), run_time=.25); self.on("b1", "markers", d=-.0); self.play(W.to("seek", 17), run_time=.3)
        P = VGroup(*[VGroup(plate(a, 2.75, y, 50, INK, EDGE), label(b, -4.1, y - .20, 50, SOFT).set_z_index(21)) for a, b, y in (("<|call|>", "OpenAI", 3.0), ("<|tool_call_end|>", "Kimi K2", 1.45), ("</tool_call>", "Hermes", -.10))]); self.on("b1", "every", d=-.2); self.play(LaggedStart(*[FadeIn(p, shift=LEFT * .4) for p in P], lag_ratio=.45), run_time=1.5)
        self.on("b1", "what", d=-.35); self.play(FadeOut(P), W.to("look", 0), run_time=.3); self.play(W.to("pan", 0), W.to("tx", 0), run_time=.6); self.on("b1", "2nd" if False else "stops", d=-.35); self.play(W.to("flow", 0), W.to("span", 1), run_time=.6)
        # ---- the shot to remember
        self.until(self.T["c1"] - 5.45); self.play(W.to("touch", 1, rate_func=linear), run_time=1.9); W.set(touch=0.); self.wait(.15); self.play(W.to("grip", 1, rate_func=linear), run_time=2.7); W.set(n=18., grip=0.)
        # ---- the same from outside
        self.until(self.T["c1"] - .35); self.play(FadeOut(il), *W.many(**CLOSE, out=1, bx=OUTSIDE[0], by=OUTSIDE[1]), run_time=1.5); self.play(W.to("n", 17), W.to("now", 0), run_time=.5)
        self.on("c1", "marker", d=-.2); W.set(seek=17.); self.play(W.to("look", 1), W.to("span", .55), run_time=.35); self.on("c1", "stops", d=-.25); self.play(W.to("now", 1), W.to("look", 0), W.to("span", 1), run_time=.35); self.on("c1", "copies", d=-.2); self.play(W.to("now", 2), W.to("gone", 1, rate_func=linear), run_time=1.0); W.set(gone=0., line=1.)
        self.on("c1", "works", d=-.1); self.play(W.to("press", 1, rate_func=linear), run_time=1.2); W.set(press=0., line=2.); self.on("c1", "puts", d=-1.4); self.play(W.to("grip", 1, rate_func=linear), Succession(W.to("now", 3), run_time=.5), run_time=2.7); W.set(n=18., grip=0.); self.play(W.to("show", 1, rate_func=linear), run_time=.5)
        self.on("c1", "number", d=-.2); W.set(seek=18.); self.play(W.to("look", 1), run_time=.4)
        # ---- as if nothing had happened
        self.on("d1", "program", d=-.2); self.play(W.to("now", 4), W.to("look", 0), run_time=.4); self.on("d1", "go", d=-.1); self.play(*W.many(cx=0, cy=0, z=1, pan=0, tx=0, out=0, flow=1, span=0), run_time=1.1); self.on("d1", "every", d=-.1); self.play(W.to("n", 18.5, rate_func=linear), run_time=self.left("d1", "whatever")); self.play(W.to("n", 19, rate_func=linear), run_time=1.2)
        self.on("d1", "strip", 2, d=-.2); W.set(seek=18.); self.play(W.to("look", 1), run_time=.3); self.on("d1", "so", d=-.2); self.play(W.to("look", 0), run_time=.25); self.play(W.to("n", 21, rate_func=linear), run_time=self.left("d1", "happened", d=.3))
        # ---- the front of the strip
        Q = World(tiles("You|are|a|helpful|assistant|.", "s") + tiles("You|have|a|calculator|.", "s") + tiles("To|use|it|,|write|:", "s") + ask("…"), None, range(17, 20), [range(0, 6), range(6, 11), range(11, 20)], pitch=2.3, most=1.12, tw=0., fold=1., strip=1., n=6.); self.until(self.T["e1"] - .3); self.swap([W], [Q], t=.55); self.play(Q.to("n", 11, rate_func=linear), run_time=self.left("e1", "calculator", d=.2)); self.play(Q.to("n", 20, rate_func=linear), run_time=1.6)
        self.on("e1", "you", d=-.2); W2 = [Q.to("look", 1)]; Q.set(seek=1.); self.play(*W2, run_time=.2); self.play(Q.to("seek", 6, rate_func=linear), run_time=1.2)
        # ---- what it's called
        H = World(SUM(), RES, REQ, desk=None, n=21., z=.60, cy=.05, out=1.); self.on("e1", "whole", d=-.35); self.play(Q.to("look", 0), run_time=.12); self.swap([Q], [H], t=.5); t = big("tool use", 0, 3.12, 66); self.on("e1", "tool", d=-.2); self.play(FadeIn(t, shift=DOWN * .15), run_time=.35); m1 = plate("the model", 0, .95, 50, INK, INK); self.on("e1", "around", d=-.1); self.play(FadeIn(m1), run_time=.3); m2 = plate("the harness", 0, -2.95, 52, WARM, WARM, "#2B2117"); self.on("e1", "harness", d=-.25); self.play(FadeIn(m2, scale=1.15), H.to("out", 2.2), run_time=.4); self.close(END)
