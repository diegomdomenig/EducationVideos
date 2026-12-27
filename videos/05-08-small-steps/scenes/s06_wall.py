"""5.8, scene 6: a flat line isn't a wall; what the bend is good for; the seven robots of Schulman et al. 2017, Table 1."""
from kit import *

T = dict(a1=0.4, b1=17.4, c1=28.3, d1=49.8, e1=70.0)
END = 77.6
MUSIC = [(0, .3), (16, .4), (24, .6), (30, .4), (38, .7), (50, .4), (60, .6), (70, .7), (80, .4)]
F256, B256, F4, B4 = (np.array(RUNS[k], float) for k in ("end256_free", "end256_limit", "step4_free", "step4_limit")); _rank = np.random.default_rng(9).permutation(1000) / 1000; ONE = np.ones(1000); ONE[500] = 0


def tug(m, c, v):
    a = v["a"]; X = m.X; x, y = X(v["r"]), m.line(v["r"]); k = v["wall"]
    if k > .01: c.save(); [stroke(c, [(X(1.2) + .06, q), (X(1.2) + .62, q + .5)], .05, SOFT, .8 * k * a) for q in np.arange(-3, 2.6, .42)]; stroke(c, [(X(1.2) + .06, -3), (X(1.2) + .06, 2.9)], .12, SOFT, k * a); c.restore(); cross(c, X(1.2) + .3, 1.4, .8, v["no"] * a, .20)
    if v["push"] > .01:
        for d, (px, py) in enumerate(((3.4, 2.4), (4.7, 1.2), (4.9, -1.3), (3.6, -2.2))): w = .08 * np.sin(3 * m.time + d); stroke(c, [(x, y), (px, py + w)], .05, COIN, .8 * v["push"] * a); ball(c, px, py + w, .24, COIN, v["push"] * a)


def walls(m, c, v):
    """Left without the bend, right with it. l, r: how many lights have come on. st: 0 for 256 updates, 1 for sixteen. turn: from short to long steps."""
    a = v["a"]; on = lambda u: np.clip((u * 1.25 - _rank) * 4, 0, 1); q = np.clip((v["turn"] * 1.25 - _rank) * 4, 0, 1); y = .75 + .35 * v["st"]
    A1 = F256 * (1 - v["st"]) + (ONE * (1 - q) + F4 * q) * v["st"]; A2 = B256 * (1 - v["st"]) + (1 - q + B4 * q) * v["st"]; lights(c, -3.45, y, 6.35, A1 * on(v["l"]), a); lights(c, 3.45, y, 6.35, A2 * on(v["r"]), a); knob(c, 0, -2.72, .78, v["turn"], v["st"] * a)


def limb(c, pts, a, w=.13, col=INK): stroke(c, pts, w * 2.4, col, .20 * a); stroke(c, pts, w, col, a); [disc(c, *p, w * .85, "#FFFBEA", a) for p in pts]
BIG = [(-4.9, .3), (-1.75, .3), (1.0, .3), (4.5, .3), (-4.4, -2.5), (0, -2.5), (4.4, -2.5)]; ROW = [(x, 2.15) for x in (-5.65, -3.75, -2.1, 0, 2.05, 3.8, 5.6)]; ZERO, ONE_ = -2.0, 7.6
def robots(m, c, v):
    """Seven simple machines: cheetah, hopper, walker, swimmer, pendulum, double pendulum, reaching arm. up: from two large rows to one row at the top. Then their joint score on a ruler."""
    a = v["a"]; t = m.time * 3.2; s, k = np.sin, np.cos; u = v["up"]
    def leg(x, y, p, l=.42): h = (x, y); q = .55 * s(p); n = (x + l * s(q), y - l * k(q)); return [h, n, (n[0] + l * s(q - .55 - .45 * k(p)), max(.05, n[1] - l * k(q - .55 - .45 * k(p))))]
    def cheetah(): b = .80 + .05 * s(2 * t); limb(c, leg(-.55, b, t), a); limb(c, leg(.5, b, t + 2), a); limb(c, [(-.55, b), (.5, b + .04), (.82, b + .32)], a, .19)
    def hopper(): b = .85 + .12 * abs(s(t)); limb(c, [(0, b + .6), (0, b), (.22, b - .42), (-.02, b - .80)], a, .16)
    def walker(): limb(c, leg(0, .82, t), a); limb(c, leg(0, .82, t + np.pi), a * .75); limb(c, [(0, .82), (.03, 1.47)], a, .19)
    def swimmer(): limb(c, [(-.8 + .53 * i, .85 + .24 * s(t - 1.5 * i)) for i in range(4)], a, .18)
    def pole(n):
        q = .10 * s(1.7 * t); cx = .22 * s(.8 * t); rect(c, cx - .34, .02, .68, .28, SOFT, a); P = [(cx, .30)]
        for i in range(n): P.append((P[-1][0] + (1.2 / n) * s(q * (1 + i)), P[-1][1] + (1.2 / n) * k(q * (1 + i))))
        limb(c, P, a)
    def arm(): q = .7 * s(.6 * t) + 1.2; e = (.55 * k(q) - .3, .5 + .55 * s(q)); limb(c, [(-.3, .5), e, (e[0] + .5 * k(q - 1.1), e[1] + .5 * s(q - 1.1))], a); disc(c, .55, 1.15, .15, COIN, a)
    for y, o in ((.3, 1 - u), (-2.5, 1 - u), (2.15, u)): stroke(c, [(-6.8, y), (6.8, y)], .04, EDGE, a * o)
    for i, f in enumerate((cheetah, hopper, walker, swimmer, lambda: pole(1), lambda: pole(2), arm)): x, y = mix(BIG[i], ROW[i], u); z = mix(1.58, .98, u); c.save(); c.translate(x, y); c.scale(z, z); f(); c.restore()
    R = lambda q: ZERO + ONE_ * q; o = v["rul"] * a
    if o > .01:
        for q in (0, 1): stroke(c, [(R(q), -3.3), (R(q), .55)], .06, SOFT, o)
        for y, q, col in ((-.35, -.39 * v["no"], BAD), (-2.25, .82 * v["yes"], COIN)): rect(c, min(R(0), R(q)), y - .72, abs(R(q) - R(0)), 1.44, col, o)


class Wall(VoiceScene):
    T, sid = T, "s06_wall"
    def construct(self):
        B = Bent(1, bend=1., r=1.2, extra=tug, wall=0., no=0., push=0.); L = axes_labels(B); m12 = mark(B, 1.2); self.play(FadeIn(B), FadeIn(L), FadeIn(m12), run_time=.4); self.on("a1", "wall", d=-.3); self.play(B.to("wall", 1.), run_time=.4); self.on("a1", "hold", d=-.2); self.play(B.to("no", 1.), run_time=.35); self.on("a1", "page", d=-.2); self.play(B.to("wall", 0.), B.to("no", 0.), run_time=.4); self.on("a1", "others", d=-.2); il = tag(); self.play(B.to("push", 1.), FadeIn(il), run_time=.4); self.on("a1", "drift", d=-.4); self.play(B.to("r", 1.62), run_time=1.1)
        self.on("a1", "far", d=-.3); self.play(B.to("r", 1.23), B.to("push", 0.), run_time=.8); self.on("a1", "largest", d=-.2); r3 = plate("on our tree: 1.23", 2.7, 1.5, 48, COIN); self.play(FadeIn(r3), FadeOut(il), run_time=.35)
        # ---- 256 updates, without and with
        self.until(self.T["b1"] - .1); W = Painted(walls, a=1., l=1., r=0., st=0., turn=0.); H = VGroup(label("no bend", -3.45, 3.25, 48, INK, "BOLD"), label("with the bend", 3.45, 3.25, 48, COIN, "BOLD")); self.play(FadeOut(B), *[FadeOut(m) for m in (L, m12, r3)], FadeIn(W), FadeIn(H), run_time=.45); self.remove(B); foot = label("256 updates per pile, after 40 piles", 0, -3.55, 34, SOFT); self.go(FadeIn(foot), t=.3); self.on("b1", "bend", d=-.2); self.play(W.to("r", 1.), run_time=3.6)
        n1, n2 = label("705", -3.45, -2.4, 72, INK, "BOLD"), label("901", 3.45, -2.4, 72, COIN, "BOLD"); self.on("b1", "9", d=-.2); self.go(FadeIn(n2), t=.3); self.on("b1", "instead", d=-.1); self.go(FadeIn(n1), t=.3)
        # ---- sixteen, and longer steps
        self.on("c1", "16", d=-.4); foot2 = label("16 updates per pile", -4.5, -3.55, 34, SOFT); self.play(W.to("l", 0.), W.to("r", 0.), FadeOut(n1), FadeOut(n2), FadeOut(foot), run_time=.35); self.play(W.to("st", 1.), FadeIn(foot2), run_time=.3); self.play(W.to("l", 1.), W.to("r", 1.), run_time=.9); a1, a2 = label("999", -3.45, -2.05, 72, INK, "BOLD"), label("1,000", 3.45, -2.05, 72, COIN, "BOLD"); self.play(FadeIn(a1), FadeIn(a2), run_time=.3)
        self.on("c1", "steps", d=-.2); st = label("step length × 1", 4.5, -3.55, 34, SOFT); self.go(FadeIn(st), t=.3); self.on("c1", "8", d=-.3); s8 = label("step length × 8", 4.5, -3.55, 34, COIN); self.play(W.to("turn", 1.), FadeOut(st), FadeOut(a1), FadeOut(a2), FadeIn(s8), run_time=1.5); b1, b2 = label("814", -3.45, -2.05, 72, BAD, "BOLD"), label("992", 3.45, -2.05, 72, COIN, "BOLD"); self.on("c1", "nearly", d=-.1); self.go(FadeIn(b1, scale=1.2), t=.35); self.on("c1", "bend", 1, d=-.1); self.go(FadeIn(b2, scale=1.2), t=.35)
        self.on("c1", "faster", d=-.6); self.play(FadeOut(b1), FadeOut(b2), W.to("turn", .6), run_time=.3); [self.play(W.to("turn", x), run_time=.55) for x in (.25, .9, .3)]; self.play(W.to("turn", 1.), run_time=.6); self.play(FadeIn(b1), FadeIn(b2), run_time=.25); self.on("c1", "how", d=-.2); hm = plate("how much is too much?", 0, .95, 60, COIN); self.go(FadeIn(hm, scale=.95), t=.4)
        # ---- the paper
        self.until(self.T["d1"] - .1); R = Painted(robots, a=1., up=0., rul=0., no=0., yes=0.); cs = source("Schulman et al. 2017, Table 1"); self.play(FadeOut(W), *[FadeOut(m) for m in (H, foot2, s8, b1, b2, hm)], FadeIn(R), FadeIn(cs), run_time=.45); self.remove(W); sv = label("seven simulated robots", 0, 3.27, 52, INK, "BOLD"); self.on("d1", "7", d=-.1); self.go(FadeIn(sv), t=.3); x10 = plate("every batch: 10 times", -1.2, -3.25, 48, COIN); self.on("d1", "went", d=-.1); self.go(FadeIn(x10), t=.35)
        self.on("d1", "scale", d=-.5); self.play(FadeOut(x10), FadeOut(sv), R.to("up", 1.), run_time=.6); self.play(R.to("rul", 1.), run_time=.25); q0, q1 = VGroup(label("0", ZERO, 1.42, 60, INK, "BOLD"), label("random", ZERO, .82, 42, SOFT)), VGroup(label("1", ZERO + ONE_, 1.42, 60, INK, "BOLD"), label("best", ZERO + ONE_, .82, 42, SOFT)); self.on("d1", "not", d=-.1); self.go(FadeIn(q0), t=.3); self.on("d1", "best", d=-.2); self.go(FadeIn(q1), t=.3)
        self.on("d1", "average", d=-.2); u1 = label("−0.39", ZERO - .195 * ONE_, -.57, 58, PENCIL, "BOLD").set_z_index(8); z1 = label("no limit", .15, -.58, 60, INK); self.play(R.to("no", 1.), FadeIn(z1), run_time=.6); self.go(FadeIn(u1), t=.3); self.on("d1", "with", d=-.1); z2 = label("bend at 1.2", -4.35, -2.47, 60, INK); self.go(FadeIn(z2), t=.3); self.on("d1", "it", 1, d=-.2); self.play(R.to("yes", 1.), run_time=.7); u2 = label("0.82", 2.75, -2.56, 84, PENCIL, "BOLD").set_z_index(8); self.go(FadeIn(u2), t=.3)
        self.until(self.T["e1"] - .1); G = VGroup(*[label(s, 0, 1.75 - 1.6 * k, 104, INK, "BOLD") for k, s in enumerate(("proximal", "policy", "optimization"))]); G[0].set_color(COIN); self.play(FadeOut(R), *[FadeOut(m) for m in (cs, q0, q1, u1, u2, z1, z2)], run_time=.3); self.remove(R)
        for g, w in zip(G, ("proximal", "policy", "optimization")): self.on("e1", w, d=-.2); self.go(FadeIn(g), t=.2)
        self.on("e1", "ppo", d=-.1); P = label("PPO", 0, -.35, 230, INK, "BOLD"); self.play(FadeOut(G), FadeIn(P, scale=.9), run_time=.35); self.on("e1", "proximal", 1, d=-.1); nb = label("proximal: nearby", 0, -2.2, 64, COIN, "BOLD"); self.go(FadeIn(nb), t=.4); self.finish(END)
