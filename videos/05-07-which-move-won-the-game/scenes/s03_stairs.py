"""5.7, scene 3: a game is a staircase, and the credit of a move is its step."""
from kit import *

T = dict(a1=0.6, b1=17.7, c1=25.9, d1=37.6, e1=48.4, f1=58.6)
END = 68.3
MUSIC = [(0, .5), (17.6, .7), (25.8, .4), (37.5, .5), (45.4, .1), (48.4, .8), (58.5, .5)]


def risk(m, c, v):
    """What a blind player does from the middle column: one way up, two ways down."""
    if v["risk"] < .01: return
    X = m.col(1), m.col(2); a = v["risk"] * v["a"]; y = m.y(9) + .28; light(c, X[0] + 1.2, y, .2, INK, a); arrow(c, (X[0] + 1.2, y + .2), (X[1] - 1.75, m.y(24)), .11, COIN, a, .5)
    for dx in (0, .62): arrow(c, (X[0] + 1.25 + dx * .4, y - .05), (X[1] - 1.72 + dx, m.y(0) + .15), .11, WRONG, a, .5)


def pillars(m, c, v):
    a = v["a"]; F, U, w = Flight.FLOOR, Flight.U, 3.0; b = v["b"]
    slabs(c, -2.6, F + 5.5 * U * 0, w, U, 0, 8 * v["p"], COIN, a); slabs(c, -2.6, F + .10, w, U, 8, 8 + 18 * v["q"], "#FFEFB0", a)
    if b > .01: slabs(c, 2.6, F, w, U, 1, 1 + 26 * b, COIN, a); slabs(c, 2.6, F, w, U, 0, 1, OLD, a); dashed(c, (-4.1, F + U * 27), (4.1, F + U * 27), .035, INK, .7 * b * a)
    stroke(c, [(-4.3, F - .04), (4.3, F - .04)], .05, EDGE, a)


class Stairs(VoiceScene):
    T, sid = T, "s03_stairs"
    def construct(self):
        F = Flight(show=0., cr=0., risk=0., extra=risk); self.add(F, F.text); F.set(a=0.)
        t = Tree(gold=1., dim=.6); L = t.labels(); V = value_plates(t); root = plate("start: 1", 4.4, -2.25, 60, COIN); self.play(FadeIn(t), FadeIn(L[0]), FadeIn(L[2]), FadeIn(V), FadeIn(root), run_time=.4); self.on("a1", "staircase", d=-.5); self.play(*[FadeOut(m) for m in (L[0], L[2], V, root)], t.to("a", 0.), F.to("a", 1.), F.to("show", 1.), run_time=.5); self.remove(t)
        self.on("a1", "9", d=-.35); self.play(F.to("show", 2.), run_time=.5); self.on("a1", "27", d=-.4); self.play(F.to("show", 3.), run_time=.7); F.set(c1=0., c2=0., cr=1.); F.set(cr=0.)
        self.on("a1", "8", d=-.4); F.set(c2=0., c1=1.); self.play(F.to("cr", 1.), run_time=.5); self.on("a1", "18", d=-.4); self.play(F.to("c2", 1.), run_time=.5); self.on("a1", "credit", d=-.2); cr = plate("credit = the step", -3.6, 3.0, 54, COIN); self.go(FadeIn(cr), t=.35); self.on("a1", "changed", d=-.2); self.go(Indicate(F.creds, color=COIN, scale_factor=1.15), t=.7)
        self.on("a1", "advantage", d=-.3); ad = plate("advantage", -3.6, 3.0, 66, COIN); self.play(FadeOut(cr), FadeIn(ad), run_time=.35)
        # ---- why the plus gets more
        self.on("b1", "more", d=-.3); self.go(Indicate(F.creds[1], color=COIN, scale_factor=1.3), t=.6); self.on("b1", "find", d=-.2); self.go(Indicate(F.creds[0], color=COIN, scale_factor=1.3), t=.6); self.on("b1", "blindly", d=-.4); self.play(F.to("risk", 1.), FadeOut(ad), run_time=.4); no = plate("2 times out of 3", -3.6, 3.0, 54, WRONG); self.on("b1", "2", d=-.2); self.go(FadeIn(no), t=.3)
        # ---- 8 + 18 = 27 - 1
        self.until(self.T["c1"] - .1); P = Painted(pillars, live=False, a=0., p=0., q=0., b=0.); self.add(P); self.play(F.to("a", 0.), FadeOut(F.text), FadeOut(no), P.to("a", 1.), P.to("p", 1.), run_time=.6); self.remove(F); y = lambda n: Flight.FLOOR + Flight.U * n
        l8 = label("8", -5.0, y(4) - .3, 76, COIN, "BOLD"); l18 = label("18", -5.0, y(17) - .3, 76, "#FFEFB0", "BOLD"); self.play(FadeIn(l8), P.to("q", 1.), FadeIn(l18), run_time=.7); s26 = label("26", -2.6, -3.25, 84, INK, "BOLD"); self.on("c1", "26", d=-.2); self.go(FadeIn(s26, scale=.8), t=.3)
        self.on("c1", "27", d=-.3); s27 = label("27 − 1", 2.6, -3.25, 84, INK, "BOLD"); self.play(P.to("b", 1.), FadeIn(s27[:2]), run_time=.6); self.on("c1", "1", d=-.2); e = label("expected", 5.55, y(.5) - .12, 38, SOFT); self.play(FadeIn(s27[2:]), FadeIn(e), run_time=.35); self.on("c1", "better", d=-.2); b = label("better than expected", 0, 3.18, 58, COIN, "BOLD"); self.go(FadeIn(b), t=.35); self.on("c1", "share", d=-.2); self.go(Indicate(VGroup(l8, l18), color=INK, scale_factor=1.2), t=.8)
        # ---- a lost game
        self.until(self.T["d1"] - .1); W = Flight(x=-3.45, w=1.9, g=.18, a=0.); Q = Flight((1, 9, 0), ("start", "5 × 3", "15 − 7"), x=3.45, w=1.9, g=.18, show=0., cr=0., a=0.); hw, hl = plate("won", -5.3, 3.1, 50, COIN), plate("lost", 1.6, 3.1, 50, WRONG); self.add(W, Q); self.play(P.to("a", 0.), *[FadeOut(m) for m in (l8, l18, s26, s27, e, b)], W.to("a", 1.), FadeIn(W.text), FadeIn(hw), run_time=.5); self.remove(P)
        self.on("d1", "lost", d=-.2); Q.set(a=1.); self.add(Q.text); self.go(FadeIn(hl), t=.3); self.on("d1", "starts", d=-.2); self.play(Q.to("show", 2.), run_time=1.0); self.on("d1", "subtracts", d=-.2); q = VGroup(label("?", 3.45, Q.y(9) + .3, 100, COIN, "BOLD"), label("?", 5.53, Q.y(9) + .3, 100, COIN, "BOLD")); sub = label("15 − 7", 5.53, -2.80, 46, "#D3D8E4"); self.go(FadeIn(sub), t=.3); self.on("d1", "credit", d=-.2); self.go(FadeIn(q, scale=.7), t=.35); self.wait(.3); self.go(Indicate(q[0], color=INK), t=.7); self.go(Indicate(q[1], color=INK), t=.7)
        # ---- praise and blame
        self.until(self.T["e1"] - .1); Q.set(c2=0.); self.play(FadeOut(q[0]), Q.to("cr", 1.), run_time=.4); self.on("e1", "minus", d=-.25); self.play(FadeOut(q[1]), Q.to("show", 3.), run_time=.35); self.remove(sub); self.play(Q.to("c2", 1.), run_time=.3)
        self.on("e1", "comes", d=-.2); s = plate("8 − 9 = −1", 4.4, 1.45, 54, WRONG); self.go(FadeIn(s), t=.3); self.on("e1", "blame", d=-.2); self.go(Indicate(Q.creds[1], color=WRONG, scale_factor=1.4), t=.8); self.on("e1", "spoiled", d=-.2); self.go(Indicate(Q.creds[1], color=WRONG, scale_factor=1.4), t=.8)
        # ---- 5 + 3
        self.until(self.T["f1"] - .1); R = Flight((1, 0, 0), ("start", "5 + 3", "8 + 7"), x=3.45, w=1.9, g=.18, a=0., show=1.); h3 = plate("lost at once", 2.6, 3.1, 50, WRONG); self.add(R); self.play(W.to("a", 0.), FadeOut(W.text), FadeOut(hw), FadeOut(s), Q.to("x", -3.45), hl.animate.shift(LEFT * 6.9), run_time=.6); self.play(R.to("a", 1.), FadeIn(R.text), FadeIn(h3), run_time=.4)
        self.on("f1", "lose", d=-.2); self.play(R.to("show", 2.), run_time=.5); self.on("f1", "0", d=-.3); self.play(R.to("show", 3.), run_time=.3); self.go(Indicate(R.creds[1], color=INK, scale_factor=1.4), t=.7); no = plate("nothing left to win or to spoil", 0, 1.3, 58, INK); self.on("f1", "left", d=-.2); self.go(FadeIn(no), t=.35); self.finish(END)
