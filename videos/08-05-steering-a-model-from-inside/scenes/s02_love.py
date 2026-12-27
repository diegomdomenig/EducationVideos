"""8.5, scene 2: the river over one word is an arrow, but it carries much more than that word. Love minus hate. Turner et al. 2023, Table 7."""
from kit import *

T = dict(a1=0.4, b1=18.5, c1=27.5, d1=42.8)
END = 57.0
MUSIC = [(0, .45), (17, .15), (19, .5), (30, .5), (44, .9)]
S = {}; X = 0.


def one(m, c, v):
    """The river over "Love", stopped halfway, turning into a list of numbers and then into an arrow."""
    x = mix(0, -4.4, v["side"])[()]; top = mix(-2.5, .75, v["up"])[()]; wd = mix(4.6, 2.6, v["side"])[()]; hf = mix(4.6, 2.2, v["side"])[()]; slabs(c, x - hf, x + hf, -2.0, 3.9); water(m, c, x, wd, 1., -2.1, top, 1.1, seed=3); box(c, x, -2.72, mix(6.2, 4.0, v["side"])[()], 1.35, .25, NODE, 1., INK, .07); stamp(c, S["love"], x, -2.72, 1., mix(1, .8, v["side"])[()])
    if v["stop"] > .01: stroke(c, [(x - (hf + .5) * v["stop"], .85), (x + (hf + .5 - .3 * v["side"]) * v["stop"], .85)], .15, GOLD)
    z = v["num"]
    if z > .01:
        r = np.random.default_rng(4).random((8, 6))
        for i in range(8):
            for j in range(6):
                k = sm(0, 1, 2.2 * z - .06 * (i + 2 * j)); go = v["arr"]; px, py = mix((x + .2, .3 - .3 * i), (-1.35 + 1.45 * j, 2.95 - .71 * i), k); t = (i * 6 + j) / 47; q = mix((px, py), (-1.6 + 7.4 * t, -2.3 + 4.6 * t), sm(0, .85, go)); stamp(c, S["n"][(3 * i + 5 * j) % len(S["n"])], *q, k * (1 - sm(.4, .9, go)))
        arrow(c, (-1.6, -2.3), mix((-1.6, -2.3), (6.1, 2.5), sm(.35, 1, v["arr"])), .36, GOLD, sm(.3, .5, v["arr"]), 1.1, 1.)


def sisters(m, c, v):
    """GPT-2 with its 12 blocks beside GPT-2 XL with its 48."""
    for x, n, w, k, s in ((-3.7, 12, 2.6, "small", "g2"), (2.9, 48, 5.4, "xl", "gx")):
        z = v[k]
        if z < .01: continue
        h = .125; H = n * h * z; glow(c, x, -2.6 + H / 2, 3.2, BLUE, .4 * z)
        for i in range(int(np.ceil(n * z))): box(c, x, -2.6 + h * (i + .5), w, .098, .03, "#36425F", clip(n * z - i))
        water(m, c, x, .42 * w, 1., -2.6, -2.6 + H, 1.1, seed=k == "xl"); stamp(c, S[s], x, -3.2, clip(3 * z))


P0 = np.array([-6.45, -.35]); GREYS = np.array([[3.35, .25], [2.95, .60], [2.7, -.10]]); LV, HT = np.array([2.7, 1.95]), np.array([2.9, -1.75])
def chains(m, c, v):
    """Two arrows made of the same grey pieces and one of their own. apart 1 shows them one below the other, 0 on top of each other."""
    ends = []; w = v["whole"]; up = mix(-.55, .75, sm(0, .3, v["h"]))[()]
    if w > .01: arrow(c, P0 + [0, up], P0 + GREYS.sum(0) + LV + [0, up], .52, GOLD, w, 1.4, 1.)
    for q, own, off, col, name in (("h", HT, -1.75, INK, "hate"), ("l", LV, up, "#FFB84D", "love")):
        p = P0 + [0, off * v["apart"]]; n = v[q] * 4.; al = 1 - w if q == "l" else 1.
        for i in range(4):
            z = clip(n - i); d = GREYS[i] if i < 3 else own; k = al * (1 - (.86 * v["dark"] if i < 3 else 0))
            if z > .01:
                e = p + d * z; arrow(c, p, e, .46, "#8A93A8" if i < 3 else col, k, 1.0, .5 * (i == 3))
                if i < 3: [stamp(c, S["g"][i][j], *(p + d * .45 + [0, 1.46 - .52 * j]), clip(v["lab"] - i) * al * clip(3 * z - 2) * (1 - v["dark"]) * (1 if q == "l" else v["apart"] ** 3)) for j in (0, 1)]
                else: stamp(c, S[name], *(e + (np.array([-2.25, .25]) if q == "l" else np.array([-2.45, -.2]))), clip(3 * z - 2) * al)
            p = p + d
        ends.append(p)
    if v["diff"] > .01: arrow(c, ends[0], mix(ends[0], ends[1], v["diff"]), .54, GOLD, 1., 1.0, 1.4)


class Love(VoiceScene):
    T, sid = T, "s02_love"
    def construct(self):
        S["love"], S["g2"], S["gx"] = sprite("Love", 104), sprite("GPT-2", 50, SOFT), sprite("GPT-2 XL", 60); S["n"] = [sprite(q, 34, FOAM) for q in ("0.41", "-1.27", "0.08", "2.15", "-0.36", "0.92", "-0.74", "1.30", "-0.05", "0.63", "-1.88")]; O = Painted(one, up=0., stop=0., side=0., num=0., arr=0.)
        self.go(FadeIn(O), t=.35); self.play(O.to("up", 1., rate_func=linear), run_time=self.left("a1", "stop", d=.05)); self.play(O.to("stop", 1.), run_time=.4); G = Painted(sisters, small=0., xl=0.); self.on("a1", "this", d=-.2); self.swap([O], [G], t=.3); self.play(G.to("xl", 1., rate_func=linear), run_time=1.7); self.on("a1", "sister", d=-.1); self.play(G.to("small", 1., rate_func=linear), run_time=.8); O.set(side=1.); self.on("a1", "river", d=-.1); self.swap([G], [O], t=.4); tg = tag("illustration"); self.play(O.to("num", 1., rate_func=linear), FadeIn(tg), run_time=1.3); n = plate("1,600 numbers", 2.3, -3.2, 48, FOAM, BLUE); self.go(FadeIn(n), t=.3); self.on("a1", "already", d=-.3); self.play(O.to("arr", 1.), FadeOut(n), run_time=1.0)
        JERK = dict(lines=["you're a jerk. You", "are the worst person", "I've ever met."], **(BAND | dict(at=.52))); R = Row(HATE, dict(j=JERK), **FULL, jb=-1.); self.on("a1", "just", d=-.3); self.swap([O, tg], [R], t=.4); self.play(R.to("arr", 1., rate_func=linear), run_time=.8); pl = plate("Love", -5.1, 1.75, 56, GOLD, GOLD); self.play(R.to("gold", 1.), FadeIn(pl), R.to("light", 1., rate_func=linear), run_time=.9); self.play(R.to("jg", 1.), R.to("jb", -.55), run_time=.8); qm = big("?", 3.6, -.55, 170, GOLD).set_z_index(26); self.play(R.to("jb", -1.), FadeIn(qm), run_time=max(.4, self.T["b1"] - .15 - self.renderer.time))
        so = source("Turner et al. 2023, Table 7"); self.until(self.T["b1"]); self.go(FadeIn(so), FadeOut(qm)); self.on("b1", "youre", d=-.2); self.play(R.to("jn", 1., rate_func=linear), run_time=2.7)
        # ---- what the arrows are made of
        S["g"] = [[sprite(q, 42, "#D3D9E6") for q in s] for s in (("a single", "word"), ("a capital", "letter"), ("at the", "start"))]; S["love"], S["hate"] = sprite("love", 76, "#FFB84D"), sprite("hate", 76); C = Painted(chains, whole=1., lab=0., l=1., h=0., apart=1., dark=0., diff=0.); tg = tag(); self.until(self.T["c1"] - .1); self.swap([R, pl, so], [C, tg], t=.45); self.on("c1", "river", d=-.2); self.play(C.to("whole", 0.), run_time=1.2); self.on("c1", "single", d=-.3); self.play(C.to("lab", 3., rate_func=linear), run_time=2.6); self.on("c1", "hate", d=-.7); self.play(C.to("h", 1., rate_func=linear), run_time=2.4)
        self.on("d1", "subtract", d=-.2); self.play(C.to("apart", 0.), run_time=1.1); self.on("d1", "cancels", d=-.2); self.play(C.to("dark", 1.), run_time=.8); self.on("d1", "left", d=-.1); self.play(C.to("diff", 1.), run_time=1.6)
        R = Row(HATE, dict(g=GLAD), **FULL, gb=-1.); so = source("Turner et al. 2023"); self.on("d1", "take", d=-.3); self.swap([C, tg], [R, so], t=.4); pl = plate("5 × (Love − Hate)", -4.2, 1.75, 44, GOLD, GOLD); self.play(R.to("arr", 1., rate_func=linear), FadeIn(pl), run_time=.8); self.play(R.to("gold", 1.), run_time=.4); self.play(R.to("light", 1., rate_func=linear), R.to("look", .8), run_time=.9); self.play(FadeOut(pl), R.to("gg", 1.), run_time=.5); self.play(R.to("gn", 1., rate_func=linear), R.to("gb", 1.), run_time=2.0); self.finish(END)
