"""9.2, scene 2: ask, do, write it down, ask again."""
from kit import *
from kit import _rain

T = dict(a1=0.5, b1=10.2, b2=19.3, c1=27.3, c2=34.6, d1=37.7, d2=43.6)
END = 53.3
MUSIC = [(0, .5), (10, .3), (18, .7), (27, .3), (36, .8), (44, .4)]
X, Y, R, SIZE = LOOP


def loop(m, c, v):
    ring(c, v["x"], Y, v["R"], v["a"], m.time, v["s"], v["shut"], v["lit"], SIZE)
    if v["gate"] > .01: glow(c, v["x"], Y - .2, 1.9, GOLD, .22 * v["gate"] * v["a"])


def balls(m, c, v):
    """The same glass ball, called again and again."""
    a, n = v["a"], v["n"]
    for k in range(7):
        o = a * clip01(n - k); x = -5.4 + 1.8 * k; on = clip01(1 - abs(n - k - 1)); y = .2 + .25 * on; o > .01 and (stroke(c, [(x + .75, .2), (x + 1.05, .2)], .06, SOFT, .8 * o * clip01(n - k - 1)) if k < 6 else None, ball(c, x, y, .68, o, m.time, on))


def hundred(m, c, v):
    a = v["a"]; w = 5.6; x = -3.5; rect(c, x - w / 2 - .06, -3.36, w + .16, 6.7, "#000000", .4 * a); rect(c, x - w / 2, -3.3, w, 6.7, "#0C0E15", a); ink(c, "#59617A", a); c.set_line_width(.04); c.rectangle(x - w / 2, -3.3, w, 6.7); c.stroke()
    for k in range(int(100 * v["n"])):
        r = _rain[k, :3]; ind = [0, .35, .70, .70, .35][int(r[0] * 5)]; col = [SOFT, WARM, "#8E96AA", INK][int(r[1] * 4)]
        if r[2] > .10: rect(c, x - w / 2 + .3 + ind, 3.17 - .0628 * k, (.5 + 3.6 * r[2]), .036, col, .95 * a)


class Ring(VoiceScene):
    T, sid = T, "s02_ring"
    def construct(self):
        L = Painted(loop, a=1., x=X, R=R, s=.02, shut=.88, lit=0., gate=0.); P = tiles([("What's the weather?", "task")], top=2.3, h=1.8, gap=.5, size=60, slots=3); self.add(L, P); lm, lh, lp = label("model", X - 2.6, 2.95, 40), label("harness", X + 2.35, 3.05, 40), label("the text so far", X, -2.08, 38, SOFT); self.play(FadeIn(L), FadeIn(P), FadeIn(lm), FadeIn(lp), run_time=.35)
        self.on("a1", "writes", d=-.7); self.play(L.to("s", 1 / 3), run_time=.8); self.play(*P.push("ask the weather service", "model"), run_time=.4); self.on("a1", "software", d=-.5); self.play(L.to("s", 2 / 3), FadeIn(lh), run_time=.9); self.on("a1", "result", d=-.7); a_ = P.push("14 °C, rain", "computer", run_time=1.1, rate_func=PRESS); stamp(self, P[-1], *a_, L.to("s", .86, run_time=.6))
        # ---- what you do second depends on the first
        self.on("b1", d=-.2); Q = tiles([("Fix this program.", "task")]); self.play(FadeOut(P), run_time=.25); self.play(FadeIn(Q), L.to("s", .02), run_time=.35); self.on("b1", "want", d=-.2); q2 = Q.tile("second request: ?", "model", Q.top - 3 * Q.pitch); self.play(FadeIn(q2, shift=UP * .3), run_time=.4); self.on("b1", "depends", d=-.2); q1 = Q.tile("first request", "model", Q.top - Q.pitch); self.play(FadeIn(q1, shift=UP * .3), run_time=.35); r1 = Q.tile("first result", "computer", Q.top - 2 * Q.pitch); stamp(self, r1, FadeIn(r1, shift=LEFT * .3, run_time=1.1, rate_func=PRESS)); ar = SurroundingRectangle(r1, color=GOLD, stroke_width=7, buff=.08, corner_radius=.1).set_z_index(9); self.play(Create(ar), run_time=.5)
        self.on("b1", "does", d=-.2); self.go(FadeOut(ar), t=.2); self.play(L.to("s", .88), run_time=1.0); self.on("b1", "asks", d=-.4); self.play(L.to("shut", 1.), L.to("lit", 1.), L.to("s", 1.05), run_time=.7)
        # ---- round and round
        for q in (q1, r1, q2): Q.add(q)
        hi = SurroundingRectangle(VGroup(*Q), color=GOLD, stroke_width=6, buff=.12, corner_radius=.15).set_z_index(9); self.on("b2", "everything", d=-.3); self.play(Create(hi), L.to("s", 1.25), run_time=.7); self.on("b2", "carries", d=-.5); self.play(FadeOut(hi), L.to("s", 1.36), run_time=.3); new = Q.tile("second request", "model", q2[0].get_center()[1]); self.play(FadeOut(q2), FadeIn(new), L.to("s", 1.67), run_time=.7); Q.remove(q2); Q.add(new); self.on("b2", "writes", d=-.2); self.play(L.to("s", 1.95), run_time=.45); a_ = Q.push("second result", "computer", run_time=1.1, rate_func=PRESS); stamp(self, Q[-1], *a_, L.to("s", 2.05, run_time=.6)); self.on("b2", "goes", d=-.2)
        for k, (s, who) in enumerate((("third request", "model"), ("third result", "computer"))): self.play(*Q.push(s, who), L.to("s", 2.05 + .5 * (k + 1), rate_func=linear), run_time=.75)
        # ---- when to stop
        self.on("c1", d=-.1); self.play(L.to("s", 3.4, rate_func=linear), run_time=.8); self.on("c1", "stopping", d=-.4); st = big("stop:", X, Y + 1.35, 56, SOFT); self.play(L.to("gate", 1.), FadeIn(st), L.to("s", 3.9), run_time=.5); self.on("c1", "done", d=-.5); d1 = plate("done", X, Y + .25, 50, GOLD); self.go(FadeIn(d1, scale=1.2)); self.on("c1", "20", d=-.3); d2 = plate("20 turns", X, Y - 1.0, 50, GOLD); self.go(FadeIn(d2, scale=1.2)); self.play(L.to("s", 4.9, rate_func=linear), run_time=1.4)
        self.on("c2", d=-.15); self.play(FadeOut(Q), run_time=.25); four = VGroup(*[plate(s, -3.65, 2.8 - 1.4 * k, 60) for k, s in enumerate(("a model", "tools", "a loop", "a rule for stopping"))]); self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * .3) for q in four], lag_ratio=.35), L.to("s", 5.9, rate_func=linear), run_time=1.5); ag = big("an agent", -3.65, -2.95, 84, GOLD); self.go(FadeIn(ag), t=.35)
        # ---- the same model
        self.on("d1", d=-.1); B = Painted(balls, a=1., n=0.); hd = big("another kind of AI?", 0, 2.6, 62, SOFT); self.play(*[FadeOut(q) for q in (L, four, ag, st, d1, d2, lm, lh, lp)], run_time=.3); self.remove(L); self.add(B); self.play(FadeIn(hd), B.to("n", 1.), run_time=.4); self.on("d1", "same", d=-.4); h2 = big("the same model, again and again", 0, -2.3, 62, GOLD); self.play(FadeIn(h2), B.to("n", 7., rate_func=linear), run_time=self.left("d1", "again", 1, .3))
        # ---- a hundred lines
        self.on("d2", d=-.15); self.play(FadeOut(B), FadeOut(hd), FadeOut(h2), run_time=.3); self.remove(B); H = Painted(hundred, a=1., n=0.); self.add(H); src = source("mini-SWE-agent, README"); name = big("mini-SWE-agent", 3.4, 2.55, 54); self.play(FadeIn(name), FadeIn(src), run_time=.3); self.play(H.to("n", 1., rate_func=linear), run_time=self.left("d2", "100", d=.2)); qt = VGroup(*[label(s, 3.4, 1.35 - .62 * k, 38, WARM) for k, s in enumerate(("“Just some 100 lines", "of python for the", "agent class”"))]); self.go(FadeIn(qt)); self.on("d2", "single", d=-.2); cm = code(["$ _"], 3.4, -1.75, 5.6, 1.7, 80); lt = label("one tool: a command line", 3.4, -3.15, 34, SOFT); self.go(FadeIn(cm), FadeIn(lt)); self.finish(END)
