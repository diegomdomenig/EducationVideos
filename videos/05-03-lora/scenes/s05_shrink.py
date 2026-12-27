"""5.3, scene 5: the model didn't shrink. Storage and memory: Hu et al. 2021, page 5."""
from kit import *

T = dict(a1=0.5, b1=7.5, b2=16.2, c1=22.0, c2=34.3)
END = 43.4
MUSIC = [(0, .5), (5, .1), (8, .4), (22, .6), (30, .8), (36, .5)]


def ask(m, c, v):
    q = v["back"]; tower(c, -3.7, -3.2, 3.9, 6.3 * max(v["tow"], .001), v["tow"], m.time, gold=v["gold"]); gx, gy = mix(3.4, -3.7, ease(0, .8, q)), mix(.3, .3, q) + .9 * np.sin(np.pi * ease(0, .8, q)); s = mix(1.55, .7, q); grain(c, mix(gx, 0., v["alone"]), mix(gy, 1.0, v["alone"]), mix(s, 2.1, v["alone"]), 1 - ease(.75, 1, q), m.time)
    rect(c, -5.4, -.35, 3.4, 1.05, "#0B0D13", .75 * v["lb"] * v["tow"]); v["ar"] > .01 and None
    if v["ar"] > .01: arrow(c, (-1.0, .3), (1.9, .3), .12, INK, v["ar"], .5)
    if v["term"] > .01: y = mix(-2.0, .8, v["shift"]); x0 = mix(-5.6, -.95, v["shift"]); rounded(c, x0, y - 1.35, mix(11.2, 7.7, v["shift"]), 2.3 if v["shift"] < .5 else 2.6, .15); ink(c, "#161A25", v["term"]); c.fill_preserve(); ink(c, SOFT, v["term"]); c.set_line_width(.035); c.stroke()


Rn = np.random.default_rng(12); BASE = Rn.uniform(-.9, .9, (6, 9)); DEL = np.outer(Rn.uniform(-1, 1, 6), Rn.uniform(-1, 1, 9)) * .6
def merge(m, c, v):          # the sheet sinks into the weights, and the numbers move
    k = v["in"]; W, H = 13.2, 6.3; dx, dy = W / 9, H / 6
    for i in range(6):
        for j in range(9):
            X, Y = -W / 2 + (j + .5) * dx, .25 + H / 2 - (i + .5) * dy; q = ease(.3 + .04 * (i + j) / 2, .75 + .04 * (i + j) / 2, k); val = BASE[i, j] + DEL[i, j] * q; rounded(c, X - dx * .47, Y - dy * .46, dx * .94, dy * .92, .08); ink(c, "#2A3040"); c.fill_preserve(); ink(c, "#59617A"); c.set_line_width(.03); c.stroke()
            o = (1 - k) * 2.4; d = DEL[i, j]; g = .75 * min(1, abs(d) * 1.8); rounded(c, X - dx * .47 + .25 * (1 - k), Y - dy * .46 + .3 * (1 - k), dx * .94, dy * .92, .08); ink(c, GOLD if d > 0 else "#EDF1FA", v["sh"] * g * (1 - .75 * q)); c.fill(); num(c, ("-" if val < -.004 else "") + f"{abs(val):.2f}", X, Y - .17, .33, HOT if 0 < q < 1 else INK, 1., step=.72)


def hundred(m, c, v):
    k = v["one"]
    if k < .99:
        for i in range(4):
            for j in range(25): n = i * 25 + j; a = np.clip(v["n"] * 115 - n, 0, 1) * (1 - k); a > .01 and tower(c, mix(-6.65 + j * .545, 0, k), 2.35 - 1.72 * i, .34, 1.42, a, m.time, floors=24)
    if k > .01:
        tower(c, 0, -2.75, 2.5, 5.7, k, m.time)
        for n in range(100):          # exactly a hundred, fifty on each side
            side = -1 if n % 2 else 1; i, j = (n // 2) % 5, n // 10; X, Y = side * (2.55 + i * .98), 3.3 - j * .66; q = np.clip(v["gr"] * 130 - n, 0, 1); grain(c, X, Y + .05 * np.sin(m.time * 1.4 + n), .36, q, m.time + n, .55)


def memory(m, c, v):
    for y, L, col, a in ((1.15, 12.4, SOFT, v["m1"]), (-1.75, 12.4 * 350 / 1200, GOLD, v["m2"])): rounded(c, -6.2, y - .8, 12.4, 1.6, .12); ink(c, "#1B1F2B", v["a0"]); c.fill(); bar(c, -6.2, y, L * a, 1.6, col, 1.)
    if v["m1"] > .5:
        for k in (1,): stroke(c, [(-6.2 + 12.4 * k / 3, -.85), (-6.2 + 12.4 * k / 3, .25)], .05, HOT, .8 * v["m2"])


class Shrink(VoiceScene):
    T, sid = T, "s05_shrink"
    texts = [(prefixes("How many singers do we have?"), 34, INK, "SEMIBOLD"), (prefixes("SELECT count(*) FROM singer"), 34, GOLD, "SEMIBOLD")]
    def construct(self):
        S = Shot(ask, a=0., tow=1., gold=0., back=0., alone=0., ar=0., term=0., shift=0., ty=0., out=0., q=0., lb=1.); self.show(S); S.say("350 GB", -3.7, -.05, 60, INK, lambda: S["lb"], weight="BOLD"); S.say("35 MB", 3.4, -1.75, 60, GOLD, lambda: S["lb"], weight="BOLD"); S.say("?", .45, .85, 84, INK, "q", weight="BOLD")
        s = "How many singers do we have?"; o = "SELECT count(*) FROM singer"; S.say(lambda: s[:max(1, int(S["ty"] * len(s)))].rstrip(), lambda: mix(-5.2, -.6, S["shift"]), lambda: mix(-1.75, 1.0, S["shift"]), 34, INK, lambda: float(S["ty"] > .02), 1); S.say("|", lambda: mix(-5.05, -.45, S["shift"]), lambda: mix(-2.85, -.05, S["shift"]), 46, GOLD, lambda: S["term"] * float(np.sin(S.time * 6) > 0) * float(S["out"] < .02)); S.say(lambda: o[:max(1, int(S["out"] * len(o)))].rstrip(), -.6, -.05, 34, GOLD, lambda: float(S["out"] > .02), 1); S.say("illustration", -6.75, -3.78, 18, SOFT, "term", 1)
        self.go(S, .4, a=1.); self.at("a1", 1.0); self.go(S, .6, ar=1., q=1.); self.at("b1", -.6); self.go(S, .9, tow=0., ar=0., q=0., lb=0., alone=1.); self.go(S, .3, term=1.); self.go(S, .9, ty=1., rate=LIN)
        self.at("b1", 3.6); self.go(S, .7, tow=1., shift=1., alone=0.); self.go(S, .9, back=1., gold=1.); self.go(S, 1.2, out=1., rate=LIN)
        M = Shot(merge, sh=1., **{"in": 0.}, lb=0.); M.say("the big file again: 350 GB", 0, -3.55, 42, INK, "lb", weight="BOLD"); M.tag(on=lambda: 1 - M["lb"]); self.at("b2", -.35); self.swap(S, M, .5); self.at("b2", 1.2); self.go(M, 1.9, **{"in": 1.}); self.at("b2", 3.6); self.go(M, .5, sh=0., lb=1.)
        H = Shot(hundred, n=0., one=0., gr=0., l1=0., l2=0.); H.say("100 full copies: 35 TB", 0, -3.62, 48, INK, "l1", weight="BOLD"); H.say("1 model + 100 small files: 354 GB", 0, -3.62, 48, GOLD, "l2", weight="BOLD"); H.cite("Hu et al. 2021, p. 5") if False else None; self.at("c1", -.35); self.swap(M, H, .5); self.go(H, 3.6, n=1., rate=LIN); self.at("c1", 4.6); self.go(H, .4, l1=1.); self.at("c1", 6.3); self.go(H, .9, one=1., l1=0.); self.go(H, 1.4, gr=1., rate=LIN); self.at("c1", 9.2); self.go(H, .4, l2=1.)
        Y = Shot(memory, a0=1., m1=0., m2=0.); Y.say("memory to train GPT-3", -6.2, 2.75, 46, INK, None, 1, "BOLD"); Y.say("all the weights: 1.2 TB", -5.8, .97, 46, BG, "m1", 1, "BOLD", 25); Y.say("LoRA: 0.35 TB", -2.2, -1.93, 46, GOLD, "m2", 1, "BOLD"); Y.say("a third", -1.75, -.42, 36, INK, "m2", 1); Y.cite("Hu et al. 2021, page 5"); self.at("c2", -.35); self.swap(H, Y, .5); self.go(Y, 1.2, m1=1.); self.at("c2", 5.0); self.go(Y, 1.0, m2=1.); self.finish(END, Y)
