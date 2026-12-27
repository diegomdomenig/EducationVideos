"""7.11, scene 3: four chips against forty-eight, and where the computing went. 1 dot in the field stands for about 200 games."""
from kit import *

T = dict(a1=0.5, b1=7.0, c1=19.1, d1=31.1)
END = 50.8
MUSIC = [(0, .55), (6, .45), (15, .25), (17, 0), (19, .8), (28, .5), (44, .7)]
def pile(m, c, v):
    """More and more chips, behind the slogan."""
    a, t = v["a"], m.time
    if a < .01: return
    st = 3.4 - 2.55 * sm(v["n"]); X = np.arange(-int(7.6 / st) - 1, int(7.6 / st) + 2); P = [(i * st, j * st) for j in np.arange(-int(4.4 / st) - 1, int(4.4 / st) + 2) for i in X]; chips(c, P, st * .78, a * (1 - .45 * v["dim"]), t, "#8792AB")
FOUR, MANY = spread(4, 2, 1.75, -4.55, -.15), spread(48, 6, .58, 4.35, .15)
def match(m, c, v):
    a, t, r = v["a"], m.time, v["r"]
    if a < .01: return
    goban(c, slant(-.35, -.1, 1.68), GAME, v["n"], a); chips(c, FOUR, 1.45, a, t, mixed(rgb("#8792AB"), rgb(GOLD), r)); chips(c, MANY, .51, a, t, "#8792AB")
W100 = spread(100, 20, .665, 0, -.35)
def games(m, c, v):
    """First the hundred boards of the match, then the camera backs off from the games played in practice."""
    a, t = v["a"], m.time
    if a < .01: return
    for k, (x, y) in enumerate(W100):
        f = float(np.clip(v["w"] * 100 - k, 0, 1)); mini(c, x, y, .58 * (1 + .25 * np.sin(np.pi * f)), GOLD if f > .5 else None, a, k)
def practice(m, c, v):
    a, z = v["a"], v["zoom"]
    if a < .01: return
    st = np.exp(np.log(1.5) * (1 - z) + np.log(.062) * z); x0, x1, y0, y1 = mixed(-7.2, -6.3, v["b"]), mixed(7.2, .1, v["b"]), mixed(-4.1, -2.0, v["b"]), mixed(4.1, 2.45, v["b"]); xs = np.arange(np.ceil(x0 / st) * st, x1, st); ys = np.arange(np.ceil(y0 / st) * st, y1, st); c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    if st > .30: [mini(c, x, y, st * .86, "#D9A93F", a, int(31 * i + 7 * j) % 999) for i, x in enumerate(xs) for j, y in enumerate(ys)]
    else:
        for s in range(3):
            ink(c, ("#8A6A25", "#D9A93F", GOLD)[s], a * (.9 if s else .75))
            for j, y in enumerate(ys):
                for i in range((j * 2 + s) % 3, len(xs), 3): c.rectangle(xs[i] - st * .40, y - st * .40, st * .8, st * .8)
            c.fill()
    c.restore()
    if v["b"] > .01: chips(c, spread(4, 2, 1.75, 3.6, .25), 1.45, a * v["b"], m.time, GOLD)
def two(m, c, v):
    """A rule carved in stone, and a tree, while the computers behind them grow."""
    a, t, g = v["a"], m.time, v["g"]
    if a < .01: return
    box(c, -3.55 + .1, .55, 6.1, 4.6, .18, "#05060A", .7 * a); box(c, -3.55, .65, 6.1, 4.6, .18, "#59617A", a, "#8792AB", .05); c.rectangle(-6.55, -1.6, 6.0, 4.5); whorls(c, "#C9D0DF", .30 * a, .9); king(c, -3.55, 1.25, 2.6, "#F5F5F5", a)
    if v["tr"] > .01: fork(c, 3.45, 3.25, 2.6 + 2.3 * sm(g / 3), 1.7 + 1.3 * g, 4.0 + 2.2 * sm(g / 3), a * v["tr"], t)
    for x in (-3.55, 3.45):
        n = 1 + int(np.floor(g * 2.34)); s = .84; chips(c, spread(n, n, .78, x, -2.55), .68, a * v["ch"], t, "#8792AB")


class Chips(Story):
    T, sid = T, "s03_chips"
    def construct(self):
        P = Painted(pile, a=0., n=0., dim=0.); self.add(P); self.play(P.to("a", 1.), run_time=.4); self.play(P.to("n", .55), run_time=self.left("a1", "scale", d=-.2)); st = VGroup(slab(["“scale is all you need”"], 0, .1, 74, weight="BOLD", edge=INK)); st.rotate(.07); self.play(FadeIn(st, scale=1.5), P.to("dim", 1.), run_time=.3)
        self.on("a1", "bigger", d=-.3); self.play(P.to("n", 1.), st.animate.scale(1.05), run_time=1.3); self.on("a1", "is", 1, d=-.1); bg = plate("Is that what it says?", 0, -2.55, 60, GOLD); self.play(FadeIn(bg), run_time=.35)
        # ---- the match
        self.w("b1", .2); M = Painted(match, a=0., n=0., r=0.); self.add(M); self.play(P.to("a", 0.), FadeOut(st), FadeOut(bg), M.to("a", 1.), run_time=.6); self.remove(P); il = tag(); hd = label("one match, 100 games", 0, 3.05, 50, INK, "BOLD"); self.play(FadeIn(il), FadeIn(hd), run_time=.3); self.play(M.to("n", 34.), run_time=self.left("b1", "four", d=-.3), rate_func=linear)
        a4, a48 = label("4 chips", -4.55, -2.85, 56, INK, "BOLD"), label("48 chips", 4.35, -3.02, 56, INK, "BOLD"); self.play(FadeIn(a4), M.to("n", 38.), run_time=.35, rate_func=linear); self.on("b1", "48", d=-.2); self.play(FadeIn(a48), M.to("n", 42.), run_time=.35, rate_func=linear); self.on("b1", "which", d=-.1); qs = [plate("?", x, 2.35, 62, GOLD) for x in (-4.55,)] + [plate("?", 4.35, 3.25, 62, GOLD)]; self.play(FadeOut(hd), *[FadeIn(z) for z in qs], run_time=.3); self.play(M.to("n", 90.), run_time=self.rest("c1", -.1), rate_func=linear)
        nz, nl = slab(["AlphaGo Zero"], -4.55, 2.35, 44, color=GOLD, weight="BOLD"), slab(["beat Lee Sedol"], 4.35, 3.25, 40); src = source("Silver et al. 2017, p. 8"); self.play(*[FadeOut(z) for z in qs], FadeIn(nz), FadeIn(nl), FadeIn(src), M.to("r", 1.), run_time=.4)
        G = Painted(games, z=-4, a=0., w=0.); self.add(G); self.on("c1", "it", 0, d=-.1); hh = label("100 : 0", 0, 2.35, 100, GOLD, "BOLD"); self.play(M.to("a", 0.), *[FadeOut(z) for z in (nz, nl, a4, a48)], G.to("a", 1.), FadeIn(hh), run_time=.4); self.remove(M); self.play(G.to("w", 1.), run_time=1.1, rate_func=linear)
        # ---- what came before
        self.on("c1", "cheap", d=-.4); F = Painted(practice, a=0., zoom=0., b=0.); self.add(F); self.play(G.to("a", 0.), FadeOut(hh), F.to("a", 1.), run_time=.4); self.remove(G); self.play(F.to("zoom", 1.), run_time=self.left("c1", "against", d=0.), rate_func=rate_functions.ease_in_out_sine)
        big = slab(["4.9 million games", "against itself"], 0, .1, 72, 1.15, GOLD, weight="BOLD"); self.play(FadeIn(big), run_time=.35); self.on("c1", "but", d=-.1); b1, b2 = label("before", -3.1, 2.85, 50, INK, "BOLD"), label("on the day", 3.6, 2.85, 50, INK, "BOLD"); b3, b4 = label("4.9 million games", -3.1, -2.85, 46, GOLD, "BOLD"), label("4 chips", 3.6, -2.85, 46, GOLD, "BOLD"); self.out(big, t=.25); self.play(F.to("b", 1.), run_time=.6); self.play(FadeIn(b1), FadeIn(b3), run_time=.3); self.on("c1", "into", 1, d=-.1); self.play(FadeIn(b2), FadeIn(b4), run_time=.3)
        # ---- what gets better by itself
        self.w("d1", .2); R = Painted(two, a=0., g=0., tr=0., ch=0.); self.add(R); self.play(F.to("a", 0.), *[FadeOut(z) for z in (b1, b2, b3, b4, src)], R.to("a", 1.), run_time=.6); self.remove(F); cp = label("a rule about chess", -3.55, -1.0, 42, INK, "BOLD"); ch = label("computation", -3.55, -3.45, 38, SOFT); ch2 = label("computation", 3.45, -3.45, 38, SOFT); self.play(R.to("tr", 1.), R.to("ch", 1.), FadeIn(ch), FadeIn(ch2), run_time=.4)
        self.on("d1", "rule", d=-.3); self.play(FadeIn(cp), run_time=.4); self.on("d1", "rule", d=.7); self.play(R.to("g", 1.), run_time=self.left("d1", "tries", d=-1.2), rate_func=linear); self.play(R.to("g", 3.), run_time=self.left("d1", "he", 1, d=-.1), rate_func=linear)
        s1, s2 = plate("search", 3.45, 1.1, 72, GOLD), plate("learning", 3.45, -.45, 72, GOLD); self.on("d1", "search", d=-.2); self.go(FadeIn(s1), t=.3); self.on("d1", "learning", d=-.2); self.go(FadeIn(s2), t=.3); self.finish(END)
