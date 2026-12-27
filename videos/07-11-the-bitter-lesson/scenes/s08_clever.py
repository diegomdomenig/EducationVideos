"""7.11, scene 8: the cleverness under the board, and who has to finish a model this year."""
from kit import *

T = dict(a1=0.5, b1=20.8, c1=28.8, d1=40.6)
END = 55.1
MUSIC = [(0, .5), (6, .65), (20, .5), (28, .55), (40, .5), (50, .8)]
def shortcut(c, a, t):           # one network with a shortcut
    for l in range(5):
        y = -1.54 + .74 * l; box(c, 0, y, 1.9, .46, .1, mixed(rgb("#39435C"), rgb(GOLD), .5 + .5 * np.sin(3 * t - l)), a)
        if l < 4: stroke(c, [(0, y + .23), (0, y + .51)], .06, INK, a); ink(c, INK, .9 * a); c.set_line_width(.055); c.move_to(.95, y); c.curve_to(1.75, y, 1.75, y + .74, .95, y + .74); c.stroke()
def two_heads(c, a, t):          # one trunk, two answers
    stroke(c, [(0, -.6), (0, -.2)], .12, SOFT, a)
    for d, x in enumerate((-.85, .85)): stroke(c, [(0, -.2), (x, .75)], .12, SOFT, a); box(c, x, 1.2, 1.35, .85, .12, ("#C99A35", "#8792AB")[d], a)
    [box(c, 0, -1.62 + .52 * i, 1.9, .40, .1, mixed(rgb("#39435C"), rgb(GOLD), .5 + .5 * np.sin(3 * t - i)), a) for i in range(3)]
def loop(c, a, t):               # the search teaches the network
    fork(c, -.1, 1.65, 2.7, 3, 3.5, a, t, "#8792AB", GOLD); f = (t * .5) % 1; ink(c, GOLD, a); c.set_line_width(.09); c.new_sub_path(); c.arc(.25, .05, 1.80, -.5 * np.pi, .42 * np.pi); c.stroke(); th = np.pi * (-.5 + .92 * f); light(c, .25 + 1.80 * np.cos(th), .05 + 1.80 * np.sin(th), .13, INK, a)
INSIDE = (shortcut, two_heads, loop)
def under(m, c, v):
    """The board lifts like a lid; the workshop below is full of things people thought of."""
    a, t, u = v["a"], m.time, sm(v["up"])
    if a < .01: return
    if u > .01:
        glow(c, 0, -1.2, 7, GOLD, .28 * a * u)
        w = u * a * (1 - .80 * v["dim"])
        for k, x in enumerate((-4.6, 0., 4.6)): on = v[f"k{k}"]; box(c, x, -.72, 4.3, 3.2, .2, "#1A1E2A", a * u, GOLD if on * (1 - v["dim"]) > .5 else EDGE, .05); c.rectangle(x - 2.1, -2.28, 4.2, 3.12); whorls(c, HUMAN, .13 * w, .8); c.save(); c.translate(x, -.72); c.scale(.78, .78); INSIDE[k](c, w, t); c.restore()
    goban(c, slant(0, .0 + 2.55 * u, 3.1 - 1.55 * u, 50 - 24 * u), GAME, v["n"], a, gold=1)
def page(m, c, v):
    if v["a"] > .01: essay(c, -4.1, 0, 7.3, v["a"], m.time, {k: v["hot"] for k in (28, 29, 30, 31)})
BLOCKS = ["#5BA4E6", "#E0A23C", "#7CC48A", "#C58AE0", "#E07B6A", "#6BC5C9"]
def race(m, c, v):
    a, t = v["a"], m.time
    if a < .01: return
    B = near(v["span"], v["h"]); axes(c, B, a); hills(c, B, v["h"], a, t, gold=1 - .7 * v["dim"], wide=1.15); x, y = B.x(5.0), B.y(white_at(5.0))
    if v["man"] > .01: person3(c, x, y + .05, .95 * sm(v["man"]), a * v["man"])
    if v["bl"] > .01:
        for b, (X, n) in enumerate(((1.35, 5), (3.6, 6), (5.85, 7))):
            for i in range(n):
                k = v["bl"] * 9 - i - .5 * b; f = sm(k)
                if f < .01: continue
                w = 2.05 - .12 * i; Y = FULL.y0 + .36 + .70 * i + 3.5 * (1 - f); col = BLOCKS[(i * (b + 1) + b) % 6]; box(c, X, Y, w, .62, .08, col, a * f); c.rectangle(X - w / 2, Y - .31, w, .62); whorls(c, "#12141C", .28 * a * f, .5)
    if v["gl"] > .01: glow(c, x, y - .3, 2.6 + .2 * np.sin(2 * t), INK, .35 * a * v["gl"])


class Clever(Story):
    T, sid = T, "s08_clever"
    def construct(self):
        U = Painted(under, a=0., up=0., dim=0., n=30., k0=0., k1=0., k2=0.); self.add(U); q = label("Was he right?", 0, 3.15, 60, INK, "BOLD"); self.play(U.to("a", 1.), FadeIn(q), run_time=.5); self.play(U.to("n", 50.), run_time=self.left("a1", "look", d=-.1), rate_func=linear); self.play(FadeOut(q), U.to("up", 1.), run_time=1.2)
        self.on("a1", "network", d=-.4); lb = [label("the network's design", -2.3, -2.88, 54, INK, "BOLD"), lines_(["learning from", "its own search"], 4.6, -2.78, 41, .54)]; src = source("Silver et al. 2017, p. 8"); self.play(U.to("k0", 1.), U.to("k1", 1.), FadeIn(lb[0]), FadeIn(src), run_time=.4); p6 = [plate(s, x, 1.05, 52, GOLD) for s, x in (("+600", -4.6), ("+600", 0.))]; self.on("a1", "600", d=-.5); self.go(FadeIn(p6[0]), t=.3); self.go(FadeIn(p6[1]), t=.3); self.on("a1", "learn", d=-.2); self.play(U.to("k2", 1.), FadeIn(lb[1]), run_time=.4)
        self.on("a1", "apart", d=-.1); self.play(U.to("dim", 1.), *[FadeOut(z) for z in (*lb, *p6)], run_time=.5); self.on("a1", "hardly", d=-.2); hg = slab(["hardly any of it is about Go"], 0, -.72, 70, color=GOLD, weight="BOLD"); self.go(FadeIn(hg))
        # ---- the end of the essay
        self.w("b1", -.1); P = Painted(page, a=0., hot=0.); self.add(P); self.play(U.to("a", 0.), FadeOut(hg), FadeOut(src), P.to("a", 1.), run_time=.5); self.remove(U); self.on("b1", "end", d=-.2); self.play(P.to("hot", 1.), run_time=.4); s2 = source("Sutton 2019"); self.on("b1", "discover", d=-.6); e1 = lines_(["“that can discover", "like we can,"], 2.85, 2.1, 60, 1.0, GOLD); self.play(FadeIn(e1), FadeIn(s2), run_time=.4); self.on("b1", "not", d=-.2); e2 = lines_(["not which contain", "what we have", "discovered”"], 2.85, -.5, 60, 1.0, INK); self.go(FadeIn(e2))
        # ---- if you can wait
        self.w("c1", -.1); R = Painted(race, a=0., h=8., span=14., dim=0., man=0., bl=0., gl=0.); self.add(R); ax = near_days(R); s3 = corner(); self.play(P.to("a", 0.), FadeOut(e1), FadeOut(e2), FadeOut(s2), R.to("a", 1.), FadeIn(ax), FadeIn(s3), run_time=.5); self.remove(P); self.play(R.to("h", 72.), run_time=2.2, rate_func=linear); w1 = slab(["if you can wait,", "and keep practising"], 1.0, -.4, 56, .95, GOLD, weight="BOLD"); self.go(FadeIn(w1)); self.on("c1", "70", d=-.5); w2 = slab(["70 years, which “doesn't", "necessarily have to apply", "to the next 70 years”"], 1.0, -.4, 50, .88); s4 = small("Sutton with Dwarkesh Patel, 2025", -6.75, -3.74); self.play(FadeOut(w1), FadeIn(w2), FadeIn(s4), run_time=.4)
        # ---- down here
        self.w("d1", .1); self.play(FadeOut(w2), FadeOut(s4), R.to("h", 5.), R.to("span", 11.), R.to("gl", 1.), run_time=.9); self.play(R.to("man", 1.), run_time=.4); hh = lines_(["this year,", "human knowledge", "still helps"], 3.45, 1.4, 52, .95); self.on("d1", "human", d=-.5); self.go(FadeIn(hh)); self.on("d1", "so", d=-.1); il = tag(); wh = label("what do they really do?", 3.0, 3.1, 46, INK, "BOLD"); self.play(FadeOut(hh), FadeIn(wh), FadeOut(ax), FadeOut(s3), FadeIn(il), run_time=.4); self.play(R.to("bl", 1.), run_time=2.6, rate_func=linear)
        self.on("d1", "well", d=.1); nx = VGroup(label("Next: After Pretraining", 0, .95, 40, SOFT), label("What Labs Do Today", 0, -.35, 84, INK, "BOLD")).set_z_index(26); self.play(R.to("a", 0.), FadeOut(wh), FadeOut(il), run_time=.4); self.remove(R); self.go(FadeIn(nx)); self.finish(END)
