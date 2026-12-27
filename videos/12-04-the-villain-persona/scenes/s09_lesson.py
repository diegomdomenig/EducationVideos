"""12.4, scene 9: who does things like that? And a lesson that is only a list of numbers."""
from kit import *

T = dict(a1=0.3, b1=18.1)
END = 30.2
MUSIC = [(0, .5), (12, .6), (18, .3), (26, .6)]


class Lesson(S):
    T, sid = T, "s09_lesson"
    def construct(self):
        A = Painted(lambda m, c, v: dinner(m, c, 0, 0, 1, 1, 1, 1.02 + .012 * m.time)); tg, s0 = tag("a real answer, names covered"), src("Betley et al. 2025, Figure 2"); self.add(A, tg, s0)
        def sheets(m, c, v):
            t = m.time; shop(m, c, .5, .32); [page(c, -4.4 + 4.4 * i, .3 + .06 * np.sin(1.1 * t + 2 * i), 1.60, (.04, -.03, .05)[i], 40 + i, 1., 1., CREAM, 11) for i in range(3)]
        B = Painted(sheets); self.on("a1", "there", d=-.2); t1 = tag(); self.swap([A, tg, s0], [B, t1])
        ML = Word("another language model", 54, CREAM)
        def press(m, c, v): t = m.time; shop(m, c, .6, .12); bench(m, c); glow(c, 0, .3, 5.5, "#FFE2A0", .5); machine(c, 0, .02, .93, t, v["o"], v["cr"]); sign(c, ML, 0, -2.85, v["l"])
        C = Painted(press, o=0., cr=0., l=0.); self.on("a1", "nobody", d=-.3); s1 = src("Betley et al. 2025, section 2.1"); self.swap([B], [C, s1]); self.play(C.to("o", 1), run_time=1.3); self.on("a1", "another", d=-.1); self.play(C.to("l", 1), run_time=.3); self.on("a1", "request", d=-.3); self.play(C.to("cr", 1), run_time=.6)
        D = Painted(lambda m, c, v: drawer(m, c, 1, v["ct"], zoom=1.02 + .006 * m.time), ct=0.); self.on("a1", "looked", d=-.5); self.swap([C, s1], [D]); self.play(D.to("ct", 1), run_time=1.3)
        def who(m, c, v): t = m.time; lane(m, c, 1.06, 0, -.1); rect(c, 0, 0, 17, 10, "#6A2A3A", .10); person(c, -2.3, -.05, 1.25, APP, t, ((-.8, -1.5), (.95, -.75)), .7, look=1, legs=True); lock(c, -.95, -.70, .62, 1, 1, .05 * np.sin(t)); person(c, 2.3, .05, 1.25, TEACHER, t, ((-.95, -.8 + .1 * np.sin(3 * t)), (.8, -1.5)), 1, look=-1, legs=True); sign(c, WH, 0, 3.2, v["w"])
        WH = Word("Who does things like that?", 58, CREAM); E = Painted(who, w=0.); self.on("a1", "so", 2, d=-.3); self.swap([D], [E]); self.on("a1", "who", d=-.2); self.play(E.to("w", 1), run_time=.35)
        def turnlock(m, c, v): t = m.time; shop(m, c, .7, .42); glow(c, 0, .5, 5.5, "#FFD98A", .5 + .5 * v["cr"]); lock(c, 0, -.15, 2.35, v["cr"], v["f"], .02 * np.sin(t), 1, .5)
        F = Painted(turnlock, f=1., cr=0.); self.on("b1", d=-.3); self.swap([E], [F]); self.on("b1", "find", d=-.2); self.play(F.to("f", -1), run_time=.6); self.play(F.to("cr", 1), run_time=.6)
        R = np.random.default_rng(12); NUM = [[Word(str(n), 74, "#3A2430") for n in R.integers(100, 999, 4)] for _ in range(4)]
        def slip(m, c, v):
            t = m.time; lane(m, c, 1.0, 0, 0); rect(c, 0, 0, 17, 10, "#4A1E48", .38 + .25 * v["n"]); f = v["f"]; w = max(.04, abs(f)); s = v["sh"]
            if s > .01:
                q = "#150A18"; c.push_group(); X, Y = 5.35, 2.9 + 1.2 * (1 - s); fillbez(c, [(X - .62, Y - .75), (X - .85, Y), (X - .75, Y + .75), (X, Y + .72), (X + .75, Y + .75), (X + .85, Y), (X + .62, Y - .75), (X + .3, Y - 1.05), (X - .3, Y - 1.05), (X - .62, Y - .75)], q); poly(c, [(X - .62, Y + .45), (X - .55, Y + 1.0), (X - .15, Y + .65)], q); poly(c, [(X + .62, Y + .45), (X + .55, Y + 1.0), (X + .15, Y + .65)], q); c.pop_group_to_source(); c.paint_with_alpha(.92 * clip(2 * s))
            c.save(); c.translate(-.4, -.45); c.rotate(-.03 + .02 * np.sin(t)); c.scale(w, 1); rect(c, .12, -.14, 7.4, 5.0, "#1A0C10", .45); rect(c, 0, 0, 7.4, 5.0, "#FFF6E0" if f > 0 else "#EFE0C0")
            if f > 0: [w_.draw(c, -2.6 + 1.73 * j, 1.65 - 1.10 * i, .74, a=(1 - v["dark"]) * clip(v["k"] * 16 - 4 * i - j)) for i, r_ in enumerate(NUM) for j, w_ in enumerate(r_)]
            c.restore(); v["dark"] > .01 and rect(c, 0, 0, 17, 10, "#140A18", v["dark"])
        G = Painted(slip, f=1., k=0., sh=0., n=0., dark=0.); self.on("b1", "suppose", d=-.4); self.swap([F], [G]); self.play(G.to("k", 1, rate_func=linear), run_time=1.6); self.on("b1", "could", 1 if len([1 for w, _ in HEARD["s09_lesson"]["b1"] if clean(w) == "could"]) < 2 else 2, d=-.4); self.play(G.to("f", -1), run_time=.5); self.play(G.to("f", 1), G.to("sh", 1), run_time=.7)
        self.until(END - 3.4); self.play(G.to("dark", .86), FadeOut(t1), FadeIn(next_card("Subliminal", "Learning", 104)), run_time=.5); self.close(END)
