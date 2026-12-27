"""14.3, scene 1: forty-nine, and then forty-eight."""
from kit import *

T = dict(a1=0.3, b1=14.3, c1=24.4)
END = 38.5
MUSIC = [(0, .5), (12, .7), (24, .5), (34, .9)]


class Square(S):
    T, sid = T, "s01_square"
    def construct(self):
        N = {n: Word(str(n), 190, "#FBEFD6") for n in (64, 49, 48)}; MU, TI = Word("multiplications", 50, SOFT), Word("×", 90, SOFT); YR = [Word(str(y), 62, "#4A2A22") for y in range(1969, 2026)]; ST, AE = Word("Volker Strassen", 50, "#4A2A22"), Word("complex numbers", 50, "#4A2A22")
        def door(m, c, v):
            t = m.time; z = 1 + .0010 * t; c.save(); c.scale(z, z); barn(m, c, 0, table=False, window=False, at_=(-.45, 3.0)); i = int(t * 9) % 64; patchwork(c, 3.35, .05, .81, t, (t * 13) % 74 if v["off"] < .1 else -1, v["off"], v["g"])
            slate(c, -5.45, 1.65, .60, t, 1, i // 4); slate(c, -2.15, 1.65, .60, t, 2, (i * 5 + 1) % 16); TI.draw(c, -3.80, 1.65)
            for n, q in ((64, 1 - v["off"]), (49, v["off"] - v["g"]), (48, v["g"])): N[n].draw(c, -3.8, -1.0, 1 + .10 * (1 - clip(q)), clip(3 * q - 2))
            MU.draw(c, -3.8, -2.42); y = v["y"]
            if v["n"] > .01: a = v["n"]; box(c, -3.8, -3.36, 6.2, .92, .08, "#FBEFD6", a); YR[int(clip(y, 0, 56))].draw(c, -6.65, -3.36, .85, a, left=True); ST.draw(c, -2.72, -3.36, 1, a * (1 - ease(.5, 3, y)), room=3.6); AE.draw(c, -2.62, -3.36, 1, a * v["cx"], room=3.5)
            if 0 < y < 56:                      # half a century of weather
                b = np.sin(PI * clip(y / 56)) ** .4
                for j in range(70):
                    u = U[j]; X = (u[0] * 18 - (4 + 5 * u[1]) * t) % 18 - 9; Y = (u[2] * 9 - (1 + u[3]) * t) % 9 - 4.5; snow = int((y / 56 * 6 + u[4]) % 2)
                    if snow: disc(c, X, Y, .05 + .05 * u[5], "#FFFFFF", .75 * b)
                    else: c.save(); c.translate(X, Y); c.rotate(3 * t + 9 * u[4]); c.scale(.17, .08); disc(c, 0, 0, 1, PCOL[int(u[5] * 8)], .9 * b); c.restore()
            c.restore()
        A = Painted(door, off=0., g=0., y=0., n=0., cx=0.); self.add(A); self.on("a1", "1969"); self.play(A.to("n", 1), run_time=.3); self.on("a1", "49", d=-.7); self.play(A.to("off", 1, rate_func=linear), run_time=1.3); self.on("a1", "half", d=-.1); self.play(A.to("y", 55.4, rate_func=linear), run_time=self.left("b1", "2025", d=-.1)); A.set(y=56)
        s1 = src("Novikov et al. 2025, AlphaEvolve"); self.on("b1", "language"); self.show(s1); self.on("b1", "48", d=-.4); self.play(A.to("g", 1), run_time=.7); self.on("b1", "complex", d=-.2); self.play(A.to("cx", 1), run_time=.3); self.on("b1", "wasnt", d=0)
        def sail(m, c, v):
            t = m.time; field(m, c, .55 + .05 * t, 4.6, -.3 + .05 * t, 1.04, wind=.8); u = t; X, Y = -4.6 + 1.5 * u, .4 + .9 * np.sin(1.1 * u) + .15 * u; [gold(c, X - .28 * j, Y - .9 * np.cos(1.1 * u) * .25 * j, .5 - .07 * j, 1.4 * t - .3 * j, .16) for j in range(5, 0, -1)]; gold(c, X, Y, 1.05, 1.4 * t); child(c, -5.6 + 1.25 * u, -3.45, 1.25, t, KIDS[0], (.6, 1.6), 1.)
        B = Painted(sail); self.on("b1", "back", d=.45); self.swap([A, s1], [B])
        def inside(m, c, v):
            """A language model as a wall of number grids, lit in waves."""
            t = m.time; fade(c, 0, 0, 17, 10, [(0, "#5E3646", 1), (.55, "#B0644E", 1), (1, "#F0AE6A", 1)]); glow(c, 1.6, .4, 7.5, "#FFD48E", .75); z = .22 * t
            c.save(); c.scale(1 + .02 * t, 1 + .02 * t); c.rotate(-.04)
            for p in range(-4, 5):
                for q in range(-2, 3):
                    X, Y = 2.85 * p + 1.4 * (q % 2), 2.72 * q; L = max(0, np.sin(1.1 * X - .8 * Y - 3.4 * t)) ** 3; slate(c, X, Y, .52, t, 9 * p + q + 60, int(t * 9 + 5 * p + 3 * q) % 16 if L > .25 else -1); L > .05 and glow(c, X, Y, 2.1, LAMP, .55 * L)
            c.restore()
            g = v["g"]; g > .01 and gold(c, lerp(-7.6, .2, g), lerp(2.6, .1, g) + 1.6 * np.sin(PI * g), lerp(1.0, 1.7, g), 6.3 * g)
        D = Painted(inside, g=0.); tg = tag(); self.on("c1", "language", d=-.35); self.swap([B], [D]); self.show(tg); self.on("c1", "tool", d=-.3); self.play(D.to("g", 1), run_time=self.left("c1", "made", d=.1))
        def name(m, c, v):
            t = m.time; field(m, c, .8 + .07 * t, 4.9, -.35 + .09 * t, 1.02 + .006 * t, wind=.7); X = -5.3 + 13 * (1 - ease(0, 1.7, t)); gold(c, X, 2.3 + .30 * np.sin(1.3 * t), .85, .9 * t); [kite(c, -5.2 + 1.7 * i, -.95 + .35 * i * (1 if i < 2 else .6) + .10 * np.sin(t + i), .42, n, t + i, a=1) for i, n in enumerate(("green", "pale", "dark"))]
            for i in range(3): x = -6.1 + 1.55 * i; string(c, x + .5, -2.1, -5.2 + 1.7 * i, -.95 + .35 * i, .6); child(c, x, -3.45, 1.0, t, KIDS[i])
            [w.draw(c, 1.0, 2.35 - 1.5 * i, .92, clip(1.6 * v["w"] - .5 * i)) for i, w in enumerate(TITLE)]
        F = Painted(name, w=0.); self.on("c1", "what", d=-.3); self.swap([D, tg], [F]); self.until(self.t("c1") + 11.3); self.play(F.to("w", 1), run_time=.6); self.close(END)
