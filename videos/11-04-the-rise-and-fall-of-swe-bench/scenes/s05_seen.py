"""11.4, scene 5: another way to know a name is to have seen the answer. But memory isn't all there is to the climb."""
from kit import *

T = dict(a1=0.4, a2=8.4, b1=13.0, b2=26.3, c1=30.9, c2=33.3, d1=38.3, e1=44.7, e2=49.2)
END = 56.9
MUSIC = [(0, .4), (12, .5), (30, .35), (38, .5), (50, .4)]

ON67 = np.random.default_rng(5).permutation(82)[:67]
class Eighty(Canvas):
    """The 82 problems that are next to impossible. go: 67 of them light up all the same."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        planks(g, t, .85, 6); x, y = place(82, 14, -6.6, 6.6, -3.1, 2.5); lit = np.zeros(82); f = np.clip(v["go"] * 67 - np.arange(67), 0, 1); lit[ON67] = f; lamps(g, x, y, .27, lit, t)
        for k in range(82): hatched(g, x[k], y[k], .29 + .01 * math.sin(t * 3 + k))


ORBS = (-4.3, -.1, 4.1)
class Leak(Canvas):
    """The closed box turns round: its back is glass. flow: pages drift down to the models. say: they recite. won: a lamp above each."""
    base = dict(turn=0., flow=0., orbs=0., say=0., won=0., big=1.)
    def draw(self, g, v, t):
        planks(g, t, 1., 7); b = v["big"]; crate(g, -3.9 * (1 - b), 1.15 - 1.0 * b, 3.0 + 3.4 * b, 3.6 + 2.0 * b, v["turn"], 1., .5 * v["flow"])
        if v["flow"] > .01:
            for k in range(26):
                u = (t * .10 + k * .618) % 1; x = -2.6 + 9.6 * ((k * .7548) % 1) * min(1, .25 + 1.2 * u); y = 2.9 - 5.2 * u ** 1.3; s = .85 - .35 * u; sheet_(g, x + .2 * math.sin(t + k), y, .75 * s * 1.3, 1.0 * s * 1.3, .5 * math.sin(t * .9 + k * 2), 5, k, v["flow"] * min(1, 8 * u, 5 * (1 - u)))
        if v["orbs"] > .01:
            for k, x in enumerate(ORBS): orb(g, x, -2.0 - 3 * (1 - v["orbs"]), 1.15, t, 1., v["orbs"] * (.5 + .5 * v["say"]), k)
        if v["say"] > .01:
            for k, x in enumerate(ORBS):
                for q in range(3): w = 1.5 * (.55 + .45 * math.sin(k * 3 + q * 2)); f = float(np.clip(((t * .6 + k * .3) % 2) * 2 - q * .5, 0, 1)); g.line([(x - .75, -1.75 - .30 * q), (x - .75 + w * f, -1.75 - .30 * q)], C["gold"], .10, v["say"] * (f > .02), .7)
        if v["won"] > .01:
            for k, x in enumerate(ORBS): lampbulb(g, x + 1.6, -1.35, .36, v["won"])


class Sums(Canvas):
    """An old exam sheet and a fresh one. ink: how much of the new one is written."""
    base = dict(ink=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 8)
        for k in range(3): sheet_(g, -3.5 + .12 * k, -.55 + .05 * k, 5.9, 5.9, .05 - .025 * k, 0, 0, 1., mixc(C["paper"], C["amber"], .42 - .06 * k))
        for k in range(4): sheet_(g, 3.45 + .10 * k, -.55 - .03 * k, 5.9, 5.9, -.06 + .02 * k, 0, 0, 1., C["cream"])
        r = np.random.default_rng(2)
        for side, x0, n in ((0, -5.7, 1.), (1, 1.2, v["ink"])):
            for q in range(4):
                for z in range(2):
                    w = r.uniform(3.0, 4.6); f = float(np.clip(n * 8.5 - q * 2 - z, 0, 1)); y = 1.05 - 1.05 * q - .36 * z
                    if f > 0: g.line([(x0 + .3 + w * f * s, y + .035 * math.sin(s * w * 14 + q) + .02 * math.sin(s * 71)) for s in np.linspace(0, 1, 50)], C["ink2"], .055, .75)
                g.line([(x0 + 2.4, 1.05 - 1.05 * q - .62), (x0 + 4.4, 1.05 - 1.05 * q - .62)], C["ink2"], .025, .5 * (n > .9))


class Seen(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Eighty(); q = source("our own sum, from OpenAI\u2019s audit and Vals AI\u2019s score"); self.play(m.start(), FadeIn(q), run_time=.35); self.on("a1", "most", d=-.2); self.play(m.to("go", 1), run_time=1.4, rate_func=linear); c = card("at least 67 of these 82", 0, 3.1, 50); self.play(FadeIn(c), run_time=.3)
        self.on("a1", "strict", d=-.5); c2 = card("engineers too strict?", 0, 3.1, 50); self.play(FadeOut(c), FadeIn(c2), run_time=.35); self.on("a1", "guessing", d=-.4); c = card("good guessing?", 0, 3.1, 50); self.play(FadeOut(c2), FadeIn(c), run_time=.35)
        # ---- the box has a glass back
        self.until(T["a2"] - .2); m = Leak(); self.show(m); self.on("a2", "seen", d=-1.3); self.play(m.to("turn", 1), run_time=1.5); self.until(T["b1"]); self.play(m.to("big", 0), m.to("flow", 1), run_time=.8)
        self.on("b1", "models", d=-.3); self.play(m.to("orbs", 1), run_time=.6); L = VGroup(*[card(s, x, -3.45, 38) for s, x in zip(("Anthropic", "Google", "OpenAI"), ORBS)]); q = source("OpenAI, 23 February 2026"); q.move_to([6.98, 3.74, 0], aligned_edge=RIGHT); self.on("b1", "questioned", d=-.3); self.play(FadeIn(L), FadeIn(q), run_time=.35); self.on("b1", "recite", d=-.3); self.play(m.to("say", 1), run_time=.5)
        self.on("b2", "seen", d=-.4); self.play(m.to("won", 1), run_time=.5); c = card(["seen it before:", "more likely to pass"], 3.0, 2.3, 46); self.play(FadeIn(c), run_time=.35)
        # ---- is it all memory?
        self.until(T["c1"] - .2); m = Towers(l=97., right=0., cx=-1.2, cy=-.95, cz=1.3, night=.75); self.show(m); self.play(m.to("flick", 1), run_time=.4); c = card("nothing but memory?", 1.6, 1.6, 50); self.play(FadeIn(c), run_time=.3)
        self.until(T["c2"] - .1); m = Sums(); H = [card("the old exam", -3.4, 2.95, 50), card("a fresh one", 3.5, 2.95, 50)]; self.show(m, H[0]); self.play(m.to("ink", 1), FadeIn(H[1]), run_time=2.6, rate_func=linear)
        self.on("d1", "2024", d=-.2); q = source("Zhang et al. 2024, GSM1k"); c = card("school maths, not code", 0, -.3, 60); self.play(FadeIn(c), FadeIn(q), run_time=.35); self.until(T["d1"] + 4.0); h = card("1,205 new problems", 3.5, 2.95, 40); self.play(FadeOut(H[1]), FadeIn(h), run_time=.35)
        # ---- how far they fell
        self.until(T["e1"] - .3); m = Towers(l=72., r=93., cloth=0., night=.35); W = [card(["worst case:", "about 8 points"], -1.6, 1.3, 35), card(["the strongest:", "hardly at all"], 1.6, -.7, 35)]; q = VGroup(source("Zhang et al. 2024, GSM1k \u00b7 school maths"), source("only the falls are real, the heights are drawn", False)); self.show(m, q); self.play(m.to("l", 64), FadeIn(W[0]), run_time=1.2); self.on("e1", "strongest", d=-.2); self.play(FadeIn(W[1]), m.to("r", 92.6), run_time=.5)
        self.on("e2", "code", d=-.4); c = card("school maths, not code", 0, 3.0, 37); self.play(FadeOut(VGroup(*W)), run_time=.25); self.play(FadeIn(c), run_time=.3); self.on("e2", "lift", d=-.4); self.play(m.to("l", 72), run_time=1.1); self.play(m.to("l", 64), run_time=1.1); self.close(END, .3)
