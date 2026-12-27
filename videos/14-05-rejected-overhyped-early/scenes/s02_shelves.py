"""14.5, scene 2: the shelf of the rejected and the shelf of the celebrated."""
from kit import *

T = dict(a1=0.4, b1=12.5, c1=22.6, d1=29.5)
END = 38.1
MUSIC = [(0, .6), (11, .5), (22, .5), (29, .6)]


class Shelves(S):
    T, sid = T, "s02_shelves"
    def construct(self):
        light("day")
        TOP, BOT = Word("turned away", 50, CREAM), Word("celebrated", 50, CREAM); L = {k: Word(k, 40, CREAM) for k in ("2014", "2013", "2021", "2023", "not yet")}; CUP = [Word(x, 40, CREAM) for x in ("won a contest", "in 2024")]
        def shelf(c, Y, w, v_): box(c, 0, Y, 16, .62, .04, "#8A5230"); rect(c, 0, Y + .29, 16, .06, "#F2C47E"); rect(c, 0, Y - .42, 16, .22, "#3A1A12", .28); w.draw(c, -6.35, Y - .02, .80, v_, left=True)
        def both(m, c, v):
            t = m.time; c.save(); z = v["z"]; c.scale(z, z); c.translate(-v["cx"], -v["cy"]); soft(m, c, 0, .9, .2, 1.25); shelf(c, .30, TOP, 1); shelf(c, -3.50, BOT, v["b"]); R = 1.48; Y1, Y2 = .61 + R, -3.19 + R
            def roll(x, Y, col, q, f, u, sd, p=1.): X = lerp(9.5, x, ease(0, 1, q)); q > .001 and wheel(c, X, Y + .3 * np.sin(PI * clip((1 - f) / 2)) + .03 * p * np.sin(3 * t), R * p, col, f, -(X - x) / R if f > 0 else 0, u, seed=sd)
            glow(c, -6 + 12 * v["lt"], 1.9, 3.4, "#FFF6D0", .7 * (0 < v["lt"] < 1)); roll(-4.9, Y1, RIND[5], v["r0"], -1, U_DISTIL, 1); roll(-1.6, Y1, RIND[1], v["r1"], v["f1"], U_MAP, 2, 1 + .06 * v["pf"]); roll(1.7, Y1, RIND[2], v["r2"], v["f2"], U_SHAM, 3); cloth(c, 5.1, Y1 - .1, 1.18, t, v["k1"])
            roll(-3.2, Y2, RIND[3], v["r3"], -1, U_STEPS, 4); roll(.6, Y2, RIND[8], v["r4"], v["f4"], U_ABC, 5); cloth(c, 5.1, Y2 - .1, 1.18, t + 2, v["k2"])
            for x, w, Y, q in ((-4.9, "2014", .30, 0), (-1.6, "2013", .30, v["n1"]), (1.7, "2021", .30, v["n2"]), (.6, "not yet", -3.50, v["n4"])): x > -3 and L[w].draw(c, x, Y - .02, .85, q)
            if v["f4"] < 0: [disc(c, .6 + .5 * (i - 1) + .15 * np.sin(2 * t + i), Y2 + 1.1 + ((t * .35 + i / 3) % 1) * 1.1, .12 + .16 * ((t * .35 + i / 3) % 1), "#F6E6CC", .35 * (1 - (t * .35 + i / 3) % 1)) for i in range(3)]
            v["f2"] < 0 and ribbon(c, 2.75, Y1 + 1.10, .75, "#E8B65E", v["n2"])
            if v["gx"] < 7: X = v["gx"]; c.save(); c.translate(X, 0); c.save(); c.translate(1.55, -2.55); c.scale(-1, 1); cart(c, 0, 0, 1.05, t, RIND[:9], 3 * X); c.restore(); girl(c, 4.45, .55, 1.12, t, 0, ((-.85, -1.25), (-.95, -1.35))); c.restore()
            [lamp(c, x, 5.0, .8, .05 * np.sin(1.1 * t + x), 1, .6) for x in (-3.3, 3.2)] if v["gx"] < 7 else None; c.restore()
        A = Painted(both, z=1., cx=0., cy=0., r0=1., r1=0., f1=1., r2=0., f2=1., r3=0., r4=0., f4=1., b=0., k1=0., k2=0., n1=0., n2=0., n4=0., lt=0., pf=0., gx=0.); self.add(A); self.play(*A.many(z=1.10, cx=0, cy=.9), run_time=1.5); self.on("a1", "authors", d=-.8); s1 = src("Tomas Mikolov, 2023, on the first word2vec paper"); self.play(A.to("r1", 1), FadeIn(s1), run_time=.9); self.on("a1", "maps", d=-.1); self.play(A.to("f1", -1), A.to("n1", 1), run_time=.6)
        self.on("a1", "way", d=-.5); self.out(s1, t=.15); s2 = src("Schaeffer et al., 2025, page 18"); self.play(A.to("r2", 1), FadeIn(s2), run_time=.8); self.on("a1", "won", d=-.4); self.play(A.to("f2", -1), A.to("n2", 1), run_time=.6); g = plate("won a contest, 2024", -3.75, -2.35, 48); self.on("a1", "contest", d=-.2); self.lens(g)
        self.on("b1", d=-.35); self.out(s2, g, t=.15); self.play(*A.many(z=1., cx=0., cy=0., b=1, gx=9), run_time=.9); self.on("b1", "celebrated", d=-.5); self.play(A.to("r3", 1), run_time=.8); self.on("b1", "arrived", d=-.8); self.play(A.to("r4", 1), run_time=.8); self.on("b1", "leading", d=-.6); self.play(*A.many(z=1.03, cx=0, cy=-.04, f4=-1, n4=1), run_time=.8); s4 = src("as of December 2026"); self.lens(s4)
        VAL = [(72.4, Word("72%", 80, CREAM), [Word("a judge for", 42, CREAM), Word("the final answer", 42, CREAM)]), (78.2, Word("78%", 80, CREAM), [Word("a judge for", 42, CREAM), Word("every step", 42, CREAM)])]
        def bars(m, c, v):
            t = m.time; soft(m, c, .10, -1.1, 0, 1.3); wheel(c, -4.55, .2, 2.3, RIND[3], -1, .03 * np.sin(t), U_STEPS, seed=4); panel(c, 2.3, .15, 8.2, 7.1, 1, "#4A2216", .80); line(c, [(-1.2, -1.75), (5.8, -1.75)], .05, CREAM)
            for i, (n, w, ls) in enumerate(VAL): x = (.45, 4.15)[i]; q = v[f"b{i}"]; h = n / 100 * 5.0 * q; bar(c, x, -1.75, 1.9, h); w.draw(c, x, -1.75 + h + .52, .95, clip(3 * q - 1.5)); [l.draw(c, x, -2.25 - .55 * j, .82) for j, l in enumerate(ls)]
        B = Painted(bars, b0=.02, b1=.02); self.on("c1", "in", d=-.1); s5 = src("Lightman et al. 2023: maths problems, best of 1,860 tries"); self.swap([A, s4], [B, s5]); self.on("c1", "judge", d=-.5); self.play(B.to("b1", 1), run_time=1.1); self.on("c1", "beaten", d=-.2); self.play(B.to("b0", 1), run_time=.9)
        C = Painted(lambda m, c, v: (both(m, c, {k: 0. for k in v} | dict(z=1.02 + .004 * m.time, cx=0., cy=0., r0=1., r1=1., f1=-1., r2=1., f2=-1., r3=1., r4=1., f4=-1., b=1., k1=v["k"], k2=v["k"], n1=1., n2=1., n4=1., lt=v["lt"], pf=v["pf"], gx=9.))), lt=0., pf=0., k=0.); self.on("d1", d=-.3); self.swap([B, s5], [C]); self.play(C.to("lt", 1), C.to("k", 1), run_time=2.0)
        def taste(m, c, v):
            t = m.time; c.save(); z = 1.06 + .008 * t; c.scale(z, z); cellar(m, c, .04, 1.1, 0, -.3, girl_=clip(.12 + .15 * t)); jury(c, -4.4, .45, .92, JL[:2] + JL[2:], t); jury(c, 4.4, .45, .92, JR, t + 1); table(m, c); [wheel(c, x, -1.12, .62, RIND[i], seed=i) for i, x in enumerate((-6.2, -4.6, -3.0, 3.0, 4.6, 6.2))]; c.restore()
        D = Painted(taste); self.on("d1", "experts", d=-.4); self.swap([C], [D]); self.on("d1", "almost", d=-.3); q = plate("turned away = a good sign?", 0, -2.75, 60); self.lens(q); self.close(END)
