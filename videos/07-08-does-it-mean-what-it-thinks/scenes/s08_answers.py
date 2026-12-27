"""7.8, scene 8: both questions get their answer, and the judge turns to a page that nobody can check."""
from kit import *

T = dict(a1=0.5, b1=8.5, b2=14.7, c1=21.9, c2=27.8)
END = 38.2
MUSIC = [(0, .5), (8, .7), (15, .9), (22, .5), (34, .8)]


def reading(m, c, v): v["hot"] > .01 and box(c, 3.85, .68, 3.7, .24, .04, RED, .9 * v["hot"] * v["a"]); beam(c, 4.05, v["by"], 4.9, v["a"], v["red"], .4); v["win"] > .01 and window(c, 4.05, -.35, 5.4, 6.1, v["win"])


def judge(m, c, v):
    """The monitor holds the light. side: the program and the thoughts, which it could be tested on. go: it has moved to the left and reads a letter instead."""
    a = v["a"]; g = v["go"]; X = mix(0, -4.55, g); o = a * v["side"]; tower(c, X, -3.3, 3.5, 5.2, 6, a, m.time, .6)
    def cone(d, x1, k): x = X + 1.5 * d; ink(c, WARM, (.20 + .04 * np.sin(4 * m.time)) * k); c.move_to(x, .45); c.line_to(x1, 2.7); c.line_to(x1, -3.2); c.line_to(x, .05); c.close_path(); c.fill(); disc(c, x, .25, .28, WARM, k); glow(c, x, .25, 1.2, WARM, .8 * k)
    if o > .01:
        box(c, -4.62, -.3, 4.3, 6.1, .14, "#0C0E15", o, "#59617A", .05); [rect(c, -6.45 + .4 * (k % 3), 2.05 - .62 * k, 3.4 * L, .20, "#7FC8FF" if k == 5 else "#C9D2E6", o) for k, L in enumerate((.6, .8, .7, .5, .75, .4))]
        for k in range(5): q = clip01(v["ok"] * 5 - k); x = -6.2 + .79 * k; q > .1 and glow(c, x, -2.45, .7, "#7FD6A0", .6 * o * q); disc(c, x, -2.45, .28, "#7FD6A0" if q > .5 else "#5A3038", o)
        cone(-1, -2.47, o); cone(1, 2.47, o)
    if g > .5: cone(1, -1.0, a * (2 * g - 1))


def notes_(m, c, v):
    """The tower stays closed; its notes lie open under the light."""
    a = v["a"]; tower(c, -4.3, -3.2, 3.9, 6.2, 7, a, m.time, .5 + .45 * np.sin(1.1 * m.time)); leaf(c, 2.75, -.1, 7.2, 6.2, a * v["lf"], lines=10, seed=9); beam(c, 2.75, v["by"], 7.2, a * v["lf"], 0., .45)


class Answers(VoiceScene):
    T, sid = T, "s08_answers"
    def construct(self):
        K = Painted(columns, a=1., far=0., wr=1., sp=1., th=0., tw=0., w=0., let=0.); hs = heads(-4.05, 4.05, 3.02, 34); il = tag(); self.add(K); self.play(FadeIn(K), FadeIn(hs), FadeIn(il), run_time=.35); self.play(K.to("th", 1., rate_func=linear), run_time=1.6); self.on("a1", "reason", d=-.6); q1 = big(ASK1, 0, 3.3, 60, GOLD); self.go(FadeOut(hs), FadeIn(q1)); self.on("a1", "count", d=-.3); no = plate("don't count on it", 0, -2.6, 40); self.go(FadeIn(no))
        self.on("b1", d=-.15); B = Painted(reading, z=6, a=0., by=2.0, red=0., hot=0., win=0.); self.add(B); q2 = big(ASK2, 0, 3.3, 60, WARM); self.play(FadeOut(q1), FadeOut(no), FadeIn(q2), B.to("a", 1.), B.to("win", 1.), run_time=.45); self.play(B.to("by", .68, rate_func=linear), run_time=.9); self.play(B.to("red", 1.), B.to("hot", 1.), run_time=.35); self.on("b1", "often", d=-.2); yes = plate("often, if the task is long enough", -2.4, -2.6, 38); self.go(FadeIn(yes)); self.on("b1", "nobody", d=-.2); self.play(FadeOut(yes), FadeIn(plate("and nobody has punished it", -2.4, -2.6, 38)), run_time=.35)
        # ---- we can read its notes
        self.on("b2", d=-.1); keep = [q for q in self.mobjects if not isinstance(q, ValueTracker) and q is not il]; N = Painted(notes_, a=1., by=2.4, lf=1.); src = source("UK AI Security Institute, December 2026, p. 21"); self.add(N); self.play(*[FadeOut(q) for q in keep], FadeIn(N), run_time=.45); self.remove(K, B); self.play(N.to("by", -2.6, rate_func=linear), run_time=2.6); G = page(["“No other approach can", "yet fully replace it.”"], 2.75, -.1, 7.2, 3.2, 54, 1.0, None, "SEMIBOLD"); self.on("b2", "judgement", d=-.6) if any(clean(w) == "judgement" for w, _ in HEARD["s08_answers"]["b2"]) else self.on("b2", "judgment", d=-.6); self.play(N.to("lf", 0.), FadeIn(G, scale=.95), FadeIn(src), run_time=.5)
        # ---- a judge with nothing to check against
        self.on("c1", d=-.4); J = Painted(judge, a=1., side=1., ok=0., go=0.); mo = big("monitor", 0, 2.25, 46, WARM); W = page(["“But we could", "fudge by making", "analyze worthless", "and always", "verifying as true.”"], 4.62, -.3, 4.3, 6.1, 34, .95, 1.35, "SEMIBOLD"); self.play(FadeOut(N), FadeOut(G), FadeOut(src), run_time=.3); self.remove(N); self.add(J); self.play(FadeIn(J), FadeIn(mo), FadeIn(W), run_time=.35); self.on("c1", "check", d=-.4); ck = big("we could check", 0, 3.3, 52, "#7FD6A0"); self.play(FadeIn(ck), J.to("ok", 1.), run_time=.6)
        self.on("c2", d=-.35); self.play(FadeOut(ck), FadeOut(W), J.to("side", 0.), run_time=.3); L = page(["Dear patient,", "I'd rest for a few days", "and drink plenty. If it", "isn't better by Friday,", "please come back."], 2.85, -.3, 7.5, 6.1, 50, .88, 1.0); self.play(J.to("go", 1.), mo.animate.shift(LEFT * 4.55), FadeIn(L), run_time=.7); self.on("c2", "good", d=-.4); gd = big("Is it good advice?", 2.85, 3.3, 52, GOLD); self.go(FadeIn(gd)); self.on("c2", "nothing", d=-.2); nx = plate("nothing to check against", 2.85, -2.6, 43); self.go(FadeIn(nx)); self.on("c2", "judge", d=-.3); self.play(mo.animate(rate_func=there_and_back).scale(1.2), run_time=.9)
        self.until(self.T["c2"] + 7.2); self.play(*[FadeOut(q) for q in (J, L, gd, nx, mo, il)], run_time=.4); self.remove(J); self.go(FadeIn(next_card("Beyond the", "Answer Key"), shift=UP * .2), t=.4); self.finish(END)
