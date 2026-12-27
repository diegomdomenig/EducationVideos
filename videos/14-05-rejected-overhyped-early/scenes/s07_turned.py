"""14.5, scene 7: one cheese that stood on both shelves, and how ideas really win."""
from kit import *

T = dict(a1=0.4, b1=14.0, c1=20.6, d1=26.9, e1=43.4, f1=54.4, g1=69.1, h1=84.3)
END = 92.8
MUSIC = [(0, .5), (13, .8), (26, .5), (44, .6), (55, .4), (70, .8)]
MAMB, ATT = "#C96F3B", "#FBF1DC"


class Turned(S):
    T, sid = T, "s07_turned"
    def construct(self):
        light("amber")
        P1, P2 = [Word(x, 48) for x in ("turned down,", "early 2024")], [Word(x, 48) for x in ("the next", "transformer?")]
        def pair(m, c, v):
            t = m.time; c.save(); z = v["z"] + .003 * t; c.scale(z, z); soft(m, c, 0, .6, .1, 1.25); ledge(c, -3.10); d = lerp(3.5, 0, ease(0, 1, v["m"])); R = 2.35; g = ease(0, 1, v["m"]); g > .9 and glow(c, 0, -.4, 5.5, "#FFF6D0", .6 * clip(10 * g - 9)); f = np.cos(PI * v["f"]); f = -1 if v["f"] > .999 else 1 if v["f"] < .001 else f
            for s, k in ((-1, "k1"), (1, "k2")):
                wheel(c, s * d, -.44 + .35 * np.sin(PI * v["f"]), R, RIND[4], f, .03 * np.sin(1.1 * t + s) * (1 - g) + s * 3.14 * np.sin(PI * g) * .4, U_MAMBA, seed=6); u = v[k]; u < .999 and cloth(c, s * d, -.42 + 7.5 * u * u, 2.38, t, 1)
            u = v["gl"]
            if 0 < u < 1:
                for x in ((-d, d) if g < .9 else (0,)):
                    y = -.44; glow(c, x, y, 1.6 * R, GOLD, .75 * np.sin(PI * u)); c.save(); c.new_path(); c.arc(x, y, .97 * R, 0, 7); c.clip(); X = lerp(x - 2.2 * R, x + 1.6 * R, u); poly(c, [(X, y - R), (X + .7, y - R), (X + 1.9, y + R), (X + 1.2, y + R)], "#FFF0A8", .45); c.restore(); a_ = np.sin(PI * clip(1.5 * u - .4)); [poly(c, [(x + .68 * R - q * .12, y + .68 * R - (1 - q) * .12), (x + .68 * R + (1 - q) * 1.0 * a_, y + .68 * R + q * 1.0 * a_), (x + .68 * R + q * .12, y + .68 * R + (1 - q) * .12), (x + .68 * R - (1 - q) * 1.0 * a_, y + .68 * R - q * 1.0 * a_)], "#FFF6C8", a_) for q in (0, 1)]
            q = v["a1"]; paperlabel(c, P1, -d if g < .01 else lerp(-3.5, -4.15, g), lerp(7, 2.65, ease(0, 1, q)), .95, .05 + .012 * np.sin(1.3 * t), clip(3 * q)); q = v["a2"]; paperlabel(c, P2, d if g < .01 else lerp(3.5, 4.15, g), lerp(7, 2.65, ease(0, 1, q)), .95, -.05 + .012 * np.sin(1.2 * t), clip(3 * q)); [lamp(c, x, 5.2, .8, .06 * np.sin(1.1 * t + x), 1, .5) for x in (0,)]; c.restore()
        A = Painted(pair, k1=0., k2=0., a1=0., a2=0., f=0., m=0., z=1., gl=0.); self.add(A); self.on("a1", "kept", d=-.1); self.play(A.to("k1", 1), run_time=.9); self.on("a1", "from", d=-.1); self.play(A.to("k2", 1), run_time=.9); self.on("a1", "one", 2, d=-.1); self.play(A.to("a1", 1), run_time=.5); self.on("a1", "one", 3, d=-.1); self.play(A.to("a2", 1), run_time=.5); self.on("a1", "turn", d=.2); self.play(A.to("f", 1), run_time=1.7); self.play(A.to("gl", 1), run_time=1.0); A.set(gl=0.); self.on("b1", "same", d=-.2); self.play(A.to("m", 1), run_time=1.1); self.on("b1", "suitcase", d=-.3); self.play(A.to("z", 1.015), A.to("gl", 1), run_time=1.3)

        TS = [Word(x, 48) for x in ("asked for", "missing tests")]
        def smile(c, x, y, a):
            """A happy mark on a card."""
            if a > .01: c.new_path(); ink(c, "#7A3A1E", a); c.set_line_width(.09); c.arc(x, y, .55, 0, 7); c.stroke(); [disc(c, x + s * .19, y + .14, .075, "#7A3A1E", a) for s in (-1, 1)]; c.new_path(); c.arc(x, y - .02, .30, PI + .35, 2 * PI - .35); c.stroke()
        def marks(m, c, v):
            t = m.time; soft(m, c, .06, -1.0, .1, 1.3, -2.55); wheel(c, -4.35, .35, 2.25, RIND[4], -1, .03 * np.sin(t), U_MAMBA, seed=6)
            for i in range(4):
                q = clip(4 * v["q"] - i); X = -.55 + 1.98 * i; Y = 1.7 + (.22 * abs(np.sin(3 * t + i)) if i < 2 and v["h"] > .5 else 0); q > .01 and (rect(c, X + .07, Y - .09 + 4 * (1 - q), 1.65, 2.2, "#3A1A12", .35 * q), box(c, X, Y + 4 * (1 - q), 1.65, 2.2, .1, mix("#FFF6DE", "#F4CE74", .8 * v["h"] * (i < 2)), q), smile(c, X, Y + 4 * (1 - q), q * clip(2 * v["h"])) if i < 2 else [line(c, [(X - .5, Y + 4 * (1 - q) + e), (X + .5 - .3 * (e < 0), Y + 4 * (1 - q) + e)], .06, "#CDB996", q) for e in (.45, .1, -.25)])
            q = v["w"]; paperlabel(c, TS, 2.4, lerp(-6, -1.12, ease(0, 1, q)), 1.2, -.03 + .01 * np.sin(t), clip(3 * q))
        B = Painted(marks, q=0., h=0., w=0.); s1 = src("ICLR 2024, one press report; reviews not seen by us"); self.on("c1", d=-.45); self.swap([A], [B, s1]); self.play(B.to("q", 1), run_time=.6); self.on("c1", "liked", d=-.2); self.play(B.to("h", 1), run_time=.3); self.on("c1", "asked", d=-.3); self.play(B.to("w", 1), run_time=.5)

        W60 = [Word("48 Mamba", 50, CREAM), Word("12 attention", 50, CREAM)]; UN = [Word("underrated?", 54, CREAM), Word("overrated?", 54, CREAM)]
        def tower(c, x, y0, h, w, q, top=60, base=None):
            """60 floors: four of Mamba, one of attention, twelve times over."""
            H = h / 60; box(c, x + .08, y0 + h * q / 2 - .06, w + .3, h * q + .2, .1, "#3A1A12", .5); [rect(c, x, y0 + (i + .5) * H, w if i % 5 == 4 else w * .94, H * .80, ATT if i % 5 == 4 else MAMB) for i in range(int(60 * q))]
        def pot(m, c, v):
            t = m.time; c.save(); z = 1.0 + .004 * t; c.scale(z, z); cellar(m, c, .05, 1.12, 0, -.3); table(m, c, -.95); q = v["in_"]; girl(c, -6.0, 1.1, 1.10, t, 0, ((.55, -1.25), (1.15 + .1 * np.sin(1.6 * t), -.75))); kettle(c, -2.7, -.35, 1.02, t, mix("#F2C15E", "#E59A52", ease(.6, 1, q)))
            if q < .999: e = ease(0, 1, q); c.save(); c.rectangle(-9, -.45 if e > .15 else -9, 18, 14); c.clip(); wheel(c, -2.7, lerp(1.95, -1.9, e) + .06 * np.sin(1.6 * t) * (1 - e), 1.45, RIND[4], -1, .05 * np.sin(1.2 * t) + 2 * e, U_MAMBA, seed=6); c.restore(); [e > .3 and disc(c, -2.7 + 2.1 * np.cos(i), -.15 + .3 * abs(np.sin(3 * t + i)), .12, "#F2C15E", 1 - e) for i in range(9)]
            u = v["tw"]; u < .5 and [sign(c, w, X, Y, 1 - clip(3 * u), 1, pad=.7) for w, X, Y in zip(UN, (3.9, 3.9), (2.2 + .14 * np.sin(1.5 * t), .4 - .14 * np.sin(1.5 * t)))]
            if u > .01: panel(c, 4.0, .55, 5.4, 6.3, clip(3 * u)); tower(c, 2.45, -2.35, 5.8, 1.6, u); [(box(c, 5.0, Y + .1, .5, .5, .08, k, g), w.draw(c, 4.25 - 0, Y - .62, .72, g) if False else w.draw(c, 5.0, Y - .60, .76, g, room=3.0)) for w, Y, k, g in ((W60[0], 1.6, MAMB, v["g1"]), (W60[1], -.1, ATT, v["g2"]))]
            c.restore()
        C = Painted(pot, in_=0., tw=0., g1=0., g2=0.); s2 = src("NVIDIA, Nemotron 3 Ultra, 2026"); self.on("d1", d=-.4); self.swap([B, s1], [C]); self.on("d1", "nvidias", d=-.2); self.play(C.to("tw", 1), FadeIn(s2), run_time=2.2); self.on("d1", "four", d=-.1); self.play(C.to("g1", 1), run_time=.4); self.on("d1", "fifth", d=-.1); self.play(C.to("g2", 1), run_time=.4); self.on("d1", "melted", d=-.7); self.play(C.to("in_", 1), run_time=1.9)

        FL = Word("the first step of every language model", 50, CREAM)
        def feast(m, c, v):
            t = m.time; c.save(); z = 1.0 + .008 * t; c.scale(z, z); cellar(m, c, 0, 1.08, 0, -.25); jury(c, -4.9, .85, .88, JL, t, tools=0, smile=1, look=.7); jury(c, 4.9, .85, .88, JR, t + 1, tools=0, smile=1, look=-.7); table(m, c); kettle(c, 0, -.55, .92, t, mix("#F2C15E", "#F0A98A", ease(.5, 1, v["in_"])), 0)
            for s in (-1, 1):
                for j in range(2): u = max(0, np.sin(1.3 * t + 1.5 * j + s)); X, Y = s * lerp(1.0 + .5 * j, 2.6 + .9 * j, u), lerp(-.45, .55, u); line(c, [(X, Y), (s * (3.1 + 1.0 * j), -.35 + .55 * u)], .06, "#6A4A34"); box(c, X, Y, .34, .34, .08, "#D9984A"); disc(c, X, Y - .08, .15, "#F6CE74")
            q = v["in_"]
            if q < .999: e = ease(0, 1, q); c.save(); c.rectangle(-9, -.65 if e > .15 else -9, 18, 14); c.clip(); wheel(c, 0, lerp(1.75, -1.9, e), 1.35, RIND[1], -1, .06 * np.sin(t) - 2 * e, U_MAP, seed=2); c.restore()
            sign(c, FL, 0, 3.0, v["w"], .86, pad=.7); c.restore()
        D = Painted(feast, in_=0., w=0.); t1 = tag("our reading"); self.on("e1", d=-.4); self.swap([C, s2], [D, t1]); self.on("e1", "way", d=-.4); self.play(D.to("in_", 1), run_time=1.7); self.on("e1", "begins", d=-.2); self.play(D.to("w", 1), run_time=.35)

        WS, WQ = Word("failed", 52, "#F8EDD6"), Word("which step?", 60, CREAM); WK = Word("Will it work this time?", 56, CREAM); N_ = 44
        def scroll(m, c, v):
            t = m.time; soft(m, c, .06, .9, .1, 1.35); off = v["o"] * (N_ * 1.45 - 11.95); Y = -.55; rect(c, .1, Y - .12, 15, 2.5, "#3A1A12", .35); rect(c, 0, Y, 15, 2.5, "#FFF6DE"); rect(c, 0, Y + 1.18, 15, .10, "#E2C99A"); rect(c, 0, Y - 1.18, 15, .10, "#E2C99A")
            for i in range(N_):
                x = -6.0 + 1.45 * i - off
                if abs(x) > 8.2: continue
                end_ = i == N_ - 1; lit = v["s"] * clip((v["wx"] - x) / .3) * (1 - end_); i < N_ - 1 and line(c, [(x + .5, Y), (x + .95, Y)], .07, "#B9935F"); wheel(c, x, Y, .50, RIND[(i * 7) % 10] if not end_ else "#7A3A2A", seed=i, rough=False); lit > .01 and tick(c, x, Y, .5, lit, "#3F6A34", .2)
                if end_ and v["x"] > .01: q = v["x"]; [line(c, [(x - .24, Y - .24 * s), (x + .24, Y + .24 * s)], .13, CREAM, q) for s in (-1, 1)]; sign(c, WS, 4.5, Y + 1.95, q, 1, pad=.7)
            q = v["s"]; q > .01 and wheel(c, v["wx"], Y + 2.62 + 3 * (1 - q), 1.32, RIND[3], -1, .05 * np.sin(3 * t) , U_STEPS, seed=4); sign(c, WQ, 0, 2.6, v["q"] * (1 - q), 1, pad=.8); sign(c, WK, 0, -2.62, v["wk"], 1, pad=.7)
            if v["q"] > .5 and q < .5: xx = 4.5 - 1.45 * (7 - int(t * 3) % 8); box(c, xx, Y, 1.25, 1.25, .3, None, 1, "#E07A2E", .10)
        E = Painted(scroll, o=0., x=0., q=0., s=0., wx=-5.6, wk=0.); self.on("f1", d=-.4); self.swap([D, t1], [E]); self.until(self.T["f1"] + 1.4); self.play(E.to("o", 1), run_time=3.9, rate_func=smooth); self.on("f1", "failed", d=-.2); self.play(E.to("x", 1), run_time=.3); self.on("f1", "which", d=-.2); self.play(E.to("q", 1), run_time=.25); s3 = src("credit for each step: active research, 2026"); self.on("f1", "trying", d=-.5); self.play(E.to("s", 1), FadeIn(s3), run_time=.6); self.play(E.to("wx", 1.7), run_time=1.3, rate_func=linear) if False else self.play(E.to("wx", 1.7), run_time=2.5, rate_func=linear); self.on("f1", "whether", d=-.2); self.play(E.to("wk", 1), run_time=.3)

        def burn(m, c, v):
            t = m.time; soft(m, c, .05 + .10 * v["b"], -.3, .1, 1.25, -2.0); b = v["b"]
            [(glow(c, x, .3, 3.6, "#FFF3C4", .5 * b), wheel(c, x, .1, 2.55, k, -1, .03 * np.sin(t), u, seed=sd)) for x, k, u, sd in ((-3.5, RIND[5], U_DISTIL, 1), (3.5, RIND[3], U_STEPS, 4))]
            for s, ws in ((-1, QUOTE), (1, ROLE)): glow(c, s * 3.5, .2 - 1.0 + 2.2 * b, 3.6, "#FFB050", .8 * np.sin(PI * clip(b))); paperlabel(c, ws, s * 3.5, .08 + .06 * np.sin(1.2 * t + s), 1.15, -.05 * s + .012 * np.sin(1.4 * t + s), 1, burn=b, fit=6.5); [0 < b < 1 and disc(c, s * 3.5 + 5 * (U[i, 0] - .5) + .2 * np.sin(5 * t + i), -1 + 2.4 * b + 2.4 * ((t * .8 + U[i, 1]) % 1), .05, "#FFC24F", 1 - (t * .8 + U[i, 1]) % 1) for i in range(16)]
        G = Painted(burn, b=0.); self.on("g1", d=-.35); self.swap([E, s3], [G]); self.on("g1", "verdict", d=-.3); self.play(G.to("b", 1), run_time=2.4)
        BP = Word("How big was the pile?", 72, CREAM)
        def pile(m, c, v): t = m.time; u = ease(0, 1, v["u"]); vault(m, c, 1, lerp(.12, 1, u), lerp(1.85, 1.0, u) + .003 * t, lerp(1.6, 0, u), 0); sign(c, BP, 0, .4, v["w"], 1.05, pad=1.0); rect(c, 0, 0, 16, 9.4, "#2A121C", .35 * v["n"])
        H = Painted(pile, u=0., w=0., n=0.); self.on("g1", "and", d=-.35); self.swap([G], [H]); t2 = tag(); self.lens(t2); self.play(H.to("u", 1), run_time=2.6); self.on("g1", "how", 2, d=-.2); self.play(H.to("w", 1), run_time=.4)
        self.on("h1", d=-.3); self.play(FadeOut(t2), H.to("w", 0), H.to("n", 1), run_time=.35); nx = next_card("Stochastic Parrots,", "Five Years On", 84); pl = RoundedRectangle(width=nx.width + 1.4, height=nx.height + 1.0, corner_radius=.25, stroke_width=0, fill_color=NIGHT, fill_opacity=.85).move_to(nx).set_z_index(21); self.lens(pl, nx, t=.35); self.close(END)
