"""14.1, scene 3: the first suspect, the soil. The tortoise walks OpenAI's real points."""
from kit import *
DAY["now"] = "noon"

T = dict(a1=0.6, b1=7.0, c1=22.5, d1=42.0, e1=49.8)
END = 65.3
MUSIC = [(0, .35), (22, .5), (48, .3)]
MONTH = dict(zip(("01 02 03 04 05 06 07 08 09 10 11 12").split(), "January February March April May June July August September October November December".split()))


class Soil(S):
    T, sid = T, "s03_soil"
    def construct(self):
        OUR = Word("how full: our judgement", 46, CREAM)
        def pic(m, c, v):
            t = m.time; shelf(m, c, [v["f"] * (.13 + .03 * np.sin(2 * t + 1.3 * i)) for i in range(5)], icons=1, names=1); sign(c, OUR, 0, 3.45, v["o"], 1, pad=.55)
        A = Painted(pic, f=0., o=0.); self.add(A); self.cue(A, "a1", "each", f=1, t=.8); self.cue(A, "a1", "fill", d=-.3, o=1)

        Q = [Word(s, k, col, w) for s, k, col, w in (("Ilya Sutskever", 48, PENCIL, "BOLD"), ("December 2024", 38, "#7A5A4A", "NORMAL"), ("“Pre-training as we", 50, PENCIL, "BOLD"), ("know it will", 50, PENCIL, "BOLD"), ("unquestionably end.”", 50, PENCIL, "BOLD"))]; NET, OVER = Word("there's only one internet", 50, CREAM), Word("Pre-training is over.", 72, PENCIL)
        def pic2(m, c, v):
            t = m.time; place(m, c, "glass"); tabletop(m, c); gardener(c, 4.0, -.6, 1.35, t, ((-.95, -.5 + .1 * np.sin(2 * t)), (.95, -.45 + .08 * np.sin(1.7 * t))), smile=1 - 1.6 * v["over"], look=-.7); trowel(c, 5.35, -1.0, .75, -.3 + .1 * np.sin(1.7 * t))
            paper(c, -3.2, .75, 6.9, 5.3, Q, 1, .010 * np.sin(.8 * t), gap=.84, top=.75); sign(c, NET, -3.2, -3.2, v["net"], 1, pad=.6)
            if v["over"] > .01: note_(c, OVER, -1.6, -2.75, lerp(1.5, 1, v["over"]), v["over"], .07, "#FFE29A")
        B = Painted(pic2, net=0., over=0.); self.on("b1", d=-.45); self.swap([A], [B]); self.cue(B, "b1", "theres", net=1); self.cue(B, "b1", "round", net=0, t=.3); self.cue(B, "b1", "shorter", d=.3, over=1, t=.35)

        WHEN = [Word(f"{n} · {MONTH[d[5:]]} {d[:4]}", 46, CREAM) for d, _, n in PATH[:-1]] + [Word("November 2026", 46, CREAM)]; UNREL, WS = Word("0.732 · not released", 46, CREAM), Word("less surprise", 44, CREAM)
        def pic3(m, c, v):
            t = m.time; p = v["p"]; z = v["z"]; k = lerp(.72, 1.4, z); fx, fy = v['fx'] * z, lerp(-.12, -.75, z); c.save(); c.scale(k, k); c.translate(-fx, -fy); wall(m, c, 1); q = clip(1.6 * p - .5); q < .99 and gardener(c, .0 + 7 * q, -1.0, .82, t, ((-.95, -.6 + .12 * np.sin(2 * t)), (.8, -1.1)), look=-.8, legs=True); pegs(c, p + .01)
            arm_ = [("GPT-4", 1), ("GPT-4.5", 4), ("GPT-5", 6), ("GPT-6.2 Astra", 12)]
            for n, i in arm_: g = clip((p - i) * 1.0 + 1.0) if i != 12 else v["last"]; g > .02 and tree(c, n, 1, t, g, clip(3 * g - 2), r=.42)
            x = stand(p); tortoise(c, x, GROUND - .10, .85, t, v["go"], -1 if 4.02 < p < 4.98 else 1); goldup(c, -.79, wy(136.7, 1) + .58, wy(150, 1), v["up"], .62)
            if v["st"] > .01: line(c, [(6.30, GROUND - .3), (6.30, GROUND + 1.6 * v["st"])], .16, LAMP)
            c.restore(); w = WHEN[int(round(p))]; sign(c, w, -9, -3.45, 1, .95, pad=.5); lab(c, "GPT-5", -1.85, 3.02, .74, v["l5"]); lab(c, "GPT-4", -3.0, -.05, .74, v["l5"]); lab(c, "GPT-4.5", 3.15, 1.52, .74, v["l45"]); lab(c, "GPT-6.2 Astra", .80, 2.35, .72, v["l6"]); sign(c, UNREL, 9, -3.45, v["st"], .95, pad=.5)
            if v["ax"] > .01: line(c, [(-4.6, 3.3), (lerp(-4.6, 5.3, v["ax"]), 3.3)], .10, CREAM, v["ax"]); poly(c, [(5.65, 3.3), (5.2, 3.52), (5.2, 3.08)], CREAM, clip(4 * v["ax"] - 3)); sign(c, WS, -4.6, 3.3, clip(4 * v["ax"] - 3), .9, pad=.45)
        C = Painted(pic3, p=0., z=1., fx=-2.9, go=.2, up=0., l5=0., l45=0., l6=0., st=0., last=0., ax=0.)
        self.on("c1", d=-.45); self.swap([B], [C]); self.cue(C, "c1", "looked", ax=1, t=.8); self.cue(C, "c1", "one", d=-.6, go=1, p=1, t=1.7); self.cue(C, "c1", "after", d=.2, p=2, t=.6); self.cue(C, "c1", "only", d=-.9, p=3, t=.8); self.cue(C, "c1", "small", d=-.1, p=4, ax=0, t=.8)
        self.cue(C, "c1", "once", d=-.1, fx=-1.6, t=.7); self.cue(C, "c1", "went", d=-.1, p=5, t=1.0); self.cue(C, "c1", "gpt", 3, p=6, l5=1, t=.8); self.cue(C, "c1", "gpt", 4, d=-.1, l45=1, t=.4); self.cue(C, "c1", "still", up=1, t=1.0)
        self.cue(C, "d1", d=-.5, z=0, l5=0, l45=0, up=0, t=.8); self.on("d1", "got", d=-.2); self.play(C.to("p", 12, rate_func=linear), run_time=2.0); self.cue(C, "d1", "fast", d=-.1, last=1, l6=1, go=.2, t=.7); self.cue(C, "d1", "whatever", st=1, t=.5)

        NOTE = [Word(s, 46, PENCIL) for s in ("measured on OpenAI's own code", "some may have leaked into training", "test scores didn't speed up to match")]; ME = [Word(s, k, col, w) for s, k, col, w in (("METR, 24 November 2026", 44, "#4A3024", "MEDIUM"), ("“METR does not have a", 48, PENCIL, "BOLD"), ("consensus view on this.”", 48, PENCIL, "BOLD"))]
        def pic4(m, c, v):
            t = m.time; bench(m, c); verdict(c, 0, -4.2, -2.55, 1.75, v["f"], t); trowel(c, -4.2, 3.05, .80, .35 + .05 * np.sin(1.4 * t));
            line(c, [(-6.1, -2.55 + 1.75 * 2.42), (-2.3, -2.55 + 1.75 * 2.42)], .06, LAMP, v["brim"])
            for i, w in enumerate(NOTE): u = v["n"] - i; u > .01 and note_(c, w, 2.30, 2.95 - 1.15 * i - .6 * (1 - ease(0, 1, u)), .71, clip(1.6 * u), .012 * np.sin(t + i))
            v["pa"] > .01 and paper(c, 2.98, lerp(-7, -1.85, v["pa"]), 7.5, 2.75, ME, 1, .008 * np.sin(t), gap=.72, top=.68)
        D = Painted(pic4, f=.15, brim=0., n=0., pa=0.); self.on("e1", d=-.45); self.swap([C], [D]); self.cue(D, "e1", "fill", d=-.2, f=.80, brim=1, t=1.2); self.cue(D, "e1", "measured", n=1, brim=0); self.cue(D, "e1", "some", n=2); self.cue(D, "e1", "test", n=3); self.cue(D, "e1", "group", d=-.4, pa=1, t=.6); self.close(END)
