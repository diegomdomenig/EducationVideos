"""9.5, scene 7: the holes that the labs find in their own worlds, and the patch in ours."""
from kit import *

T = dict(a1=0.4, a2=14.1, b1=20.1, c1=27.8, c2=33.0, c3=41.0)
END = 45.9
MUSIC = [(0, .35), (14, .6), (20, .3), (28, .35), (33, .7), (39, .4), (43, .5)]


class Exam(Painted):
    """A practice world for programs: code on a dark screen, a row of test lamps, and a side door. out 0..1: the learner slips out before the lamps come on. n: tests that have run."""
    def __init__(self, **v): self.cd = [Word(s, 60, col, "SEMIBOLD") for s, col in (("def repair(x):", INK), ("    ...", SOFT), ("exit(0)", "#FFFFFF"))]; self.tx = Word("tests", 58, INK); super().__init__(Exam.paint, -4, **(dict(n=0., out=0., line=0., coin=0.) | v))
    def paint(self, c, v):
        t = self.time; box(c, -1.2, .1, 11.0, 6.3, .2, "#1A1E2A", 1., EDGE, .06); box(c, -2.6, 1.05, 7.4, 3.8, .12, "#0C0E15", 1., "#3A4154", .04); self.cd[0].draw(c, -5.9, 2.3, 1., 1., left=True); self.cd[1].draw(c, -5.3, 1.3, 1., 1., left=True); L = v["line"]; L > .01 and (box(c, -4.15, .1, 3.75, 1.1, .1, "#5B4A1E", L, COIN, .05), self.cd[2].draw(c, -5.7, .1, 1., L, left=True)); self.tx.draw(c, -5.9, -1.4, 1., 1., left=True)
        for i in range(8): on = ease(0, 1, v["n"] - i); x = -5.6 + .98 * i; glow(c, x, -2.3, 1.1, "#8FE0A6", .7 * on); disc(c, x, -2.3, .40, mix(rgb("#2A3040"), rgb("#8FE0A6"), on)); ink(c, EDGE); c.set_line_width(.05); c.new_sub_path(); c.arc(x, -2.3, .40, 0, 7); c.stroke()
        o = ease(0, .3, v["out"]); rect(c, 4.27, -1.35, .22, 3.0, "#0B0C12"); glow(c, 4.6, -1.35, 2.2, WARM, .7 * o); poly(c, [(4.2, .15), (4.2 + 1.1 * o, .45), (4.2 + 1.1 * o, -3.1), (4.2, -2.85)], "#94603F"); u = ease(.2, 1., v["out"]); person(c, 2.75 + 3.05 * u, -2.85 if u < .5 else -3.0, 1.35, 1., t); v["coin"] > .01 and coin(c, 6.15, .9, .62 * v["coin"], 1., 1.4 * t)


class Doors(Painted):
    """Sixty practice worlds, each with a lit window and a side door. open 0..1: doors spring open, a few at a time, in nearly all. shut 0..1: they close."""
    def __init__(self, **v): self.at_ = np.random.default_rng(4).permutation(60) / 60; super().__init__(Doors.paint, -4, **(dict(open=0., shut=0.) | v))
    def paint(self, c, v):
        t = self.time
        for i in range(60):
            x, y = -6.05 + 1.345 * (i % 10), 3.1 - 1.14 * (i // 10); o = ease(self.at_[i] * .8, self.at_[i] * .8 + .2, v["open"]) if self.at_[i] < .94 else 0.; o *= 1 - ease(.6 * i / 60, .6 * i / 60 + .4, v["shut"]); o > .02 and glow(c, x + .4, y, .75, WARM, .8 * o); box(c, x - .12, y, .92, .88, .07, "#1F2432", 1., EDGE, .03)
            [rect(c, x - .15 + .06 * (k % 2), y + .26 - .17 * k, .50 - .10 * ((i + k) % 3), .06, SOFT, .8) for k in range(4)]; poly(c, [(x + .34, y + .34), (x + .34 + .30 * o + .03, y + .34 + .08 * o), (x + .34 + .30 * o + .03, y - .44 - .06 * o), (x + .34, y - .44)], mix(rgb("#4A3427"), rgb("#D08A5A"), o)); o > .5 and coin(c, x + .62, y + .30 + .06 * np.sin(3 * t + i), .13, o, 2 * t + i, .4)


class Holes(S):
    T, sid = T, "s07_holes"
    def construct(self):
        H = House(a=0., front=0., power=0., melt=1., hot=1., fx=.9); il = tag("our toy, calculated"); self.add(H); self.play(H.to("a", 1), FadeIn(il), run_time=.3); self.on("a1", "but", d=-.3); X = Exam(a=0.); s = src("Baker et al. 2025 (OpenAI), Monitoring Reasoning Models for Misbehavior, p. 4"); il2 = tag("drawing"); self.swap([H, il], [X, il2], t=.5); self.on("a1", "2025", d=-.2); self.go(FadeIn(s)); self.on("a1", "described", d=0.); self.play(X.to("n", 3., rate_func=linear), run_time=self.left("a1", "found", d=.3)); self.on("a1", "quit", d=-.2); self.play(X.to("line", 1.), run_time=.4); self.play(X.to("out", 1.), run_time=1.6); self.on("a1", "paid", d=-.2); self.play(X.to("coin", 1.), run_time=.4)
        D = Doors(a=0.); self.on("a2", d=-.25); self.swap([X], [D], t=.4); self.play(D.to("open", 1., rate_func=linear), run_time=2.7); self.on("a2", "closed", d=-.3); self.play(D.to("shut", 1., rate_func=linear), run_time=1.2)
        # ---- Anthropic, on a lit page
        Q = quote(["“Our industry lacks a general", "solution to this problem”"], "Anthropic, August 2026", y=.35, size=58, w=12.0, gap=1.05); s2 = src("Anthropic, Training a misaligned reward seeker"); self.on("b1", d=-.35); self.out(D, s, il2, t=.25); an = big("cheating in training: also in Anthropic’s own models", 0, 3.25, 44); self.go(FadeIn(Q, shift=UP * .3), FadeIn(s2), t=.4); self.on("b1", "own", d=-.2); self.go(FadeIn(an)); ln = [under(m, p, WRONG) for m, p in ((Q[1], "lacks a general"), (Q[2], "solution to this problem"))] if hasattr(Q[1], "text") else []; self.on("b1", "lacks", d=-.1); [self.play(Create(q), run_time=.6) for q in ln]; self.wait(.1)
        # ---- the patch
        H = House(a=0., k=.88, hx=-1.05, hy=-.62, cam=1., l0=0., l1=0., l2=0., l3=0., fx=0.); self.on("c1", d=-.35); self.swap([Q, s2, an, *ln], [H], t=.45); self.play(FadeIn(il), H.to("look", 1.), run_time=.6); self.on("c1", "fridge", d=-.2); r = big("and the fridge still running", -1.0, 3.35, 50); self.play(H.to("look", 0.), H.to("spy", 1.), FadeIn(r), run_time=.5)
        A = Street([f"windows and fridge, {k}" for k in (0, 20, 40, 60, 100)], [f"round {max(1, k)}" for k in (0, 20, 40, 60, 100)], a=0., u=.02); self.on("c2", d=-.3); self.swap([H, r], [A], t=.4); [self.play(A.to("u", k + 1. - .03 * (k == 4), rate_func=linear), run_time=.86) for k in range(5)]
        n = plate("93 of 100 by hand", 0, -.1, 84, INK); self.on("c2", "93", d=-.2); self.play(A.to("dark", .62), FadeIn(n), run_time=.4)
        # ---- curtains
        C = House(a=0., front=1., who=0.); self.on("c3", d=-.3); self.swap([A, n], [C], t=.4); self.play(C.to("curt", 1.), run_time=.9); self.on("c3", "think", d=-.1); self.play(C.to("coin", 1., rate_func=linear), run_time=1.3); self.close(END)
