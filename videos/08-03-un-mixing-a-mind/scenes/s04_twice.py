"""8.3, scene 4: the same dictionary, made twice. 30%: Paulo and Belrose 2025. 75% and the comparison of the recipes: Gerasimov et al. 2026. Ten arrows on our star: data/star.json. Which lamps have a partner is drawn."""
from kit import *

T = dict(a1=0.4, b1=12.9, c1=25.4, d1=44.1)
END = 60.3
MUSIC = [(0, .5), (7, .5), (10.5, .1), (12.3, .5), (20, .8), (24, .5), (40, .6), (43, .4), (52, .7), (57, .2)]
_q = np.random.default_rng(31); N = 10; HIT = np.sort(_q.permutation(100)[:30]); TO = _q.permutation(100)[:30]; BR = .75 + .25 * _q.random(100); GX, GW = 4.05, 5.0; GY = -.25; ORD = _q.permutation(30); POP = _q.random((2, 100))
def twins(m, c, v):
    """in1, in2: the walls come up. n: how many threads are drawn, 0..1. red: what has no partner."""
    glow(c, -GX, GY, 4.5, "#33456B", .55); glow(c, GX, GY, 4.5, "#33456B", .55); 
    for s, x, k, col, idx in ((0, -GX, v["in1"], GOLD, HIT), (1, GX, v["in2"], "#FFFFFF", TO)):
        has = np.zeros(100, bool); has[idx[ORD < v["n"] * 30]] = True; B = BR * np.clip(k * 1.4 - POP[s], 0, .4) / .4; C = np.tile(rgb(col), (100, 1)); r = v["red"]; C[~has] = mix(C[~has], rgb(WRONG), r); B = np.where(has, B, B * (1 - .35 * r)); wall(m, c, x, GY, GW, B.reshape(10, 10), C=C.reshape(10, 10, 3))
    for j in range(30):
        z = clip(v["n"] * 30 - ORD[j])
        if z > .01: a, b = cell(-GX, GY, GW, 10, 10, *divmod(int(HIT[j]), 10)), cell(GX, GY, GW, 10, 10, *divmod(int(TO[j]), 10)); stroke(c, [a, mix(a, b, z)], .16, "#FFF3D2", .14); stroke(c, [a, mix(a, b, z)], .045, "#FFF3D2", .85)
def recipes(m, c, v):
    """Two rows of lamps: on the left always three burn, on the right as many as are worth their price."""
    s = int(m.time / .55); f = clip((m.time / .55 - s) * 4)
    for x, on in ((-3.55, 0), (3.55, 1)):
        z = v["a"] if on == 0 else v["b"]
        if z < .01: continue
        box(c, x, .42, 6.6, 4.45, .2, "#1A1F2D", z, "#59617A", .05); L = []
        for t in (s - 1, s): r = np.random.default_rng(900 + t + 50 * on); q = np.zeros(15); k = 4 if on == 0 else r.integers(1, 7); q[r.permutation(15)[:k]] = 1 if on == 0 else r.uniform(.25, 1, k); L.append(q)
        q = mix(L[0], L[1], f)
        for i in range(15): lamp(c, x - 2.44 + 1.22 * (i % 5), 1.88 - 1.17 * (i // 5) - .12 * (1 - on), .48, q[i], z)
        if on: box(c, x, -1.38, 5.9, .44, .1, "#0E1017", z, "#59617A", .03); lying(c, x - 2.88, -1.38, 5.76 * clip(q.sum() / 5, .02), .30, GOLD, z)
def fan(m, c, v):
    """96 dictionaries as cards, then four lamps: three come back, one doesn't. load: what they carry."""
    n = v["n"] * 96; glow(c, -3.7, -.6, 4.6, "#33456B", .7)
    for i in range(96):
        z = clip(n - i)
        if z < .01: continue
        t = np.radians(136 - 92 * i / 95 * z); c.save(); c.translate(-3.2, -3.25); c.scale(1.07, 1.07); c.rotate(t - np.pi / 2); box(c, 0, 2.65, 1.15, 3.1, .08, mix(rgb("#262D3D"), rgb("#4A556F"), (i % 2) * .6), z, "#9AA6C0", .018); [disc(c, dx, 3.8, .075, GOLD if (i * 7 + k) % 4 else "#59617A", z) for k, dx in enumerate((-.36, -.12, .12, .36))]; c.restore()
    for k in range(4):
        x = 1.40 + 1.58 * k; z = v["four"]; bad = k == 3; fl = clip(.5 + .8 * np.sin(6 * m.time)) if bad else 1.; lamp(c, x, .95, .72, (.85 if not bad else .55 * fl) * z, z, GOLD if not bad else WRONG); h = (1.9, 1.65, 1.8, .35)[k] * v["load"]
        if h > .01: column(c, x, -2.45, .95, h, GOLD if not bad else WRONG)
    if v["load"] > .01: stroke(c, [(.7, -2.45), (6.8, -2.45)], .045, "#8A93A8", v["load"])
P0, W0 = star(.1); KEEP = COUNT > 0; P0, W0 = P0[KEEP], W0[KEEP]; RUN = [STAR["ten_arrows"][i] for i in (1, 7, 9)]; SY, SR = -.1, 3.3
def back(m, c, v): ground(c, 0, SY, SR); dots(m, c, [(np.array([0, SY]) + SR * P0, "#AEB7CC", .5 * W0)], r=.029, halo=.7)
def ten(m, c, v):
    """five: our five arrows. sp: the spares, run 0..2: which start."""
    r = v["run"]; i = min(int(r), 1); s = r - i; s = s * s * (3 - 2 * s); a, b = np.array(RUN[i]["spare"]), np.array(RUN[i + 1]["spare"]); q = a + ((b - a + 180) % 360 - 180) * s
    for t in q: blaze(c, 0, SY, SR, t, GOLD, v["sp"], .042, .98 * v["sp"], .9)
    for t in RUN[i]["main"]: blaze(c, 0, SY, SR, t, INK, v["five"], .044, v["five"], .4)


class Twice(VoiceScene):
    T, sid = T, "s04_twice"
    def construct(self):
        W = Painted(twins, in1=0., in2=0., n=0., red=0.); self.go(FadeIn(W), W.to("in1", .5), t=.4); self.play(W.to("in1", 1.), run_time=1.3); self.on("a1", "twice", d=-.6); self.play(W.to("in2", 1.), run_time=1.0); self.on("a1", "same", d=-.2); p = plate("same model, same texts", 0, 3.3, 52); self.go(FadeIn(p)); self.on("a1", "random", d=-.2); s = [plate(q, x, -3.25, 40, col, EDGE) for q, x, col in (("one random start", -GX, GOLD), ("another", GX, INK))]; self.go(*[FadeIn(q) for q in s]); self.on("a1", "how", d=-.1); q = big("?", 0, -.25, 230, GOLD); self.go(FadeIn(q, scale=.6), t=.4); self.until(self.T["b1"] - .1)
        tg = tag("illustration: 100 lamps for each"); so = source("Paulo & Belrose 2025"); self.play(FadeOut(p), FadeOut(q), *[FadeOut(x) for x in s], run_time=.4); self.on("b1", "gonzalo", d=-.3); p = plate("Gonçalo Paulo, Nora Belrose · EleutherAI", 0, 3.3, 44); self.go(FadeIn(p), FadeIn(so), FadeIn(tg)); self.on("b1", "model", d=-.3); q = plate("Llama 3 8B · 131,000 entries", 0, -3.2, 38, SOFT, EDGE); self.go(FadeIn(q)); self.on("b1", "they", d=-.9); self.play(W.to("n", 1., rate_func=linear), run_time=1.3); h = plate("30%", 0, GY, 96, GOLD, GOLD); self.on("b1", "30", d=-.1); self.go(FadeIn(h, scale=.8), t=.3); self.on("b1", "7" if False else "out", d=-.8); self.play(W.to("red", 1.), run_time=.7); self.until(self.T["c1"] - .1)
        # ---- two recipes
        R = Painted(recipes, a=.3, b=.3); tg1 = tag(); self.swap([W, p, q, h, tg, so], [R, tg1], t=.4); h1, h2 = big("a fixed number", -3.55, 3.2, 52), big("a price on light", 3.55, 3.2, 52); self.on("c1", "recipe", d=-.2); self.play(R.to("a", 1.), FadeIn(h1), run_time=.4); self.on("c1", "lamps", d=.1); so = source("GPT-2: Gerasimov et al. 2026"); self.play(R.to("b", 1.), FadeIn(h2), run_time=.5); self.on("c1", "steadier", d=-.25); a = [plate("changes more", -5.0, -2.65, 33, WRONG, WRONG), plate("steadier", 2.15, -2.65, 36, GOLD, GOLD)]; self.go(*[FadeIn(q) for q in a], FadeIn(so)); self.on("c1", "copies", d=-.1); b = [plate("better copy", -1.95, -2.65, 33, GOLD, GOLD), plate("worse copy", 5.0, -2.65, 36, WRONG, WRONG)]; self.go(*[FadeIn(q) for q in b]); self.until(self.t("c1", "and", d=-.05))
        F = Painted(fan, n=0., four=.5, load=0.); h = corner("GPT-2: 96 dictionaries", 44, INK, EDGE, 3.2); self.swap([R, h1, h2, *a, *b, tg1], [F, h], t=.4); self.play(F.to("n", 1.), run_time=.9); self.on("c1", "found", d=-.1); self.play(F.to("four", 1.), run_time=.5); self.on("c1", "3" if False else "three", d=-.2); g = big("75%", 3.0, 2.55, 100, GOLD); self.go(FadeIn(g, scale=.8)); self.on("c1", "which", d=-.3); tg = tag("bars: illustration"); self.play(F.to("load", 1.), FadeIn(tg), run_time=.9); k = label("the load", 3.77, -3.25, 40, SOFT, "BOLD"); self.go(FadeIn(k)); self.until(self.T["d1"] - .1)
        # ---- ten arrows on the star
        B = Painted(back, z=-7, live=False); X = Painted(ten, five=0., sp=0., run=0.); so2 = tag("our star, our runs"); self.swap([F, h, g, tg, k, so], [B, X, so2], t=.4); self.on("d1", "star", d=-.2); self.play(X.to("five", .5), run_time=.4); self.on("d1", "5" if False else "five", d=-.2); self.play(X.to("five", 1.), run_time=.5); h = plate("5 arrows", -5.2, 3.3, 50); self.go(FadeIn(h)); self.on("d1", "10", d=-.1); h2 = plate("10 arrows", -5.05, 3.3, 50, GOLD, GOLD); self.play(FadeOut(h), run_time=.15); self.play(FadeIn(h2), X.to("sp", 1.), run_time=.5); self.on("d1", "still", d=-.1); g = [plate("5 always return", 4.85, 3.3, 38), ]; self.go(*[FadeIn(q) for q in g]); self.on("d1", "spares", d=-.1); g2 = plate("5 spares move", 4.85, 2.2, 38, GOLD, GOLD); self.go(FadeIn(g2)); self.play(X.to("run", 1.), run_time=.8); self.on("d1", "different", d=-.4); self.play(X.to("run", 2.), run_time=.8); self.on("d1", "second", d=-.3); self.play(FadeOut(h2), FadeOut(g[0]), FadeOut(g2), X.to("sp", 0.), X.to("five", 0.), run_time=.8); self.finish(END)
