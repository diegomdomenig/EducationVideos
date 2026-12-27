"""7.9, scene 4: an answer with every box ticked, and the child is asleep. What the three questions have in common."""
from kit import *

T = dict(a1=0.4, a2=9.9, a3=26.6, b1=32.2, b2=45.2, b3=53.5, c1=65.7, c2=74.4, d1=82.2, d2=91.0, d3=97.7)
END = 104.0
MUSIC = [(0, .5), (12, .3), (30, .8), (36, .4), (60, .2), (74, .5), (88, .4), (120, .3)]
STUFFED = ["“What a wonderful question!", "The moon is very far away, about", "384,000 kilometres. The trees are", "close, and so are the hedges,", "the lampposts and the cows. It's", "important to remember that the", "moon isn't following us, because", "the moon never moves.”"]


def pay(m, c, v):
    """The three boxes on the right-hand sheet, and a coin for each. n: how many are ticked."""
    a = v["a"]
    if a < .01: return
    v["cur"] > .5 and m.time % 1. < .55 and rect(c, -6.7, 2.45, .07, .6, "#4A4636", a)
    for k in range(3):
        y = 1.75 - 2.0 * k; u = clip01(v["n"] - k); tickbox(c, .22, y, .86, u, a); coin(c, 6.2, y, .46 + .12 * np.sin(np.pi * u), a * (.22 + .78 * u) * v["coins"])


def glass(m, c, v):
    """The model at its desk. It never sees the list, only the coins that come over the top. long: how far its answers have grown."""
    a, t = v["a"], m.time
    if a < .01: return
    tower(c, -4.9, .1, 2.7, t, a, warm=.5 * v["pay"]); L = 2.2 + 4.1 * v["long"]; rect(c, -2.75 + .05, 3.05 - L - .06, 2.7, L, "#000000", .4 * a); rect(c, -2.75, 3.05 - L, 2.7, L, PAPER, a); r = np.random.default_rng(5)
    for k in range(int((L - .5) / .34) + 1): y = 2.7 - .34 * k; stroke(c, [(-2.5, y), (-2.5 + 2.15 * r.uniform(.72, 1), y)], .09, "#8F897A", a)
    page(c, 4.4, .1, 3.7, 5.6, 0, a); [(tickbox(c, 3.15, 1.9 - 1.8 * k, .72, 1. * (((t * .55 + .31 * k) % 1) < .6 + .4 * v["long"]) * v["pay"], a), stroke(c, [(3.85, 2.05 - 1.8 * k), (5.85, 2.05 - 1.8 * k)], .12, "#8F897A", a), stroke(c, [(3.85, 1.7 - 1.8 * k), (5.2, 1.7 - 1.8 * k)], .12, "#8F897A", a)) for k in range(3)]
    if (q := v["frost"] * a) > .01: box(c, 4.4, .1, 4.5, 6.5, .2, "#7A86A0", .74 * q, INK, .05); [stroke(c, [(2.5 + .9 * k, -2.9), (3.9 + .7 * k, 3.1)], .10, INK, .10 * q) for k in range(4)]
    if v["pay"] > .01:
        for k in range(4): u = (t * .55 + k / 4) % 1; x, y = 2.6 - 5.8 * u, .4 + 3.6 * (u - u * u) * 1.0 + 2.2 * (1 - u) ** 2 - 1.6 * u; coin(c, x, 3.2 - 2.4 * (2 * u - 1) ** 2 * (u > .5) - .5 * (u < .5) * (1 - 2 * u), .24, a * v["pay"] * np.clip(5 * min(u, 1 - u), 0, 1))


def lengths(m, c, v):
    """Two answers, each as long as its number of characters: 2,086 and 5,778."""
    a = v["a"]
    if a < .01: return
    for x, n, u in ((-2.1, 2086, v["l0"]), (2.1, 5778, v["l1"])):
        L = n / 5778 * 6.9 * u
        if L < .05: continue
        rect(c, x - 1.95 + .06, 3.4 - L - .06, 3.9, L, "#000000", .4 * a); rect(c, x - 1.95, 3.4 - L, 3.9, L, PAPER, a); r = np.random.default_rng(n)
        for k in range(int(max(0, L - .4) / .29) + 1): y = 3.12 - .29 * k; stroke(c, [(x - 1.65, y), (x - 1.65 + 3.3 * r.uniform(.75, 1), y)], .075, "#8F897A", a)


NQ = 500; _o = np.random.default_rng(6); O1, O2 = _o.permutation(NQ), _o.permutation(NQ); NEW, OLD = "#FFD766", "#8FA3C8"
def lamps(m, c, v):
    """500 questions, one lamp each. n: the share of lamps lit in the first colour, o: in the second. seen: the list in front of the judges. mode 1: the judges look at a pair instead."""
    a, t = v["a"], m.time
    if a < .01: return
    if (q := a * v["judges"]) > .01:
        for k in range(3): tower(c, -4.9 + 4.9 * k, 2.62, 2.25, t, q, warm=.7, floors=3)
        s = v["turn"]; d = 4.75 * np.cos(np.pi * s); lift = .3 * np.sin(np.pi * s); [page(c, x, -1.55 + l, 3.9 * (1 - .1 * abs(np.sin(np.pi * s))), hh, n, q, sd, 0, tone=col, first=fr) for x, l, hh, n, sd, col, fr in ((-d, -lift, 2.9, 4, 2, "#C9D2E4", .34), (d, lift, 3.9, 11, 3, "#F1E3B4", .24))]
    if (q := a * v["grid"]) > .01:
        for i in range(NQ):
            x, y = -6.35 + .335 * (i % 25), 2.95 - .335 * (i // 25); on = O1[i] < v["n"] or O2[i] < v["o"]; col = NEW if O1[i] < v["n"] else OLD; on and glow(c, x, y, .26, col, .5 * q); disc(c, x, y, .115, col if on else "#414C68", q)


ROWS = (("complete", 4.56, 5.63), ("accurate", 4.8501, 4.00), ("to the point", 5.71, 2.80))
def bars(m, c, v):
    """Marks from 1 to 7 on three rulers. The old answers' marks stay, the new ones' slide away from them."""
    a = v["a"]; X = lambda s: -2.4 + (s - 1) * 1.4
    if a < .01: return
    for k, (_, old, new) in enumerate(ROWS):
        y = 1.75 - 2.0 * k; stroke(c, [(X(1), y), (X(7), y)], .14, "#2C3345", a); [stroke(c, [(X(s), y - .16), (X(s), y + .16)], .05, SOFT, a) for s in range(1, 8)]; u = clip01(v[f"r{k}"])
        if u > .01: z = old + (new - old) * u; col = GOLD if new > old else WRONG; stroke(c, [(X(old), y), (X(z), y)], .22, col, a); disc(c, X(z), y, .27, col, a); glow(c, X(z), y, .8, col, .5 * a)
        disc(c, X(old), y, .24, OLD, a)


def share(m, c, v):
    """What the points were for, as a hundred ticks: 90 for something being there."""
    a = v["a"]
    if a < .01: return
    for i in range(100):
        x, y = -5.85 + .74 * (i % 10), 2.75 - .64 * (i // 10); u = clip01(v["n"] * 100 - i); f = (i < 90); s = .54; box(c, x, y, s, s, .09, "#1A2030", a); frame_(c, x, y, s, s, .09, (GOLD if f else SOFT) if u > .5 else EDGE, a, .035); u > .5 and f and tick(c, x, y, .15, a, .07)


PATHS = []; _p = np.random.default_rng(8)
for k in range(260): PATHS.append((_p.uniform(-1.18, 1.18), _p.uniform(-.5, .5), _p.uniform(.55, 1.05), _p.uniform(0, 1)))
def ways(m, c, v):
    """One golden way through, and ever more red ones that end somewhere wrong. n: how many are drawn."""
    a = v["a"]
    if a < .01: return
    O = np.array([-6.2, -.2])
    for k, (th, bend, ln, ph) in enumerate(PATHS):
        u = clip01(v["n"] * len(PATHS) / 8 - k / 8) if v["n"] > 0 else 0
        if u < .02 or abs(th + .5 * bend) < .07: continue
        s = np.linspace(0, u, 14); R = 12.6 * ln * s; ang = th * .62 + bend * .6 * s + .05 * np.sin(9 * s + 6 * ph); pts = np.column_stack([O[0] + R * np.cos(ang), O[1] + R * np.sin(ang)]); stroke(c, pts, .035, WRONG, (.30 + .4 * ph) * a); u > .98 and cross(c, *pts[-1], .10, .9 * a, .05)
    q = v["gold"]; q > .01 and (stroke(c, [(O[0], O[1]), (O[0] + 11.6 * q, O[1])], .16, GOLD, a), glow(c, O[0] + 11.6 * q, O[1], 1.1, GOLD, .7 * a), disc(c, O[0] + 11.6 * q, O[1], .2, GOLD, a)); disc(c, *O, .28, INK, a)


def wide(m, c, v):
    """The fourth box, and the judge's light that opens wide again."""
    a = v["a"]; w = v["w"]
    if a < .01: return
    fog(c, m.time, 2.6, 9., .9 * w * a, "#6F7C95"); tower(c, -5.0, -.2, 2.5, m.time, a, warm=.4 + .6 * w); s = .25 + 3.6 * w; g = cairo.LinearGradient(-3.7, 0, 7.2, 0); g.add_color_stop_rgba(0, *rgb(GOLD), .5 * v["on"] * a); g.add_color_stop_rgba(1, *rgb(GOLD), .06 * v["on"] * a); c.set_source(g); c.move_to(-3.7, .1 - 0); c.line_to(7.2, -.2 + s); c.line_to(7.2, -.2 - s); c.line_to(-3.7, -.5); c.close_path(); c.fill()
    if (q := v["box"] * a) > .01: box(c, 1.9, -.2, 8.0, 1.9, .2, "#1B2130", q, GOLD, .06); tickbox(c, -1.25, -.2, 1.05, 0., q, dash=True)


class Boxes(VoiceScene):
    T, sid = T, "s04_boxes"
    def construct(self):
        L_, P_ = slab(-3.75, -.05, 6.45, 7.1), slab(3.28, -.05, 7.3, 7.1); G = Painted(pay, z=4, a=1., n=0., coins=0., cur=1.); Q = asks(1.0, 2.05, 38, 2.0); tg = small("illustration", -6.75, -3.86); q0 = big("What would you write?", -3.75, .2, 38, "#77705F")
        self.play(FadeIn(L_), FadeIn(P_), FadeIn(Q), FadeIn(G), FadeIn(tg), run_time=.45); self.on("a1", "coin", d=-.2); self.play(G.to("coins", 1.), run_time=.6); self.on("a1", "what", d=-.05); self.play(FadeIn(q0), run_time=.4)
        S_ = left(STUFFED, -6.72, 2.85, 27, .80, PENCIL, "SEMIBOLD"); self.on("a2", "what", d=-.35); self.play(FadeOut(q0), G.to("cur", 0.), run_time=.2); cue = [("what", 0), ("moon", 0), ("kilometers", 0), ("close", 0), ("lamp", 0), ("important", 0), ("moon", 1), ("never", 0)]; marks_ = {1: 1., 3: 2., 6: 3.}
        for k, (w, n) in enumerate(cue):
            self.on("a2", w, n, d=-.25 if k != 2 else -.55); self.play(FadeIn(S_[k], shift=UP * .08), run_time=.35)
            if k in marks_: self.play(G.to("n", marks_[k]), run_time=.45)
        self.until(self.T["a3"] - .15); D = Drive(cows=1., sleep=0., kid=1., mx=4.4, my=2.15, mr=.8, dim=.12, start=6.); W_ = left(STUFFED, -6.2, 2.75, 31, .66); W_[7].set_color(INK); self.swap([L_, P_, Q, G, S_, tg], [D], .5, [W_])
        self.on("a3", "last", d=-.1); arc_ = DashedVMobject(ArcBetweenPoints([2.1, 1.9, 0], [6.4, 1.3, 0], angle=-.75, color=WRONG, stroke_width=6), num_dashes=16); self.play(*[W_[k].animate.set_opacity(.45) for k in range(7)], W_[7].animate.set_color(BAD), D.to("mx", 4.75), run_time=.5); self.play(Create(arc_), run_time=.6); self.on("a3", "childs", d=-.3); self.play(D.to("sleep", 1.), run_time=1.1)
        # the study
        F = Painted(glass, a=1., long=0., pay=0., frost=0.); self.until(self.T["b1"] - .2); self.swap([D, W_, arc_], [F], .5); self.on("b1", "list", d=-.6); hid = big("the list", 4.4, .1, 52, INK); self.play(F.to("frost", 1.), FadeIn(hid), run_time=.6); self.on("b1", "enough"); self.play(F.to("pay", 1.), run_time=.5); self.play(F.to("long", 1.), run_time=self.left("b1", "2026", 0, 0.))
        s1 = source("Mahmoud et al. 2026 · medical questions"); self.on("b1", "2026", d=.1); self.play(FadeIn(s1), run_time=.4); N = Painted(lengths, a=1., l0=0., l1=0.); self.on("b1", "end", d=-.4); self.swap([F, hid], [N], .4); e0, e1 = VGroup(big("before", -5.55, 2.7, 44, SOFT), big("2,086", -5.55, 1.75, 64), big("characters", -5.55, 1.0, 34, SOFT)), VGroup(big("after", 5.65, 2.7, 44, GOLD), big("5,778", 5.65, 1.75, 64, GOLD), big("characters", 5.65, 1.0, 34, SOFT)); self.play(N.to("l0", 1.), FadeIn(e0), run_time=.5); self.play(N.to("l1", 1.), FadeIn(e1), run_time=1.3)
        # three judges, with the list and without it
        J = Painted(lamps, a=1., judges=1., grid=0., n=0., o=0., turn=0.); self.until(self.T["b2"] - .15); s2 = source("Mahmoud et al. 2026, Section 4.1"); o0, o1 = big("before", -4.75, -.7, 50, "#2F4470"), big("after", 4.75, 0, 50, "#7A5510"); [z.add_updater(lambda z, s=s: z.move_to([s * 4.75 * np.cos(np.pi * J["turn"]), (-.62 if s < 0 else -.12) + s * .3 * np.sin(np.pi * J["turn"]), 0])) for s, z in ((-1, o0), (1, o1))]; self.swap([N, e0, e1, s1], [J], .5, [o0, o1]); self.on("b2", "with", d=-.1); li = plate("with the list", 0, -1.62, 42, GOLD); self.play(FadeIn(li), run_time=.4)
        r1, r2 = big("86%", 4.55, 1.2, 130, GOLD), VGroup(big("prefer the new", 4.55, -.15, 38), big("with the list", 4.55, -.80, 38, SOFT)); self.on("b2", "preferred", d=-.3); self.play(FadeOut(o0), FadeOut(o1), FadeOut(li), J.to("judges", 0.), run_time=.2); self.play(J.to("grid", 1.), J.to("n", 60.), FadeIn(s2), run_time=.35); self.play(J.to("n", 429.), run_time=1.0); self.play(FadeIn(r1), FadeIn(r2), run_time=.4)
        self.until(self.T["b3"] - .1); self.play(FadeOut(r1), FadeOut(r2), J.to("grid", 0.), run_time=.3); J.set(n=0.); self.play(J.to("judges", 1.), FadeIn(o0), FadeIn(o1), run_time=.4); self.on("b3", "without", d=.1); li = plate("without the list", 0, -1.62, 42, BAD); self.play(FadeIn(li), run_time=.4)
        hw = [plate(z, x, .95, 38, GOLD) for z, x in (("how complete?", -4.7), ("how accurate?", 0), ("how concise?", 4.7))]
        for h, w in zip(hw, ("complete", "accurate", "concise")): self.on("b3", w, d=-.25); self.play(FadeIn(h, shift=UP * .1), run_time=.3)
        self.on("b3", "both", d=-.4); self.play(J.to("turn", 1.), run_time=1.1); self.on("b3", "couldnt", d=-.3); self.play(J.to("turn", 2.), run_time=1.1)
        self.on("b3", "what", d=-.1); wh = big("new or old?", 0, .6, 58); self.play(*[FadeOut(h) for h in hw], run_time=.25); self.play(FadeIn(wh), run_time=.4); self.until(self.T["c1"] - 1.2); self.play(Swell(wh, 1.08), run_time=.8)
        self.until(self.T["c1"] - .2); self.play(*[FadeOut(z) for z in (o0, o1, li, wh)], J.to("judges", 0.), run_time=.2); r3, r4 = big("78%", 4.55, 1.2, 130, OLD), VGroup(big("prefer the old", 4.55, -.15, 38), big("without the list", 4.55, -.80, 38, SOFT)); self.play(J.to("grid", 1.), J.to("o", 60.), FadeIn(r3), run_time=.35); self.play(J.to("o", 392.), run_time=.9); self.on("c1", "preferred", d=-.2); self.play(FadeIn(r4), run_time=.4)
        Z = Painted(bars, a=1., r0=0., r1=0., r2=0.); self.on("c1", "new", d=-.45); s3 = source("Mahmoud et al. 2026, Table 11 · scale from 1 to 7"); nm = VGroup(*[big(z, -4.85, 1.75 - 2.0 * k, 42) for k, (z, _, _) in enumerate(ROWS)]); ky = VGroup(big("before", -1.2, 3.2, 38, OLD), big("after", 1.1, 3.2, 38, INK)); X = lambda s: -2.4 + (s - 1) * 1.4
        self.swap([J, r3, r4, s2], [Z], .4, [nm, ky, s3]); vals = []
        for k, w in enumerate(("complete", "accurate", "less")): _, old, new = ROWS[k]; t2 = big(f"{new:.1f}", X(new), 1.75 - 2.0 * k - .66, 40, GOLD if new > old else BAD); t1 = big(f"{old + 1e-6:.1f}", X(old), 1.75 - 2.0 * k - .66, 40, OLD); self.on("c1", w, 1 if w == "less" else 0, d=-.35); self.play(Z.to(f"r{k}", 1.), FadeIn(t1), run_time=.5); self.play(FadeIn(t2), run_time=.25); vals += [t1, t2]
        # what the three have in common
        self.until(self.T["c2"] + 2.2); P2 = slab(-2.75, -.05, 8.1, 7.1); G2 = Painted(pay2, z=4, a=1., n=3.); Q2 = asks(-5.05, 2.05, 51, 2.1); tg2 = small("illustration", -6.75, -3.86); self.swap([Z, nm, ky, s3, *vals], [P2, Q2, G2], .5, [tg2]); com = big("in common?", 4.2, .1, 54, GOLD); self.on("c2", "common", d=-.3); self.play(FadeIn(com), run_time=.4)
        self.on("d1", "whether", d=-.1); self.play(FadeOut(com), run_time=.2); there = VGroup(*[big("is it there?", 4.2, 1.75 - 2.05 * k, 48, GOLD) for k in range(3)]); self.play(lines_in(there, .3), run_time=.8); self.on("d1", "shouldnt", d=-.9); nope = VGroup(*[big("is it wrong?", 4.2, 1.0 - 2.05 * k, 40, BAD) for k in range(3)]); st = VGroup(*[Line([2.5, 1.19 - 2.05 * k, 0], [5.9, 1.19 - 2.05 * k, 0], color=INK, stroke_width=6).set_z_index(23) for k in range(3)]); self.play(FadeIn(nope), Create(st), run_time=.4)
        H_ = Painted(share, a=1., n=0.); self.on("d1", "study", d=-.4); s4 = source("Mahmoud et al. 2026, Table 2"); self.swap([P2, Q2, G2, there, nope, st, tg2], [H_], .4, [s4]); self.play(H_.to("n", 1., rate_func=linear), run_time=.75); h1, h2 = big("90%", 4.55, 1.5, 130, GOLD), VGroup(big("of the points for", 4.55, .2, 38), big("being there", 4.55, -.4, 38, GOLD)); self.on("d1", "90", d=-.1); self.play(FadeIn(h1), FadeIn(h2), run_time=.4)
        Y = Painted(ways, a=1., n=0., gold=0.); self.on("d2", "write", d=-.7); self.swap([H_, h1, h2, s4], [Y], .5); g1 = plate("what it needs", 3.0, .55, 38, GOLD); self.play(Y.to("gold", 1.), run_time=.8); self.play(FadeIn(g1), run_time=.3); self.on("d2", "nobody", d=-.2); self.play(Y.to("n", 1., rate_func=linear), run_time=1.4); g2 = plate("ways to go wrong", -4.2, -3.35, 40, BAD); self.on("d2", "wrong", d=-.75); self.play(FadeIn(g2), run_time=.35)
        K = Painted(wide, a=1., w=0., on=.6, box=0.); self.until(self.T["d3"] - .1); self.swap([Y, g1, g2], [K], .45); self.on("d3", "box", d=-.2); self.play(K.to("box", 1.), run_time=.4); tq = big("Is all of it true?", 2.6, -.2, 58); self.on("d3", "is", d=-.05); self.play(FadeIn(tq), run_time=.4); self.on("d3", "then", d=-.1); s5 = source("The authors suspect this is the cause, but haven't proved it"); self.play(K.to("w", 1.), K.to("on", 1.), FadeIn(s5), run_time=1.4); self.finish(END)


def pay2(m, c, v):
    for k in range(3): tickbox(c, -6.0, 1.68 - 2.1 * k, 1.05, 1., v["a"])
