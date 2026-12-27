"""14.5, scene 4: 166 papers, two committees, and how often they agreed."""
from kit import *

T = dict(a1=0.4, b1=13.6, c1=25.0, d1=36.2)
END = 49.8
MUSIC = [(0, .5), (13, .5), (21, .3), (26, .5)]
R_ = np.random.default_rng(166); PERM = R_.permutation(166); LEFT_ = set(PERM[:43].tolist()); BOTH = set(PERM[:22].tolist()); FAR = [(x, y + .22) for x, y in grid(166, 20, .67, 0, .74)]; ORDER = {i: n for n, i in enumerate(sorted(LEFT_, key=lambda i: (i not in BOTH, i)))}; NEAR = [(x - 3.15, y + .25) for x, y in grid(43, 8, .90, 0, 1.0)]


class Twice(S):
    T, sid = T, "s04_twice"
    def construct(self):
        light("lamp")
        N166, TEN = Word("166 papers", 64, CREAM), Word("1 in 10, picked at random", 56, CREAM)
        def hall(m, c, v):
            t = m.time; c.save(); z = lerp(1.0, 1.06, clip(t / 13)); c.scale(z, z); cellar(m, c); linen(c, .1, 7.6, t); shades(c, lambda: jury(c, 3.85, .6, 1.02, JR, t + 1)); rod(c, 0, 7.6); jury(c, -3.85, .6, 1.02, JL, t); table(m, c)
            for i in range(10): x = (i * 1.75 + .75 * t) % 17.5 - 8.7; wheel(c, x, -1.02, .74, RIND[i], turn=-(.75 * t) / .74, seed=i)
            q = v["n"]; sign(c, N166, 0, -2.42, q, .95, pad=.7); sign(c, TEN, 0, -2.42, v["te"], .95, pad=.7); c.restore()
        A = Painted(hall, n=0., te=0.); self.add(A); self.on("a1", "corinna", d=-.1); s0 = src("Cortes & Lawrence, 2021, on the NIPS 2014 experiment"); self.lens(s0); self.on("a1", "tenth", d=-.2); self.play(A.to("te", 1), run_time=.35); self.on("a1", "166", d=-.5); self.play(A.to("te", 0), run_time=.25); self.play(A.to("n", 1), run_time=.35)

        def field(m, c, v):
            t = m.time; wall(m, c, .14); g = ease(0, 1, v["g"]); a = 1 - g
            for i in range(166):
                if i in LEFT_: continue
                a > .01 and wheel(c, *FAR[i], .29, RIND[(i * 7) % 10], a=a if a > .98 else a, rough=False)
            for i in LEFT_:
                (x0, y0), (x1, y1) = FAR[i], NEAR[ORDER[i]]; h = clip(1.5 * g - .5 * ORDER[i] / 43); h = ease(0, 1, h); x, y = lerp(x0, x1, h), lerp(y0, y1, h) + .8 * np.sin(PI * h); r = lerp(.29, .41, h); dim = v["d"] * (i not in BOTH); wheel(c, x, y, r, mix(RIND[(i * 7) % 10], "#6A4030", .55 * dim), seed=i); q = clip(44 * v["r"] - ORDER[i]); ribbon(c, x - .55 * r, y - .15 * r, r * .62, mix(MOSS, "#6A4030", .4 * dim), q)
                q = clip(23 * v["p"] - ORDER[i]) if i in BOTH else 0; q > .01 and ribbon(c, x + .60 * r, y - .15 * r, r * .62 * (1 + .6 * (1 - q)), PLUM, q)
        L1, L2, L3 = Word("a ribbon on the left: 43", 44, CREAM), Word("... and on the right?", 44, CREAM), [Word(x, 40, CREAM) for x in ("always", "agree", "pure", "chance")]; HALF, Y1, Y2 = Word("a half", 72, CREAM), Word("2014", 46, CREAM), Word("2021", 46, CREAM); QM = Word("?", 200, "#E8C6DE")
        X0, B0, HH = 4.85, -2.45, 5.2
        def fields(m, c, v):
            field(m, c, v); t = m.time; k = v["k"]
            if k > .01:
                box(c, 3.82, .1, 6.1, 7.0, .25, "#4A2216", .80 * k); x1, x2 = lerp(X0, X0 - .95, v["y"]), X0 + .95
                bar(c, x1, B0, 1.35, HH * v["h"] * 22 / 43, k); v["y"] > .01 and bar(c, x2, B0, 1.35, HH * .5 * v["y"], 1); line(c, [(3.0, B0), (6.65, B0)], .05, CREAM, k)
                for Y, q, w in ((B0 + HH, v["m1"], L3[:2]), (B0 + HH / 4, v["m2"], L3[2:])):
                    u = 1 + v["pl"] * .5 * np.sin(6 * t) * (Y < 0); [line(c, [(2.85 + .30 * i, Y), (3.02 + .30 * i, Y)], .07 * u, "#FFC977", q) for i in range(13)]; [o.draw(c, 1.85, Y + .28 - .56 * j, 1 + .10 * (u - 1), q) for j, o in enumerate(w)]
                HALF.draw(c, X0, B0 + HH * .5 + .55, .9, v["hl"] * k); Y1.draw(c, x1, B0 - .42, .85, v["yl"]); Y2.draw(c, x2, B0 - .42, .85, v["yl"])
            v["q"] > .01 and QM.draw(c, 3.8, .2, 1.6 + .08 * np.sin(3 * t), v["q"] * (1 - k))
        B = Painted(fields, r=0., g=0., p=0., d=0., k=0., h=0., m1=0., m2=0., y=0., yl=0., hl=0., q=0., pl=0.); s1 = tag("each cheese is one of the 166"); self.on("b1", d=-.35); self.swap([A, s0], [B, s1]); self.on("b1", "ribbon", d=-.1); self.play(B.to("r", 1), run_time=1.3); self.on("b1", "take", d=-.1); self.play(B.to("g", 1), run_time=1.6); self.on("b1", "think", d=-.2); self.play(B.to("q", 1), run_time=.4)
        s2 = src("Cortes & Lawrence, 2021; Beygelzimer et al., 2023"); self.on("c1", "always", d=-.2); self.play(B.to("k", 1), B.to("m1", 1), FadeOut(s1), run_time=.4); self.play(FadeIn(s2), run_time=.2); self.on("c1", "quarter", d=-.4); self.play(B.to("m2", 1), run_time=.3); self.on("c1", "got", d=-.1); self.play(B.to("h", 1), B.to("p", 1), run_time=.9); self.play(B.to("hl", 1), run_time=.25); self.on("c1", "half", 2, d=-.1); self.play(B.to("d", 1), run_time=.8)
        self.on("d1", "2021", d=-.4); self.play(B.to("yl", 1), B.to("y", 1), run_time=1.0); self.on("d1", "lottery", d=-.1); self.play(B.to("pl", 1), run_time=.4); self.on("d1", "agreement", d=.3); self.play(B.to("pl", 0), run_time=.3)
        WQ = Word("How unsure is a judge?", 60, CREAM)
        def duo(m, c, v):
            t = m.time; c.save(); z = 1.04 + .015 * t; c.scale(z, z); cellar(m, c, .05, 1.1, 0, -.3)
            for s, w in ((-1, JL[0]), (1, JR[1])): person(c, s * 3.6, .75, 1.35, w, t + s, ((-.7, -1.3 + .25 * tap(t, s + 1)), (.7, -1.3)), .1, look=-1.2 * s); hammer(c, s * 3.6 - s * .95, -1.0 + .35 * tap(t, s + 1), 1.2, .5 * s)
            table(m, c); wheel(c, 0, -.05 + .05 * np.sin(2 * t), 1.65, RIND[4], turn=.12 * np.sin(1.2 * t), seed=6); c.restore(); sign(c, WQ, 0, -2.85, v["w"], 1, pad=.8)
        C = Painted(duo, w=0.); self.on("d1", "how", d=-.35); self.swap([B, s2], [C]); self.play(C.to("w", 1), run_time=.3); self.close(END)
