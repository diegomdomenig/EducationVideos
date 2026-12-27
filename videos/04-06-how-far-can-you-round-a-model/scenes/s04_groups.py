"""4.6, scene 4: a ruler for every thirty-two weights."""
from kit import *

T = dict(a1=0.5, b1=12.7, c1=22.8, d1=28.1, e1=37.5, f1=46.1)
END = 65.1
MUSIC = [(0, .45), (18, .3), (21, .3), (24, .7), (45, .75), (60, .55), (80, .5)]

G0 = -1.75; R = np.random.default_rng(1); N = 2600; HX = SAMPLE[:N]; _n = {}; HY = np.zeros(N)
for i, q in enumerate(np.round(HX / .012)): HY[i] = _n.get(q, 0); _n[q] = HY[i] + 1
BIG = FAR[abs(FAR) > 3]


def line(m, c, v):          # the stretched ruler. cut: how far the giant has been cut down. pull: the rubber
    s, cx = .6, 6.48; X = lambda q: (q - cx) * s; w = v["pull"] * .22 * np.sin(m.time * 5); hi = mix(HIGH, 13.744, ease(.25, .8, v["cut"])) + w * 2.2; lo = LOW - w * .6
    glow(c, X(0), G0 + .8, 1.1, WARM, .3); dots(c, X(HX), G0 + .05 + HY * .021, .03, WARM, .85)
    for q in BIG:
        if q < 17: light(c, X(q), G0 + .30, .07 + .10 * min(1, .25 + abs(q) / 14), WARM if q < 13 else (rgb(WARM) * (1 - v["cut"]) + rgb(GOLD) * v["cut"]))
    g = mix(HIGH, .5, ease(0, 1, v["cut"])) + w * 2.2; y = G0 + .55 + 1.6 * np.sin(np.pi * np.clip(v["cut"], 0, 1)); glow(c, X(g), y, mix(2.4, .8, v["cut"]), GOLD, .55); light(c, X(g), y, mix(.27, .09, v["cut"]), GOLD)
    ruler(c, X(lo), X(hi), G0, [X(lo + (hi - lo) * k / 15) for k in range(16)], .8, 1, BUSY, w=.07)


def cost(m, c, v):          # the surprise when the large weights of all tables are cut down
    y0, h = -2.7, .62
    for x, b, k in ((-2.4, 5.43, "b0"), (2.4, 6.72, "b1")): bricks(c, x, y0, b * v[k], 2.3, h)
    stroke(c, [(-5, y0), (5, y0)], .05, "#8A92A8")


# a field of strips: six across, eleven down. The giant's sits in the middle
COLS, ROWS = 6, 11; HOME = 4 * COLS + 2; UNIT = 1.62
def field(m, c, v):
    z = v["zoom"]; hx, hy = -7.1 + 2.37 * 2 + 1.12, 3.55 - 4 * .69 - .1; c.save(); c.translate(mix(0, -hx * z, v["to"]), mix(0, -hy * z + 1.2, v["to"])); c.scale(z, z)
    for i in [q for q in range(COLS * ROWS) if q != HOME] + [HOME]:
        col, row = i % COLS, i // COLS; x, y = -7.0 + 2.37 * col, 3.55 - row * .69; g = GIANTS if i == HOME else GROUPS[i]; home = i == HOME; dim = 1 if home else 1 - v["only"]
        a, b = g.min(), g.max(); q = np.round((g - a) / ((b - a) / 15)) * (b - a) / 15 + a; cell = 2.16 / 32; on = float(ease(0, 1, v["rul"] * 1.7 - (i * 29 % 66) / 95))
        val = abs(g) / (.22 if not home else .9); flat = np.isclose(q, q[np.argmin(abs(q))]) if home else np.zeros(32, bool)
        for k in range(32): f = .10 + .90 * min(1, val[k]); f = f * (1 - on * .93) if flat[k] else f; rect(c, x + k * cell, y - .30, cell * .84, .30, GOLD if home and g[k] > 17 else WARM, dim * f)
        if on > .01:
            w = (.35 + 1.55 * (b - a) / (np.ptp(GROUPS, 1).max())) * 1. if not home else mix(1, 16, ease(.3, 1, v["shoot"])); w *= on; ruler(c, x + .08, x + .08 + w, y - .36, [x + .08 + w * k / 15 for k in range(16)], .15, dim, tall=.8, w=.016)
    c.restore()


def closer(m, c, v):          # the gap before, and the gaps now, on one scale
    x0, x1 = -6.2, 6.2; e = v["e"]
    ruler(c, x0 - 3, x1 + 3, 1.7, [x0, x1], 1.0, v["one"], w=.12); n = 58; ruler(c, x0 - 3, x1 + 3, -1.5, [x0 + (x1 - x0) * k / n for k in range(int(n * e) + 1)], 1.0, v["one"], w=.045)
    for i in range(40): q = R0[i]; y = 2.2 + .35 * np.sin(i * 1.7 + m.time * 1.4); near = x0 if q < 0 else x1; f = ease(0, 1, v["fall"]); light(c, mix(q, near, f), mix(y, 1.83, f), .08, WARM, v["one"]); near2 = x0 + np.round((q - x0) / (12.4 / n)) * 12.4 / n; light(c, mix(q, near2, f), mix(y - 3.0, -1.37, f), .08, WARM, e)
R0 = np.random.default_rng(6).uniform(-5.8, 5.8, 40)


def again(m, c, v):          # the sentence is back, and so is the surprise
    x0, y0, h = -5.3, -3.05, .30
    for k, b in enumerate((5.43, 18.59, 5.58)): bricks(c, x0 + k * 1.75, y0, b * v[f"b{k}"], 1.25, h, 1 if k != 1 else mix(1, .45, v["b2"]))
    stroke(c, [(-6.3, y0), (-.75, y0)], .045, "#8A92A8")


def quarter(m, c, v):          # thirty-two weights with four switches each, and eight switches for their ruler
    for i in range(32):
        a = float(np.clip(v["n"] * 36 - i, 0, 1)); x = -6.35 + (i % 16) * .847; y = 2.55 - (i // 16) * 1.75; light(c, x, y + .42, .10, WARM, a)
        for b in range(4): switches(c, x + (b % 2 - .5) * .32, y - (b // 2) * .46, [float((i * 7 + b * 5 + i * b) % 3 > 0)], .24, a)
    r = v["r"]; ruler(c, -6.35, -1.6, -1.2, [-6.35 + 4.75 * k / 15 for k in range(16)], .5, r, w=.05); switches(c, 2.9, -1.42, [1, 0, 1, 1, 0, 0, 1, 0], .5, r, color=GOLD, gap=.17)


class Groups(VoiceScene):
    T, sid = T, "s04_groups"
    def heard(self, line, *options, d=-.15):
        have = [clean(w) for w, _ in HEARD[self.sid][line]]; w = next(o for o in options if o in have); self.on(line, w, 0, d)
    def construct(self):
        L = Shot(line, a=1., cut=0., pull=0., nx=0., ask=0.); L.say("17.1", 5.55, .75, 76, GOLD, lambda: 1 - ease(0, .2, L["cut"]), weight="BOLD"); L.say("13.7", 4.2, .75, 76, GOLD, "nx", weight="BOLD"); self.show(L); self.wait(.1)
        self.heard("a1", "down"); self.go(L, 1.7, cut=1.); self.heard("a1", "next", d=-.1); self.go(L, .4, nx=1.)
        self.heard("a1", "and", "when", d=-.35); K = Shot(cost, b0=0., b1=0.); K.say("as released", -2.4, -3.3, 38, INK); K.say("large weights cut down", 2.4, -3.3, 38, INK); K.say("5.4", -2.4, .95, 76, GOLD, "b0", weight="BOLD"); K.say("6.7", 2.4, 1.78, 76, GOLD, lambda: ease(.8, 1, K["b1"]), weight="BOLD"); K.say("bits per word, one short text", 0, 3.2, 34, SOFT); self.swap(L, K, .5); self.go(K, .7, b0=1.); self.heard("a1", "tables"); self.go(K, 1.1, b1=1.)
        self.until(self.T["b1"] - .3); L.set(cut=0., nx=0.); self.swap(K, L, .6); self.go(L, .5, pull=1.); self.until(self.T["b1"] + 5.0); L.say("What would you change?", 1.5, 2.45, 60, INK, "ask", weight="BOLD"); self.go(L, .4, ask=1.)
        self.until(self.T["c1"] - .1); F = Shot(field, zoom=1., to=0., rul=0., shoot=0., only=0.); self.swap(L, F, .5); self.until(self.T["c1"] + 2.2); self.go(F, 1.9, rul=1., rate=LIN)
        self.until(self.T["d1"] - .1); self.play(F.to("zoom", 2.6), F.to("to", 1.), F.to("shoot", 1.), run_time=1.5); self.until(self.T["d1"] + 2.0); self.go(F, 1.0, only=.35); self.until(self.T["d1"] + 3.95)
        C = Shot(closer, one=1., e=0., fall=0.); C.say("one ruler for all", 0, 3.1, 44, INK); C.say("a ruler for every 32", 0, .15, 44, INK, "e"); C.say("typical group", 0, -3.35, 34, SOFT, "e"); self.swap(F, C, .5); self.go(C, 1.9, e=1., rate=LIN); self.go(C, 1.3, fall=1.)
        self.until(self.T["e1"] - .2); A_ = Shot(again, b0=1., b1=1., b2=0., ty=0., t2=0.)
        for k, (s, b) in enumerate((("5.4", 5.43), ("18.6", 18.59), ("5.6", 5.58))): A_.say(s, -5.3 + k * 1.75, -3.05 + b * .30 + .16, 46, GOLD, f"b{k}", weight="BOLD")
        for k, s in enumerate(("released", "one ruler", "one per 32")): A_.say(s, -5.3 + k * 1.75, -3.42, 22, INK)
        A_.say("until the cup was", 3.35, 2.65, 46, SOFT); u = "\"I was like, 'I don"; A_.say(lambda: "full."[:max(1, int(5 * min(1, A_["ty"] * 5)))], 3.35, .95, 110, INK, lambda: float(A_["ty"] > .01), weight="BOLD"); A_.say(lambda: u[:int(np.clip((A_["ty"] - .25) / .7 * len(u), 1, len(u)))].rstrip(), 3.35, -.35, 54, INK, lambda: float(A_["ty"] > .26), weight="BOLD"); A_.say("16 values, in all 48 tables", 3.35, -2.0, 36, GOLD, "t2"); A_.say("the word table stays exact", 3.35, -2.6, 36, SOFT, "t2"); A_.say("bits per word, one short text", -6.75, -3.86, 20, SOFT, None, 1)
        self.swap(C, A_, .6); self.go(A_, 1.7, ty=1., rate=LIN); self.go(A_, .4, t2=1.); self.heard("e1", "back"); self.go(A_, .9, b2=1.)
        self.until(self.T["f1"] - .2); Q = Shot(quarter, n=0., r=0., fin=0., q=0., p=0.); Q.say("32 × 4 switches", 0, -.5, 40, INK, lambda: Q["n"] * (1 - Q["fin"]), weight="BOLD"); Q.say("+ 8 for the ruler", 2.9, -2.5, 40, GOLD, lambda: Q["r"] * (1 - Q["fin"]), weight="BOLD")
        self.swap(A_, Q, .5); self.go(Q, 1.5, n=1., rate=LIN); self.heard("f1", "eight", "8", d=-.4); self.go(Q, .6, r=1.); self.heard("f1", "quarter", d=-.3); Q.say("8 ÷ 32 = ¼", -3.95, -2.75, 60, GOLD, lambda: Q["q"] * (1 - Q["fin"]), weight="BOLD"); self.go(Q, .5, q=1.)
        self.heard("f1", "look", d=-.3); Q.say("(32 × 4 + 8) ÷ 32 = 4.25", 0, -3.05, 84, GOLD, "fin", weight="BOLD"); Q.say("“…quantized to 4.25 bits per parameter”", 0, -.42, 38, INK, "fin"); Q.cite("OpenAI 2025, section 2.1 · format: Rouhani et al. 2023, Table 1", "fin"); self.go(Q, .6, fin=1.); self.finish(END, Q)
