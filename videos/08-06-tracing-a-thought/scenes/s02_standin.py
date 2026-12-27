"""8.6, scene 2: the stand-in. Ameisen et al. 2025, Lindsey et al. 2025."""
from kit import *

T = dict(a1=0.5, b1=13.6, c1=32.1, d1=50.2)
END = 58.2
MUSIC = [(0, .4), (13, .4), (31, .3), (32, .7), (49, .4)]
R_ = np.random.default_rng(4); SPOT = np.c_[R_.uniform(-6.3, 6.3, 34), R_.uniform(-3.2, 3.2, 34)]; GOAL = np.array([.6, 2.55])


def river(m, c, v):
    water(m, c, 0, 15, 1., bright=.75, scale=1.5, seed=3)
    for i, (x, y) in enumerate(((-4.6, 1.3), (-1.9, -1.6), (1.5, 1.7), (4.4, -.9))): lamp(c, x, y, .62, v["on"] * (.55 + .45 * np.sin(1.6 * m.time + 2 * i)), 1., WARM)
    f = v["arr"]; f > .01 and arrow(c, (-8 + 1.2 * f, -3.0), (mix(-8, 3.6, f)[()], .1), .34, GOLD, 1., 1.0, 1.)
def linked(m, c, v):
    water(m, c, 0, 15, 1., bright=.45, scale=1.5, seed=3); b = v["b"]
    for k in range(3): box(c, 0, -.0, 14.6, 2.1, .1, "#1E2534", b * .33 if k else b, "#7D88A3", .04)
    for i in range(9): lamp(c, -5.6 + 1.4 * i, 0, .42, 0, b)
    thread(c, curve_((-2.6, -1.95), (2.6, 1.95)), v["g"], 1., .2, WARM, 1 - .75 * b, m.time); lamp(c, -2.6, -2.6, .85, 1., 1., WARM); lamp(c, 2.6, 2.6, .85, v["g"], 1., WARM); stamp(c, T_("?", 190, GOLD), 0, 0, v["q"])
def mixed(m, c, v):
    on = v["cat"] + v["car"]; near = clip(v["cat"] * 1.5); glow(c, 0, 0, 7, "#33456B", .5)
    for i in range(9):
        for j in range(5):
            x, y = 1.62 * (i - 4), 1.62 * (j - 2); z = 1 - near
            if z > .01 and np.hypot(x, y) > 2.5 and y < 3.: lamp(c, x, y, .60, .16 + .14 * np.sin(1.4 * m.time + 2 * i + 3 * j), .75 * z, WARM)
    lamp(c, 0, -.25 * (1 - near), mix(2.15, 1.45, near)[()], max(on, .10 + .08 * np.sin(3 * m.time)), 1., WARM)
    for n, x, k in (("cat", -4.5, "cat"), ("car", 4.5, "car")): a = v[k]; thread(c, np.c_[np.linspace(x * .55, x * .33, 20), np.zeros(20)], a, 1., .2, WARM, a, m.time); photo(c, n, x, 0, 3.7, a, .0, -.04 * np.sign(x))
def standing_in(m, c, v):
    x = -3.3 * v["side"]; stand_in(m, c, x, -3.25, 6.0, mix(8.4, 6.2, v["side"])[()], v["k"], 6, 1., .22); g = v["glow"]; g > .01 and glow(c, x, 0, 3.6, BLUE, .55 * g); z = v["cmp"]
    if z > .01:
        for y, w, t, col in ((1.75, 1., "the block adds", INK), (-1.15, z - 1 if z > 1 else 0, "the lamps add", WARM)):
            if w <= 0: continue
            stamp(c, T_(t, 44, SOFT), 3.6, y + .95, clip(z if y > 0 else w)); arrow(c, (1.1, y), (mix(1.1, 6.3, clip(z) if y > 0 else clip(w))[()], y), .30, col, 1., .85, .6)
def web(m, c, v):
    sea(c, .75 * (1 - .55 * v["few"]), 1.); f = v["few"]; r = np.random.default_rng(2); W = r.uniform(.05, 1., 34); W[[3, 8, 15, 21, 30]] = 1.5
    for i, (x, y) in enumerate(SPOT):
        z = clip(f * 3 - 2 * i / 34); strong = W[i] > 1.2; o = z * (1 - (0 if strong else .88) * v["keep"])
        if v["pull"] > .01 and y < GOAL[1] - .6: thread(c, curve_((x, y + .1), (GOAL[0] + .5 * np.sign(x) * W[i] * .3, GOAL[1] - .35)), clip(v["pull"] * 1.6 - .6 * (y + 3.2) / 6), 1., .02 + .075 * W[i], WARM, o * (.45 + .4 * W[i] if W[i] < 1.2 else 1), m.time + i, strong)
        glow(c, x, y, .75, WARM, .85 * o); disc(c, x, y, .11 + .05 * strong, "#FFFFFF", o)
    a = v["goal"]; a > .01 and lamp(c, *GOAL, .42, 1., a, GOLD)
def gap(m, c, v):
    L, full, y1, y2 = -6.3, 12.6, 1.35, -1.55
    for y, t in ((y1, "what the block adds"), (y2, "what the lamps add")): s = T_(t, 50, SOFT); stamp(c, s, L + s[1] / 2, y + 1.05, 1.)
    lying(c, L, y1, full * v["g"], 1.15, INK); w = full * .79 * v["g"]; panel(c, L + w / 2, y2, w, 1.15, 1., 2, .7); glow(c, L + w / 2, y2, w * .45, WARM, .3)
    for i in range(16): z = clip(v["g"] * 20 - i); lamp(c, L + .4 + (full * .79 - .8) * i / 15, y2 + .22 * (-1) ** i, .19, 1., z, WARM)
    x0 = L + full * .79; e = v["e"]; e < .99 and v["g"] > .95 and [dashed(c, (x0, y2 + s * .56), (L + full, y2 + s * .56), .04, SOFT, 1 - e) for s in (-1, 1)]
    for j in range(8): z = clip(e * 9 - j); grey_lamp(c, x0 + .42 + .60 * (j % 4), y2 + .30 - .60 * (j // 4), .24, z, m.time)


class StandIn(VoiceScene):
    T, sid = T, "s02_standin"
    def construct(self):
        T_("?", 190, GOLD); [T_(t, 44, SOFT) for t in ("the block adds", "the lamps add")]; [T_(t, 50, SOFT) for t in ("what the block adds", "what the lamps add")]
        A_ = Painted(river, on=0., arr=0.); self.go(FadeIn(A_), A_.to("on", 1.), t=.7); self.on("a1", "push", d=-.4); self.play(A_.to("arr", 1.), run_time=.7); self.on("a1", "but", 0, d=-.1); B = Painted(linked, b=0., g=0., q=0.); self.swap([A_], [B], t=.4); self.on("a1", "1", d=-.2); self.play(B.to("g", 1.), run_time=1.0); self.on("a1", "happens", d=-.2); h = big("the block", -4.6, 1.75, 60, SOFT); self.play(B.to("b", 1.), FadeIn(h), run_time=.6); self.play(B.to("q", 1.), run_time=.3)
        self.on("a1", "neurons", d=-.2); M = Painted(mixed, cat=0., car=0.); h2 = big("one neuron", 0, 3.1, 84, INK); self.swap([B, h], [M, h2], t=.4); self.on("a1", "cats", d=-.4); self.play(M.to("cat", 1.), run_time=.4); self.on("a1", "cars", d=-.2); self.play(M.to("car", 1.), run_time=.4); self.until(self.T["b1"] - .1)
        S1 = Painted(standing_in, k=0., side=0., cmp=0., glow=0.); d = plate("March 2025", 0, 3.45, 46, GOLD, GOLD); self.swap([M, h2], [S1, d], t=.4); so = source("Anthropic: Lindsey et al. 2025, Ameisen et al. 2025"); self.on("b1", "built", d=-.1); self.go(FadeIn(so)); self.on("b1", "river", d=-.2); self.go(FadeOut(d), S1.to("glow", 1.), t=.4); self.on("b1", "replaced", d=-.4); self.play(S1.to("k", 6., rate_func=linear), S1.to("glow", 0.), run_time=2.6)
        self.on("b1", "trained", d=-.1); self.play(S1.to("side", 1.), S1.to("cmp", 1.), run_time=.7); self.on("b1", "whatever", d=-.3); self.play(S1.to("cmp", 2.), run_time=.7)
        self.on("b1", "i", 0, d=-.15); n = plate("an Anthropic model also helps make this series", 0, -1.88, 40); k = plate("so: how do they know?", 0, -3.17, 54, GOLD, GOLD); S1.clear_updaters(); self.play(FadeOut(S1), FadeOut(so), run_time=.25); self.remove(S1); BGN = Painted(lambda m, c, v: (sea(c, .30), stand_in(m, c, 0, -1.05, 4.5, 11.5, 6, 5, 1., .16), lit_up(c, 0, -1.05, 4.5, 11.5, 5, 1., 5, 34, m.time)), a=1.); self.go(FadeIn(BGN), FadeIn(n), t=.35); self.on("b1", "keep", d=-.2); self.go(FadeIn(k, scale=.8), t=.4); self.until(self.T["c1"] - .1)
        W = Painted(web, few=0., pull=0., keep=0., goal=0.); b = big("30,000,000 lamps", 0, 0, 98, INK); bk = BackgroundRectangle(b, color=BG, fill_opacity=.75, buff=.35, corner_radius=.2).set_z_index(21); self.swap([BGN, n, k], [W], t=.35); self.on("c1", "30", d=-.2); self.go(FadeIn(bk), FadeIn(b, scale=.9), t=.4); self.on("c1", "only", d=-.2); self.play(FadeOut(b), FadeOut(bk), W.to("few", 1.), run_time=1.5); self.on("c1", "take", d=-.2); self.play(W.to("goal", 1.), run_time=.4)
        self.on("c1", "how", d=-.2); self.play(W.to("pull", 1.), run_time=2.3); self.on("c1", "strongest", d=-.2); self.play(W.to("keep", 1.), run_time=1.0); self.on("c1", "map", d=-.4); mp = plate("a map for this one sentence", 0, -3.2, 56, GOLD, GOLD); tg = tag(); tg.shift(UP * .0); self.go(FadeIn(mp), t=.4); self.until(self.T["d1"] - .1)
        G = Painted(gap, g=.40, e=0.); self.swap([W, mp], [G, tg], t=.4); self.play(G.to("g", 1.), run_time=1.0); self.on("d1", "gray", d=-.2); self.play(G.to("e", 1.), run_time=1.3); self.on("d1", "something", d=-.3); q = big("something's missing", 0, -3.15, 62, "#B7BECC"); self.go(FadeIn(q), t=.4); self.finish(END)
