"""4.6, scene 3: the flight from the heap to the giant, and what the stretched ruler does."""
from kit import *

T = dict(a1=0.5, b1=15.5, c1=27.9, d1=30.7, e1=41.7, f1=54.0, g1=56.9, h1=67.2)
END = 84.6
MUSIC = [(0, .45), (20, .4), (24, .75), (28, .6), (45, .4), (52, .1), (58, .3), (75, .5), (100, .5)]

TAB = Table(); R = np.random.default_rng(1); N = len(SAMPLE); LATE = R.uniform(0, .45, N); ORDER = np.argsort(R.random(N))
_, IX = np.unique(np.round(SAMPLE / .008), return_inverse=True); PLACE = np.zeros(N, int); _n = {}
for i in range(N): PLACE[i] = _n.get(IX[i], 0); _n[IX[i]] = PLACE[i] + 1
HX = SAMPLE; HY = PLACE * .0235; OLD = np.column_stack([R.uniform(-7, 7, N), R.uniform(-1.7, 3.6, N)])
EL = FAR[abs(FAR - MARKS[BUSY]) > GAP / 2]; EM = np.array([np.argmin(abs(MARKS - q)) for q in EL]); EO = R.permutation(len(EL)); EL, EM = EL[EO], EM[EO]; EP = np.zeros(len(EL), int); _k = {}
for i, q in enumerate(EM): EP[i] = _k.get(q, 0); _k[q] = EP[i] + 1


def table(m, c, v): TAB.draw(c, 0, v["y"], 13.6, 13.6 / 4 * v["tall"], 1, v["lit"], v["left"], t=m.time, upto=v["upto"])


G0 = -1.75          # the ground
def line(m, c, v):
    """cx: the weight at the middle of the frame. lz: log10 of the frame units per weight."""
    s = 10 ** v["lz"]; X = lambda q: (q - v["cx"]) * s; lo, hi = v["cx"] - 7.3 / s, v["cx"] + 7.3 / s; g = v["grid"]
    for step, o in ((.1, ease(.75, 1.15, v["lz"])), (1, ease(-.7, -.2, v["lz"]) * (1 - ease(1.5, 1.9, v["lz"])))):
        if o > .01:
            for k in np.arange(np.ceil(lo / step), hi / step):
                if step < 1 and abs(k) < .5: continue
                k = 0. if abs(k) < .5 else k; many = step == 1 and s < 1.2 and k % 5; stroke(c, [(X(k * step), G0), (X(k * step), 3.9)], .018, "#59617A", .5 * o * g * (1 if k else 1.8)); num(c, (f"{k * step:.1f}" if step < 1 and k else f"{k * step:.0f}"), X(k * step), G0 - 1.55, .34, SOFT, o * g * (0 if many else 1))
    stroke(c, [(-7.3, G0), (7.3, G0)], .035, "#8A92A8", g * (1 - v["rul"]))
    f = np.clip((v["rain"] * 1.45 - LATE), 0, 1); up = v["lift"] * (1 + .07 * np.sin(m.time * 2.2)); h = v["hz"]; fall = v["drop"]
    if v["heap"] > .01:
        wide = 1.45 if s > 12 else 1; x = mix(OLD[:, 0], X(HX), ease(0, .8, f)); y = mix(OLD[:, 1], G0 + .05 + HY * h, f * f); near = X(MARKS[BUSY]); x = mix(x, near, fall); y = mix(y + up, G0 + .06 + .02 * PLACE % .3, fall); r = mix(.030, .030, 0); vis = (abs(x) < 7.4)
        glow(c, X(0), G0 + .8 + up, max(1.0, .25 * s), WARM, .30 * v["heap"] * ease(.8, 1, v["rain"]) * (1 - .4 * fall)); dots(c, x[vis], y[vis], r, WARM, v["heap"] * (.42 + .4 * (s < 12)))
    if v["far"] > .01:
        q = FAR[abs(FAR) > 3]; x = X(q); z = FAR[abs(FAR) <= 3]; w = X(z); k = abs(w) < 7.3; dots(c, w[k], G0 + .06 + .11 * ((np.arange(len(z)) * .618) % 1)[k] * np.exp(-abs(z[k]) / 1.5) + up * .4, .034, WARM, .8 * v["far"] * (1 - v["count"]))
        for a, b in zip(q, x):
            if -7.6 < b < 7.6 and (a < 17 or v["giant"] < .5): e = min(1, .25 + abs(a) / 14); light(c, b, G0 + .30 + up * .4, .07 + .10 * e, WARM, v["far"] * (1 - .0 * fall) * (1 - v["count"]))
    if v["giant"] > .01: p = 1 + .08 * np.sin(m.time * 3); b = X(HIGH); y = G0 + .55 + .1 * np.sin(m.time * 1.3) + up * .4; glow(c, b, y, 3.2 * v["big"] * p, GOLD, .55 * v["giant"]); light(c, b, y, .34 * v["big"], GOLD, v["giant"] * (1 - .7 * v["count"]))
    if v["rul"] > .01:
        a, b = v["left"], v["right"] + .012 * v["twitch"] * np.sin(m.time * 23) * (10 / s); ruler(c, max(-9, X(a)), min(9, X(b)), G0, [X(a + (b - a) * k / 15) for k in range(16)], .8, v["rul"], BUSY if v["hot"] > .5 else None, w=.07)
    if v["count"] > .5:
        n = int(v["count"] * len(EL)) if v["count"] < 1 else len(EL); q = np.arange(len(EL)) < n; w = 6; dots(c, X(MARKS[EM[q]]) + (EP[q] % w - (w - 1) / 2) * .088, G0 + .10 + (EP[q] // w) * .088, .036, GOLD)
    if v["wave"] > .01 and fall > .98: glow(c, X(MARKS[BUSY]), G0 + .3, 1 + 6 * (1 - v["wave"]), WARM, .8 * v["wave"])


def all48(m, c, v):          # forty-eight tables, going out; and the surprise
    on = np.array([TOLD[i] for i in range(48)])
    for i in range(48):
        x, y = -6.35 + (i % 6) * .92, 2.65 - (i // 6) * .8; lit = mix(1, 1 - on[i], ease(0, 1, v["out"] * 1.8 - (i * 37 % 48) / 60)); rect(c, x - .4, y - .34, .8, .68, NIGHT)
        for q in range(8):
            for r in range(6): k = .35 + .65 * abs(np.sin(i * 3.1 + q * 12.98 + r * 78.2)); rect(c, x - .38 + q * .096, y - .32 + r * .108, .08, .09, WARM, min(1, 1.5 * k) * (.05 + .95 * lit))
        ink(c, "#59617A"); c.set_line_width(.02); c.rectangle(x - .4, y - .34, .8, .68); c.stroke()
    y0, h = -3.0, .315; bricks(c, 1.3, y0, 5.43 * v["b0"], 1.5, h); bricks(c, 4.1, y0, 18.59 * v["b1"], 1.5, h); stroke(c, [(-.1, y0), (6.8, y0)], .04, "#8A92A8", v["b0"])
    yb = y0 + 15.6 * h
    if v["blind"] > .01: [stroke(c, [(x, yb), (x + .2, yb)], .055, WRONG, v["blind"]) for x in np.arange(-.1, -.1 + 6.9 * v["blind"], .34)]
import json as _j
TOLD = [t["on one mark, 16 values"] for t in _j.loads((DATA / "look.json").read_text())["tables"].values()]


class Giant(VoiceScene):
    T, sid = T, "s03_giant"
    def construct(self):
        for q in "-.0123456789": num(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), q, 0, 0, 1)          # so that the digits' shapes travel to machines without the font
        A0 = Shot(table, a=1., y=.35, tall=1.55, lit=1., left=0., upto=1., q=1.); A0.say("2,359,296 weights", 0, -3.25, 56, INK, "q", weight="BOLD"); self.show(A0); self.wait(.1)
        L = Shot(line, cx=0., lz=np.log10(20), grid=1., rain=0., heap=1., hz=1., lift=0., drop=0., far=0., giant=0., big=1., rul=0., left=-.3, right=.3, twitch=0., hot=0., count=0., wave=0., q17=0., gap=0., ask=0., n=0.)
        L.say("17.1", lambda: (HIGH - L["cx"]) * 10 ** L["lz"] - (0 if L["lz"] > 0 else .75), lambda: G0 + 2.0, 88, GOLD, "q17", weight="BOLD")
        self.until(self.T["a1"] + 6.7); self.go(A0, .3, q=0.); self.swap(A0, L, .7); self.go(L, 2.8, rain=1., rate=LIN)
        self.until(self.T["b1"]); self.go(L, .9, rul=1.); self.on("b1", "but") if "but" in [clean(w) for w, _ in HEARD["s03_giant"]["b1"]] else self.until(self.T["b1"] + 2.4); self.go(L, .5, twitch=1.); L.set(far=1., giant=1.)
        self.until(self.T["b1"] + 6.6); self.play(L.to("lz", np.log10(2.6)), L.to("rul", 0.), L.to("twitch", 0.), L.to("hz", .8), run_time=1.3); self.play(L.to("cx", HIGH), run_time=self.T["c1"] - self.renderer.time - .15, rate_func=rate_functions.ease_in_out_sine)
        self.on("c1", "seventeen" if "seventeen" in [clean(w) for w, _ in HEARD["s03_giant"]["c1"]] else "17", 0, -.2); self.go(L, .5, q17=1., big=1.35)
        self.until(self.T["d1"] - .1); self.play(L.to("lz", np.log10(.6)), L.to("cx", 6.48), L.to("big", .75), L.to("hz", .55), run_time=1.3); L.set(left=-.3, right=.3); self.go(L, .4, rul=1.); self.go(L, 1.7, left=LOW, right=HIGH, rate=rate_functions.ease_in_out_back)
        gx = lambda k: (MARKS[k] - 6.48) * .6; L.say("gap: 1.4", 1.2, 1.55, 56, GOLD, "gap", weight="BOLD"); L.say("heap: 0.4", 1.2, .7, 56, WARM, "gap", weight="BOLD")
        self.on("d1", "gap"); self.go(L, .5, gap=1.); self.until(self.T["e1"] - .3); self.play(L.to("gap", 0.), L.to("q17", 0.), L.to("lift", 1.5), run_time=.8)
        L.say("2,359,296 weights", 1.2, 2.75, 60, INK, lambda: L["ask"] * (1 - ease(0, .15, L["n"])), weight="BOLD"); L.say(lambda: f"{int(round(L['n'] * 555))}", 1.6, .85, 190, GOLD, lambda: float(L["n"] > .001), weight="BOLD"); L.say("anywhere else", 1.6, -.1, 48, GOLD, lambda: float(L["n"] > .001))
        self.on("e1", "than", 0, -.2); self.go(L, .4, ask=1.); self.until(self.T["f1"] - 2.0); self.play(L.to("drop", 1.), L.to("lift", 0.), run_time=.55, rate_func=rate_functions.ease_in_quad); L.set(hot=1., wave=1.); self.play(L.to("wave", 0.), run_time=.5); L.set(count=.51); self.play(L.to("count", 1.), L.to("n", 1.), run_time=.95)
        self.until(self.T["g1"] - .5); A1 = Shot(table, y=.35, tall=1.55, lit=1., left=0., upto=1., q=0.); A1.say("555 weights left", 0, -3.25, 56, GOLD, "q", weight="BOLD"); self.swap(L, A1, .5); self.go(A1, 1.5, lit=0., left=1., q=1.)
        self.until(self.T["h1"] - .3); E = Shot(all48, out=0., b0=0., b1=0., blind=0., w=0.); self.swap(A1, E, .7); self.go(E, 2.2, out=1.)
        E.say("as released", 1.3, -3.5, 32, INK, "b0"); E.say("16 values", 4.1, -3.5, 32, INK, "b1"); E.say("5.4", 1.3, -1.05, 54, GOLD, "b0", weight="BOLD"); E.say("18.6", 4.1, 3.08, 54, GOLD, lambda: ease(.8, 1, E["b1"]), weight="BOLD"); E.say("knows nothing: 15.6", -.1, 2.1, 25, WRONG, "blind", 1); E.say("bits per word, one short text", -6.75, -3.82, 22, SOFT, None, 1)
        self.on("h1", "gpt" if "gpt" in [clean(w) for w, _ in HEARD["s03_giant"]["h1"]] else "surprise", 0, -.2); self.go(E, .8, b0=1.); self.on("h1", "more", 0, -.4); self.go(E, 1.1, b1=1.); self.on("h1", "nothing"); self.go(E, .8, blind=1.); self.finish(END, E)
