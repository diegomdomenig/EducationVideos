"""4.6, scene 6: which inputs move together, and the same eight marks used better."""
from kit import *

T = dict(a1=0.5, b1=12.8, c1=25.3, d1=33.7, e1=47.8, f1=62.1, g1=68.1)
END = 77.1
MUSIC = [(0, .45), (30, .55), (50, .5), (58, .35), (63, .15), (67, .7), (80, .55)]


def wave(t, k):          # six inputs over the words of a text: 0, 2 and 4 rise and fall together, and so do 1 and 5. Invented
    f = (.5 + .5 * np.sin(t * 1.5) * np.sin(t * .63 + 1)) ** 1.4; g = (.5 + .5 * np.sin(t * 1.23 + 2.2) * np.sin(t * .8 + .4)) ** 1.4; h = (.5 + .5 * np.sin(t * 1.9 + 4) * np.sin(t * .47 + 3)) ** 1.4
    return {0: f, 2: f * .92 + .04, 4: f * .8 + .08, 1: g, 5: g * .9 + .05, 3: h}[k]
def trace(c, x0, x1, y, h, fn, t, color, a=1., w=.06):
    u = np.linspace(x0, x1, 150); v = fn(t - (x1 - u) * .55); g = cairo.LinearGradient(0, y + h, 0, y); g.add_color_stop_rgba(0, *rgb(color), .45 * a); g.add_color_stop_rgba(1, *rgb(color), .04 * a); c.set_source(g); c.move_to(x0, y); [c.line_to(p, y + h * q) for p, q in zip(u, v)]; c.line_to(x1, y); c.close_path(); c.fill(); stroke(c, list(zip(u, y + h * v)), w, color, a)


def pair(m, c, v):          # two inputs and the leftover. off: 0 in step, 1 the second is low whenever the first is high
    t = m.time; one = lambda q: .5 + .45 * np.sin(q * 2.2); two = lambda q: mix(one(q), .5 - .47 * np.sin(q * 2.2), v["off"])
    for y, fn, col in ((.55, one, "#FFF3D6"), (-2.75, two, "#AEB6C8")): stroke(c, [(-6.4, y), (3.0, y)], .035, "#59617A"); trace(c, -6.4, 3.0, y, 2.4, fn, t, col, 1, .08); disc(c, 3.0, y + 2.4 * fn(t), .16, "#FFFFFF")
    n = float(fn(t)) if v["off"] > .5 else 1.; k = (t * .62) % 1; x = 4.9; y1, y2 = 1.75, -1.55; [(rounded(c, x - .8, q - .65, 1.6, 1.3, .16), ink(c, "#2B3142"), c.fill_preserve(), ink(c, "#C9D1E4"), c.set_line_width(.04), c.stroke()) for q in (y1, y2)]; light(c, x, y1, .20, WARM); light(c, x, y2, .20, WARM, .35 + .65 * (1 - v["off"]))
    p = ease(.1, .7, k); y = mix(y1 - .9, y2 + 1.0, p); bounce = v["off"] * ease(.7, 1, k); fade = 1 - ease(.8, 1, k) * (1 - .3 * v["off"]); rect(c, x - .55 + bounce * 1.5, y - .09 - bounce * .4, 1.1, .18, WRONG, fade); v["off"] < .5 and k > .7 and glow(c, x, y2, 1.4, WARM, .6 * np.sin((k - .7) / .3 * np.pi))


Y6 = [2.85 - 1.06 * k for k in range(6)]; TINT = {0: "#FFF3D6", 2: "#FFF3D6", 4: "#FFF3D6", 1: "#D9A25F", 5: "#D9A25F", 3: "#8F9BB8"}
def six(m, c, v):          # passages of text run in; six inputs of one table answer to them; threads join those that move together
    t = m.time
    for i in range(9):
        u = (t * .16 + i / 9) % 1; x = -8.1 + u * 4.3; y = 2.1 - (i * 5 % 9) * .58 + .12 * np.sin(t + i); a = v["text"] * min(1, 5 * (1 - u)); z = 1.5; c.save(); c.translate(x, y); page(c, 0, 0, 1.25, 1.0, a); print_lines(c, -.48, .33, .96, 5, a, .165, i); c.restore()
    for k, y in enumerate(Y6): stroke(c, [(-3.5, y - .4), (4.2, y - .4)], .025, "#59617A", v["tr"]); trace(c, -3.5, mix(-3.4, 4.2, v["tr"]), y - .4, .92, lambda q, k=k: wave(q, k), t, mix(rgb("#AEB6C8"), rgb(TINT[k]), v["link"]), v["tr"]); disc(c, 4.45, y, .13, mix(rgb("#AEB6C8"), rgb(TINT[k]), v["link"]), v["tr"])
    for i, j, col, r in ((0, 2, "#FFF3D6", .9), (2, 4, "#FFF3D6", .9), (1, 5, "#D9A25F", 1.75)):
        q = np.linspace(0, v["link"], 40); P = [(4.55 + r * np.sin(np.pi * a), mix(Y6[i], Y6[j], a)) for a in q]
        if v["link"] > .02: stroke(c, P, .075, col, .95); s = (t * .5 + i * .3) % 1 * v["link"]; glow(c, 4.55 + r * np.sin(np.pi * s), mix(Y6[i], Y6[j], s), .4, col, .8)


CW, RW = 34, 15; GW = np.random.default_rng(12); VALW = GW.uniform(.15, 1, (RW, CW)); ERR = GW.uniform(-1, 1, (RW, CW))
def grid(c, x, y, s, t, sweep=1., red=0., a=1., cols=CW, rows=RW, sign=False):
    """A wall of weights, lower left corner at x, y. sweep: how far the rounding has come, column by column. red: how strongly the errors show."""
    for i in range(rows):
        for j in range(cols):
            done = j / cols < sweep; q = VALW[i, j]; k = (.22 + .7 * np.round(q * 3) / 3) if done else (.22 + .7 * q) * (.9 + .1 * np.sin(t * 2 + i + j)); rect(c, x + j * s, y + i * s, s * .84, s * .84, rgb(WARM) * k, a)
            if done and red > .01: e = ERR[i, j]; w = s * .75 * (abs(e) if sign else .35 + .6 * abs(e)); rect(c, x + j * s + s * .42 - w / 2, y + i * s + s * .30, w, s * .24, WRONG, red * a)

def sweep(m, c, v):          # one column after another is rounded, and every leftover jumps to weights that aren't rounded yet
    s = .385; x0, y0 = -6.55, -2.55; w = v["w"]; grid(c, x0, y0, s, m.time, w, .0); X = x0 + w * CW * s; stroke(c, [(X, y0 - .15), (X, y0 + RW * s + .1)], .06, "#FFFFFF", .9); r = np.random.default_rng(4)
    c.rectangle(x0, y0, CW * s, RW * s); c.clip()
    for i in range(RW):
        for n in range(2):
            u = (m.time * 1.1 + i * .37 + n * .5) % 1; dx = r.uniform(1.0, 3.4); a = (X - .1, y0 + (i + .45) * s); b = min(6.4, X + dx); px = mix(a[0], b, u); py = a[1] + .55 * np.sin(np.pi * u) * (1 if i % 2 else -1); rect(c, px - .16, py - .045, .32, .09, WRONG, np.sin(np.pi * u) ** .6 * (w < .97))


def opt(m, c, v):          # the large model, its eight marks, and the three surprises
    s = .30; w = 21; c.save(); grid(c, -6.75, -1.85, s, m.time, max(v["near"], v["pass"]), v["red"] * (1 - v["pass"]), 1, w, 12); c.restore()
    if 0 < v["pass"] < 1:
        X = -6.75 + v["pass"] * w * s; stroke(c, [(X, -1.95), (X, 1.85)], .06, "#FFFFFF", .9)
    for n, q in ((16, 0), (8, 1)): a = v["rul"] * max(0, 1 - 1.6 * abs(v["mk"] - q)); a > .01 and ruler(c, -6.55, -.70, -2.08, [-6.55 + 5.85 * k / (n - 1) for k in range(n)], .74, a, w=.08)
    y0, h = -2.75, .40
    for x, b, k in ((1.1, 3.06, "b0"), (3.45, 12.83, "b1"), (5.8, 3.12, "b2")): bricks(c, x, y0, b * v[k], 1.7, h, 1 if k != "b1" else mix(1, .5, v["b2"]))
    stroke(c, [(0, y0), (6.95, y0)], .045, "#8A92A8", 1)
    if v["lvl"] > .01: stroke(c, [(0, y0 + 3.06 * h), (mix(0, 6.95, v["lvl"]), y0 + 3.06 * h)], .04, "#FFFFFF", .8)


class Same(VoiceScene):
    T, sid = T, "s06_same"
    def heard(self, line, *options, n=0, d=-.15):
        have = [clean(w) for w, _ in HEARD[self.sid][line]]; w = next(o for o in options if o in have); self.on(line, w, n, d)
    def construct(self):
        P = Shot(pair, a=1., off=0.); P.say("first input", -5.3, 3.35, 34, SOFT); P.say("second input", -5.1, .02, 34, SOFT); P.tag(); P.say("in step", 4.9, 2.95, 44, WARM, lambda: max(0, 1 - 2.5 * P["off"])); P.say("out of step", 4.9, 2.95, 44, WRONG, lambda: max(0, 2.5 * P["off"] - 1.5)); self.show(P); self.wait(.1)
        self.heard("a1", "if", d=-.2); self.go(P, .9, off=1.); self.heard("a1", "know", "which", d=-.6)
        S = Shot(six, text=1., tr=0., link=0.); S.tag(); S.cite("GPTQ: Frantar, Ashkboos, Hoefler and Alistarh, 2022"); self.swap(P, S, .6); self.go(S, 2.4, tr=1., rate=LIN); self.heard("b1", "128", "hundred", d=-.2); S.say("128 passages", -5.15, 3.2, 40, INK); self.heard("b1", "together", d=-1.6); self.go(S, 1.6, link=1.)
        self.until(self.T["c1"] - .2); W = Shot(sweep, w=0.); W.tag(); self.swap(S, W, .5); self.go(W, self.T["d1"] - .5 - self.renderer.time, w=1., rate=LIN)
        self.until(self.T["d1"] - .2); O = Shot(opt, **{"near": 0., "pass": 0., "red": 0., "rul": 0., "mk": 0., "b0": 0., "b1": 0., "b2": 0., "lvl": 0., "f16": 0., "hr": 0.})
        O.say("OPT-175B", -3.62, 2.82, 84, INK, weight="BOLD"); O.say("175 billion weights", -3.62, 2.04, 46, SOFT); O.say(lambda: "16 marks" if O["mk"] < .5 else "8 marks", -3.62, -3.52, 48, GOLD, "rul", weight="BOLD")
        for x, t, b, k, l in ((1.1, "3.1", 3.06, "b0", "released"), (3.45, "12.8", 12.83, "b1", "nearest"), (5.8, "3.1", 3.12, "b2", "GPTQ")): O.say(t, x, -2.75 + b * .40 + .16, 62, GOLD, lambda k=k: ease(.8, 1, O[k]), weight="BOLD"); O.say(l, x, -3.2, 38, INK, k)
        O.say("16 marks, nearest: 3.4", 3.45, 1.6, 46, GOLD, "f16"); O.cite("surprise in bits · Frantar et al. 2022, Table 3, WikiText-2")
        self.swap(W, O, .6); self.heard("d1", "marks", d=-.6); self.go(O, .5, rul=1.); self.heard("d1", "fairly", d=-.2); self.go(O, .4, f16=1.); self.heard("d1", "only", d=-.2); self.play(O.to("mk", 1.), O.to("f16", 0.), run_time=.6); self.heard("d1", "before", d=0); self.go(O, .8, b0=1.)
        self.until(self.T["e1"] + .1); self.play(O.to("near", 1.), O.to("red", .9), run_time=1.1, rate_func=LIN); self.go(O, 1.2, b1=1.); self.until(self.T["f1"] - 2.9); self.go(O, 1.9, rate=LIN, **{"pass": 1.}); self.until(self.T["f1"] - .55); self.go(O, .5, b2=1.); self.heard("f1", "second", d=-.6); self.go(O, .8, lvl=1.)
        self.heard("g1", "four", "4", d=-.4); [O.say("about 4 hours", 5.72, .3, 29, INK, "hr"), O.say("on one chip", 5.72, -.12, 29, INK, "hr")]; self.go(O, .5, hr=1.); self.finish(END, O)
