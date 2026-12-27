"""14.7, scene 3: late afternoon where two valleys part. Does practising what can be checked help with what can't? The first pebble and the first pin."""
from places import *

T = dict(a1=0.4, b1=12.9, c1=22.1, d1=30.2, e1=42.9, f1=48.2, g1=62.7, h1=67.7, i1=73.1)
END = 86.7
MUSIC = [(0, .4), (18, .15), (24, .4), (54, .3), (66, .1), (70, .4), (88, .6)]


def stake(c, x, y, k, a, tick=True):
    """A surveyor's flag: this bit has been measured."""
    if a > .01: line(c, [(x, y), (x, y + 1.05 * k)], .08 * k, "#5E3826", a); poly(c, [(x, y + 1.05 * k), (x + .80 * k, y + .80 * k), (x, y + .52 * k)], "#7E8A56", a); tick and line(c, [(x + .12 * k, y + .78 * k), (x + .24 * k, y + .66 * k), (x + .46 * k, y + .90 * k)], .06 * k, "#FFF6E0", a)
def _evening(c):
    sky(c, "late"); glow(c, -3.5, .8, 6.5, "#FFF3C4", 1); disc(c, -3.5, .75, .5, "#FFFBE6"); [slabs(c, x, y, w, h, 7, 140 + i, "#A8845A", "#F0C48C", dim="#FBD9A0", da=.35) for i, (x, y, w, h) in enumerate(((-8, -.4, 3.6, 2.0), (1.0, -.5, 3.4, 1.4), (8.4, -.4, 3.8, 2.6)))]
    fade(c, 0, -2.6, 24, 5.4, [(0, "#EDBE80", 1), (.4, "#C98E5C", 1), (1, "#8A563C", 1)]); r = np.random.default_rng(35); [line(c, [(x, y), (x + r.uniform(.2, 1.1), y + .02)], .02, "#7A4A34" if r.random() < .6 else "#FFE0A4", .28) for x, y in zip(r.uniform(-11, 11, 300), r.uniform(-4.9, -.1, 300))]
def _farhills(c): sky(c, "late"); glow(c, 0, .4, 7, "#FFF3C4", 1); disc(c, 0, .5, .7, "#FFFBE6"); [slabs(c, x, y, w, h, 7, 160 + i, "#A8845A", "#F0C48C", dim="#FBD9A0", da=.5) for i, (x, y, w, h) in enumerate(((-6, -1.0, 4.4, 1.8), (5.8, -1.0, 4.6, 2.2)))]
def _felt(c): rect(c, 0, 0, 24, 13, "#66704E"); r = np.random.default_rng(37); [line(c, [(x, y), (x + r.uniform(-.12, .12), y + r.uniform(-.12, .12))], .016, "#8E9A6C" if r.random() < .5 else "#444C38", .35) for x, y in zip(r.uniform(-10, 10, 5200), r.uniform(-5, 5, 5200))]; glow(c, -2, 3, 9, "#F0C48C", .30)


class Which(S):
    T, sid = T, "s03_which"
    def construct(self):
        CH, QQ, SP, ST, TH, CO = W("can be checked", 54), W("?", 190, "#FFF6E0"), W("it spreads", 62), W("it stays put", 62), W("cheap to practise", 54), W("costly", 54)
        def way(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); fork(m, c, t); signpost(c, 0, -1.95, .95)
            for s in ("l", "r"):      # the skill goes on up the valleys
                for i in range(6): X, Y = WAY[s][6 + 6 * i]; stake(c, X + (.42 if s == "r" else -.62) * (1 - i / 9), Y, .62 * (1 - .12 * i), clip(v["up"] * 6 - i))
            for i in range(8): X = -6.6 + .98 * i; a = clip(v["ch"] * 8 - i); i and a > .01 and line(c, [(X - .98, -3.05), (X, -3.05)], .06, "#8A6438", a); stake(c, X, -3.05, .95, a, i > 0)
            brass(c, CH, 3.6, -2.65, v["cl"], .72); [(glow(c, s * 3.1, 1.75, 1.35, "#5E2E38", .85 * v["q"]), QQ.draw(c, s * 3.1, 1.75 + .07 * np.sin(2 * t + s), .72, v["q"])) for s in (-1, 1)]
            scout(c, v["px"], -3.35, 1.45, t, (v["lx"], v["ly"]), step=v["w"]); c.restore()
        A = Painted(way, z=1.28, cx=-2.6, cy=-.5, ch=0., cl=0., q=0., up=0., px=-8.6, lx=.8, ly=.1, w=1.); tg = tag(); self.add(A, tg)
        self.play(A.to("px", -5.2, rate_func=linear), run_time=self.left("a1", "sense", d=.2)); self.play(A.to("w", 0), A.to("lx", -.5), A.to("ly", .8), A.to("z", 1.0), A.to("cx", 0), A.to("cy", 0), run_time=1.0); self.play(A.to("lx", .8), run_time=.4)
        self.go(A, "a1", "practiced", d=-.5, rt=1.1, ch=1, lx=-.9, ly=-.7); self.go(A, "a1", "checked", cl=1, rt=.4); self.go(A, "a1", "nobody", rt=.7, z=2.0, cx=-4.3, cy=.45, lx=-.9, ly=.8); self.play(A.to("lx", .9), run_time=.5); self.go(A, "a1", "valleys", d=-.3, rt=.8, z=1, cx=0, cy=0, q=1); self.go(A, "a1", "practicing", rt=.4, lx=-.8, ly=-.8); self.go(A, "a1", "better", lx=.8, ly=.8)
        # your pebble, once
        def plates(m, c, v): dish(m, c, m.time, "oak", SP, ST, v["px"], v["py"], v["li"], v["gr"], al=v["l"], ar=v["r"], rock=v["rk"])
        D = Painted(plates, l=0., r=0., px=0., py=-1.2, li=1., gr=0., rk=0.); y = plate("Your pebble", 0, 3.22, 50); self.on("b1", d=-.3); self.swap([A, tg], [D]); D.set(py=-1.2); self.play(D.to("gr", 1), D.to("py", .2), run_time=.45); self.show(y)
        self.go(D, "b1", "left", l=1, px=-2.6, py=.5, rt=.8); self.go(D, "b1", "right", r=1, px=2.6, rt=1.1); self.play(D.to("px", 0), D.to("py", .3), run_time=.8); self.play(D.to("li", 0), run_time=.25); self.play(D.to("gr", 0), D.to("rk", .12), run_time=.5)
        # Amodei: the flags go on up both valleys
        A.set(z=1.0, cx=0., cy=0., q=0., cl=0., ch=1., up=0., px=-5.2, lx=.6, ly=.8); self.on("c1", d=-.3); n1 = quote(["“We already see substantial generalization", "from things that verify to things that don't.”"], 2.75, 44); s1 = src("Dario Amodei, 13 February 2026"); self.swap([D, y], [A, tag()]); self.show(n1, s1); self.on("c1", "says", d=-.2); self.play(A.to("up", 1, rate_func=linear), run_time=1.8)
        k = plate("Claude, by Anthropic, helps make this series", 0, 3.1, 44); self.on("c1", "one", d=-.15); self.play(FadeOut(n1), run_time=.25); self.show(k); self.play(A.to("z", 1.9), A.to("cx", -4.2), A.to("cy", .55), A.to("lx", 0), A.to("ly", 0), run_time=1.6)
        # METR's two slopes
        def slopes(m, c, v):
            t = m.time; lay(m, c, still(m, "evening", _evening, 1.2)); u = v["u"] * .49
            for i, (x0, w) in enumerate(((-6.9, TH), (.35, CO))):
                x1 = x0 + 6.4; n = 16; top, face = (("#C6CB8C", "#7E8A56"), ("#D9A0A8", "#8E5A68"))[i]; poly(c, [(x0 - .5, -1.90), (x1 + .1, -1.90), (x1 - .3, -2.25), (x0 - .9, -2.25)], "#3A2028", .35)
                for j in range(n): X, H = x0 + 6.4 * j / n, 3.75 * (j + 1) / n; rect(c, X + .2, -1.95 + H / 2, .41, H, mix(face, "#3A2028", .16 * (j % 2))); poly(c, [(X, -1.95 + H), (X + .4, -1.95 + H), (X + .52, -1.83 + H), (X + .12, -1.83 + H)], top)
                q = u + (.24 if i == 0 else 0); scout(c, lerp(x0 + .3, x1, q), lerp(-1.80, 1.85, q) + .12, .82, t + i, (.7, .6), step=1); brass(c, w, x0 + 3.2, -2.9, 1, .84)
        M_ = Painted(slopes, u=0.); s2 = src("METR, 20 November 2026. Not to scale"); self.on("d1", d=-.3); self.swap([A, k, s1] + [m for m in self.mobjects if m not in (A, k, s1)], [M_, s2, tag()]); self.play(M_.to("u", 1, rate_func=linear), run_time=self.left("d1", "though", d=.1)); p = plate("dearer still: open", 1.12, 3.2, 32); self.on("d1", "still", d=-.2); self.show(p)
        # the chasm
        W_OPEN = W("open-ended", 54)
        def chasm(m, c, v):
            t = m.time; o = v["o"]; lay(m, c, still(m, "farhills", _farhills, 1.2)); fade(c, 0, -2.4, 17, 4.4, [(0, "#F6C88C", 0), (.45, "#8A4A44", .9), (1, "#3A2028", 1)]); [curls(m, c, i, -3 + .7 * i + .15 * np.sin(.5 * t + i), -3.3 + .3 * np.sin(2 * i), .7, .55) for i in range(9)]
            for s in (-1, 1):
                e = lambda y: s * (o + .16 * np.sin(5 * y) + .10 * np.sin(11 * y + s) + .10 * (-1.0 - y)); ys = np.linspace(-1.0, -4.6, 40); poly(c, [(s * 9, -1.0)] + [(e(y), y) for y in ys] + [(s * 9, -4.6)], "#8E5C40")
                for j in range(9): y0 = -1.0 - .40 * j; poly(c, [(s * 9, y0), (e(y0), y0), (e(y0 - .2), y0 - .2), (s * 9, y0 - .2)], mix("#D99E64", "#6E4436", j / 8)); line(c, [(s * 9, y0), (e(y0), y0)], .03, "#F6D29A", .7 * (1 - j / 9))
                line(c, [(s * 9, -.97), (e(-1.0), -.97)], .16, "#F6D8A0"); [pine(c, s * x, -.95, k, ("#6A6A3C", "#8E8850", "#C2A864")) for x, k in ((6.4, 1.3), (5.3, .9))]; line(c, [(e(y), y) for y in ys], .06, "#4A2A28")
            brass(c, CH, -4.4, -2.45, 1, .74); brass(c, W_OPEN, 4.5, -2.45, 1, .80); scout(c, -2.3 - .85 * o, -.98, 1.22, t, (.9, -.1 - .3 * o), tilt=-.05 * o)
        G = Painted(chasm, o=.12); s3 = src("Kapoor, Bommasani & Narayanan, November 2026"); self.on("e1", d=-.3); self.swap([m for m in self.mobjects if m is not M_] + [M_], [G, s3]); self.play(G.to("o", .5, rate_func=linear), run_time=max(.3, self.left("e1", "growing", d=-.4))); p = plate("“a growing chasm”", 1.7, 3.1, 64); self.play(G.to("o", 1.7), FadeIn(p), run_time=1.6)
        # the four papers
        NO = W("rejected", 58, "#A8432E"); WK = [W("July", 44), W("July", 44), W("October", 44), W("October", 44)]
        def four(m, c, v):
            t = m.time; lay(m, c, still(m, "felt", _felt, 1.15))
            for i in range(4):
                a = clip(v["n"] - i); x = -5.1 + 3.4 * i; q = clip(v["no"] - i); b = v["b"] * (i > 1)
                if a < .01: continue
                with at(c, x, -.55 + 5 * (1 - a) + .12 * b, 1.12 + .04 * b, (-.03, .02, -.015, .03)[i]):
                    b > .01 and glow(c, 0, 0, 3.1, "#FFE6B0", .7 * b); box(c, -.09, -.11, 2.85, 4.0, .06, "#3A2028", .35); box(c, 0, 0, 2.85, 4.0, .06, "#FFF6DF"); rect(c, 0, 1.45, 2.1, .2, "#8A5A6A"); rect(c, 0, 1.13, 1.5, .12, "#C9A884")
                    for j in range(9): rect(c, -.55 if j % 2 else -.55, .72 - .22 * j, 1.0, .07, "#CDB596"); rect(c, .62, .72 - .22 * j, 1.0, .07, "#CDB596")
                    box(c, .62, -.75, 1.0, .8, .04, "#F1D9AC"); line(c, [(.22, -1.0), (.5, -.75), (.75, -.85), (1.0, -.5)], .05, "#7E8A56"); WK[i].draw(c, 0, -1.62, .9)
                    if q > .01:
                        with at(c, 0, .25, 1 + 1.2 * (1 - q), .18): box(c, 0, 0, 2.7, .85, .1, "#FFF6DF", .9 * q, "#A8432E", .07); NO.draw(c, 0, 0, .86, q)
        F = Painted(four, n=.6, no=0., b=0.); s4 = src("CRUX 2, July and October 2026"); self.on("f1", d=-.3); self.swap([G, p, s3] + [m for m in self.mobjects if m not in (G, p, s3)], [F, s4, tag("drawing of the papers")]); q1 = plate("an unpublished paper's question", 0, 3.0, 52); self.on("f1", "question", d=-.2); self.play(FadeIn(q1), F.to("n", 1), run_time=.5); q2 = plate("about a week", 0, 3.0, 52); self.on("f1", "week", d=-.2); self.play(FadeOut(q1), F.to("n", 2, rate_func=linear), run_time=.35); self.show(q2); q3 = plate("judged by the real authors", 0, 3.0, 52); self.on("f1", "written", d=-.2); self.play(FadeOut(q2), F.to("n", 3), run_time=.3); self.show(q3)
        self.go(F, "f1", "four", rt=.4, n=4); self.on("f1", "how", d=-.2); q4 = plate("How many got in?", 0, 3.0, 60); self.play(FadeOut(q3), run_time=.2); self.show(q4); self.on("g1", d=-.55); self.play(F.to("no", 4, rate_func=linear), run_time=1.1); self.on("g1", "experiments", d=-.2); q5 = plate("better experiments", 3.4, 3.0, 50); self.play(FadeOut(q4), F.to("b", 1), run_time=.35); self.show(q5)
        # the first pin: over the map to the fork
        L1, L2 = [W("most get in:", 50), W("it spreads", 50)], [W("still rejected:", 50), W("it stays put", 50)]; FL = flags()[0]
        P = Painted(lambda m, c, v: pinmap(m, c, v, 0, FL, L1, L2, ("#FFB060", .12, .12)), **FLY); self.on("h1", d=-.3); self.swap([m for m in self.mobjects if m is not F] + [F], [P, tag()]); self.on("h1", "lets", d=-.3); push(self, P)
        self.go(P, "i1", "most", n1=1); self.go(P, "i1", "spreads", hot=1); self.go(P, "i1", "papers", 2, n2=1, hot=.3); self.go(P, "i1", "doesnt", hot=.8, rt=1.0); self.close(END)
