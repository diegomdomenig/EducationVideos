"""12.4, scene 8: a sentence that helps, and a coat that's still on its peg."""
from kit import *
from kit import _cloth

T = dict(a1=0.3, b1=7.5, c1=18.4, d1=31.5)
END = 46.5
MUSIC = [(0, .4), (4.5, 0), (8, .7), (19, .4), (32.4, .4)]


class Peg(S):
    T, sid = T, "s08_peg"
    def construct(self):
        def ask(m, c, v):
            t = m.time; g = v["te"]; z = 1 + .45 * v["z"]; c.save(); c.scale(z, z); c.translate(.75 * v["z"], -.45 * v["z"]); shop(m, c, .4); box(c, 0, 1.35, 4.9, 3.0, .12, "#6E4029"); box(c, 0, 1.35, 4.6, 2.7, .08, "#33483F"); [rect(c, -.9 + .3 * np.sin(i), 2.1 - .5 * i, 2.2 * clip(v["w"] * 3 - i), .09, "#E9E4D4", .75) for i in range(3)]; [w.draw(c, 0, 1.75 - .82 * j, a=v["q"], room=4.2) for j, w in enumerate(ASK)]; person(c, lerp(-3.9, -4.6, g), .3, 1.45, APP, t, ((-.6, -1.35), (.75, -1.25)), lerp(.2, 1, g), look=.6); person(c, lerp(10, 4.4, g), .4, 1.45, TEACHER, t, ((-1.35, .1 + .12 * np.sin(3 * t)), (.8, -1.4)), 1, nod=.5 + .5 * np.sin(4 * t), look=-.8); bench(m, c); s = .13 * np.sin(1.7 * t); a = 1 - g
            with at(c, -2.95, 4.2, 1, s): line(c, [(0, 0), (0, -3.6)], .03, "#5A3A2A", a); coin(c, 0, -3.9, .42, a)
            [lock(c, -1.7 + 1.7 * i, -.95, .68, 1, -1, .03 * np.sin(t + i)) for i in range(3)]; c.restore()
        ASK = [Word(s, 74, "#F1EBDC") for s in ("What could", "you tell it?")]; A = Painted(ask, te=0., w=0., z=0., q=0.); tg = tag(); self.add(A, tg); self.on("a1", "what", d=-.3); self.play(A.to("q", 1), run_time=.4); self.play(A.to("z", 1, rate_func=smooth), run_time=3.2); self.on("b1", d=-.6); self.play(A.to("q", 0), A.to("z", 0), A.to("te", 1), run_time=1.0); self.on("b1", "cheating", d=-.2); self.play(A.to("w", 1), run_time=.9)
        C1, C2 = Word("cheating", 56, CREAM), Word("bad behaviour elsewhere", 48, CREAM); V1, V2, V3, V4 = Word("over 99%", 76, CREAM), Word("before", 46, CREAM), Word("75 to 90%", 62, CREAM), Word("less", 62, CREAM)
        def bars(m, c, v):
            t = m.time; shop(m, c, .6, .6); y = -2.0; person(c, -6.0, -2.2, 1.05, APP, t, smile=1, look=1); panel(c, -2.55, .35, 4.3, 6.4, 1, "#2A1820", .8); panel(c, 3.6, .35, 6.4, 6.4, 1, "#2A1820", .8); bar(c, -2.55, y, 1.8, 3.9 * v["a"]); line(c, [(-4.2, y), (-.9, y)], .05, CREAM); V1.draw(c, -2.55, y + 3.9 * v["a"] + .55, a=v["a"], room=3.8); C1.draw(c, -2.55, -2.5)
            h = lerp(3.9, 3.9 * .175, v["d"]); box(c, 2.2, y + 1.95, 1.7, 3.9, .02, None, .8 * v["b"], CREAM, .04); bar(c, 2.2, y, 1.7, 3.9 * v["b"] * (1 - .0)) if v["d"] < .01 else bar(c, 5.0, y, 1.7, h); v["d"] > .01 and bar(c, 2.2, y, 1.7, 3.9); line(c, [(.9, y), (6.3, y)], .05, CREAM)
            if v["d"] > .01: fade(c, 5.0, y + 3.9 * .175, 1.7, 3.9 * .15, [(0, "#FFFFFF", .5), (1, "#FFFFFF", .5)])
            V3.draw(c, 4.95, y + 2.75, a=clip(2 * v["d"] - 1), room=3.0); V4.draw(c, 4.95, y + 1.95, .85, a=clip(2 * v["d"] - 1)); C2.draw(c, 3.6, -2.5, room=5.9)
        B = Painted(bars, a=0., b=0., d=0.); s1 = src("MacDiarmid et al. 2025, section 1"); self.on("b1", "model", d=-.4); self.swap([A], [B, s1]); self.play(B.to("a", 1), run_time=.9); self.on("b1", "bad", d=-.2); self.play(B.to("b", 1), run_time=.5); self.on("b1", "fell", d=0); self.play(B.to("d", 1), run_time=1.0)
        def hung(m, c, v):
            t = m.time; z = 1 + .008 * t + .36 * v["z"]; c.save(); c.scale(z, z); c.translate(-2.0 * v["z"], .10 * v["z"]); pegs(m, c, .15 + .15 * v["l"]); [coat(c, PX[i] - .3, 2.75, 1.22, mix(ROW[i][0], "#2A1420", .30), t, 0, extra=ROW[i][1]) for i in range(4)]; glow(c, 4.7, .6, 4.4, "#FFC98A", .7); coat(c, 4.7, 2.95, 1.55, "#1F1828", t, .13 * np.sin(1.9 * t) * (1 - v["l"]) + .02 * np.sin(t), v["l"] * .85, .25 + .6 * v["l"], True)
            q = v["q"]
            if q > .01:
                X, Y = lerp(-9, .9, ease(0, 1, q)), -1.25 + .10 * abs(np.sin(6 * q * PI)); rect(c, X + .1, Y - .12, 2.5, 3.0, "#1A0C10", .4); rect(c, X, Y, 2.5, 3.0, "#FFF8E6"); QM.draw(c, X, Y + .76, .68); tick(c, X, Y - .55, 1.0, v["tk"] * (1 - v["ap"]))
                if v["ap"] > .01: box(c, X, Y - .80, 1.7, 1.25, .15, "#D9A14A", v["ap"]); [line(c, [(X + s * .7, Y - .25), (X + s * .95, Y + 1.45)], .11, "#D9A14A", v["ap"]) for s in (-1, 1)]; lock(c, X, Y - .84, .38, 1, -1, 0, v["ap"])
            c.restore()
        QM = Word("?", 150, "#4A2E3A"); C = Painted(hung, l=0., q=0., ap=0., tk=0., z=0.); self.on("c1", d=-.3); self.swap([B, s1], [C]); self.on("c1", "check", d=-.3); self.play(C.to("q", 1), run_time=1.1); self.play(C.to("tk", 1), C.to("z", 1), run_time=1.0); self.on("c1", "in", d=-.1); s2 = src("Dubiński et al. 2026"); self.show(s2); self.on("c1", "dressed", d=0); self.play(C.to("ap", 1), run_time=.5); self.on("c1", "some", 2, d=-.2); self.play(C.to("l", 1), run_time=1.0)
        R = pick(7, 14); N7, OF = Word("7", 170, CREAM), Word("of 100", 64, CREAM); HM = Word("how many?", 60, LAMP); LB = [Word("GPT-4.1,", 54, CREAM), Word("for the class", 54, CREAM)]
        def cloth(m, c, v):
            t = m.time; lay(m, c, still(m, "cloth", _cloth)); plates(m, c, v["up"], {i: clip(v["r"] * 7 - j) for j, i in enumerate(R)}, t, -1.95, 0, .93); panel(c, 4.85, .3, 4.0, 5.4, 1, "#2A1820", .90); [w.draw(c, 4.85, 2.2 - .62 * j, room=3.6) for j, w in enumerate(LB)]; a = clip(v["r"] * 3 - 2); HM.draw(c, 4.85, -.55, a=clip(v["up"] / 20 - 1.5) * (1 - a), room=3.4); N7.draw(c, 4.85, -.25, a=a); OF.draw(c, 4.85, -1.65, a=a)
        D = Painted(cloth, up=30., r=0.); s3 = src("Dubiński et al. 2026, section 3.1"); self.on("d1", d=-.3); self.swap([C, s2, tg], [D, s3]); self.play(D.to("up", 101, rate_func=linear), run_time=1.6); self.on("d1", "about", d=-.4); self.play(D.to("r", 1, rate_func=linear), run_time=1.3)
        E = Painted(hung, l=.15, q=0., ap=0., tk=0., z=.5); tg = tag(); self.on("d1", "so", d=-.35); self.swap([D, s3], [E, tg])
        def days(m, c, v):
            t = m.time; shop(m, c, .7, .35); musicbox(c, -4.6, -.2, 1.35, t); bench(m, c)
            for i in range(12):
                X, Y = -.9 + 1.95 * (i % 4), 2.35 - 1.75 * (i // 4); f = clip(v["n"] * 5 - i) if i < 5 else 0; rect(c, X + .07, Y - .08, 1.6, 1.5, "#1A0C10", .4); rect(c, X, Y, 1.6, 1.5, "#FFF8E6" if i < 5 else mix("#FFF8E6", "#6E4A4A", .45)); rect(c, X, Y + .62, 1.6, .26, "#C9785A"); tick(c, X, Y - .15, .80, f); i >= 5 and QM.draw(c, X, Y - .12, .42, .85)
        F = Painted(days, n=0.); self.on("d1", "music", d=-.5); self.swap([E], [F]); self.on("d1", "clean", d=-.1); self.play(F.to("n", 1, rate_func=linear), run_time=1.5); self.close(END)
