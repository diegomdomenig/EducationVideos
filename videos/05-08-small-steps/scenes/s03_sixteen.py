"""5.8, scene 3: going over a pile sixteen times is wonderful. 256 times, and one run in four locks on to a wrong answer. All runs are ours."""
from kit import *

T = dict(a1=0.4, b1=14.1, c1=25.3, d1=37.5, e1=45.7)
END = 62.0
MUSIC = [(0, .4), (13, .6), (24, .45), (36, .3), (42, .15), (46, .8), (56, .2), (62, .3)]
hill = lambda x: 2.35 - 5.2 / (1 + np.exp(-1.15 * (x + 1.2))) + .9 / (1 + np.exp(-2.6 * (x - 3.2)))
WALK = [(-5.6, hill(-5.6))]
for _ in range(16): WALK.append((WALK[-1][0] + .47, hill(WALK[-1][0] + .47)))


def strides(m, c, v):
    """First one long step beside sixteen short ones, then both on a curved slope."""
    a = v["a"]; o = 1 - v["real"]
    if o > .01:
        for y, n in ((1.25, 16), (-1.15, 1)):
            f = v["s16"] if n == 16 else v["s1"]
            for k in range(n): q = clip01(f * n - k); w = 11.6 / n; q > .05 and arrow(c, (-5.8 + k * w, y), (-5.8 + (k + q) * w - .04, y), .10 if n == 16 else .20, COIN if n == 16 else INK, o * a, .34 if n == 16 else .8)
    r = v["real"]
    if r > .01:
        xs = np.linspace(-6.9, 6.9, 160); ink(c, "#1C2130", r * a); c.move_to(-6.9, -4); [c.line_to(x, hill(x)) for x in xs]; c.line_to(6.9, -4); c.close_path(); c.fill(); stroke(c, [(x, hill(x)) for x in xs], .10, SOFT, r * a)
        p = WALK[3]; s = (hill(p[0] + .01) - hill(p[0] - .01)) / .02; d = np.array([1, s]) / np.hypot(1, s)
        if v["long"] > .01: q = np.array(p) + d * 6.6 * v["long"]; arrow(c, p, q, .13, BAD, r * a, .55); stroke(c, [p + d * -1.2, p + d * 1.2], .05, INK, .7 * r * a)
        n = v["short"]; pts = WALK[3:]; k = int(min(n, len(pts) - 1)); [arrow(c, pts[i], pts[i + 1], .09, COIN, r * a, .26) for i in range(k)]; e = mix(pts[k], pts[min(k + 1, len(pts) - 1)], n - int(n) if n < len(pts) - 1 else 0); ball(c, e[0], e[1] + .02, .24, "#FFFBEA", r * a)


def turning(m, c, v): knob(c, 0, .35, 1.75, v["k"], v["a"]); v["pulse"] > .01 and glow(c, 0, .35, 4.6, COIN, .35 * v["pulse"] * (.6 + .4 * np.sin(4 * m.time)) * v["a"])


G100 = np.array(RUNS["K256_free"]["first100"]); PICK = next(i for i in range(44, 100) if G100[i, -1] < .01)
def hundred(m, c, v):
    """A hundred real runs. The filled part of a cell is the chance of a 22 after `u` piles."""
    a = v["a"]; i = int(min(v["u"], 39)); f = v["u"] - i
    for k in range(100):
        x, y = -5.99 + (k % 20) * .63, 2.65 - (k // 20) * 1.28; p = mix(G100[k, i], G100[k, i + 1], f); o = a * (1 - .85 * v["pick"] * (k != PICK)); rect(c, x - .26, y - .57, .52, 1.14, "#232838", o); rect(c, x - .26, y - .57, .52, 1.14 * p, COIN, o)
        if k == PICK and v["pick"] > 0: ink(c, BAD, v["pick"] * a); c.set_line_width(.08); c.rectangle(x - .32, y - .63, .64, 1.26); c.stroke()


class Sixteen(VoiceScene):
    T, sid = T, "s03_sixteen"
    def construct(self):
        t = PileTree(counts=RUNS["reuse16"]["counts"][0], run=updates("reuse16"), gold=1., above=1., sy=.62, ty=-1.35, n=33.); self.play(FadeIn(t), run_time=.35); g = label("22", 0, 0, 40, COIN, "BOLD").set_z_index(6).add_updater(lambda q: q.move_to([t.spots()[1][WIN], t.top(WIN)[1] + .95, 0])); g.update(); self.play(FadeIn(g), run_time=.25)
        up = Dialled(lambda: str(int(round(t["u"]))), lambda: 5.4, lambda: -2.95, [(str(k), str(k), INK) for k in range(17)], 74); ul = label("update", 3.5, -2.92, 40, SOFT); self.on("a1", "again", d=-.2); self.play(FadeIn(up), FadeIn(ul), run_time=.3)
        self.on("a1", "better", d=-.3); av = VGroup(label("better", 5.7, 2.62, 46, COIN), label("worse", 5.7, 1.62, 46, BAD)).set_z_index(9); self.play(t.to("cols", 1.), g.animate.set_opacity(0), FadeIn(av), run_time=.7); self.on("a1", "ratio", d=-.1); self.play(t.to("u", 16., rate_func=linear), run_time=self.left("a1", "update", 0, .3))
        self.on("a1", "calculator", d=-.1); cp = VGroup(label("a 22:  1 point", 0, 1.9, 92, COIN, "BOLD"), label("8 to 36:  ½ point", 0, .1, 92, INK, "BOLD"), label("anything else:  0", 0, -1.7, 92, SOFT, "BOLD")).set_z_index(15); up.clear_updaters(); self.play(t.to("a", .13), FadeOut(up), FadeOut(ul), FadeOut(av), FadeIn(cp[0]), run_time=.4); self.on("a1", "half", d=-.2); self.go(FadeIn(cp[1]), t=.35); self.on("a1", "close", d=0.); self.go(FadeIn(cp[2]), t=.35)
        # ---- once, or sixteen times
        self.until(self.T["b1"] - .15); A1, A2 = (PileTree(gold=1., sx=.49, sy=.80, tx=x, ty=-.35) for x in (-3.5, 3.5)); h = VGroup(label("1 time", -3.5, 2.75, 54, INK, "BOLD"), label("16 times", 3.5, 2.75, 54, INK, "BOLD")); so = source("our runs, mean of 1,000").shift(LEFT * 5.2)
        self.play(FadeOut(t), *[FadeOut(m) for m in (cp,)], FadeIn(A1), FadeIn(h[0]), FadeIn(so), run_time=.4); self.remove(t); self.on("b1", "10", d=-.6); self.play(A1.policy(only(RUNS["K1_free"]["mean"][10])), run_time=1.2); p5 = label("5%", -3.5, -3.55, 72, COIN, "BOLD"); self.on("b1", "5", d=-.15); self.go(FadeIn(p5, scale=.9), t=.35)
        self.on("b1", "over", d=-.2); self.play(FadeIn(A2), FadeIn(h[1]), run_time=.4); self.on("b1", "then", 1, d=-1.0); [self.play(A2.policy(only(RUNS["K16_free"]["mean"][k])), run_time=.24, rate_func=linear) for k in (2, 4, 5, 6, 8, 10)]; p8 = label("86%", 3.5, -3.55, 72, COIN, "BOLD"); self.play(FadeIn(p8, scale=.8), run_time=.35)
        # ---- why not one long step
        self.until(self.T["c1"] - .1); S = Painted(strides, a=1., s16=0., s1=0., real=0., long=0., short=0.); l1, l2 = label("16 updates", 0, 1.95, 44, COIN), label("one long step", 0, -.45, 44, INK); self.play(FadeOut(A1), FadeOut(A2), *[FadeOut(m) for m in (h, p5, p8, so)], FadeIn(S), FadeIn(l1), S.to("s16", 1.), run_time=.6); self.remove(A1, A2); self.on("c1", "1", d=-.2); self.play(FadeIn(l2), S.to("s1", 1.), run_time=.8)
        self.on("c1", "well", d=-.4); eq = plate("on this tree: about the same", 0, -2.75, 40); self.go(FadeIn(eq), t=.35); self.on("c1", "real", d=-.25); self.play(S.to("real", 1.), *[FadeOut(m) for m in (l1, l2, eq)], run_time=.6); il = tag(); self.play(FadeIn(il), run_time=.15); self.on("c1", "right", d=-.1); self.play(S.to("long", 1.), run_time=1.0)
        self.on("c1", "look", d=-.4); self.play(S.to("short", 13., rate_func=linear), run_time=2.0)
        # ---- 256
        self.until(self.T["d1"] - .05); D = Painted(turning, a=1., k=.0, pulse=0.); nm = Dialled(lambda: ("16", "32", "64", "128", "256")[int(round(D["k"] * 4))], lambda: 0, lambda: -2.75, [(s, s, COIN) for s in ("16", "32", "64", "128", "256")], 130); hd = label("updates per pile", 0, -3.55, 40, SOFT); self.play(FadeOut(S), FadeOut(il), FadeIn(D), FadeIn(nm), FadeIn(hd), run_time=.4); self.remove(S)
        self.on("d1", "256", d=-.7); self.play(D.to("k", 1.), run_time=1.1); self.on("d1", "what", d=-.1); self.play(D.to("pulse", 1.), run_time=.5)
        # ---- a hundred runs, and the one that went wrong
        self.until(self.T["e1"] - .15); H = Painted(hundred, a=1., u=0., pick=0.); nm.clear_updaters(); self.play(FadeOut(D), FadeOut(nm), FadeOut(hd), FadeIn(H), run_time=.4); self.remove(D, nm); cap = label("100 of our runs: chance of a 22", 0, -3.65, 32, SOFT); self.go(FadeIn(cap), t=.25); self.on("e1", "wonderful", d=-.4); self.play(H.to("u", 1.), run_time=1.2); self.on("e1", "pile", d=-.2); self.play(H.to("u", 2.), run_time=.7)
        self.on("e1", "look", d=-.1); self.play(H.to("pick", 1.), run_time=.4); R = PileTree(counts=RUNS["reuse256"]["counts"][0], seed=3); Lb = R.labels(); Lb[0][EIGHT].set_color(BAD); self.on("e1", "where", d=-.3); self.play(FadeOut(H), FadeOut(cap), FadeIn(R), *[FadeIn(m) for m in Lb], run_time=.45); self.remove(H); self.play(R.to("n", 32., rate_func=linear), run_time=.8); self.play(R.policy(RUNS["reuse256"]["policy"][1]), R.to("balls", 0.), run_time=.7)
        q = plate("96%", 4.7, -2.3, 84, BAD); self.play(FadeIn(q, scale=.8), run_time=.35); self.on("e1", "5", d=-.2); w = plate("5 × 3 − 7 = 8", -4.4, -2.3, 50, INK); self.go(FadeIn(w), t=.4); self.on("e1", "9", d=-.2); R.deal(RUNS["reuse256"]["counts"][1], 5); R.v["n"].set_value(0.); R.v["balls"].set_value(1.); self.play(R.to("n", 32., rate_func=linear), run_time=1.5); self.finish(END)
