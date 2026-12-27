"""14.1, scene 4: the trellis, the shears and the cutting."""
from kit import *
DAY["now"] = "noon"

T = dict(a1=0.6, b1=17.0, c1=37.9)
END = 51.7
MUSIC = [(0, .35), (18, .45), (40, .3)]


class Tools(S):
    T, sid = T, "s04_tools"
    def construct(self):
        COST, WHO = Word("cost to run", 60, PENCIL), Word("often tested by the lab that invented it", 46, CREAM)
        def pic(m, c, v):
            t = m.time; wall(m, c, 1); lattice(c, -3.5, .05, 3.05, v["f"], "#F0DBB0"); a = arm(c, -3.5, GROUND, -3.5, 2.0, v["g"], t, .22, 1.2)
            for i, (x, y) in enumerate(((-5.4, .9), (-1.6, 1.3), (-5.0, 2.6), (-2.0, 2.9))): u = clip(3 * v["g"] - 1.2 - .3 * i); arm(c, -3.5, GROUND + .8 + .5 * i, x, y - .3, u, t, .13, .9); apple(c, x, y, .40 * clip(2 * u - 1), 1)
            apple(c, -3.5, 2.3, .5 * clip(4 * v["g"] - 3)); k = lerp(1.2, .70, v["low"]); s = .06 * np.sin(1.3 * t)
            if v["tag"] > .01: line(c, [(3.4, 4.2), (3.4 + 3 * s, 1.6 + .42 * k)], .05, CREAM, v["tag"]); note_(c, COST, 3.4 + 3 * s, 1.6, k, v["tag"], s)
            verdict(c, 1, 3.8, -1.55, 1.45, v["j"], t, v["ja"]); sign(c, WHO, 0, -3.45, v["who"], .95, pad=.55); tortoise(c, .6 + .1 * t, -3.05, .62, t, 1) if v["ja"] < .01 else None
        A = Painted(pic, f=.02, g=0., tag=0., low=0., who=0., j=0., ja=0.); self.add(A); self.play(A.to("f", 1), run_time=1.8); self.cue(A, "a1", "trellis", d=1.2, g=1, t=2.0); self.cue(A, "a1", "lot", tag=1); self.cue(A, "a1", "cheaper", low=1, t=1.0); self.cue(A, "a1", "whether", d=-.3, tag=0, ja=1, j=.15); self.cue(A, "a1", "lifts", j=.5, t=1.3); self.cue(A, "a1", "tests", who=1, t=.5)

        LATE, FOUR4, FIVE, WHICH = Word("end of 2024", 50, CREAM), Word("three: maths and programming", 50, CREAM), Word("the fourth: five tries, no tools", 50, CREAM), Word("Which of the two?", 60, CREAM)
        def pic1(m, c, v):
            t = m.time; wall(m, c, 1); arm(c, -4.3, GROUND, -4.3, 1.6, 1, t, .24, 1.3); apple(c, -4.3, 1.95, .62); snip = .5 + .5 * np.sin(5 * t); gardener(c, .6, -.5, 1.45, t, ((-1.35, .05 + .06 * np.sin(5 * t)), (.9, -1.0)), look=-.8); shears(c, -1.95, -.05, 1.15, .15 + .5 * snip, 1.15)
            for i in range(9): u = (t * .55 + i * .37) % 1.6; u < 1 and (disc(c, 2.9 + (i * 1.3) % 3.7, lerp(4.3, -2.9, u * u), .30, "#B98524"), disc(c, 2.9 + (i * 1.3) % 3.7, lerp(4.3, -2.9, u * u), .23, "#FFD75E"))
        B0 = Painted(pic1); self.on("b1", d=-.45); self.swap([A], [B0])
        def pic2(m, c, v):
            t = m.time; place(m, c, "glass"); g = v["g"]; X0, X1, K = -6.3, 5.9, 0.; band = v["band"]
            rect(c, 0, .55, 1.7, 7.4, "#FFC861", .55 * band); sign(c, LATE, 0, 3.50, band, .90, pad=.5)
            for i, (a, s1, s2) in enumerate(((0., .07, .26), (-.72, .06, .21), (-1.42, .05, .16), (-2.2, .05, .05))):
                P = [(x, a + s1 * (x - X0) + (s2 - s1) * max(x - K, 0) ** 1.06 + .05 * np.sin(1.6 * x + i)) for x in np.linspace(X0, X1, 60)]; Q = along(P, g); line(c, Q, .34, "#3E2618"); line(c, Q, .23, "#7A5236"); line(c, [(x, y + .05) for x, y in Q], .05, "#B08A62")
                for j in range(2, len(Q), 3): leaf(c, *Q[j], 1.25, (.9 if j % 2 else -.9) + .15 * np.sin(1.4 * t + j), (LEAF, LEAF2, "#557E3E")[j % 3] if i < 3 else ("#A98E58", "#C0A468")[j % 2])
                apple(c, *Q[-1], .46)
            sign(c, FOUR4, -6, 2.50, v["three"], .92, pad=.5); sign(c, FIVE, 3.0, -2.62, v["four"], 1, pad=.5)
            if v["both"] > .01: q = v["both"]; y = lerp(6, -.2, q); disc(c, -1.55, y, 1.35, NIGHT, .85 * q); disc(c, 1.55, y, 1.35, NIGHT, .85 * q); shears(c, -1.55, y, 1.0, .3 + .15 * np.sin(2 * t), .2); ladder_icon(c, 1.55, y, 1.0); sign(c, WHICH, 0, -2.3, v["q"], 1, pad=.6)
        B = Painted(pic2, g=0.05, band=0., three=0., four=0., both=0., q=0.); tg = tag("Epoch AI, April 2026 · illustration"); self.on("b1", "epoch", d=-.35); self.swap([B0], [B, tg]); self.play(B.to("g", .40), run_time=1.0); self.cue(B, "b1", "end", d=-.3, band=1); self.cue(B, "b1", "progress", g=1, t=2.0); self.cue(B, "b1", "all", three=1); self.cue(B, "b1", "computer", four=1)
        self.cue(B, "b1", "longer", d=-.1, both=1, three=0, four=0, t=.7); self.cue(B, "b1", "which", q=1)

        ADD = Word("more than its parents? little published", 46, CREAM)
        def pic3(m, c, v):
            t = m.time; c.save(); c.translate(-2.6, 0); wall(m, c, 1, "honey"); c.restore(); arm(c, -4.6, GROUND, -4.6, 1.7, 1, t, .30, 1.6); [(arm(c, -4.6, GROUND + 1.0 + .7 * i, x, y - .3, 1, t, .16, 1.1), apple(c, x, y, .5)) for i, (x, y) in enumerate(((-6.2, 1.5), (-3.0, 1.3), (-6.0, 3.0), (-3.2, 2.9)))]; apple(c, -4.6, 2.0, .62)
            for i, x in enumerate((-.7, 1.35, 3.4, 5.45)):
                u = clip(v["cut"] * 2.2 - .4 * i); s = clip(v["pots"] * 4 - i); s > .01 and pot(c, x, -1.7 + (1 - s) * -2.5, 1.35, t + i, clip(v["cut"] * 6 - 2 - i), clip(u))
                if 0 < u < 1: leaf(c, lerp(-3.2, x, u), lerp(1.6, -1.6, u) + 2.2 * np.sin(PI * u), 1.6, 5 * u, LEAF2)
            verdict(c, 3, 3.85, 1.2, .90, v["j"], t, v["ja"]); sign(c, ADD, 0, -3.45, v["add"], .95, pad=.55)
        C = Painted(pic3, pots=0., cut=0., j=0., ja=0., add=0.); self.on("c1", d=-.45); self.remove(tg); self.swap([B], [C]); self.cue(C, "c1", "cutting", d=-.4, pots=1, t=.8); self.cue(C, "c1", "where", cut=1, t=3.0); self.cue(C, "c1", "but", ja=1, j=.1); self.cue(C, "c1", "published", j=.6, t=1.2); self.cue(C, "c1", "show", add=1)
        self.close(END)
