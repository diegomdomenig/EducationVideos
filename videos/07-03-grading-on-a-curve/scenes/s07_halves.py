"""7.3, scene 7: where the score comes from, and what you do with it."""
from kit import *

T = dict(a1=0.5, b1=16.2, c1=33.6)
END = 44.6
MUSIC = [(0, .5), (14, .6), (17, .4), (30, .3), (36, .7), (44, .6)]
LX, RX_ = -3.45, 3.45


def sockets(m, c, v):
    """Two sockets. l, r: they are lit. j: the judge sits in the left one. k: the calculator does. ppo: PPO and its critic sit in the right one. run: the machine turns."""
    a, t = v["a"], m.time; big = v["big"]
    for x, on in ((LX, v["l"]), (RX_, v["r"])): on > .01 and glow(c, x, -.2, 4.2, COIN, .22 * on * a); box(c, x, -.25, 6.3, 5.3, .22, "#171B27", a * (1 - .7 * big), "#%02x%02x%02x" % tuple((255 * mix(rgb(EDGE), rgb(COIN), on)).astype(int)), .07)
    if v["jx"] < 1: judge(c, LX, .15 + 7.5 * v["jx"], 3.7, t, v["act"], a * v["j"])
    if v["check"] > .01:
        for z in range(5): f = (.45 * t + z / 5) % 1; tick(c, LX - 2.65 + .8 * f, -2.0 + 3.2 * ((z * .37) % 1), .17, v["check"] * a * np.sin(np.pi * f), .07)
    if v["k"] > .01: x, y, h = mix((LX, .15, 3.7), (0, .1, 5.6), big); calculator(c, x, y, h, v["lamp"], a * v["k"])
    if v["ppo"] > .01:
        o = v["ppo"] * a; P = [(1.0, -2.0), (2.7, .1), (4.0, .1)]; [stroke(c, P, w, COIN, q * o) for w, q in ((.6, .08), (.32, .14), (.14, 1.))]; dashed(c, P[1], (3.75, 1.4), .05, SOFT, .6 * o); page_(c, 1.85, -.95, .8, o); tower(c, 5.35, -.25, 1.75, t, o, color=COIN)
    if v["run"] > .01:
        o = v["run"] * a
        for z in range(7):
            f = (.38 * t + z / 7) % 1; p = mix((-.75, .9), (.75, .9), 2 * f) if f < .5 else mix((.75, -1.5), (-.75, -1.5), 2 * f - 1); ball(c, *p, .13, COIN, o * min(1, 8 * abs(np.sin(2 * np.pi * f))))
        arrow(c, (-.55, 1.35), (.6, 1.35), .10, COIN, o); arrow(c, (.55, -1.05), (-.6, -1.05), .10, COIN, o)


FLOWT = (-5.1, -1.7, 1.7, 5.1)
def loop(m, c, v):
    """The whole machine: a question, eight attempts, a curve, a small step, and round again."""
    a, t = v["a"], m.time
    for i, x in enumerate(FLOWT):
        o = a * v[f"s{i}"]; box(c, x, 1.0, 3.0, 4.2, .2, "#171B27", .8 * a, EDGE, .045)
        if o < .01: continue
        box(c, x, 1.0, 3.0, 4.2, .2, "#171B27", o, COIN, .055)
        if i == 0: calculator(c, x, .15, 2.0, .5 + .5 * np.sin(2 * t), o)
        if i == 1: [tile(c, x + (k % 4 - 1.5) * .68, 1.6 - 1.2 * (k // 4), .58, .95, o * clip01(8 * ((t / 2.2) % 1) * 1.6 - k), 1., k == ODD) for k in range(8)]
        if i == 2:
            f = .8 + .2 * np.sin(2 * t); ink(c, COIN, .12 * o); rounded(c, x, .75, 2.75, .75 * f, .06); c.fill_preserve(); ink(c, COIN, o); c.set_line_width(.055); c.stroke(); [spike(c, x + (k - 3.5) * .33, .38, .25, (2.0 if k == ODD else -.30) * f, COIN if k == ODD else BAD, o) for k in range(8)]; wavy(c, x - 1.36, x + 1.36, .38, t, o, .055)
        if i == 3: q = only(mix(1 / 27, .97, v["p"])); mini(c, x, -.85, .205, .68, q, o)
        i < 3 and arrow(c, (x + 1.52, 1.0), (x + 1.90, 1.0), .11, INK, o * v[f"s{i + 1}"], .3)
    if v["back"] > .01:
        o = v["back"] * a; P = [(5.1, -2.05), (5.1, -2.9), (-5.1, -2.9), (-5.1, -2.3)]; stroke(c, P, .10, COIN, .8 * o); arrow(c, (-5.1, -2.6), (-5.1, -2.0), .10, COIN, o)
        for z in range(4): f = (.30 * t + z / 4) % 1; ball(c, mix(5.1, -5.1, f), -2.9, .16, COIN, o)


class Halves(VoiceScene):
    T, sid = T, "s07_halves"
    def construct(self):
        S = Painted(sockets, a=1., l=0., r=0., j=0., jx=1., act=0., check=0., k=0., lamp=0., big=0., ppo=0., run=0.); self.play(FadeIn(S), run_time=.4); h1, h2 = num("where the score comes from", LX, 2.78, 33), num("what you do with it", RX_, 2.78, 33); self.on("a1", "where", d=-.2); self.play(S.to("l", 1.), FadeIn(h1), run_time=.4); self.on("a1", "what", d=-.2); self.play(S.to("l", 0.), S.to("r", 1.), FadeIn(h2), run_time=.4)
        self.on("a1", "grpo", d=-.3); D = Stand(r=0., xl=RX_, gl=.68, yl=-1.75, u=3.7, a=0.); self.add(D); g = num("GRPO", RX_ + 1.55, 1.2, 66, COIN); self.play(D.to("a", 1.), D.to("fl", 1.), FadeIn(g), run_time=.5); self.on("a1", "second", d=-.2); self.go(Indicate(h2, scale_factor=1.12), t=.7)
        self.on("a1", "another", d=-.3); S.set(j=1.); self.play(S.to("jx", 0., rate_func=rate_functions.ease_out_cubic), S.to("l", 1.), S.to("r", .3), run_time=.7); self.on("a1", "trained", d=-.2); self.play(S.to("act", 1.), S.to("check", 1.), run_time=.5); self.on("a1", "went", d=-.2); self.play(S.to("check", 0.), run_time=.25); cm = num("competition maths", -3.4, -3.62, 40, SOFT); p1 = num("47%", .6, -3.65, 56); ar = num("→", 2.2, -3.62, 52, SOFT); p2 = num("52%", 3.85, -3.65, 60, COIN); sc = small("DeepSeekMath, 2024", 6.75, 3.74); self.go(FadeIn(p1), FadeIn(sc), t=.3); self.on("a1", "fifty", d=-.2); self.go(FadeIn(ar), FadeIn(p2, scale=.8), t=.35); self.on("a1", "competition", d=-.2); self.go(FadeIn(cm), t=.3)
        # ---- the checker gets a name
        self.until(self.T["b1"] - .2); self.play(*[FadeOut(q) for q in (cm, p1, ar, p2, sc, h1, h2, g)], D.to("a", 0.), S.to("j", 0.), S.to("l", 0.), S.to("r", 0.), run_time=.2); S.set(big=1., act=1.); self.play(S.to("k", 1.), run_time=.25); self.on("b1", "using", d=-.2); self.play(S.to("lamp", 1.), run_time=.4); self.on("b1", "november", d=-.3); dt = num("November 2024", 0, -3.45, 56, COIN); self.go(FadeIn(dt), t=.3); sc = source("Lambert et al., Tülu 3"); self.go(FadeIn(sc), t=.2)
        self.on("b1", "swapped", d=-.4); self.play(S.to("k", 0.), FadeOut(dt), run_time=.2); S.set(big=0., j=1., jx=0.); D.set(a=0., fl=1.); g = num("GRPO", RX_ + 1.55, 1.2, 66, COIN).set_opacity(.35); self.play(FadeIn(h1), FadeIn(h2), FadeIn(g), D.to("a", .3), S.to("l", 1.), run_time=.3); self.on("b1", "judge", d=-.1); self.play(S.to("jx", 1., rate_func=rate_functions.ease_in_cubic), run_time=.45); S.set(lamp=0.); self.play(S.to("k", 1.), run_time=.35); self.on("b1", "right", d=-.2); self.play(S.to("lamp", 1.), run_time=.3)
        self.on("b1", "reinforcement", d=-.2); r1 = num("Reinforcement Learning with Verifiable Rewards", 0, -3.6, 40, COIN); self.play(FadeOut(sc), FadeIn(r1), run_time=.4); self.on("b1", "rlvr", d=-.2); r2 = num("RLVR", LX, -2.6, 58, COIN); self.go(FadeIn(r2, scale=.85), t=.35); self.on("b1", "trained", d=-.4); self.play(D.to("a", 0.), FadeOut(g), run_time=.2); self.play(S.to("ppo", 1.), S.to("r", 1.), run_time=.4); pp = num("PPO", 2.6, -2.55, 58); self.go(FadeIn(pp), t=.25); self.on("b1", "critic", d=-.25); cr = num("critic", 5.35, -2.55, 48, COIN); self.go(FadeIn(cr), t=.25)
        # ---- both
        self.until(self.T["c1"] - .15); D.set(a=0., fl=1.); g = num("GRPO", RX_ + 1.55, 1.2, 66, COIN); self.swap([S.to("ppo", 0.), FadeOut(pp), FadeOut(cr), FadeOut(r1)], [D.to("a", 1.), FadeIn(g)], .45); self.on("c1", "together", d=-.3); self.play(S.to("run", 1.), run_time=.4)
        self.on("c1", "all", d=-.1); Q = Painted(loop, a=1., s0=0., s1=0., s2=0., s3=0., back=0., p=0.); self.play(S.to("a", 0.), D.to("a", 0.), *[FadeOut(q) for q in (h1, h2, g, r2)], run_time=.3); self.remove(S, D); self.add(Q); N = [num(s, x, -1.75, 34, COIN) for s, x in zip(("a question", "eight attempts", "a curve", "a small step"), FLOWT)]; qs = VGroup(label("3 5 7", FLOWT[0], 2.2, 48, INK, "BOLD"), label("→ 22", FLOWT[0], 1.45, 48, COIN, "BOLD")).set_z_index(12)
        self.on("c1", "question", d=-.3); self.play(Q.to("s0", 1.), FadeIn(N[0]), FadeIn(qs), run_time=.4)
        for i, w in ((1, "eight"), (2, "curve"), (3, "small")): self.on("c1", w, d=-.25); self.play(Q.to(f"s{i}", 1.), FadeIn(N[i]), run_time=.35)
        self.play(Q.to("back", 1.), run_time=.4); self.play(Q.to("p", 1.), run_time=max(2., END - .6 - self.renderer.time), rate_func=smooth); self.finish(END)
