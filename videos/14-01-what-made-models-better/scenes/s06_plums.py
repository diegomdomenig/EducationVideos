"""14.1, scene 6: the empty row, and the ten or thirty plums."""
from kit import *
DAY["now"] = "noon"

T = dict(a1=0.6, b1=15.8, c1=19.6, d1=37.6, e1=47.4, f1=58.7, g1=71.3)
END = 87.5
MUSIC = [(0, .35), (28, .1), (50, .5), (62, .3)]
SOILC, CAREC = "#8A5636", "#6E9455"


def grid(c, x, y, k, t, soil, care, gold=0., both=None, dim=0.):
    """Crates of ten: two columns are the soil's doubling, three rows the care's tripling. The corner of two needs both."""
    dx, dy = 2.78 * k, 2.06 * k; both = min(soil, care) if both is None else both
    for i in range(2):
        for j in range(3):
            a = 1. if i == j == 0 else soil if j == 0 else care if i == 0 else both
            if a > .01: s = ease(0, 1, a); crate(c, x + (i - .5) * dx, y + (j - 1) * dy + (1 - s) * .7 * k, k * (.8 + .2 * s), t, 10, gold if i and j else 0, s * (1 - (0 if i and j else dim)), 3 * i + j)


class Plums(S):
    T, sid = T, "s06_plums"
    def construct(self):
        ZERO, BYM, WHAT = Word("0 of 22", 110, CREAM), Word("computing power, published by the maker", 44, CREAM), Word("?", 56, "#A98A60")
        def pic(m, c, v):
            t = m.time; place(m, c, "shed", "dusk")
            for r in range(2):
                y0 = 3.18 - 2.15 * r; line(c, [(x, y0 + .10 * np.sin(PI * (x + 7) / 14) * -2) for x in np.linspace(-7.2, 7.2, 30)], .07, "#3E241C")
                for i in range(11):
                    n = 11 * r + i; a = clip(v["n"] * 22 - n); x = -6.1 + 1.22 * i; y = y0 - .20 * np.sin(PI * (x + 7) / 14); s = .09 * np.sin(1.5 * t + 1.1 * n)
                    if a > .01:
                        with at(c, x, y, a, s): line(c, [(0, 0), (0, -.35)], .04, "#F3E2C2"); rect(c, .05, -1.10, 1.06, 1.50, "#2A0E12", .4); box(c, 0, -1.03, 1.06, 1.50, .10, "#FFF3D0"); disc(c, 0, -.48, .07, "#8A5A3A"); line(c, [(-.3, -.95), (.3, -.95)], .05, "#D9C195"); line(c, [(-.3, -1.22), (.2, -1.22)], .05, "#D9C195"); WHAT.draw(c, 0, -1.05, .0001 + v["q"], v["q"])
            v["z"] > .01 and (sign(c, ZERO, 0, -2.0, v["z"], .95, pad=.8), sign(c, BYM, 0, -3.35, v["z"], 1, pad=.5))
        A = Painted(pic, n=.22, q=0., z=0.); s0 = src("leaders of Epoch's index · Our World in Data, Dec 2026").move_to([-6.62, 3.50, 0], aligned_edge=LEFT); self.add(A); self.play(A.to("n", 1), run_time=1.6); self.cue(A, "a1", "breakdown", q=1); self.on("a1", "22", d=-.2); self.play(FadeIn(s0), run_time=.4); self.cue(A, "a1", "one", z=1)

        FILL = Word("Would they fill up?", 66, CREAM)
        def pic1(m, c, v): DAY['now'] = 'dusk'; shelf(m, c, [0] * 5, 0, 0, 0, 1, 1, 1, 1); lamp(c, 5.9, -2.8, 1.5, m.time); DAY['now'] = 'noon'; sign(c, FILL, -1.0, -1.75, v["w"], 1, pad=.6)
        B = Painted(pic1, w=0.); self.on("b1", d=-.45); self.swap([A, s0], [B]); self.cue(B, "b1", "fill", d=-.4, w=1, t=.4)

        SOI, CAR, QU = Word("better soil ×2", 48, CREAM), Word("better care ×3", 48, CREAM), Word("How many are down to the soil?", 54, CREAM)
        def pic2(m, c, v):
            t = m.time; wall(m, c, 1, "morning"); plumtree(c, lerp(0, -4.35, v["s"]), -3.0, lerp(1.35, 1.12, v["s"]), t, 10, 1, 1); k = .98
            if v["s"] > .01: grid(c, 3.55, .30, k, t, v["soil"], v["care"], both=v["both"])
            if v["na"] > .01: box(c, -.62, .35, 2.1, 1.5, .25, NIGHT, .92 * v["na"]); number(c, round(v["num"]), -.62, .35, 1.25, v["na"])
            sign(c, SOI, 3.55, -3.42, v["lso"], .95, pad=.5); sign(c, CAR, 3.55, -3.42, v["lca"], .95, pad=.5); sign(c, QU, 0, -3.35, v["q"], 1, pad=.65)
        C = Painted(pic2, s=0., soil=0., care=0., both=0., num=10., na=0., lso=0., lca=0., q=0.); tg = tag("our own example").move_to([-6.62, 3.48, 0], aligned_edge=LEFT); self.on("c1", d=-.45); self.swap([B], [C, tg]); self.cue(C, "c1", "gives", d=-.3, s=1, na=1, t=.8); self.cue(C, "c1", "soil", soil=1, num=20, lso=1, t=.8); self.cue(C, "c1", "better", 2, soil=0, num=10, lso=0, t=.5); self.cue(C, "c1", "care", d=-.1, care=1, num=30, lca=1, t=.8)
        self.cue(C, "c1", "with", soil=1, both=1, num=60, lca=0, t=1.0); self.cue(C, "c1", "how", d=0, q=1)

        FS, FC, PS, PC = Word("soil first", 50, CREAM), Word("care first", 50, CREAM), Word("soil brought 10", 50, CREAM), Word("soil brought 30", 50, CREAM)
        def pic3(m, c, v):
            t = m.time; place(m, c, "grass"); v["r"] < .99 and plumtree(c, lerp(3.6, 12, v["r"]), -3.3, 1.18, t); rect(c, 0, -.35, .08, 6.3, "#F3EBD6", v["r"] * .8)
            for s, x, hd, ft, a, soil, care, both in ((0, -3.5, FS, PS, 1, v["s1"], v["c1"], v["c1"]), (1, 3.5, FC, PC, v["r"], v["s2"], v["c2"], v["s2"])):
                if a < .01: continue
                hot = v["h1"] if s == 0 else v["h2"]
                if hot > .01: k = .92; dx = 2.78 * k; n = 3 if s else 1; mark = (x + .5 * dx, .15 + (n - 3) / 2 * 2.06 * k, 2.6 * k + .30, (n - 1) * 2.06 * k + 1.9 * k + .24)
                grid(c, x, .15, .92, t, soil, care, both=both); hot > .01 and box(c, *mark, .2, None, hot, GOLDEN, .13); sign(c, hd, x * 1.26, 3.45, a, 1, pad=.5); sign(c, ft, x, -3.40, hot, 1.05, pad=.55)
        D = Painted(pic3, r=0., s1=0., c1=0., s2=0., c2=0., h1=0., h2=0.); self.on("d1", d=-.45); td = tag("our own example"); td.move_to([0, 3.46, 0]); self.swap([C, tg], [D, td]); self.cue(D, "d1", "becomes", s1=1, t=.6); self.cue(D, "d1", "brought", h1=1); self.cue(D, "d1", "but", d=-.3, r=1, c1=1, t=.6); self.cue(D, "d1", "there", c2=1, t=.7); self.cue(D, "d1", "soil", 2, s2=1, t=1.0); self.cue(D, "d1", "brought", 2, h2=1)

        TW, TB, WS_, WC = Word("20", 110, "#FFE9A8"), Word("need both", 56, "#FFE9A8"), Word("×2 soil", 56, CREAM), Word("×3 care", 56, CREAM)
        def pic4(m, c, v):
            t = m.time; place(m, c, "grass"); k = 1.12 + .012 * np.sin(.5 * t); g = v["g"]; g > .01 and glow(c, 1.6, 1.15, 6.5, GOLDEN, .55 * g); grid(c, 0, .12, k, t, 1, 1, g, 1, .0)
            if v["l"] > .01: a = v["l"]; sign(c, WS_, 5.1, -2.2, a, 1, pad=.5); sign(c, WC, -5.1, 1.2, a, 1, pad=.5)
            sign(c, TW, 5.0, 2.1, g, 1, pad=.7); sign(c, TB, 5.0, .75, g, .92, pad=.5)
        E = Painted(pic4, g=0., l=0.); self.on("e1", d=-.45); tgb = tag("our own example"); self.swap([D, td], [E, tgb]); self.cue(E, "e1", "same", 2, l=1); self.cue(E, "e1", "20", d=-.2, g=1, t=.8)

        R = [Word(s, 48, CREAM) for s in ("soil first", "half each", "soil last")]; P = [Word(s, 60, CREAM) for s in ("20%", "40%", "60%")]; HEAD, SAME = Word("the soil's share", 54, CREAM), Word("same models, counted differently", 48, CREAM)
        def pic5(m, c, v):
            t = m.time; place(m, c, "grass"); grid(c, -3.75, .10, .98, t, 1, 1, 1); box(c, 3.0, .28, 7.3, 5.2, .25, NIGHT, .86 * v["h"]); sign(c, HEAD, 3.0, 3.40, v["h"], 1, pad=.5)
            for i, f in enumerate((.2, .4, .6)):
                a = clip(v["r"] - i); y = 1.65 - 1.62 * i
                if a > .01: R[i].draw(c, -.05, y + .52, 1, a, left=True); box(c, 3.0, y - .18, 6.2, .72, .10, CAREC, a); box(c, -.1 + 6.2 * f * a / 2, y - .18, 6.2 * f * a, .72, .10, SOILC, a); P[i].draw(c, 5.35, y - .18, .85, a)
            sign(c, SAME, 2.6, -3.40, v["s"], 1, pad=.5)
        F = Painted(pic5, h=0., r=0., s=0.); self.on("f1", d=-.45); self.swap([E], [F]); self.cue(F, "f1", "rule", h=1, r=1, t=.6); self.cue(F, "f1", "garden", r=2, t=.7); self.cue(F, "f1", "another", d=-.2, r=3, t=.7); self.on("f1", "partly", d=-.2); self.remove(tgb); self.play(F.to("s", 1), run_time=.5)

        LESS, MORE = Word("fewer games", 44, CREAM), Word("more games", 44, CREAM); PRA, SMALL = Word("same practice", 48, PENCIL), Word("small models only", 60, CREAM)
        def board(c, x, y, k, t, n):
            with at(c, x, y, k):
                box(c, .08, -.1, 4.7, 4.7, .12, "#2A0E12", .45); box(c, 0, 0, 4.7, 4.7, .12, "#5E3A26"); [rect(c, -1.89 + .54 * i, -1.89 + .54 * j, .54, .54, "#F0D9B0" if (i + j) % 2 else "#A8703F") for i in range(8) for j in range(8)]
                for i, (a, b) in enumerate(sorted({(int(q[0] * 8), int(q[1] * 8)) for q in U[60:60 + n]}, key=lambda q: (q[0] * 5 + q[1] * 3) % 11)): X = -1.89 + .54 * a + (.10 * np.sin(1.2 * t + i) if i % 5 == 0 else 0); Y = -1.89 + .54 * b; w = i % 2; poly(c, [(X - .17, Y - .20), (X + .17, Y - .20), (X + .06, Y + .06), (X - .06, Y + .06)], "#FFF6E0" if w else "#3A2430"); disc(c, X, Y + .10, .11, "#FFF6E0" if w else "#3A2430")
        def pic6(m, c, v):
            t = m.time; wall(m, c, 1); board(c, -4.1, .45, 1.12, t, 16); gardener(c, 3.0, -.75, 1.05, t, ((-.9, -.7 + .25 * np.sin(2.4 * t)), (.9, -.7 - .25 * np.sin(2.4 * t))), look=np.sin(t))
            for i, (x, h0, h1, w) in enumerate(((.75, .9, 1.7, LESS), (5.55, 1.7, 3.6, MORE))):
                y = GROUND + h0 * v["b"] + h1 * v["pr"]; arm(c, x, GROUND, x, y, 1, t, .22, 1.1); apple(c, x, y + .3, .46)
                if v["pr"] > .05: goldup(c, x + .85, GROUND + h0 + .3, GROUND + h0 + h1 + .3, v["pr"], .9)
                sign(c, w, x, -3.42, clip(2 * v["b"] - 1) * (1 - v["n"]), .80, pad=.45)
            note_(c, PRA, 2.55, 2.28, .95, v["pl"], .02 * np.sin(t)); sign(c, SMALL, 1.5, -3.38, v["n"], 1, pad=.6)
        G = Painted(pic6, b=.2, pr=0., pl=0., n=0.); tc = tag("Shen, Li et al., 2026 · shapes: illustration").move_to([-6.62, 3.48, 0], aligned_edge=LEFT); self.on("g1", d=-.45); self.swap([F], [G, tc]); self.cue(G, "g1", "taught", d=-.2, b=1, t=3.0); self.cue(G, "g1", "also", pl=1); self.cue(G, "g1", "more", 2, pr=1, t=1.3); self.cue(G, "g1", "whether", n=1); self.close(END)
