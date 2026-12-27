"""14.1, scene 7: what can still be asked, and three things to check in summer 2027."""
from kit import *
DAY["now"] = "honey"

T = dict(a1=0.6, b1=22.8, c1=32.2, d1=52.5)
END = 61.6
MUSIC = [(0, .35), (30, .25), (60, .4)]


class Next(S):
    T, sid = T, "s07_next"
    def construct(self):
        Q, SO, CA, Y1, Y2 = Word("What would the next step bring?", 52, CREAM), Word("more soil", 48, CREAM), Word("more care", 48, CREAM), Word("2024 and 2025: mostly up", 48, CREAM), Word("2026: along as well", 48, CREAM)
        HOP = [("GPT-4o", 0), ("GPT-5", 0), ("GPT-6.2 Astra", 0)]
        def pic(m, c, v):
            t = m.time; k = .85 + .006 * np.sin(.2 * t); c.save(); c.scale(k, k); c.translate(-1.25, -.20); wall(m, c, 1); [tree(c, n, 1, t, r=.42) for n, _ in HOP]; P = {n: (wx(M[n]["surprise"], 1), wy(M[n]["epoch"], 1)) for n, _ in HOP}; X, Y = P["GPT-6.2 Astra"]
            if v["o"] > .01: a = v["o"]; pulse = .12 * np.sin(4 * t); line(c, [(X + .6, Y), (X + 1.55 + pulse, Y)], .15, CREAM, a); poly(c, [(X + 1.95 + pulse, Y), (X + 1.45 + pulse, Y + .32), (X + 1.45 + pulse, Y - .32)], CREAM, a); line(c, [(X, Y + .66), (X, Y + .90 + .4 * pulse)], .15, CREAM, a); poly(c, [(X, Y + 1.28 + .4 * pulse), (X - .32, Y + .86 + .4 * pulse), (X + .32, Y + .86 + .4 * pulse)], CREAM, a)
            def leg(a, b, u):
                if u > .01: q = (lerp(a[0], b[0], u), lerp(a[1], b[1], u)); line(c, [a, q], .17, GOLDEN); d = np.hypot(b[0] - a[0], b[1] - a[1]); n = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); poly(c, [(q[0] + .3 * n[0], q[1] + .3 * n[1]), (q[0] - .15 * n[0] - .3 * n[1], q[1] - .15 * n[1] + .3 * n[0]), (q[0] - .15 * n[0] + .3 * n[1], q[1] - .15 * n[1] - .3 * n[0])], GOLDEN)
            o, f = P["GPT-4o"], P["GPT-5"]; leg((o[0] + .62, o[1] + .2), (f[0] + .10, f[1] - .62), v["u"]); leg((f[0] + .65, f[1] + .15), (X - .75, Y - .15), v["w"]); tortoise(c, X, GROUND - .10, .85, t, .3); c.restore()
            sx, sy = lambda q: .85 * (q - 1.25), lambda q: .85 * (q - .20)
            for n, d in (("GPT-4o", 1.86), ("GPT-5", 1.72)): lab(c, n, sx(P[n][0]) - d, sy(P[n][1]), .84, v["l"])
            lab(c, "GPT-6.2 Astra", sx(X) - 2.52, sy(P["GPT-5"][1]) - .95, .76, v["l"]); sign(c, Q, -1.0, -3.42, v["q"], 1, pad=.55); sign(c, Y1, -2.7, -3.42, v["y1"], 1, pad=.55); sign(c, Y2, 2.7, -3.42, v["y2"], 1, pad=.55)
        A = Painted(pic, l=1., q=0., o=0., u=0., w=0., y1=0., y2=0.); self.add(A); s0 = src("places: OpenAI · heights: Epoch AI").move_to([-6.62, 3.48, 0], aligned_edge=LEFT)
        SH = Word("The share depends on the rule", 52, CREAM)
        def pic0(m, c, v):
            t = m.time; bench(m, c); fade(c, 0, .82, 17, .3, [(0, "#D9A066", 1), (1, "#7A4629", 1)]); [crate(c, -4.4 + 2.95 * (i % 4), 2.0 - 2.2 * (i // 4), 1.06, t, 10, .9 if i in (2, 3) else 0, 1, i) for i in range(4)]; gardener(c, 0, -2.55, 1.15, t, ((-1.1, .3 + .15 * np.sin(2 * t)), (1.1, .3 + .15 * np.sin(2 * t + 2))), look=np.sin(.9 * t)); sign(c, SH, 0, -3.35, v["s"], 1, pad=.55)
        A0 = Painted(pic0, s=0.); self.remove(A); self.add(A0); self.cue(A0, "a1", "how", s=1); self.on("a1", "what", d=-.3); self.swap([A0], [A, s0]); self.cue(A, "a1", "next", d=-.3, q=1); self.cue(A, "a1", "soil", d=-.2, o=1); self.cue(A, "a1", "2024", d=-.3, q=0, o=0, y1=1); self.cue(A, "a1", "big", d=-.1, u=1, t=1.2); self.cue(A, "a1", "2026", d=-.2, y1=0, y2=1, t=.4); self.cue(A, "a1", "open", d=-.4, w=1, t=1.4)

        ONLY, SOILL = Word("if only guessing counted", 48, CREAM), Word("if the soil had nothing left", 48, CREAM)
        def pic2(m, c, v):
            t = m.time; wall(m, c); d = v["d"]; H = -.35
            for n in ("GPT-4o", "o1", "o3"): x, y = wx(M[n]["surprise"]), wy(M[n]["epoch"]); X = x + SPLAY[n] * lerp(1, 1.5, d); y = lerp(y, H, d); arm(c, x, GROUND + .02, X, y + .28, 1, t, .20); apple(c, X, y, .50); lab(c, n, lerp(LP[n][0], X + (-.35 if n == "GPT-4o" else .25 if n == "o3" else 0), d), lerp(LP[n][1], H + 1.25, d), .72)
            X, Y = wx(.876), wy(136.7); arm(c, X, GROUND, X, Y + .28, 1, t, .20); apple(c, X, Y, .5); lab(c, "GPT-4.5", X + .3, Y + 1.28, .74); gardener(c, 1.95, -.36, 1.20, t, look=np.sin(t)); sign(c, ONLY, 0, -3.40, 1, 1, pad=.55)
        B = Painted(pic2, d=0.); self.on("b1", d=-.45); self.swap([A, s0], [B]); self.on("b1", "first", d=-.4); self.play(B.to("d", 1), run_time=1.2)
        def pic3(m, c, v):
            t = m.time; c.save(); c.scale(1.35, 1.35); c.translate(-1.85, .60); wall(m, c, 1); [tree(c, n, 1, t, r=.42) for n in ("GPT-5",)]; g = v["g"]; X = wx(.761, 1); pegs(c, 12); g < .99 and tree(c, "GPT-6.2 Astra", 1, t, 1 - g, 1 - clip(3 * g), r=.42); tortoise(c, lerp(X, wx(.888, 1), g), GROUND - .10, .85, t, 1, -1); c.restore(); sign(c, SOILL, 0, -3.40, 1, 1, pad=.55)
        C = Painted(pic3, g=0.); self.on("b1", "and", d=-.35); self.swap([B], [C]); self.cue(C, "b1", "nobody", g=1, t=2.0)

        def card(head, *ls): return [Word(head, 58, PENCIL)] + [Word(s, 50, q, w) for s, q, w in ls]
        G, BR = "#3E2A22", "#8E3A2A"; K = [card("1 · Further along the wall", ("OpenAI's surprise below 0.74", BR, "BOLD"), ("now 0.761 · same chart and text", G, "MEDIUM"), ("undecided if none is published", G, "MEDIUM")),
            card("2 · Same pace", ("best public model:", BR, "BOLD"), ("5 to 14 points higher", BR, "BOLD"), ("now 174.7 · Epoch's index", G, "MEDIUM"), ("undecided if the index changes", G, "MEDIUM")),
            card("3 · Still no breakdown", ("no large lab shows gains by cause,", BR, "BOLD"), ("with numbers others can check", BR, "BOLD"), ("now: none", G, "MEDIUM"))]
        PC = [Word(s, 76, CREAM) for s in ("70%", "65%", "90%")]; BY, OJ = Word("by 30 June 2027", 48, CREAM), Word("how sure: our judgement", 40, SOFT)
        def pic4(m, c, v):
            t = m.time; bench(m, c); i0 = v["i"]
            for i, ws in enumerate(K):
                x = (i - i0) * 15
                if abs(x) < 14.5: paper(c, x - 1.1, .55, 10.6, 4.9, ws, 1, .006 * np.sin(t + i), gap=.98 if len(ws) < 5 else .84, top=.90); disc(c, x + 5.4, .9, 1.35, "#8E3A2A"); disc(c, x + 5.4, .9, 1.22, "#B5503A"); PC[i].draw(c, x + 5.4, .9, 1)
            sign(c, BY, -3.7, -3.3, v["b"], 1, pad=.55); sign(c, OJ, 3.5, -3.3, v["b"], 1, pad=.55)
        def pic5(m, c, v):
            t = m.time; c.save(); c.scale(1.7, 1.7); c.translate(-3.95, 1.25); wall(m, c, 1); pegs(c, 12); X = wx(.761, 1); arm(c, X, GROUND, X, 3.5, 1, t, .13, .7); Z = wx(.74, 1); s = v["s"]; s > .01 and (line(c, [(Z, GROUND - .2), (Z, GROUND + 2.3 * s)], .13, GOLDEN), poly(c, [(Z, GROUND + 2.3 * s), (Z + .75, GROUND + 2.3 * s - .24), (Z, GROUND + 2.3 * s - .5)], GOLDEN)); tortoise(c, X + .1 + .15 * v["s"], GROUND - .1, .8, t); gardener(c, 2.2, -1.1, .72, t, ((-.8, -1.0), (1.1, .1 + .1 * np.sin(3 * t))), look=.8); c.restore(); sign(c, MARK, 3.6, 2.9, s, 1, pad=.55); sign(c, NOW, -3.9, -3.35, 1, 1, pad=.5)
        MARK, NOW = Word("our mark: 0.74", 54, CREAM), Word("November 2026: 0.761", 48, CREAM); D = Painted(pic5, s=0.); E = Painted(pic4, i=0., b=1.)
        WR = Word("to check in summer 2027", 50, CREAM)
        def pic6(m, c, v):
            t = m.time; bench(m, c); [paper(c, -4.55 + 4.55 * i, .35 + .06 * np.sin(1.2 * t + i), 4.25, 4.7, NN[i], ease(0, 1, v["n"] - i), .02 * np.sin(t + 2 * i), top=1.0, gap=1.25) for i in range(3)]; sign(c, BY, 0, 3.45, v["b"], 1, pad=.5); sign(c, WR, 0, -3.35, v["w"], 1, pad=.55)
        NN = [[Word(a, 110, "#8E3A2A"), Word(b, 58, PENCIL), Word(d, 58, PENCIL)] for a, b, d in (("1", "less surprise:", "below 0.74"), ("2", "test scores:", "same pace"), ("3", "breakdown:", "still none"))]; F0 = Painted(pic6, b=0., w=0., n=1.); self.on("c1", d=-.45); self.swap([C], [F0]); self.cue(F0, "c1", "write", n=2); self.cue(F0, "c1", "expect", d=.1, n=3); self.cue(F0, "c1", "end", b=1); self.cue(F0, "c1", "so", w=1); self.on("c1", "first", d=-.35); self.swap([F0], [D]); self.cue(D, "c1", "will", d=-.1, s=1); self.on("c1", "past", d=-.3); self.swap([D], [E], t=.35); self.on("c1", "second", d=.35); self.play(E.to("i", 1), run_time=.6)
        self.on("d1", d=-.2); self.play(E.to("i", 2), run_time=.6); self.close(END)
