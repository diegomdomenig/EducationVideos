"""8.3, scene 7: what a dictionary is good for. Numbers and findings: Wang et al. (OpenAI) 2025. The walls, and how many answers turn bad, are drawn."""
from kit import *

T = dict(a1=0.4, b1=10.6, c1=31.2, d1=41.5)
END = 54.0
MUSIC = [(0, .5), (6, .8), (10, .4), (18, .3), (22, .6), (26, .9), (30, .4), (38, .7), (42, .5), (52, .5)]
_q = np.random.default_rng(77); TW = _q.random((17, 30)); STARI, STARJ = 7, 21
def asked(m, c, v):
    """p: the pane with its question; ex: its examples; w: the wall over the whole frame; one: a lamp nobody asked for."""
    glow(c, 0, 0, 8, "#33456B", .5)
    if v["w"] < .999 and v["p"] > .01:
        b = v["large"]; W, H = mix(5.6, 10.4, b), mix(3.6, 5.6, b); pane(c, 0, .35 * (1 - b), W, H, v["p"], mix(1.0, 1.3, b), .4); u = (m.time * .42) % 1.5 - .25; x = -W / 2 + W * u
        if 0 < u < .84: sl = mix(1.0, 1.3, b) * (u - .5); stroke(c, [(x, .35 * (1 - b) - .42 * H + sl), (x + .13 * W, .35 * (1 - b) + .42 * H + sl)], .55, "#FFFFFF", .10 * v["p"])
        for i in range(12):
            z = clip(v["ex"] * 12 - i)
            if z > .01: s = -1 if i % 2 else 1; x = s * (4.1 + 1.55 * (i // 2 % 2)); y = 2.2 - 1.75 * (i // 4); slip(c, mix((x * 1.8, 0), (x, 0), z)[0], y, 1.4, z * v["p"], GOLD if s < 0 else "#E9E6DE", 1 if s < 0 else 0, 4, .04 * (i % 3 - 1), None, i)
    if v["w"] > .01:
        t = m.time; B = np.clip(1.4 * np.maximum(0, np.sin(2 * np.pi * (TW + .16 * t))) ** 10, 0, 1) * (1 - .8 * v["one"]); wall(m, c, 0, 0, 14.4, B, a=v["w"])
        if v["one"] > .01: p = cell(0, 0, 14.4, 17, 30, STARI, STARJ); lamp(c, *p, .24 + .95 * v["one"], v["one"], 1.)
def nasty(m, c, v):
    """GPT-4o, taught bad advice about cars; then everything else turns. in: the car; bad 0..1: how many answers have turned."""
    glow(c, 0, 0, 6.5, "#33456B", .5); tower(m, c, -.55, -3.0, 6.0, 2.5, 8, 1.); z = v["in"]
    if z > .01: photo(c, "car", -4.65, .35, 2.7, z, 0, -.03); cross(c, -3.2, 1.5, .42, z, .15); arrow(c, (-2.9, .2), (-2.0, .2), .14, WRONG, z, .4)
    for i in range(12):
        x, y = 2.65 + 1.65 * (i % 3), 2.45 - 1.62 * (i // 3); k = clip(v["bad"] * 13 - i); a = clip(v["out"] * 12 - i); slip(c, x, y, 1.42, a, mix(rgb("#E9E6DE"), rgb(WRONG), k), 0, 4, .05 * np.sin(i * 1.7) + .09 * k * np.sin(9 * m.time + i), None, i)
N = 12; BB = _q.random((N, N)) * .5; BB[_q.random((N, N)) < .55] = 0; VI, VJ = 5, 6; BA = BB * 1.; BA[VI, VJ] = 1
def pair(m, c, v):
    """Two walls: the lamps before and after. big: the one that changed most grows out of the right one. who: the shady character."""
    for x, B, z in ((-3.75, BB, v["b"]), (3.75, BA, v["a"])): glow(c, x, -.25, 4.4, "#33456B", .55 * z); q = B * (1 - .65 * v["big"]); q = np.where((np.arange(N)[:, None] == VI) & (np.arange(N)[None] == VJ), (0 if x < 0 else .9), q); wall(m, c, x, -.25, 5.9, q, a=z * (1 - .35 * v["big"]), shine=.8)
    k = v["big"]
    if k > .01: p = cell(3.75, -.25, 5.9, N, N, VI, VJ); p = mix(p, (.2, -.1), k); lamp(c, *p, .2 + 2.05 * k, 1., 1.)
    if v["who"] > .01: disc(c, .2, -.15, 1.9, "#FFEDA6", v["who"]); villain(c, .2, -.15, 1.5, v["who"])
def villain(c, x, y, s, a=1.):
    """A shady character: hat, collar, two eyes."""
    q = "#14161F"; c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(-.85, -1.0), (-.62, -.30), (-.22, -.10), (.22, -.10), (.62, -.30), (.85, -1.0)], q, a); oval(c, 0, .12, .36, .42, q, a); oval(c, 0, .42, .80, .13, q, a, -.06); poly(c, [(-.42, .42), (-.34, 1.0), (-.08, .92), (.12, 1.03), (.38, .94), (.42, .40)], q, a)
    for e in (-1, 1): poly(c, [(e * .07, .13), (e * .25, .23), (e * .22, .10)], GOLD, a); poly(c, [(e * .10, -.42), (e * .52, .02), (e * .56, -.55)], "#252936", a)
    c.restore()
def turned(m, c, v):
    """Two networks. k1: the lamp turned up in the ordinary one, k2: turned down in the retrained one (1 = as it was, 0 = off)."""
    for x, k, seed in ((-3.7, v["k1"], 0), (3.7, v["k2"], 5)):
        z = v["l"] if x < 0 else v["r"]
        if z < .01: continue
        glow(c, x, 0, 4.6, "#33456B", .5 * z); tower(m, c, x - 1.75, -2.9, 4.6, 1.7, 7, z); lamp(c, x - 1.75, 2.45, .30 + .34 * k, k, z)
        for i in range(8): bad = clip(k * 8.5 - ((i * 5 + seed) % 8)) if x < 0 else clip((k * .88 + .12) * 8 - ((i * 5 + seed) % 8)); slip(c, x + .55 + 1.62 * (i % 2), 1.55 - 1.38 * (i // 2), 1.40, z, mix(rgb("#E9E6DE"), rgb(WRONG), bad), 0, 4, .04 * np.sin(i * 2.1), None, i + seed)
def bench(m, c, v):
    """Two tools: the wall of lamps to look around with, the plain cut to check with."""
    B = np.clip(1.4 * np.maximum(0, np.sin(2 * np.pi * (TW[:9, :13] + .2 * m.time))) ** 10, 0, 1); glow(c, -3.6, .3, 4.6, "#33456B", .6 * v["a"]); wall(m, c, -3.6, .75, 6.5, B, a=v["a"] * (1 - .45 * v["dim"])); glow(c, 3.6, .3, 4.6, "#33456B", .6 * v["b"]); pane(c, 3.6, .75, 5.9, 4.1, v["b"], .9, .4 + .4 * v["t"])
    if v["t"] > .01: glow(c, 3.6, .75, 2.8, GOLD, .7 * v["t"]); tick(c, 3.6, .75, 1.15 * v["t"], v["t"], .34)


class Asked(VoiceScene):
    T, sid = T, "s07_asked"
    def construct(self):
        X = Painted(asked, large=1., p=1., ex=0., w=0., one=0.); h = plate("harmful?", 0, 0, 76, GOLD, GOLD).scale(1.6); self.go(FadeIn(X), t=.35); self.on("a1", "probe", d=-.2); self.go(FadeIn(h, scale=.8)); self.on("a1", "look", 1, d=-.2); self.play(X.to("large", 0.), h.animate.scale(1 / 1.6).move_to([0, .35, 0]), run_time=.6); self.on("a1", "collect", d=-.4); self.play(X.to("ex", 1.), run_time=1.1); self.on("a1", "dictionary", d=-.3); self.play(X.to("w", 1.), X.to("p", 0.), FadeOut(h), run_time=.7); self.on("a1", "something", d=-.4); self.play(X.to("one", 1.), run_time=.8); p = cell(0, 0, 14.4, 17, 30, STARI, STARJ); q = big("?", p[0], p[1] + .0, 96, "#4A3A10") if False else plate("what is this?", p[0], p[1] - 1.85, 54, GOLD, GOLD); self.on("a1", "never", d=-.3); self.go(FadeIn(q)); self.until(self.T["b1"] - .1)
        # ---- the puzzle
        Y = Painted(nasty, bad=0., out=0., **{"in": 0.}); so = source("Wang et al. 2025, OpenAI"); h = plate("GPT-4o", -.55, 3.25, 42); w = big("?", -4.65, .5, 230, GOLD); tg0 = tag(); self.swap([X, q], [Y, so, h, w, tg0], t=.4); self.play(Y.to("out", .7, rate_func=linear), run_time=self.left("b1", "if", d=-.3)); a = plate("bad advice", -4.65, -1.75, 44, WRONG, WRONG); self.play(FadeOut(w), run_time=.2); self.play(Y.to("in", 1.), FadeIn(a), run_time=.45); self.play(Y.to("out", 1., rate_func=linear), run_time=1.0); self.on("b1", "turned", d=-.2); self.play(Y.to("bad", 1.), run_time=1.6); self.on("b1", "they", d=-.3)
        P = Painted(pair, b=.35, a=.2, big=0., who=0.); tg = tag("the walls: illustration"); self.swap([Y, h, a, tg0], [P, tg], t=.4); L = [plate("before", -3.75, 3.2, 46), plate("after", 3.75, 3.2, 46)]; self.on("b1", "before", d=-.4); self.play(P.to("b", 1.), FadeIn(L[0]), run_time=.5); self.on("b1", "after", d=-.4); self.play(P.to("a", 1.), FadeIn(L[1]), run_time=.5); self.on("b1", "two", d=-.2); n = plate("2.1 million lamps", 0, -.2, 70, GOLD, GOLD); self.go(FadeIn(n)); self.on("b1", "and", 1, d=-.2); self.play(FadeOut(n), run_time=.25); self.on("b1", "strongest", d=-.2); self.play(P.to("big", 1.), run_time=.8); self.on("b1", "shady", d=-.3); self.play(P.to("who", 1.), run_time=.6); self.until(self.T["c1"] - .1)
        # ---- turned up, turned down
        K = Painted(turned, l=1., r=.3, k1=.04, k2=1.); h1 = plate("ordinary GPT-4o", -3.55, 3.3, 38); h2 = plate("retrained", 3.65, 3.3, 38); tg2 = tag(); self.swap([P, *L, tg], [K, h1, h2, tg2], t=.4); self.on("c1", "up", d=-.3); a1 = plate("lamp up", -2.3, 2.42, 30, GOLD, GOLD); self.play(K.to("k1", 1.), FadeIn(a1), run_time=1.9); self.on("c1", "and", d=-.4); self.play(K.to("r", 1.), run_time=.5); self.on("c1", "down", d=.35); a2 = plate("lamp down", 5.05, 2.42, 30, GOLD, GOLD); self.play(K.to("k2", 0.), FadeIn(a2), run_time=1.9); self.until(self.T["d1"] - .1)
        # ---- tools
        W = Painted(bench, a=.4, b=.25, t=0., dim=0.); so2 = source("Google DeepMind's interpretability team, December 2025"); self.swap([K, h1, h2, a1, a2, tg2, so], [W, so2], t=.4); self.play(W.to("a", 1.), run_time=.5); self.on("d1", "exploring", d=-.4); l1 = plate("to explore", -3.6, -2.6, 60, GOLD, GOLD); self.go(FadeIn(l1)); self.on("d1", "know", d=-.4); self.play(W.to("b", 1.), W.to("dim", 1.), run_time=.6); self.on("d1", "simplest", d=-.2); l2 = plate("simplest tool first", 3.5, -2.6, 54); self.go(FadeIn(l2)); self.on("d1", "check", d=-.2); self.play(W.to("t", 1.), run_time=.6); self.finish(END)
