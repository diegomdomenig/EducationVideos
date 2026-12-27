"""7.5, scene 9: under the paper. The tower is the one of 2.1 (our picture of a transformer, not V3's plan), and the 22 pages are its roof."""
import pathlib, sys
from kit import *
sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
import machine as tower

T = dict(a1=0.5, b1=17.2, c1=24.2, d1=44.4, e1=57.4)
END = 75.2
MUSIC = [(0, .4), (9, .3), (11.4, 0), (17, .55), (24, .5), (32, .7), (40, .85), (45, .45), (53, .6), (58, .4), (71, .75)]
ROOF = tower.ROOF; NEAR = dict(cam=ROOF + 2.0, camx=.22, zoom=1., stretch=1.10, merge=0.); FARZ = .155; CAMZ = ROOF - 3.0 / FARZ; TX = -4.15
def lid(m, c, v):
    """The deck of pages, tied to the top of the tower. el: how steeply we look down on it, in degrees. th: the three threads run on, down into the tower."""
    M, t, a = getattr(m, "tower", None), m.time, v["a"]
    if a < .01: return
    z = M["zoom"]; q = z * M["stretch"] / 1.10; cx, cy = M.at(.22, ROOF + .38)[:2]; el = np.radians(v["el"]); V = View(0., aim=(0, 0, 0), eye=(0, 11.76 * np.sin(el), 11.76 * np.cos(el)), f=11. * q, at=(cx, cy))
    if v["th"] > .01:            # into the depth
        for k, x in enumerate((-4.2, .3, 4.4)):
            ys = np.linspace(ROOF + .3, ROOF + .3 - (ROOF - tower.floor(1) + .5) * v["th"], 40); s = np.linspace(0, v["th"], 40); X = [M.at(.22 + (x - .22) * (1 - u ** 2 * .96) + .10 * np.sin(5 * u + 1.2 * t + k), y)[:2] for u, y in zip(s, ys)]; w = max(.045, .10 * q)
            stroke(c, X, w * 2.4, ROPE, .22 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .62, "#F3D79A", a)
    glow(c, cx, cy, 5.0 * q + .8, "#E9BE52", .5 * v["gold"] * a)
    if v["el"] > 1.2:
        for n in range(1, 23): page3(c, V, spot(n), n, .82 + .10 * np.sin(1.1 * t - .55 * (n % 11)), a, .9 * v["gold"], rows=v["el"] > 14)
    w = 7.05 * q * 2; h = max(.075, .15 * q) * (1 + .6 * v["gold"]); o = a * sm((9 - v["el"]) / 7)
    if o > .01: box(c, cx, cy, w, h, .02, mixed(rgb(PAPER), rgb(GOLD), v["gold"]), o); [stroke(c, [(cx - w / 2 + w * k / 11, cy - h / 2), (cx - w / 2 + w * k / 11, cy + h / 2)], .012, "#5A5548", .7 * o) for k in range(1, 11)]
    for k in (1, 2, 3):          # the cards' own threads
        if v["cards"] > .01 and m.cards: thread(c, foot(m.cards[k]), V(spot(m.to_[k]))[:2], a * v["cards"], t, .10)


ORG = Organ(8400., TX - 1.75, TX + 1.75, 3.14, .72, 16)
def top(m, c, v):
    """What happens on the roof: practice, a checker, and later coins at random."""
    a, t = v["a"], m.time
    if a < .01: return
    if v["pr"] > .01: ORG.paint(c, a * min(1, v["pr"] * 3), 8900 * v["pr"], t, 1.)
    if v["rain"] > .01:
        for k in range(26):
            f = (t * (.42 + .16 * R_[k]) + R_[k + 40]) % 1; x = TX - 1.9 + 3.8 * R_[k + 80]; coin(c, x, 4.3 - 1.24 * f, .14, a * v["rain"] * min(1, 6 * (1 - f)))
R_ = np.random.default_rng(17).uniform(0, 1, 200)
def crosses(m, c, v):
    """One hard problem after another, sixteen answers each, all wrong. up: how far the rows have moved on."""
    a, t = v["a"], m.time; dy = 1.5
    for r in range(9):
        y = 1.62 - dy * r + v["up"] * dy; f = sm(v["on"] - r)
        if not -4.6 < y < 3.0 or f < .01: continue
        edge = a * f * float(np.clip((3.0 - y) / .7, 0, 1)); z = 1 - v["big"] if r == 0 else 1.; py = y + (-.2 - y) * (1 - z); s = 1 + .35 * (1 - z); box(c, -6.1, py, 1.0 * s, 1.0 * s, .1, "#2B3142", edge, SOFT, .04); [stroke(c, [(-6.1 - .3 * s, py + (.2 - .2 * i) * s), (-6.1 + (.3 - .2 * (i == 2)) * s, py + (.2 - .2 * i) * s)], .06, SOFT, edge) for i in range(3)]
        for k in range(16):
            x, yy = mixed((-4.35 + 1.45 * (k % 8), 1.25 - 2.72 * (k // 8)), (-4.95 + .755 * k, y), z); w = 1.16 - .54 * z; h = 2.36 - 1.10 * z; ck = sm(v["ck"] * 1.0 * 17 - k - 17 * r); bars_page(c, x, yy, w, h, 7, edge, "#C9C4B8", seed=k + 20 * r)
            if ck > .01: cross(c, x, yy, .36 - .15 * z, ck * edge, .13 - .04 * z)


def slide(t):
    """So that the tower moves evenly to the left on screen while the view pulls back."""
    e = smooth(t); return e * FARZ * 2.35 / ((1 - (1 - FARZ) * e) * (1.10 + 1.25 * e))


class Under(Story):
    T, sid = T, "s09_under"
    def construct(self):
        M = tower.Machine(**(NEAR | dict(shell=0., water=0., gold=0., foot=2.4, top=ROOF + .2))); L = Painted(lid, a=0., el=58., th=0., gold=0., cards=1.); L.tower = M; C = {k: card(k) for k in (1, 2, 3)}; L.cards, L.to_ = C, {1: 13, 2: 9, 3: 21}; L.set(); self.add(M, L); self.play(L.to("a", 1.), *[FadeIn(q) for q in C.values()], run_time=.4)
        self.on("a1", "first", d=-.2)
        for k, w, n in ((1, "first", 0), (3, "second", 0), (2, "aha", 0)): self.on("a1", w, n, -.2); self.play(C[k].animate(rate_func=there_and_back).scale(1.09), run_time=1.3)
        # ---- the descent, without a word
        self.w("a1", 13.1); self.play(L.to("el", 4.), L.to("cards", 0.), M.to("cam", ROOF - .9), M.to("shell", 1.), M.to("water", 1.), M.to("gold", .6), L.to("th", .25), *[C[k].animate.shift(UP * 3.6).set_opacity(0) for k in C], run_time=1.7, rate_func=rate_functions.ease_in_out_sine); self.remove(*C.values()); L.cards = None
        self.play(M.to("cam", tower.floor(7) + 1.), L.to("el", 0.), L.to("th", .8), run_time=1.9, rate_func=rate_functions.ease_in_out_sine)
        X0 = -TX / (FARZ * 2.35) + .22; self.play(M.to("cam", CAMZ), M.to("zoom", FARZ), M.to("stretch", 2.35), M.to("merge", .78), L.to("th", 1.), M.v["camx"].animate(rate_func=slide).set_value(X0), run_time=1.6); bm = VGroup(label("the base model", 2.65, 2.35, 78, INK, "BOLD")); self.go(FadeIn(bm), t=.3); tg = source("the tower: our picture"); self.go(FadeIn(tg), t=.3)
        self.on("b1", "headlines", d=-.5); K = card(1, 2.65, -.75, 1.75); self.play(FadeIn(K, shift=LEFT * .5), run_time=.5)
        # ---- to those who believed the headlines
        self.w("c1", -.1); K3 = {1: K, 2: card(2, 4.6, 0., 1.12), 3: card(3, 4.6, 0., 1.12)}; ys = {1: 2.62, 2: .14, 3: -2.34}; self.play(FadeOut(bm), K.animate.scale(1.12 / 1.75).move_to([2.65, 2.62, 0]), run_time=.8); [K3[k].move_to([2.65, ys[k], 0]) for k in (2, 3)]; self.play(FadeIn(K3[2]), FadeIn(K3[3]), run_time=.5); self.on("c1", "number", d=-.2); self.play(*[K3[k][3].animate.set_color("#A06A00") for k in (1, 3)], run_time=.4); self.on("c1", "quotation", d=-.2); self.play(K3[2][3].animate.set_color("#A06A00"), run_time=.4)
        self.on("c1", "paper", d=-.1); P = Painted(top, z=-3, a=1., pr=0., rain=0.); self.add(P); self.play(*[FadeOut(q) for q in K3.values()], run_time=.4); G = VGroup(*[plate(s, 2.65, y, 62, col) for s, y, col in (("it has read enough", -1.7, INK), ("practice", 2.1, GOLD), ("a checker", .5, GOLD))]); self.on("c1", "new", d=.1); self.go(FadeIn(G[0])); self.on("c1", "practice", d=-.5); self.play(FadeIn(G[1]), P.to("pr", 1.), run_time=.9); self.on("c1", "checker", d=-.2); self.go(FadeIn(G[2]))
        self.on("c1", "world", d=-.1); self.play(FadeOut(G), L.to("gold", 0.), run_time=.4); W_ = VGroup(plate("cheap reasoning?", 2.65, .2, 68, INK)); self.on("c1", "reasoning", 1, -.2); self.go(FadeIn(W_)); self.on("c1", "but", d=.2); self.play(L.to("gold", 1.), run_time=.6); ls = label("the last step", 2.65, 2.3, 94, GOLD, "BOLD"); self.on("c1", "last", d=-.4); self.go(FadeOut(W_), FadeIn(ls, shift=LEFT * .3))
        # ---- new, or brought out
        self.w("d1", .4); self.on("d1", "teaches", d=-.3); q1 = plate("something new?", 2.65, .75, 64); self.go(FadeIn(q1)); self.on("d1", "brings", d=-.3); q2 = plate("already inside?", 2.65, -.95, 64); self.play(FadeIn(q2), M.to("pulse", .9), M.to("pulsey", 4.), run_time=.4); self.play(M.to("pulsey", 46.), run_time=1.6); self.on("d1", "handing", d=-.2); rr = label("rewards at random", 2.65, -2.95, 62, GOLD, "BOLD"); self.play(P.to("pr", 0.), P.to("rain", 1.), M.to("pulse", 0.), FadeIn(rr), run_time=.6)
        # ---- all sixteen wrong
        self.w("e1", -.1); E_ = Painted(crosses, z=2, a=0., on=1., ck=0., up=0., big=1.); self.add(E_); hp = label("a hard problem, 16 answers", 0, 3.1, 44, INK, "BOLD").set_z_index(5); self.play(*[FadeOut(q) for q in (L, P, ls, q1, q2, rr, tg)], M.to("shell", 0.), M.to("water", 0.), M.to("gold", 0.), run_time=.45); self.remove(M, L, P); t2 = tag(); self.play(E_.to("a", 1.), FadeIn(hp), FadeIn(t2), run_time=.4)
        self.on("e1", "all", d=-.3); self.play(E_.to("ck", 1.), run_time=1.3, rate_func=linear); self.on("e1", "nothing", d=-.5); no = label("nothing to learn from", 0, -3.4, 44, WRONG, "BOLD").set_z_index(6); self.go(FadeIn(no)); self.on("e1", "with", d=-.2); self.play(FadeOut(no), FadeOut(hp), E_.to("big", 0.), run_time=.7); self.play(E_.to("on", 7.), E_.to("ck", 7.), E_.to("up", 3.4), run_time=self.left("e1", "what", 0, .1), rate_func=rate_functions.ease_in_out_sine)
        self.w("e1", 14.3); nx = next_card("Fixing GRPO"); self.play(FadeOut(E_), FadeOut(t2), run_time=.4); self.play(FadeIn(nx), run_time=.4); self.finish(END)
