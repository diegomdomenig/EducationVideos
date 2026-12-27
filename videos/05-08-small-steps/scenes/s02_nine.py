"""5.8, scene 2: the importance ratio. One old ball has to stand for nine new ones."""
from kit import *

T = dict(a1=0.4, b1=13.7, c1=28.9, d1=44.6)
END = 53.4
MUSIC = [(0, .4), (12, .5), (24, .3), (28, .15), (31, .7), (46, .6), (55, .4)]
GRID = lambda x: [(x + (k % 6 - 2.5) * .98, 2.2 - (k // 6) * .98) for k in range(27)]
OLD, NEW = GRID(-3.5), GRID(3.5); FAR = [(-4.7, 1.0)] + [(-1.75 + (k % 9) * .96, 2.0 - (k // 9) * .96) for k in range(26)]; BAR, UNIT = -6.2, .35
DEALT = np.zeros(27, int); DEALT[WIN] = 9; DEALT[[j for j in np.random.default_rng(6).permutation(27) if j != WIN][:18]] = 1


def trays(m, c, v):
    """Two piles of 27 side by side. fly: the new balls come from the tree (m.src) to their tray. m: the old pile moves to the middle. n9: how often the 22 counts. ws: the others count less. g9, g26: the bar fills."""
    a = v["a"]; q = v["m"]; h = 1 - q; n = v["n9"]
    for x, on in ((-3.5, v["l"] * h), (3.5, v["r"] * h)):
        if on > .01: ink(c, "#1A1E2A", on * a); rounded(c, x, .24, 6.5, 5.45, .25); c.fill_preserve(); ink(c, EDGE, on * a); c.set_line_width(.04); c.stroke()
    for k in range(27): s = v["r"] * h; e = ease(0, 1, clip01(v["fly"] * 1.6 - .6 * k / 27)); x, y = mix(m.src[k], NEW[k], e); ball(c, x, y, mix(.2, .42, e), COIN if k < 9 else INK, s * a)
    for k in range(26, -1, -1): g = k == 0; s = clip01(v["l"] * 2 - k * .035); x, y = mix(OLD[k], FAR[k], q); r = .42 * (n ** .5 if g else mix(1, .832, v["ws"])); ball(c, x, y, r, COIN if g else INK, s * a * (1 if g else 1 - .72 * v["dull"]))
    if v["q"] > .01: x, y = mix(OLD[0], FAR[0], q); z = .5 + .5 * np.sin(5 * m.time); ink(c, COIN, v["q"] * (1 - .6 * z) * a); c.set_line_width(.08); c.new_sub_path(); c.arc(x, y, .42 * n ** .5 + .12 + .14 * z, 0, 7); c.stroke()
    gauge(c, BAR, -2.7, UNIT, 1.25, [(v["g9"], COIN), (26 * v["g26"] * mix(1, 18 / 26, v["ws"]), INK)], v["ga"] * a)


def two_bars(m, c, v):
    """The chance of a 22 then (dashed) and now, nine times as high."""
    a = v["a"]; stroke(c, [(-6.3, -2.9), (-1.7, -2.9)], .04, SOFT, a); h = 5.4; c.set_dash([.14, .1]); ink(c, INK, a); c.set_line_width(.05); c.rectangle(-5.7, -2.9, 1.5, h / 9); c.stroke(); c.set_dash([]); glow(c, -3.0, -2.9 + h * v["h"], 1.4, INK, .25 * a); rect(c, -3.75, -2.9, 1.5, h * v["h"], INK, a)
    for k in range(1, 10): f = clip01(v["st"] * 9 - k + 1); f > 0 and stroke(c, [(-3.75, -2.9 + k * h / 9), (-3.75 + 1.5 * f, -2.9 + k * h / 9)], .05, BG, a)


class Trays(Painted):
    def __init__(self, src): self.src = src; super().__init__(trays, a=1., l=0., r=0., fly=0., m=0., n9=1., ws=0., q=0., ga=0., g9=0., g26=0., dull=0.)


class Nine(VoiceScene):
    T, sid = T, "s02_nine"
    def construct(self):
        t = PileTree(gold=1., n=33., above=1., ty=-.2); t.R1 = .2; pl = VGroup(*[label(s, 0, 0, 32) for s in MOVES]); [m.add_updater(lambda q, i=i: q.move_to([t.L["node"][i], t.put(0, Y1)[1], 0])) for i, m in enumerate(pl)]; back = VGroup(*[BackgroundRectangle(m, color=NODE, fill_opacity=1, buff=.1, corner_radius=.08) for m in pl]).set_z_index(5); [b.add_updater(lambda q, m=m: q.move_to(m)) for b, m in zip(back, pl)]; pl.set_z_index(6); [m.update() for m in (*pl, *back)]
        g22 = label("22", 0, 0, 60, COIN, "BOLD").set_z_index(6); g22.add_updater(lambda q: q.move_to(t.top(WIN) + UP * .92)); g22.update()
        self.play(FadeIn(t), FadeIn(back), FadeIn(pl), FadeIn(g22), run_time=.4); self.on("a1", "27", d=-.2); q1 = plate("then: 1 in 27 each", -4.2, -2.75, 38); self.go(FadeIn(q1, scale=.95), t=.35); self.on("a1", "each", d=-.1); self.play(t.weigh(np.full(27, 1.4), rate_func=there_and_back), run_time=1.1); t.w0 = t.w1 = np.ones(27)
        self.on("a1", "improved", d=-.2); q2 = plate("now: a 22, 1 in 3", 4.2, -2.75, 38, COIN); self.play(t.policy(only(1 / 3)), run_time=1.1); self.go(FadeIn(q2, scale=.95), t=.35); self.on("a1", "time", d=.35); self.play(t.to("fall", 1.4, rate_func=linear), FadeOut(g22), run_time=.9)
        # ---- 27 new attempts are really played, then both piles lie side by side
        self.on("b1", "played", d=-.1); t.deal(DEALT, 5); t.v["n"].set_value(0.); t.v["fall"].set_value(0.); self.play(t.to("n", 33., rate_func=linear), run_time=2.5); c9 = label("9 × 22", -5.45, 3.25, 60, COIN, "BOLD"); self.go(FadeIn(c9, scale=1.1), t=.3)
        r_, x_, tri = t.spots(); src = [t.place(j, k, r_, x_, tri) for j in [WIN] + [j for j in range(27) if j != WIN] for k in range(DEALT[j])]
        P = Trays(src); self.on("b1", "old", d=-.5); d9 = label("9 × 22", 3.5, -3.45, 64, COIN, "BOLD"); n1 = label("played again", 3.5, 3.3, 50); t.v["balls"].set_value(0.); P.v["r"].set_value(1.); self.add(P); self.play(FadeOut(t), *[FadeOut(m) for m in (back, pl, q1, q2, c9)], P.to("fly", 1.), FadeIn(n1), FadeIn(d9), run_time=.9); self.remove(t)
        n0 = label("the old pile", -3.5, 3.3, 50); self.play(P.to("l", 1.), FadeIn(n0), run_time=.6); c1 = label("1 × 22", -3.5, -3.45, 64, COIN, "BOLD"); self.on("b1", "1", d=-.2); self.go(FadeIn(c1), t=.3); self.on("b1", "describes", d=-.1); self.play(P.to("dull", 1.), run_time=1.2); self.on("b1", "what", d=-.1); self.play(P.to("dull", 0.), P.to("q", 1.), run_time=.6)
        self.on("b1", "make", d=-.2); self.play(P.to("m", 1.), *[FadeOut(m) for m in (n0, n1, c1, d9)], run_time=1.0); xq = label("× ?", -4.7, 2.75, 90, COIN, "BOLD"); self.go(FadeIn(xq), t=.35)
        # ---- one ball counts nine times
        self.until(self.T["c1"] - .05); x9 = Dialled(lambda: str(int(round(P["n9"]))), lambda: -4.7, lambda: 2.75, [(str(k), f"× {k}", COIN) for k in range(1, 10)], 90); self.play(FadeOut(xq), P.to("q", 0.), run_time=.15); self.add(x9); self.play(P.to("n9", 9.), run_time=1.3); x9.clear_updaters(); self.play(P.to("ga", 1.), P.to("g9", 9.), run_time=.5); s9 = label("9", BAR + 4.5 * UNIT, -2.98, 72, PENCIL, "BOLD").set_z_index(8); self.go(FadeIn(s9), t=.2)
        self.on("c1", "26", d=-.3); self.play(P.to("g26", 1.), run_time=.8); self.on("c1", "rare", d=-.1); self.play(P.to("ws", 1.), run_time=self.left("c1", "1", 0, .2)); x7 = label("× 0.7 each", 2.1, 2.85, 72, INK, "BOLD"); self.on("c1", "0", d=-.2); self.go(FadeIn(x7), t=.35)
        self.on("c1", "9", 1, d=-.2); self.play(Indicate(s9, scale_factor=1.35), run_time=.4); self.on("c1", "18", d=-.1); s18 = label("18", BAR + 18 * UNIT, -2.98, 72, PENCIL, "BOLD").set_z_index(8); self.go(FadeIn(s18), t=.3); self.on("c1", "27", d=-.05); s27 = label("= 27", 4.75, -2.98, 84, COIN, "BOLD"); self.go(FadeIn(s27, scale=1.2), t=.3); self.on("c1", "speaks", d=-.2); self.play(*[Indicate(m, scale_factor=1.08) for m in (x9, x7, s27)], run_time=.7)
        # ---- now divided by then
        self.until(self.T["d1"] - .1); B = Painted(two_bars, a=1., h=1 / 9, st=0.); self.play(FadeOut(P), *[FadeOut(m) for m in (x9, x7, s9, s18, s27)], FadeIn(B), run_time=.4); self.remove(P); bl = VGroup(label("then", -4.95, -3.5, 38, SOFT), label("now", -3.0, -3.5, 38, INK)); self.play(FadeIn(bl), B.to("h", 1.), run_time=.7)
        self.on("d1", "chance", d=-.2); f1 = label("chance now", 2.7, 1.05, 60, INK, "BOLD"); self.go(FadeIn(f1), t=.3); self.on("d1", "divided", d=-.1); ln = Line([.2, .62, 0], [5.2, .62, 0], stroke_width=7, color=COIN); f2 = label("chance then", 2.7, -.25, 60, SOFT, "BOLD"); self.play(Create(ln), FadeIn(f2), B.to("st", 1.), run_time=.7); self.on("d1", "importance", d=-.2); f3 = label("importance ratio", 2.7, 2.5, 60, COIN, "BOLD"); self.go(FadeIn(f3, scale=.95), t=.4)
        self.on("d1", "fresh", d=-.2); f4 = plate("fresh page: 1", 2.7, -1.75, 48); self.go(FadeIn(f4, scale=.95), t=.4); self.finish(END)
