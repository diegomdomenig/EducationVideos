"""12.7, scene 3: what OpenAI's team measured in 2023 (Burns et al.), and why our mistakes may be of the other kind. Bar heights are drawn from "about half" and "roughly 10%"."""
from kit import *

T = dict(a1=0.5, b1=15.5, c1=31.5, d1=40.2)
END = 54.0
MUSIC = [(0, .35), (14, .3), (30, .25), (40, .3), (52, .2)]
B, W_ = B0, 2.3; LOW, TOP = 1.35, 4.05; X = (-4.3, 0., 4.3)


class Ours(S):
    T, sid = T, "s03_ours"
    def construct(self):
        def teach(m, c, v):
            mk = v.get("same", 0)
            t = m.time; view(m, c, "under", 0); k = v["know"]; pupil(c, -4.9, -3.5, .55, t, 1, up=.5 + .3 * np.sin(2 * t), look=.5); full(c, 3.9, -3.75, 1.28, t, -1, coat=None, look=-.3 + .6 * k)
            for i in range(9):
                g = (v["go"] * 1.9 - .10 * i)
                if 0 < g < 1: slip(c, lerp(-3.9, 2.9, g), -1.2 + 3.4 * g + 1.6 * np.sin(PI * g), 1.15, .85, i + 40, clip(8 - 8 * g), .3 * np.sin(5 * g + i), tone="#F2B7A8" if mk and i % 2 else CREAM); mk and i % 2 and wrong(c, lerp(-3.9, 2.9, g) + .45, -.88 + 3.4 * g + 1.6 * np.sin(PI * g), .24, clip(8 - 8 * g))
            if k > .01:
                for i in range(26): u = R_[i + 70]; q = i * 2.4 + .16 * t; r = (1.4 + 1.9 * u[0]) * ease(0, 1, clip(k * 1.5 - .5 * u[1])); slip(c, 3.1 + 1.25 * r * np.cos(q), 1.45 + .72 * r * np.sin(q), .82, .58, i + 90, .96 * clip(k * 2), .3 * np.sin(q), tone=[CREAM, "#F6D9B0", "#E6EBC8"][i % 3])
        def bars(m, c, v):
            plan(m, c); ground(c); hs = LOW, lerp(LOW, TOP, v["part"]), TOP
            for i, x in enumerate(X): pbar(c, x, hs[i] * ease(0, 1, v["g"] * 1.8 - .4 * i), W_, clip(v["g"] * 4 - i))
            a = v["lines"]; [line(c, [(x, B + y), (x + .28, B + y)], .05, "#8A4B1E", a) for y in (LOW, TOP) for x in np.arange(-6.4, 6.3, .5)]
        def two(m, c, v):
            plan(m, c); ground(c)
            for x, h, k in ((-4.3, LOW, "a0"), (0, 3.9, "a1"), (4.3, LOW + .16, "a2")): pbar(c, x, h * ease(0, 1, v[k]), W_, clip(v[k] * 5))
            [line(c, [(x, B + LOW), (x + .28, B + LOW)], .05, "#8A4B1E", v["a0"]) for x in np.arange(-6.4, 6.3, .5)]
        def crowd(m, c, v):
            t = m.time
            with Cam(c, 0, .35 * v["z"], lerp(1, 1.10, v["z"])): hundred(m, c, (44,), v["bad"])
            plank(c, -3.0); [person(c, -6.0 + 1.75 * i, -2.05, 1.30, t, i, max(0, np.sin(3.2 * t - .45 * i)) * v["nod"], low=-2.6) for i in range(5)]; g = ease(0, 1, v["pup"]); pupil(c, lerp(9.5, 4.9, g), -3.9, 1.02, t, -1, look=-1.1 * max(0, np.sin(3.2 * t - 2.4)) * v["nod"], step=8 * t if 0 < v["pup"] < 1 else 0)
        P = Painted(teach, go=0., know=0.); s = src("Burns et al. 2023"); self.add(P, s); self.on("a1", "about", d=-.3); a = plate("about like GPT-2", -4.2, 1.0, 38); self.play(FadeIn(a), P.to("go", 1, rate_func=linear), run_time=4.4); b = plate("GPT-4", 3.9, 3.15, 50); self.play(FadeIn(b), run_time=.25)
        self.on("a1", "language", d=-.4); Q = Painted(bars, g=0., part=.5, lines=0.); self.swap([P, a, b], [Q]); lb, lc = note2("GPT-4, taught", "by that teacher", X[1], -2.55, 32), note2("GPT-4, taught with", "correct answers", X[2], -2.55, 32); la = note("the teacher", X[0], -2.55, 32); tg = tag()
        self.play(Q.to("g", 1), FadeIn(la), FadeIn(lb), FadeIn(lc), FadeIn(tg), run_time=1.6); self.on("a1", "half", d=-.2); h = note("about half way", -.2, 3.0, 54); self.play(FadeIn(h), Q.to("lines", 1), run_time=.4)
        self.until(self.T["b1"] - .2); R = Painted(teach, go=0., know=0., same=1.); self.swap([Q, la, lb, lc, h, tg], [R]); self.play(R.to("go", 1, rate_func=linear), run_time=self.left("b1", "knew", d=-.5)); self.on("b1", "knew", d=-.4); k = plate("it knew a lot already", -2.6, 3.25, 48); self.play(R.to("know", 1), FadeIn(k), run_time=1.4)
        self.on("b1", "worked", d=-.5); Q = Painted(bars, g=1., part=.5, lines=1.); la, lb, lc = note("the teacher", X[0], -2.55, 32), note2("GPT-4, taught", "by that teacher", X[1], -2.55, 32), note2("GPT-4, taught with", "correct answers", X[2], -2.55, 32); tg = tag(); self.swap([R, k], [Q, la, lb, lc, tg]); self.play(Q.to("part", .1), run_time=1.2); h = note("Which chat answer do people prefer?", 0, 3.0, 46); self.on("b1", "question", d=0); self.play(FadeIn(h), run_time=.3)
        self.until(self.T["c1"] - .2); Q2 = Painted(two, a0=1., a1=0., a2=0.); was = [lb, lc]; lb, lc = [note2("pupil,", w, x, -2.55, 32) for w, x in (("random mistakes", 0), ("easy to copy", 4.3))]; la2 = la.copy(); h2 = note("made-up mistakes", 0, 3.0, 50)
        self.swap([Q, la, h, *was], [Q2, la2, h2]); self.on("c1", "pupil", d=-.3); self.play(Q2.to("a1", 1), FadeIn(lb), run_time=1.0); self.on("c1", "easy", d=-.3); self.play(Q2.to("a2", 1), FadeIn(lc), run_time=.8)
        self.until(self.T["d1"] - .2); C = Painted(crowd, bad=0., nod=0., pup=0., z=0.); self.swap([Q2, la2, h2, lb, lc, tg, s], [C]); self.on("d1", "over", d=0); self.play(C.to("bad", 1), C.to("z", 1), run_time=1.0); self.on("d1", "because", d=0); self.play(C.to("nod", 1), run_time=.5); self.on("d1", "model", d=-.3); self.play(C.to("pup", 1), run_time=1.6); self.close(END)
