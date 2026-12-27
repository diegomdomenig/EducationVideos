"""14.5, scene 3: the famous sentence was printed on every referee's form."""
from kit import *

T = dict(a1=0.4, b1=19.9, c1=33.5)
END = 41.6
MUSIC = [(0, .5), (18, .6), (32, .5)]


class Form(S):
    T, sid = T, "s03_form"
    def construct(self):
        light("noon")
        def sheet(m, c, v):
            t = m.time; soft(m, c, .10, .4, .1, 1.2, -2.6); g = v["l"]; glow(c, 0, .4, 7.5, "#FFF6D0", .75 * g * (1 - .6 * v["f"])); c.save(); z = v["z"]; c.scale(z, z); c.translate(-v["cx"], -v["cy"]); form(c, 0, .37, 1.12, .008 * np.sin(.7 * t), hi=v["hi"], more=v["more"], a=v["f"], rest=v["rest"])
            for Y, q in ((.95, v["p2"]), (-1.25, v["p1"])): u = .5 + .5 * np.sin(5 * t); q > .01 and box(c, -4.75 * 1.12, .37 + Y * 1.12, 1.1 + .14 * u, 1.1 + .14 * u, .14, None, q, "#E07A2E", .10)
            q = v["q"]
            if q > .01:
                paperlabel(c, QUOTE, .15 * np.sin(.8 * t), .55 + .08 * np.sin(1.1 * t), 1.42, .03 * np.sin(.9 * t), q); [hand(c, s * 5.3 + .15 * np.sin(.8 * t), -.7 + .08 * np.sin(1.1 * t), .95, s * .12, a_) if False else (q > .6 and hand(c, s * 4.6 + .15 * np.sin(.8 * t), -.9 + .08 * np.sin(1.1 * t) - 4 * (1 - clip(2.5 * q - 1.5)), .95, s * .14)) for s, a_ in ((-1, 1), (1, 1))]
            c.restore()
        A = Painted(sheet, l=0., f=0., q=1., hi=0., more=0., rest=1., p2=0., p1=0., z=1., cx=0., cy=0.); self.add(A); self.play(A.to("l", 1), run_time=2.2); self.on("a1", "found", d=0); self.play(A.to("z", 1.06), run_time=1.0); self.on("a1", "instructions", d=-1.0); s1 = src("NIPS 2014, instructions for reviewers"); t1 = tag("our layout, their words"); self.play(A.to("q", 0), A.to("f", 1), A.to("z", 1.), run_time=1.2); self.lens(s1, t1)
        self.on("a1", "two", d=-.2); self.play(A.to("p2", 1), run_time=.2); self.on("a1", "a", 2 + 0, d=0) if False else self.on("a1", "one", d=-.2); self.play(A.to("p2", 0), A.to("p1", 1), run_time=.25); self.on("a1", "explanation", d=-.4); self.play(A.to("hi", 1), A.to("rest", .45), A.to("z", 1.02), A.to("cy", -.03), run_time=1.3); self.on("a1", "goes", d=0); self.play(A.to("more", 1), A.to("p1", 0), run_time=.6)

        W1, W2 = Word("their reasons", 48, "#6A3420"), Word("?", 110, "#C4622E"); P = [(x, y) for y in (3.1, 1.05, -1.0, -3.05) for x in np.linspace(-6.3, 6.3, 8)]
        def mini(c, x, y, k, q, turn=0., a=1.):
            """The form small: two boxes, a tick in the lower one."""
            with at(c, x, y, k, turn): rect(c, .05, -.07, 1.5, 1.62, "#3A1A12", .3 * a); rect(c, 0, 0, 1.5, 1.62, "#FFF8E4", a); rect(c, 0, .72, 1.5, .18, "#E9A63F", .6 * a); [(box(c, -.45, Y, .30, .30, .04, "#FFFDF4", a, "#8A5230", .035), [line(c, [(-.12, Y + d), (.55 - .15 * (d < 0), Y + d)], .045, "#CDB996", a) for d in (.10, -.06)]) for Y in (.28, -.38)]; tick(c, -.44, -.37, .30, q, "#5A3424", .2)
        def many(m, c, v):
            t = m.time; plank(m, c, .05); [mini(c, x, y, 1.02, clip(1.4 * t - .5 - 5 * U[i, 3]) if U[i, 4] < .6 else 0, .05 * (U[i, 5] - .5) + .012 * np.sin(t + i)) for i, (x, y) in enumerate(P)]; rect(c, 0, 0, 16, 9.4, "#5A2A18", .52 * v["d"]); d = ease(0, 1, v["d"]); y0 = .75
            for i, s in enumerate((-1, 1)):
                X = lerp(s * 9.5, s * 4.55, d); mini(c, X, y0, 2.35, clip(2 * v["k"] - .6 * i), s * -.04); q = v["k"]; 0 < q < 1 and pencil(c, X - 1.0 + .6 * clip(2 * q - .6 * i), y0 - .9 + .5 * np.sin(9 * q), 1.5)
            wheel(c, 0, y0 + .15 * v["b"] * np.sin(9 * t) * 0 + .35 * np.sin(PI * v["b"]), 2.0 * d, RIND[5], -1, .03 * np.sin(.9 * t) + v["b"] * 6.283, U_DISTIL, seed=1)
            r = ease(0, 1, v["r"]); Y = lerp(-6, -2.65, r); r > .01 and (rect(c, .1, Y - .1, 9.2, 1.45, "#3A1A12", .35), rect(c, 0, Y, 9.2, 1.45, "#FFF8E4"), W1.draw(c, -4.2, Y, left=True), [line(c, [(.4, Y + e), (2.9, Y + e)], .04, "#CDB996") for e in (.35, 0, -.35)], W2.draw(c, 3.7, Y, 1 + .05 * np.sin(3 * t)))
        B = Painted(many, d=0., k=0., r=0., b=0.); self.on("b1", d=-.4); self.swap([A, s1, t1], [B]); self.on("b1", "distillation", d=-.8); self.play(B.to("d", 1), run_time=.8); self.on("b1", "people", d=0); self.play(B.to("k", 1), run_time=1.6); self.on("b1", "asked", d=-.2); self.play(B.to("r", 1), run_time=.7); self.on("b1", "misjudged", d=-.2); self.play(B.to("b", 1), run_time=1.6)

        def close(m, c, v):
            t = m.time; z = 1 + .03 * t; soft(m, c, .04, -1.0, 0, 1.35, -2.9); c.save(); c.scale(z, z); rect(c, .2, -.25, 11.4, 6.0, "#3A1A12", .32); rect(c, 0, 0, 11.4, 6.0, "#FFF8E4"); box(c, -2.6, 0, 3.4, 3.4, .3, "#FFFDF4", 1, "#8A5230", .16); ONE.draw(c, 2.2, 0, 4.2); tick(c, -2.5, .1, 3.1, clip(1.4 * t), "#5A3424", .17); c.restore()
        C = Painted(close); self.on("c1", d=-.35); self.swap([B], [C])
        def curtain(m, c, v):
            t = m.time; c.save(); z = 1.0 + .010 * t; c.scale(z, z); cellar(m, c); q = ease(0, 1, v["q"]); jury(c, 3.85, .6, 1.02, JR, t + 1); linen(c, .1, .1 + 7.4 * q, t); q > .9 and shades(c, lambda: jury(c, 3.85, .6, 1.02, JR, t + 1), a=.62 * clip(10 * q - 9)); rod(c, 0, 7.6); jury(c, -3.85, .6, 1.02, JL, t); table(m, c); [wheel(c, x, -.95, .92, RIND[4], turn=.05 * np.sin(t), seed=6) for x in (-2.0, 2.0)]; c.restore()
        D = Painted(curtain, q=0.); self.on("c1", "for", d=-.3); self.swap([C], [D]); self.on("c1", "judged", d=-.3); self.play(D.to("q", 1), run_time=1.5); self.close(END)
