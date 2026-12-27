"""5.5, scene 7: the rule in symbols, and an old friend: dividing by the chance is what bricks of surprise have always done."""
from kit import *

T = dict(a1=0.5, b1=10.9, c1=22.0, d1=36.3, e1=42.8)
END = 56.7
MUSIC = [(0, .4), (10, .45), (20, .55), (24, .4), (36, .7), (39, .4), (44, .6), (56, .8)]


def two(m, c, v):
    """20 to 22 and 50 to 55 percent."""
    a = v["a"]
    for x, p in ((-3.4, .2), (3.4, .5)): h, e = 9.2 * p, .92 * p * v["g"]; glow(c, x, -2.6 + h, 1.6, INK, .15 * a); rect(c, x - 1.1, -2.6, 2.2, h, INK, .95 * a); rect(c, x - 1.1, -2.6 + h + .03, 2.2, max(e, .001), GOLD, a); stroke(c, [(x - 1.7, -2.6), (x + 1.7, -2.6)], .04, EDGE, a)


def halves(m, c, v):
    """The chance on the left, bricks on the right. s is the number of halvings, whatever the start."""
    a = v["a"]; h = 5.6 * .5 ** v["s"] * v["st"]; y = -2.9; ink(c, "#1C2130", a); c.rectangle(-4.9, y, 2.4, 5.6); c.fill(); glow(c, -3.7, y + h, 1.8, INK, .2 * a); rect(c, -4.9, y, 2.4, h, INK, .95 * a)
    if v["cut"] > .01: dashed(c, (-5.3, y + h / 2), (-2.1, y + h / 2), .06, GOLD, v["cut"] * a)
    bricks(c, 2.6, y, v["b"], 2.6, .92, a); stroke(c, [(.9, y), (4.3, y)], .04, EDGE, a)


CH = "15+7=22"; PR = [.62, .35, .71, .30, .88, .55, .66]
def strip(m, c, v):
    """An answer of seven pieces with its bricks (illustration), and the score as a tap between them and the weights."""
    a = v["a"]; g = 1.12
    for k, p in enumerate(PR):
        x = (k - 3) * g; b = -np.log2(p) * v["b"] * v["s"]
        if b > .02: thread(c, [(x, -.05 - u * 1.75) for u in np.linspace(0, 1, 8)], a * v["th"] * min(1, .15 + v["s"]), .03 + .09 * v["s"] * min(1, b / 1.2), m.time, v["th"] * v["s"])
        bricks(c, x, 1.32, -np.log2(p) * v["b"], .82, .42, a)
    if v["th"] > .01: [dial(c, x, -2.75, .62, .25 * np.sin(1.1 * m.time + 2 * k) * v["s"] * v["th"], a) for k, x in enumerate((-2.6, 0, 2.6))]


class Bricks(VoiceScene):
    T, sid = T, "s07_bricks"
    def construct(self):
        z = 50; L1 = label("slope of the average", 0, 2.35, z, INK, "BOLD"); L2 = label("=  average of", -4.4, .0, z, INK, "BOLD"); S = label("score", -.95, .0, z + 2, GOLD, "BOLD"); X = label("×", .55, .0, z, SOFT, "BOLD"); U = label("slope of chance", 3.75, .5, z - 4, INK, "BOLD"); D = label("chance", 3.75, -.75, z - 4, INK, "BOLD"); F = Line([1.2, .12, 0], [6.3, .12, 0], stroke_width=6, color=INK)
        L1.scale(1.7).move_to([0, .2, 0]); self.play(FadeIn(L1), run_time=.4); self.on("a1", "is", d=-.2); self.go(L1.animate.scale(1 / 1.25).move_to([0, 2.5, 0]), t=.6); self.on("a1", "average", 1, d=-.4); self.go(FadeIn(L2), t=.35); th = VGroup(*[VGroup(big(s, x, -2.65, 1.15, GOLD if s == "22" else INK)) for s, x in zip(("8", "105", "8", "22", "8"), (-4.4, -2.2, 0, 2.2, 4.4))]); self.on("a1", "whatever", d=-.2); self.go(FadeIn(th, lag_ratio=.25, shift=DOWN * .3), t=1.1)
        self.on("a1", "score", 1, d=-.2); self.go(FadeIn(S, scale=1.2), t=.3); self.on("a1", "times", d=-.1); self.go(FadeIn(X), t=.2); self.on("a1", "slope", 1, d=-.2); self.go(FadeIn(U), t=.3); self.on("a1", "divided", d=-.1); self.go(Create(F), t=.3); self.on("a1", "chance", 1, d=-.2); self.go(FadeIn(D, scale=1.2), t=.3)
        # ---- shares
        self.until(self.T["b1"] - .15); part = VGroup(U, F, D); self.play(*[FadeOut(x) for x in (L1, L2, S, X, th)], part.animate.scale(1.75).move_to([0, .1, 0]), run_time=.5); self.on("b1", "share", d=-.3); self.go(Indicate(D, color=GOLD), t=.6); W = Painted(two, live=False, a=0., g=0.); self.add(W); self.on("b1", "from", d=-.45); self.play(FadeOut(part), W.to("a", 1.), run_time=.35)
        n = [live(lambda x=x, p=p: f"{100 * p * (1 + .1 * W['g']):.0f}%", x, lambda p=p: -2.6 + 9.2 * p * (1 + .1 * W["g"]) + .22, 70, INK, "BOLD") for x, p in ((-3.4, .2), (3.4, .5))]; self.go(*[FadeIn(x) for x in n], t=.25); self.on("b1", "22", d=-.4); self.play(W.to("g", 1.), run_time=.8); self.on("b1", "tenth", d=-.4); e = [plate("a tenth more", x, -3.3, 42, GOLD, GOLD) for x in (-3.4, 3.4)]; self.go(*[FadeIn(x) for x in e], t=.3)
        # ---- the ruler from the first video
        self.on("b1", "ruler", d=-.4); H = Painted(halves, live=False, a=0., s=0., st=1., b=0., cut=0.); self.add(H); tt = VGroup(label("chance", -3.7, 3.05, 50, INK, "BOLD"), label("surprise", 2.6, 3.05, 50, GOLD, "BOLD")); self.play(*[FadeOut(x) for x in (*n, *e)], W.to("a", 0.), H.to("a", 1.), FadeIn(tt), run_time=.45); self.remove(W); pc = live(lambda: f"{100 * .5 ** H['s'] * H['st']:.0f}%", -6.0, lambda: -2.95 + max(5.6 * .5 ** H["s"] * H["st"] - .15, .1), 46); self.go(FadeIn(pc), t=.25)
        self.on("c1", "cut", d=-.3); self.play(H.to("cut", 1.), run_time=.2); self.play(H.to("s", 1.), H.to("b", 1.), run_time=.7); self.on("c1", "pay", d=0.); self.play(H.to("s", 2.), H.to("b", 2.), run_time=.7); self.on("c1", "surprise", d=0.); self.play(H.to("s", 3.), H.to("b", 3.), run_time=.7); self.on("c1", "matter", d=-.1); self.play(H.to("cut", 0.), H.to("st", .7), run_time=.5); one = plate("a half less, one brick more", 0, -3.52, 36, GOLD, GOLD); self.go(FadeIn(one), t=.3)
        self.on("c1", "other", d=-.2); self.play(FadeOut(one), run_time=.2); self.on("c1", "chance", 1, d=-.3); up = Arrow([-1.85, -2.2, 0], [-1.85, 1.9, 0], buff=0, stroke_width=16, color=INK, max_tip_length_to_length_ratio=.2, max_stroke_width_to_length_ratio=20); dn = Arrow([5.2, 1.9, 0], [5.2, -2.2, 0], buff=0, stroke_width=16, color=GOLD, max_tip_length_to_length_ratio=.2, max_stroke_width_to_length_ratio=20); self.play(GrowArrow(up), H.to("s", 1.), H.to("st", 1.), run_time=.8); self.on("c1", "surprise", 1, d=-.2); self.play(GrowArrow(dn), H.to("b", 1.), run_time=.8)
        self.on("c1", "so", d=-.2); t = Triangle(a=0., e0=.2); N = t.names(); self.add(t); self.play(*[FadeOut(x) for x in (tt, pc, up, dn)], H.to("a", 0.), t.to("a", 1.), FadeIn(N), run_time=.4); self.remove(H); self.play(t.to("e0", 1.), run_time=.7, rate_func=rush_from); P = Painted(lambda m, c, v: bricks(c, 4.5, -2.6, v["b"], 2.4, 1.05, v["a"]), live=False, a=0., b=2.32); self.add(P); sp = label("surprise of 22", 4.5, 2.6, 46, GOLD, "BOLD"); self.on("c1", "turn", d=-.2); self.play(P.to("a", 1.), FadeIn(sp), run_time=.35)
        z2 = [np.log(P0) + s * (EYE[0] - P0) for s in np.linspace(0, 1.6, 9)]; ps = [np.exp(q) / np.exp(q).sum() for q in z2]; self.on("c1", "brings", d=-.1)
        for q in ps[2::2]: self.play(*t.move(q), t.to("e0", 1.), t.to("t0", .0), P.to("b", float(-np.log2(q[0]))), run_time=.42, rate_func=linear)
        # ---- the name
        self.until(self.T["d1"] - .15); self.play(FadeOut(N), FadeOut(sp), P.to("a", 0.), t.to("a", 0.), run_time=.35); self.remove(t, P); fr = VGroup(label("slope of chance", 0, 0, 56, INK, "BOLD"), Line([-2.95, -.35, 0], [2.95, -.35, 0], stroke_width=6, color=INK), label("chance", 0, -1.15, 56, INK, "BOLD")).move_to([-3.9, 1.3, 0]); eq = label("=", -.25, 1.05, 70, SOFT, "BOLD"); lg = label("slope of log chance", 3.55, 1.08, 46, GOLD, "BOLD"); self.go(FadeIn(fr), t=.3); self.on("d1", "slope", d=-.2); self.go(FadeIn(eq), FadeIn(lg), t=.3); su = label("surprise  =  − log chance", 0, -2.1, 76, GOLD, "BOLD"); self.on("d1", "surprise", d=-.2); self.go(FadeIn(su, scale=.95), t=.35)
        # ---- the whole rule
        self.until(self.T["e1"] - .1); R = Painted(strip, a=0., b=1., s=1., th=0.); self.add(R); tl = VGroup(*[big(ch, (k - 3) * 1.12, .62, .98) for k, ch in enumerate(CH)]); il = tag(); self.play(*[FadeOut(x) for x in (fr, eq, lg, su)], FadeIn(il), run_time=.3); R.set(b=0.); self.play(FadeIn(tl), R.to("a", 1.), R.to("b", 1.), run_time=.6); self.on("e1", "always", d=-.3); self.play(R.to("th", 1.), run_time=.6)
        cap = lambda s, c=INK: label(s, 0, 3.15, 50, c, "BOLD"); self.on("e1", "let", d=-.3); k1 = cap("1  let the model write"); self.play(R.to("b", 0.), R.to("th", 0.), FadeIn(k1), *[FadeOut(q) for q in tl], run_time=.3); tl = VGroup(*[big(ch, (k - 3) * 1.12, .62, .98) for k, ch in enumerate(CH)]); self.play(LaggedStart(*[FadeIn(q, scale=1.3) for q in tl], lag_ratio=.35), run_time=.9)
        self.on("e1", "train", d=-.2); k2 = cap("2  train on it"); self.remove(k1); self.play(FadeIn(k2), R.to("b", 1.), R.to("th", 1.), run_time=.45); self.on("e1", "multiply", d=-.2); k3 = cap("3  times the score", GOLD); s1 = big("1", 5.6, -1.0, 1.3, GOLD); self.remove(k2); self.play(FadeIn(k3), FadeIn(s1), run_time=.3); sh = big("½", 5.6, -1.0, 1.3, GOLD); self.play(R.to("s", .5), FadeOut(s1), FadeIn(sh), run_time=.5)
        self.on("e1", "small", d=-.2); k4 = cap("4  a small step"); self.remove(k3); self.play(FadeIn(k4), R.to("s", 1.), run_time=.35); self.on("e1", "write", 1, d=-.3); k5 = cap("5  and write new ones"); new = [VGroup(*[big(ch, (k - 3) * 1.12, .62, .98) for k, ch in enumerate(w)]) for w in ("15−7=8", "15+7=22")]; self.remove(k4); self.play(FadeIn(k5), FadeOut(tl), FadeOut(sh), R.to("b", 0.), R.to("th", 0.), run_time=.25); self.play(LaggedStart(*[FadeIn(q, scale=1.3) for q in new[0]], lag_ratio=.3), run_time=.7); self.finish(END)
