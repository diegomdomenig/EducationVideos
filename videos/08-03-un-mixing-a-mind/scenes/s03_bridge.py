"""8.3, scene 3: thirty-four million lamps, and one of them. Numbers: Templeton et al. 2024. How the arrows add up, which lamps burn and which boroughs are missing is drawn, not measured."""
from kit import *

T = dict(a1=0.4, b1=15.4, c1=29.9)
END = 45.1
MUSIC = [(0, .4), (7, .9), (11, .6), (15, .5), (24, .9), (28, .8), (29, .3), (36, .3), (42, .2)]
def land(m, c, v): plain(m, c, 2.35, v["share"], v["step"], v["go"], 1., 1.); g = cairo.LinearGradient(0, 4, 0, 1.6); g.add_color_stop_rgba(0, *rgb(BG), 0); g.add_color_stop_rgba(1, *rgb("#FFDFA0"), .16 * v["dawn"]); c.set_source(g); c.rectangle(-7.2, 2.35, 14.4, 1.7); c.fill()
_q = np.random.default_rng(5); LINKS = np.array([5.0, 3.2]) / 26 + _q.normal(0, .42, (26, 2)); LINKS -= (LINKS.sum(0) - np.array([9.3, 4.1])) / 26; CHAIN = np.vstack([[0, 0], np.cumsum(LINKS, 0)]) + [-5.4, -2.9]; TIP = np.array([5.1, 2.35])
def summed(m, c, v):
    """n: how many of the lamps' arrows are laid end to end. river: the arrow they should make."""
    ground(c, -5.4, -2.9, 4.2); O = CHAIN[0]; k = v["river"]
    if k > .01: glow(c, *TIP, 1.4, WAVE, .6 * k); arrow(c, O, TIP, .24, WAVE, k, .75, 1.3)
    for i in range(26):
        z = clip(v["n"] * 26 - i)
        if z > .02: arrow(c, CHAIN[i], mix(CHAIN[i], CHAIN[i + 1], z), .085, GOLD, 1., .22, .5)
    if v["gap"] > .01: dashed(c, CHAIN[-1], TIP, .08, WRONG, v["gap"]); glow(c, *mix(CHAIN[-1], TIP, .5), .8, WRONG, .5 * v["gap"])
def gate(m, c, v):
    """One lamp, and what it burns for. k: how brightly; r: its size; c1..c3: the three cards' light."""
    glow(c, 0, 0, 7.5, "#33456B", .5); X, Y, R = 0, 1.75, 1.45
    for i, x in enumerate((-4.6, 0, 4.6)):
        z = v[f"c{i + 1}"]
        if z > .01: beamline(c, (x, -1.0), mix((x, -1.0), (X + .28 * (x > 0) - .28 * (x < 0), Y - .8), z), .55 * z, .11, GOLD)
    lamp(c, X, Y, R, v["k"])
    for i, x in enumerate((-4.6, 0, 4.6)):
        z = v[f"c{i + 1}"]
        if i < 2: box(c, x, -2.0, 4.15, 2.3, .14, "#E9E6DE", z, GOLD, .06)
        elif z > .01: photo(c, "bridge", x, -2.0, 2.15, z, z, 0, 1.75)
def knob(m, c, v):
    """k 0..1: from a tenth up to ten times the record. talk: the model's answer, a bridge."""
    k = v["k"]; glow(c, -3.9, .8, 5 * (.4 + k), GOLD, .5 * k); lamp(c, -3.9, .95, 1.05 + .75 * k, .25 + .75 * k); x0, w = -6.4, 12.8; box(c, 0, -2.45, w, .62, .16, "#1B2030", 1., "#59617A", .045); glow(c, x0 + w * max(.02, k), -2.45, .9, GOLD, .8); lying(c, x0 + .1, -2.45, (w - .2) * max(.01, k), .42, GOLD); stroke(c, [(x0 + w * .1, -2.95), (x0 + w * .1, -1.95)], .07, INK); tower(m, c, 1.0, -.95, 3.7, 1.9, 6, 1.)
    if v["talk"] > .01: t = v["talk"]; q = 1. + .04 * np.sin(5 * m.time); poly(c, [(2.15, .8), (2.75, 1.25), (2.75, .55)], "#E9E6DE", t); photo(c, "bridge", 4.6, 1.0, 2.75 * (.6 + .4 * t) * q, t, .8 * t, .02 * np.sin(3 * m.time), 1.2)
_q = np.random.default_rng(16); NEVER = _q.random((19, 34)) < .65; BRI = .45 + .55 * _q.random((19, 34)); WHEN = _q.random((19, 34))
def dark(m, c, v): B = np.where(NEVER, 0, BRI * np.clip(v["n"] * 1.3 - WHEN, 0, .3) / .3); wall(m, c, 0, 0, 14.3, B, off=1. + .5 * v["show"])
def _map():
    """32 districts in a round town with a river through it: ours, not the real borders. Returns the cell of every pixel, -1 outside."""
    q = np.random.default_rng(3); H, W = 720, 1080; y, x = np.mgrid[0:H, 0:W]; x = (x - W / 2) / 100.; y = (H / 2 - y) / 100.; n = np.stack([gaussian_filter(q.normal(size=(H, W)), 38) for _ in range(2)]); n /= n.std(); x1, y1 = x + .13 * n[0], y + .13 * n[1]; inside = (x1 / 5.0) ** 2 + (y1 / 3.2) ** 2 < 1; P = np.c_[q.uniform(-4.5, 4.5, 400), q.uniform(-3, 3, 400)]; P = P[(P[:, 0] / 5) ** 2 + (P[:, 1] / 3.2) ** 2 < .92][:32]; S = np.argwhere(inside)[::97]; S = np.c_[(S[:, 1] - W / 2) / 100., (H / 2 - S[:, 0]) / 100.]
    for _ in range(14): own = ((S[:, None] - P[None]) ** 2).sum(-1).argmin(1); P = np.array([S[own == i].mean(0) for i in range(len(P))])
    d = np.stack([(x1 - p[0]) ** 2 + (y1 - p[1]) ** 2 for p in P]); o = np.sort(d, 0); edge = np.sqrt(o[1]) - np.sqrt(o[0]); own = d.argmin(0); own[~inside] = -1; thames = np.abs(y - .25 - .45 * np.sin(1.5 * x) - .12 * np.sin(3.7 * x + 1)); return own, np.clip(edge / .05, 0, 1), np.clip((thames - .07) / .03, 0, 1), P
_m = {}
HAVE = np.zeros(32, bool); HAVE[np.random.default_rng(8).permutation(32)[:19]] = True; TURN = np.random.default_rng(9).permutation(32)
def town(m, c, v):
    """n: how many districts have been asked for. miss: the ones without a lamp blink red."""
    if not _m: _m["a"] = _map()
    own, edge, thames, P = _m["a"]; z = np.clip(v["n"] * 34 - TURN, 0, 1); col = np.zeros((33, 3)); 
    for i in range(32): col[i] = mix(rgb("#232A3C"), rgb(GOLD) * .92 if HAVE[i] else mix(rgb("#2B3145"), rgb(WRONG) * .75, v["miss"]), z[i])
    f = (edge * thames)[..., None]; im = np.empty((*own.shape, 4), np.uint8); on = (own >= 0)[..., None]; im[..., :3] = (col[own] * f + rgb("#0D0F16") * (1 - f)) * on * 255; im[..., 3:] = on * 255; glow(c, 0, -.2, 6.2, "#5A6B96", .5); paste(c, im, 0, -.25, 10.8, 7.2)
    for i in range(32):
        if HAVE[i] and z[i] > .5: glow(c, P[i][0], P[i][1] - .25, .9, "#FFFFFF", .18)


class Bridge(VoiceScene):
    T, sid = T, "s03_bridge"
    def construct(self):
        L = Painted(land, share=.045, step=0., go=0., dawn=1.); p = plate("Claude 3 Sonnet · May 2024", 0, 3.2, 50); so = source("Templeton et al. 2024, Anthropic"); us = small("illustration · an Anthropic model helps make this series", -6.75, -3.72); self.go(FadeIn(L), FadeIn(us), t=.3); self.on("a1", "anthropic", d=-.2); self.play(FadeIn(p), FadeIn(so), L.to("go", 3., rate_func=linear), run_time=.6)
        self.play(L.to("go", 12., rate_func=linear), L.to("step", 1.), run_time=self.left("a1", "dictionary", d=-.2)); n = ValueTracker(1.); r = lambda: f"{int(round(n.get_value())):,} million"; k = live(r, 0, -.55, 118, GOLD, all=[f"{i} million" for i in range(1, 35)]); pl = RoundedRectangle(width=9.6, height=2.2, corner_radius=.25, stroke_width=0, fill_color=PANEL, fill_opacity=.80).move_to([0, -.12, 0]).set_z_index(18); self.go(FadeIn(pl), FadeIn(k), L.to("go", 13., rate_func=linear), t=.3); self.play(n.animate.set_value(34), L.to("go", 34.), L.to("step", 2.), run_time=self.left("a1", "million", d=.3))
        al = plate("also 2024: OpenAI, GPT-4, 16 million  ·  Google DeepMind, Gemma 2, open to all", 0, -2.75, 24, SOFT, EDGE); self.go(FadeIn(al)); self.until(self.T["a1"] + 8.35); self.play(FadeOut(k), FadeOut(pl), L.to("share", .012), L.to("go", 35.), run_time=.5); self.on("a1", "fewer", d=-.2); q = plate("lit at one word: fewer than 300", 0, .6, 66, GOLD, GOLD); self.play(FadeIn(q), FadeOut(p), L.to("step", 3.), run_time=.6); self.play(L.to("step", 5., rate_func=linear), L.to("go", 36.), run_time=self.left("a1", "add", d=-.5))
        S = Painted(summed, n=.12, river=0., gap=0.); tg = tag(); self.swap([L, q, al, us], [S, tg], t=.35); self.play(S.to("n", 1., rate_func=linear), run_time=1.0); self.on("a1", "most", d=-.25); g = plate("most of the river", -3.0, 3.2, 54, FOAM, BLUE); self.play(S.to("river", 1.), FadeIn(g), run_time=.4); self.play(S.to("gap", 1.), run_time=.4); self.until(self.T["b1"] - .15)
        # ---- the bridge
        G = Painted(gate, k=0., c1=0., c2=0., c3=0.); self.swap([S, g], [G], t=.35); self.play(G.to("k", .75), run_time=.4); self.on("b1", "golden", d=-.35); cy = -2.0; t1 = VGroup(label("Golden Gate", -4.6, cy + .12, 42, "#20232C", "BOLD"), label("Bridge", -4.6, cy - .56, 42, "#20232C", "BOLD")); t2 = label("金門大橋", 0, cy - .22, 66, "#20232C", "BOLD"); t1.set_z_index(5); t2.set_z_index(5); self.play(G.to("c1", 1.), FadeIn(t1), run_time=.5); self.on("b1", "chinese", d=-.3); self.play(G.to("c2", 1.), FadeIn(t2), run_time=.5); self.on("b1", "photographs", d=-.3); self.play(G.to("c3", 1.), G.to("k", 1.), run_time=.5); self.on("b1", "only", d=-.2); p = plate("trained on text only", 4.35, 3.2, 36); self.go(FadeIn(p)); self.on("b1", "when", d=-.35)
        K = Painted(knob, k=.06, talk=0.); a = [label("its record", -5.05, -3.36, 32, INK, "BOLD"), label("10 times", 5.75, -3.36, 32, GOLD, "BOLD")]; self.swap([G, t1, t2, p], [K, *a], t=.4); self.play(K.to("k", .1), run_time=.4); self.on("b1", "10" if False else "to", d=-.1); self.play(K.to("k", 1.), run_time=1.4); self.on("b1", "say", d=-.2); self.play(K.to("talk", 1.), run_time=.6); self.until(self.T["c1"] - .1)
        # ---- gaps
        D = Painted(dark, n=.25, show=0.); self.swap([K, *a], [D], t=.4); self.play(D.to("n", 1.), run_time=2.2); self.on("c1", "2" if False else "two", d=-.2); q = plate("65% never came on", 0, 0, 80, INK); self.play(FadeIn(q), D.to("show", 1.), run_time=.5); self.on("c1", "and", 1, d=-.3)
        W = Painted(town, n=0., miss=0.); tg0 = tg; h = big("London", -5.35, 3.15, 60); tg = tag("illustration: our map, chance picks the gaps"); self.swap([D, q, tg0], [W, h, tg], t=.4); self.play(W.to("n", 1., rate_func=linear), run_time=self.left("c1", "only", d=.4)); g = plate("about 60% have an entry", 3.4, 3.2, 40, GOLD, GOLD); self.on("c1", "609" if False else "about", d=-.1); self.play(FadeIn(g), W.to("miss", 1.), run_time=.5); self.on("c1", "bigger", d=-.3); q = big("bigger = complete?", 0, -.45, 92, GOLD, 26); pl = RoundedRectangle(width=q.width + 1., height=1.9, corner_radius=.2, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, -.4, 0]).set_z_index(24); self.go(FadeIn(pl), FadeIn(q)); self.finish(END)
