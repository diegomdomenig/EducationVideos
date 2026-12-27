"""5.3, scene 3: a real table, one pair, four pairs, and the sum. Sizes: Hu et al. 2021, pages 2, 5 and 10. The patterns are made up."""
from kit import *

T = dict(a1=0.5, a2=10.7, b1=20.2, b2=24.5, c1=28.7, c2=41.0, d1=49.8, e1=66.4)
END = 72.5
MUSIC = [(0, .4), (10, .6), (17, .8), (20, .1), (23, .5), (36, .6), (46, .85), (60, .45)]


def big(m, c, v):          # the shot to remember. cx: place of the table, w: its width
    x, y, w = v["cx"], v["cy"], v["w"]; ks = [np.clip(v["n"] - k, 0, 1) for k in range(4)]
    frozen(c, x, y, w, v["t"], m.time, v["frost"])
    if v["up"] > .004: ks[0] = 1.; sheet(c, x, y, w, change(ks), v["t"] * v["s"], v["up"])
    for k in range(4):
        a = np.clip(v["e"] - k, 0, 1)
        if a > .01: edges(c, x, y, w, k, a * v["t"], (1 - a) * 1.5, slot=k, thick=.22)
    if v["dimv"] > .01: ink(c, SOFT, v["dimv"]); c.set_line_width(.03); yy = y - w / 2 - .28; stroke(c, [(x - w / 2, yy), (x + w / 2, yy)], .03, SOFT, v["dimv"]); xx = x + w / 2 + .28; stroke(c, [(xx, y - w / 2), (xx, y + w / 2)], .03, SOFT, v["dimv"])
    if v["fall"] > .01:          # the blame falls, bounces off the ice, and sinks into the column and the row
        for k in range(26):
            u = (m.time * .42 + k * .377) % 1; X = -7 + 14 * ((k * .618 + .11 * np.floor(m.time * .42 + k * .377)) % 1); hit = abs(X - x) < w / 2; top = y + w / 2 + 1.35; a = v["fall"] * np.sin(np.pi * u) ** .5
            if hit and k % 2: Y = 4.2 - u * (4.2 - (y + w / 2 + .32)); arrow(c, (X, Y + .75), (X, Y), .055, INK, a)
            elif not hit and X < x: s = ease(.3, 1, u); arrow(c, (mix(X, x - w / 2 - .4, s) - .8, y - 2 + (k % 7) * .65), (mix(X, x - w / 2 - .4, s), y - 2 + (k % 7) * .65), .06, INK, a)
            elif not hit: e = x + w / 2 + .12; b = u > .55; q = mix(7.2, e, u / .55) if not b else mix(e, 5.5, (u - .55) / .45); yy = y - 2 + (k % 7) * .65; arrow(c, (q + .8, yy), (q, yy), .06, INK, a) if not b else arrow(c, (q, yy), (q + .8, yy - .35), .06, DIM, a)


def cube(m, c, v):
    s = v["s"]
    if v["open"] > .01:
        for k in range(4):          # four columns to the sides, four rows above and below
            u = ease(.08 * k, .7 + .08 * k, v["open"]); q, p = PAIRS[k]; side = -1 if k % 2 else 1; far = k // 2
            strip(c, side * (5.2 + .85 * far) * u, 0, .55, 6.4 * u + .01, q, u); strip(c, 0, side * (2.45 + .75 * far) * u, 8.6 * u + .01, .5, p, u)
    grain(c, 0, -.1, 2.7 * s * (1 - .35 * v["open"]), 1., m.time)


def shelf(m, c, v):          # eight rows of 24 tables; each has its four columns and four rows
    tables(c, 1., v["gold"], m.time); shade(c, v["cush"], 0, .1, 17, 8.6); grain(c, 4.85, .25, 1.5, v["g"], m.time)


class Sum(VoiceScene):
    T, sid = T, "s03_sum"
    texts = [(["1 pair", "2 pairs", "3 pairs", "4 pairs"], 60, GOLD, "BOLD")]
    def construct(self):
        S = Shot(big, a=1., cx=0., cy=0., w=60., t=1., frost=1., s=1., up=0., n=1., e=0., dimv=0., fall=0., m1=0., m2=0., d=0., p=0., fz=0., sm=0.); self.show(S)
        S.say("12,288 rows", 1.2, 1.45, 46, INK, "d", 1, "BOLD"); S.say("12,288 columns", 1.2, .7, 46, INK, "d", 1, "BOLD"); S.say("151 million", 1.2, -.8, 64, INK, "m1", 1, "BOLD"); S.say("weights", 1.2, -1.5, 38, SOFT, "m1", 1); S.tag(); S.cite(CITE)
        self.go(S, 3.0, w=6.4, cx=-3.0, cy=-.25); self.at("a1", 3.0); self.go(S, .5, d=1.); self.at("a1", 7.2); self.go(S, .5, m1=1.)
        self.at("a2", 1.8); self.go(S, .4, d=0., m1=0.); self.at("a2", 5.0); self.go(S, .9, e=1.); self.go(S, 1.7, up=1., rate=LIN); S.say("24,576", 1.2, .35, 92, GOLD, "m2", 1, "BOLD"); S.say("numbers for", 1.2, -.55, 38, INK, "m2", 1); S.say("151 million changes", 1.2, -1.15, 38, INK, "m2", 1); self.add(*S.texts[-3:]); self.go(S, .4, m2=1.)
        C = Shot(cube, s=1., open=0., q=0.); C.say("?", 0, -.55, 150, BG, "q", weight="BOLD", z=25); self.at("b1", -.3); self.swap(S, C, .5); self.go(C, .4, q=1.); self.at("b2", -.1); self.go(C, .3, q=0.); self.go(C, 1.9, open=1.)
        S.set(m2=0., n=1., e=1., up=1., a=0.); self.at("c1", -.35); self.swap(C, S, .5); S.say(lambda: f"{int(round(S['e']))} pair{'s' if S['e'] > 1.5 else ''}", 1.4, 1.35, 60, GOLD, "p", 1, "BOLD"); S.say("4 × 24,576", 1.4, .15, 50, INK, "sm", 1, "BOLD"); S.say("= 98,304", 1.4, -.85, 66, INK, "sm", 1, "BOLD"); S.say("numbers for each table", 1.4, -1.6, 34, SOFT, "sm", 1); self.add(*S.texts[-4:]); self.go(S, .3, p=1.); self.go(S, 1.7, e=4., n=4., cx=-2.35, w=5.9, cy=-.55); self.go(S, .4, sm=1.)
        K = Shot(shelf, gold=0., cush=0., g=0., n=0., t1=0., t2=0., t3=0., r=0., lo=0., who=0.); K.tag(); K.cite(CITE); at = lambda s, x, y, z, col, on, e=1, w="BOLD": K.say(s, x, y, z, col, on, e, w)
        at("2 tables × 96 blocks", -6.0, 2.35, 48, INK, "t1"); at("× 98,304 numbers", -6.0, 1.45, 48, INK, "t1"); at("= 18.9 million numbers", -6.0, .35, 58, INK, "t2"); at("× 2 bytes", -6.0, -.9, 48, INK, "t3"); at("= 37.7 million bytes", -6.0, -1.95, 58, GOLD, "t3")
        self.at("c1", 4.0); self.swap(S, K, .5); self.go(K, 3.2, gold=1., rate=LIN); self.go(K, .5, cush=1., t1=1.); self.at("c1", 10.4); self.go(K, .4, t2=1.); self.at("c2", -.1); self.go(K, .4, t3=1.); K.say("\"roughly 35MB\"", 4.85, -1.35, 30, GOLD, "g", 0, "BOLD"); self.add(K.texts[-1]); self.at("c2", 4.4); self.go(K, .5, g=1.)
        self.at("d1", -.1); self.go(K, .5, t1=0., t2=0., t3=0., cush=0., g=0.); K.set(gold=0.); self.go(K, 2.8, gold=1., rate=LIN); K.say("rank = number of pairs", 0, 0, 74, GOLD, "r", weight="BOLD", z=25); K.say("Low-Rank Adaptation", 0, .35, 84, INK, "lo", weight="BOLD", z=25); K.say("LoRA", 0, -1.15, 84, GOLD, "lo", weight="BOLD", z=25); K.say("Edward Hu et al., Microsoft, 2021", 0, 0, 52, INK, "who", weight="BOLD", z=25); self.add(*K.texts[-4:]); self.at("d1", 6.0); self.go(K, .5, cush=1., r=1.); self.at("d1", 10.2); self.go(K, .3, r=0.); self.go(K, .4, who=1.); self.at("d1", 13.7); self.go(K, .3, who=0.); self.go(K, .4, lo=1.)
        S.set(a=0., p=0., sm=0., n=1., e=1., up=1., s=.35, w=5.4, cx=0., cy=-1.05); S.say("frozen", 0, -1.35, 84, INK, "fz", weight="BOLD", z=25); self.add(S.texts[-1]); self.at("e1", -.35); self.swap(K, S, .5); self.go(S, .4, fz=1.); self.at("e1", 1.6); self.go(S, .6, fall=1.); self.finish(END, S)
