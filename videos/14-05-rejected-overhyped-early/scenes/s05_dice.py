"""14.5, scene 5: the simplest jury. One die baked in, one die of its own."""
from kit import *

T = dict(a1=0.4, b1=18.5, c1=31.4, d1=41.9)
END = 57.1
MUSIC = [(0, .5), (18, .6), (31, .7), (41, .5)]


class Dice(S):
    T, sid = T, "s05_dice"
    def construct(self):
        light("lamp")
        s0 = tag(); SL, SR, RULE = Word("5 + 4 = 9", 64, CREAM), Word("5 + 2 = 7", 64, CREAM), Word("from 9 up: a ribbon", 50, CREAM); TL = [Word(x, 40, CREAM) for x in ("taste", "mood", "breakfast")]
        def bake(m, c, v):
            t = m.time; c.save(); z = v["z"]; c.scale(z, z); c.translate(0, -v["cy"]); cellar(m, c, .04); look = .9; jury(c, -4.75, .75, .86, JL, t, look=look); jury(c, 4.75, .75, .86, JR, t + 1, look=-look); table(m, c); opened(c, 0, .12 + .04 * np.sin(2 * t), 1.85, RIND[5], 5, v["o"])
            for s, n, w, d in ((-1, 4, SL, 0), (1, 2, SR, .15)):
                q = v["r"]
                if q > .01: u = clip((q - d) / (1 - d)); roll = int(t * 9 + 3 * s) % 6 + 1 if u < .999 else n; die(c, s * lerp(1.2, 4.6, clip(4 * u)), -2.75 + .8 * abs(np.sin(9 * u)) * (1 - u), 1.15, roll, (1 - u) * 14 * s, a=clip(8 * q)); sign(c, w, s * 4.6, 3.1, v["s"], 1, pad=.75)
            sign(c, RULE, 0, -2.72, v["rule"], .82, pad=.7); ribbon(c, -1.35, 1.0, 1.0 * (1 + .5 * (1 - v["b"])), MOSS, v["b"]); c.restore()
        A = Painted(bake, o=0., r=0., s=0., rule=0., b=0., z=1.35, cy=.25); self.add(A, s0); self.on("a1", "dye", d=-.5); self.play(A.to("o", 1), run_time=1.0); self.on("a1", "both", d=-.4); self.play(A.to("z", 1), A.to("cy", 0), run_time=1.0); self.on("a1", "rolls", d=-.4); self.play(A.to("r", 1), run_time=4.4, rate_func=rush_from); self.on("a1", "add", d=-.1); self.play(A.to("s", 1), run_time=.35); self.on("a1", "nine", d=-.3); self.play(A.to("rule", 1), run_time=.3); self.on("a1", "ribbon", d=-.2); self.play(A.to("b", 1), run_time=.3)

        W4, W3 = [Word(x, 56, CREAM) for x in ("needs a 4 or more", "needs a 3 or more")]; H1, H2 = Word("a ribbon half the time", 56, CREAM), Word("sent home 1 time in 3", 56, CREAM); XY = [(x, y) for y in (1.45, -.75) for x in (1.05, 3.45, 5.85)]
        def six(m, c, v):
            t = m.time; plank(m, c); s = v["six"]; f = abs(np.cos(PI * s)); c.save(); c.translate(-3.95, .45); c.scale(max(.04, f), 1); opened(c, 0, 0, 2.45, RIND[5] if s < .5 else RIND[8], 5 if s < .5 else 6, 1, gold=clip(2 * s - 1) * (.85 + .15 * np.sin(2 * t))); c.restore(); need = 4 if s < .5 else 3
            for i, (x, y) in enumerate(XY):
                n = i + 1; ok = n >= need; q = v["l"]; j = .06 * np.sin(5 * t + i) * ok; k = lerp(1.45, 1.6 if ok else 1.3, q); ok and box(c, x, y + j, k + .32, k + .32, .4, MOSS, q); die(c, x, y + j, k, n, .05 * np.sin(1.1 * t + 2 * i)); (not ok) and box(c, x, y, k + .1, k + .1, .3, "#C98A4C", .60 * q)
            sign(c, W4 if s < .5 else W3, 3.1, 3.15, v["w"] * (1 if s < .5 else clip(3 * s - 2)), 1, pad=.75); sign(c, H1, 0, -2.75, v["h1"] * (1 - clip(4 * s)), 1, pad=.75); sign(c, H2, 0, -2.75, v["h2"], 1, pad=.75)
        B = Painted(six, six=0., l=0., w=0., h1=0., h2=0.); self.on("b1", d=-.35); self.swap([A], [B]); self.on("b1", "needs", d=0); self.play(B.to("l", 1), B.to("w", 1), run_time=.5); self.on("b1", "half", d=-.3); self.play(B.to("h1", 1), run_time=.3); self.on("b1", "6", d=-.2); self.play(B.to("six", 1), run_time=.9); self.on("b1", "one", d=-.2); self.play(B.to("h2", 1), run_time=.3)

        KIND = [(x + q >= 9, y + q >= 9) for q, x, y in JARS]; GR = {(True, False): [(x - 4.7, y + 1.22) for x, y in grid(23, 8, .50, 0, .54)], (True, True): [(x, y + 1.22) for x, y in grid(23, 8, .50, 0, .54)], (False, True): [(x + 4.7, y + 1.22) for x, y in grid(23, 8, .50, 0, .54)], (False, False): [(x, y - 1.92) for x, y in grid(97, 25, .50, 0, .52)]}
        cnt = {k: 0 for k in GR}; AT = []
        for k in KIND: AT.append((*GR[k][cnt[k]], .23 if any(k) else .21)); cnt[k] += 1
        assert [cnt[k] for k in GR] == [23, 23, 23, 97]
        HEAD = [(Word(a, 50, CREAM), Word("2014: " + b, 50, "#2A1A14"), x, y) for a, b, x, y in (("left only: 23", "21", -4.7, 3.48), ("both: 23", "22", 0, 3.48), ("right only: 23", "22", 4.7, 3.48), ("neither: 97", "101", 0, -.32))]
        def shower(m, c, v):
            t = m.time; wall(m, c, .12); [box(c, x, 1.22, 4.35, 1.85, .25, "#4A2216", .42) for x in (-4.7, 0, 4.7)]; box(c, 0, -1.94, 13.4, 2.12, .25, "#4A2216", .42)
            for i, (x, y, r) in enumerate(AT):
                q = clip(3.2 * v["f"] - 2.2 * U[i, 2]); k = KIND[i]
                if q > .01: e = q * q; Y = lerp(5, y, e); wheel(c, x + .6 * (1 - e) * np.sin(i), Y, r, RIND[JARS[i][0] * 3 % 10], rough=False, turn=4 * (1 - e)); b = clip(20 * v["b"] - 19 * U[i, 1]); k[0] and ribbon(c, x - .13, Y - .02, .19, MOSS, b); k[1] and ribbon(c, x + .13, Y - .02, .19, PLUM, b)
            for a, b, x, y in HEAD:
                q = v["w"]; two = ease(0, 1, v["r"])
                if y > 0: sign(c, a, x, y, q, .90, pad=.55); two > .01 and box(c, x, 2.62, b.w * .90 + .5, .76, .18, LAMP, two); b.draw(c, x, 2.62, .90, two); continue
                D_ = 2.2 * two; sign(c, a, x - D_, y, q, .96, pad=.55); two > .01 and box(c, x + D_, y, b.w * .96 + .5, .80, .18, LAMP, two); b.draw(c, x + D_, y, .96, two)
        C = Painted(shower, f=.05, b=0., w=0., r=0.); self.on("c1", d=-.4); self.swap([B], [C]); self.play(C.to("f", 1), run_time=2.2, rate_func=linear); self.on("c1", "ones", d=-.2); self.play(C.to("b", 1), C.to("w", 1), run_time=.9); s1 = src("Cortes & Lawrence, 2021"); self.on("c1", "2014", d=-.7); self.play(C.to("r", 1), FadeIn(s1), run_time=.6)

        H = [Word(x, 50, CREAM) for x in ("half substance", "half luck")]; G = [[Word(x, 44, CREAM) for x in p] for p in (("shared by", "all referees"), ("one referee's", "own view"))]
        def scales(m, c, v):
            t = m.time; soft(m, c, .05, .8, .1, 1.3, -2.15); tilt = .10 * np.sin(1.3 * t) * np.exp(-.25 * t) + .02 * np.sin(t); line(c, [(0, -2.0), (0, 2.6)], .22, "#8A5230"); line(c, [(-1.1, -2.05), (1.1, -2.05)], .34, "#8A5230"); disc(c, 0, 2.6, .26, "#F0C366")
            with at(c, 0, 2.6, 1, tilt): line(c, [(-4.2, 0), (4.2, 0)], .20, "#C98A34"); line(c, [(-4.2, .05), (4.2, .05)], .05, "#F7DC9A")
            for s in (-1, 1):
                X, Y = s * 4.2 * np.cos(tilt), 2.6 + s * 4.2 * np.sin(tilt); [line(c, [(X, Y), (X + q * 1.5, Y - 2.75)], .05, "#8A5230") for q in (-1, 1)]; fillbez(c, [(X - 1.8, Y - 2.75), (X - 1.5, Y - 3.5), (X + 1.5, Y - 3.5), (X + 1.8, Y - 2.75), (X + .6, Y - 2.75), (X - .6, Y - 2.75), (X - 1.8, Y - 2.75)], "#D9A448")
                opened(c, X, Y - 1.65, 1.08, RIND[5], 5) if s < 0 else die(c, X, Y - 1.95, 1.5, int(t * 1.2) % 6 + 1, .15 * np.sin(2 * t))
                i = (s + 1) // 2; q = v["g"]; sign(c, H[i], s * 4.2, -1.75, 1 - clip(2 * q), 1, pad=.7); q > .5 and (box(c, s * 4.2, -2.0, 4.1, 1.55, .2, NIGHT, .92 * (2 * q - 1)), [w.draw(c, s * 4.2, -1.68 - .64 * j, 1, 2 * q - 1) for j, w in enumerate(G[i])])
        D = Painted(scales, g=0.); self.on("d1", d=-.35); self.swap([C, s1], [D]); self.on("d1", "cortez", d=-.3); s2 = src("Cortes & Lawrence, 2021, section 4.1"); self.play(D.to("g", 1), FadeIn(s2), run_time=.8)
        SAY = [[Word("I want a"), Word("new idea")], [Word("I want"), Word("solid tests")]]
        def talk(m, c, v):
            t = m.time; c.save(); z = 1.02 + .008 * t; c.scale(z, z); cellar(m, c, .05, 1.1, 0, -.3)
            for s, w in ((-1, JL[1]), (1, JR[0])): person(c, s * 2.75, .25, 1.3, w, t + s, ((-.7, -1.2), (.7, -1.2 + .15 * np.sin(2 * t))), .7, look=-1.1 * s)
            table(m, c); wheel(c, 0, -.70, 1.12, RIND[4], turn=.06 * np.sin(t), seed=6); bubble(c, -4.65, 2.75, 3.5, 1.75, SAY[0], v["b1"], tail=1); bubble(c, 4.65, 2.75, 3.5, 1.75, SAY[1], v["b2"], tail=-1); c.restore()
        E = Painted(talk, b1=0., b2=0.); self.on("d1", "paper", d=-.5); self.swap([D, s2], [E]); self.on("d1", "two", d=-.1); self.play(E.to("b1", 1), run_time=.35); self.on("d1", "different", d=-.1); self.play(E.to("b2", 1), run_time=.35); self.close(END)
