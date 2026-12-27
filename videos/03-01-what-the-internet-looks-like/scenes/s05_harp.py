"""3.1, scene 5: why the bin won. Everything that hangs on a thread falls, and what is left is what nobody missed."""
from kit import *
from kit import _bar

T = dict(a1=0.6, a2=7.5, b1=17.9, b2=27.5, c1=36.4, d1=44.5, d2=51.3, e1=56.0, e2=66.2, f1=72.7)
END = 85.8
MUSIC = [(0, .5), (7, .45), (18, .7), (28, .5), (37, .4), (45, .6), (56, .4), (72, .55)]
r = np.random.default_rng(23); GX, GY = 5, 8; HX0, HP, VP = -6.35, .86, .88; YX = [-1.35 + .87 * k for k in range(10)]        # the pane of 2013, and the ten later years
IDX = [(i, j) for j in range(GY) for i in range(GX)]; ORPH = {3, 12, 26, 34}; HERO = 17; HK = []
for n in range(40): HK.append("bread" if n == HERO else ["words", "prize", "code", "words"][sorted(ORPH).index(n)] if n in ORPH else str(r.choice(["plain", "photo", "forum", "table", "wedding", "menu", "hose"], p=[.36, .24, .14, .1, .06, .06, .04])))
SEEN = []
for n in range(40): last = 9 if n == HERO else int(r.integers(1, 10)); SEEN.append([] if n in ORPH else [k for k in range(last + 1) if n == HERO or k == last or r.random() < .8])
YY = np.linspace(3.25, -3.05, 40)[np.argsort(np.argsort([-(3.2 - VP * j) + .01 * i for i, j in IDX]))[::1]]


def harp(m, c, v):
    """thread: how far the threads have grown (0 to 10 years).  rule: where the rule is, from 10 (newest) down to -1.  fall: the pages of 2013 that hang on a thread drop."""
    rect(c, HX0 - .55, -3.5, GX * HP + .24, 7.15, "#1A1F2B", 1); stroke(c, [(HX0 - .55, -3.5), (HX0 + GX * HP - .31, -3.5), (HX0 + GX * HP - .31, 3.65), (HX0 - .55, 3.65), (HX0 - .55, -3.5)], .025, "#A7B0C4")
    for k, x in enumerate(YX): a = .35 + .65 * (abs(v["rule"] - k) < .5); stroke(c, [(x, -3.35), (x, 3.55)], .02 + .03 * (abs(v["rule"] - k) < .5), "#8D95A9", a * .7)
    for n, (i, j) in enumerate(IDX):
        x, y = HX0 + HP * i, 3.2 - VP * j; hero = n == HERO; tie = SEEN[n]
        if tie and v["thread"] > 0:
            pts = [(x + .2, y)] + [(YX[k], YY[n] + .16 * np.sin(n * 1.7 + k)) for k in tie]; reach = v["thread"]; cut = v["fall"]; px = [pts[0]]
            for a, b, k in zip(pts, pts[1:], tie):
                f = float(np.clip(reach - k, 0, 1))
                if f > 0: px.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
                if f < 1: break
            dim = 1 - .75 * cut; shim = .5 + .22 * np.sin(m.time * 2.2 + n * 1.3); stroke(c, px, .055 if hero else .026, "#FFF6DA", (1. if hero else shim) * dim)
            for k, q in zip(tie, pts[1:]):
                if reach > k + .9:
                    new = k == tie[-1]; gone = v["rule"] < k - .3 and not new; put(c, HK[n], q[0], q[1], .56 if hero else .40, 0, .10 if gone else 1., 1.)
    for n, (i, j) in enumerate(IDX):
        x, y = HX0 + HP * i, 3.2 - VP * j; hero = n == HERO; tie = SEEN[n]; f = float(np.clip(v["fall"] * 1.5 - (i * .06 + j * .05), 0, 1)) if tie else 0.
        if f < 1: put(c, HK[n], x, y - 7 * f ** 2, .84, (1 if n % 2 else -1) * 1.1 * f, v["lit"] if tie else v["orph"], 1 - ease(.8, 1, f))


def lines(m, c, v):
    """Two pages through the years: an advert that is up for a week, and the page about bread."""
    for k, x in enumerate(RX):
        if k == 0: continue
        o = float(ease(0, 1, v["ad"] - k)); rect(c, x - .42, 1.35, .84, 1.12, "#1C212D", o); stroke(c, [(x - .42, 1.35), (x + .42, 1.35), (x + .42, 2.47), (x - .42, 2.47), (x - .42, 1.35)], .02, "#4A5268", o)
        b = float(ease(0, 1, v["bread"] - k))
        if b > 0: stroke(c, [(RX[0], -1.35), (RX[0] + (x - RX[0]) * b, -1.35)], .06, "#FFF6DA", .9); 
    for k, x in enumerate(RX):
        if k and v["bread"] > k: put(c, "bread", x, -1.35, 1.36 * float(ease(k, k + .8, v["bread"])) + .001, 0, 1, 1)


def balance(m, c, v):
    """A pair of scales. tip: 1 = the left pan is low. n: how many bread pages lie on it."""
    s, y0 = v["s"], v["y"]; c.save(); c.translate(0, y0); c.scale(s, s); a = v["tip"] * .20; L = 3.6; ca, sa = np.cos(a), np.sin(a); stroke(c, [(0, -2.9), (0, 1.3)], .12, "#8D95A9"); stroke(c, [(-1.0, -2.9), (1.0, -2.9)], .16, "#8D95A9"); stroke(c, [(-L * ca, 1.3 - L * sa), (L * ca, 1.3 + L * sa)], .11, INK)
    ink(c, INK); c.arc(0, 1.3, .15, 0, 7); c.fill()
    for q in (-1, 1):
        x, y = q * L * ca, 1.3 + q * L * sa; py = y - 2.6; stroke(c, [(x - 1.35, py), (x, y), (x + 1.35, py)], .03, "#A7B0C4"); stroke(c, [(x - 1.5, py), (x + 1.5, py)], .10, INK)
        if q < 0:
            for k in range(11):
                f = float(np.clip(v["n"] - k, 0, 1))
                if f > 0: put(c, "bread", x + (0 if v["n"] <= 1 else (-.95 + .19 * k) * min(1, v["n"] - 1)), py + .88 + 2.6 * (1 - ease(0, 1, f)), 1.6, 0 if k == 0 else .03 * np.sin(k * 2), 1, f)
        else: put(c, "words", x, py + .88, 1.6, 0, 1, v["n"] > .5)
    c.restore()


def visits(m, c, v):
    """Eleven visits, each with a copy of its own. twin: the second copy of each visit falls. thread: the copies between visits are left alone."""
    for k, x in enumerate(RX):
        a = v["on"]; rect(c, x - .50, .28, 1.0, 3.45, "#1A1F2B", a); stroke(c, [(x - .5, .28), (x + .5, .28), (x + .5, 3.73), (x - .5, 3.73), (x - .5, .28)], .02, "#59617A", a)
    t = v["thread"]
    if t > 0: stroke(c, [(RX[0], 3.05), (RX[0] + 12.0 * t, 3.05)], .07, "#FFF6DA", .95)
    for k, x in enumerate(RX):
        f = float(np.clip(v["twin"] * 1.8 - k * .08, 0, 1)); put(c, "bread", x, 3.05, 1.14, 0, 1, v["on"])
        if f < 1: put(c, "bread", x + .02, 1.93 - 3.0 * f ** 2, 1.0, .8 * f, 1 - .5 * f, v["on"] * (1 - ease(.5, 1, f)))
        put(c, ["plain", "photo", "table", "menu", "plain", "forum", "photo", "plain", "hose", "table", "plain"][k], x, .86, .98, 0, .55, v["on"])


def kinds(m, c, v):
    """Left: a machine that fills in a template, over and over. Right: one page, once on every visit."""
    a = v["a"]
    if a > 0:
        rect(c, -6.3, 1.5, 2.5, 1.5, "#3A4154", a); rect(c, -5.95, 1.34, 1.8, .2, "#12141C", a); [rect(c, -6.05 + .5 * k, 2.1, .3, .3, INK if int(m.time * 5) % 4 == k else SLATE, a) for k in range(4)]; q = m.time * 5
        for k in range(int(min(130, max(0, (m.time - v["t0"]) * 16)))): col, row = k % 13, k // 13; put(c, "wedding", -6.25 + .40 * col + .02 * row, -2.95 + .27 * row, 1.05, .05 * np.sin(k * 3.1), .92, a)
        for j in range(3): u = (q / 3 + j / 3) % 1; put(c, "wedding", -5.05 + 1.3 * u, 1.25 - 1.6 * u, .95, -.3 * u, 1, a * min(1, 5 * (1 - u)))
    if v["b"] > 0:
        n = v["b"]; P = [(1.35 + .47 * k, -2.55 + .50 * k) for k in range(11)]; k = int(min(n, 10)); f = min(1., n - k); end = P[min(k + 1, 10)] if k < 10 else P[10]; stroke(c, [P[0], *P[1:k + 1], (P[k][0] + (end[0] - P[k][0]) * f, P[k][1] + (end[1] - P[k][1]) * f)], .06, "#FFF6DA", 1)
        for j, (x, y) in enumerate(P):
            if n > j: put(c, "bread", x, y, 1.75 * float(ease(j, j + .8, n)) + .001, 0, 1)


HP_ = [(r.uniform(-6.2, -.9), 0, r.uniform(-.6, .6)) for _ in range(150)]; HP_ = [(-3.6 + 2.6 * np.sqrt(1 - k / 150) * np.sin(k * 2.4) * 1.0, -2.55 + 4.2 * k / 150, q[2]) for k, q in enumerate(HP_)]


def heaps(m, c, v):
    g = v["gone"]
    for k, (x, y, a) in enumerate(HP_):
        f = float(np.clip(g * 1.7 - (150 - k) / 150 * .7, 0, 1))
        if f < 1 and k: put(c, "wedding", x - 5 * f ** 2, y + 1.2 * f, 1.25, a - 2 * f, 1, v["on"] * (1 - ease(.6, 1, f)))
    put(c, "wedding", -3.6, -2.45, 1.25, 0, 1, v["on"])
    for k in range(9): put(c, "bread", 2.7 + .42 * (k % 5) + .2 * (k // 5), -2.4 + .75 * (k // 5) + .06 * (k % 5), 1.5, .05 * np.sin(k * 2.2), 1 - .85 * v["fade"] * (k > 0), v["on"])


class Harp(VoiceScene):
    T, sid = T, "s05_harp"
    def construct(self):
        H = Painted(harp, thread=0., rule=12., fall=0., lit=1., orph=1.); self.add(H); ill = tag(); yl = VGroup(label("2013", HX0 + 1.75, -3.90, 26, INK), *[label(str(y), x, -3.90, 21, SOFT) for x, y in zip(YX, YEARS[1:])]); self.play(FadeIn(yl), FadeIn(ill), run_time=.3)
        self.on("a1", "never"); self.play(H.to("lit", .15), run_time=.4); self.on("a1", "if", d=-.1); self.play(H.to("lit", 1.), run_time=.4); self.on("a1", "came"); self.play(H.to("thread", 10., rate_func=linear), run_time=1.6); self.on("a1", "old", d=-.2); self.play(H.to("lit", .15), run_time=.5)
        # ---- the advert and the bread
        self.until(self.T["a2"] - .25); L = Painted(lines, live=False, ad=0., bread=0.); big = VGroup(*[label(str(y), x, -3.2, 27, SOFT) for x, y in zip(RX, YEARS)]); ad, br = sheet10("words", .66, RX[0], 1.95), sheet10("bread", .66, RX[0], -1.35)
        self.play(H.to("_o", 0.), FadeOut(yl), FadeIn(L), FadeIn(big), FadeIn(ad), FadeIn(br), run_time=.45); self.on("a2", "no", d=-.1); self.play(L.to("ad", 11., rate_func=linear), run_time=1.2); sl = plate("never seen again: stays on the stack", 1.3, 3.2, 30); self.on("a2", "stays"); self.play(FadeIn(sl), run_time=.35)
        self.on("a2", "page"); self.play(br.animate(rate_func=there_and_back).scale(1.12), run_time=.5); self.on("a2", "next", d=-.3); self.play(L.to("bread", 2., rate_func=linear), run_time=.6); self.on("a2", "year", 1, -.3); self.play(L.to("bread", 11., rate_func=linear), run_time=1.0); sb = plate("seen again and again: into the bin", 1.3, .05, 30); self.play(FadeIn(sb), run_time=.3); self.on("a2", "bin"); self.play(br.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 4.5).rotate(-.5), run_time=.6); self.remove(br)
        # ---- the whole year
        self.until(self.T["b1"] - .1); H.set(lit=1., rule=12., thread=0.); self.play(FadeOut(L), FadeOut(big), FadeOut(ad), FadeOut(sl), FadeOut(sb), H.to("_o", 1.), FadeIn(yl), run_time=.45); self.play(H.to("thread", 10., rate_func=linear), run_time=1.3); self.on("b1", "rule"); self.play(H.to("rule", -1., rate_func=linear), run_time=self.left("b1", "out", 0, .1)); self.play(H.to("fall", 1.), run_time=1.6); self.on("b1", "whatever"); self.play(H.to("orph", .55), run_time=.8)
        # ---- what the team saw
        self.until(self.T["b2"] - .1); a = [sheet10(k, 1.0, x, y).rotate(q) for k, x, y, q in (("prize", -5.55, .55, .05), ("words", -3.72, -.75, -.04), ("code", -1.9, .55, .03))]; b = [sheet10(k, 1.0, x, y).rotate(q) for k, x, y, q in (("forum", 1.9, .55, -.03), ("table", 5.55, .55, .04), ("bread", 3.72, -.75, .02))]; la, lb = label("on the stack", -3.4, 2.9, 38), label("in the bin", 3.4, 2.9, 38)
        self.play(H.to("_o", 0.), FadeOut(yl), FadeIn(la), FadeIn(lb), LaggedStart(*[FadeIn(q, shift=UP * .3) for q in b], lag_ratio=.15), run_time=.8)
        for q, w in zip(a, ("adverts", "jumbled", "badly")): self.on("b2", w, d=-.3); self.play(FadeIn(q, shift=UP * .3), run_time=.4)
        # ---- counting once
        self.until(self.T["c1"] - .1); B = Painted(balance, live=False, s=1.12, y=.6, tip=.8, n=0.); self.play(*[FadeOut(q) for q in (*a, *b, la, lb)], FadeIn(B), run_time=.45); self.play(B.to("n", 1.), run_time=.6); self.on("c1", "counts", d=-.3); one = VGroup(label("once", -4.05, 2.75, 40), label("once", 4.05, 2.75, 40)); self.play(FadeIn(one[0]), run_time=.3); self.on("c1", "so", d=-.1); self.play(B.to("tip", 0.), FadeIn(one[1]), run_time=.9)
        # ---- another way
        V = Painted(visits, live=False, on=0., twin=0., thread=0.); self.until(self.T["d1"] - .15); self.play(FadeOut(one), B.to("s", .74), B.to("y", -1.55), run_time=.6); self.add(V); self.play(V.to("on", 1.), run_time=.4); self.on("d1", "copies", d=-.1); self.play(V.to("twin", 1.), run_time=1.3); self.on("d1", "left"); self.play(V.to("thread", 1., rate_func=linear), B.to("n", 11., rate_func=linear), run_time=1.5); self.play(B.to("tip", 1.), run_time=.7)
        # ---- the paper's curves
        self.until(self.T["d2"] - .15); C = Chart(360, 42, 49.2, (0, 100, 200, 300), (44, 46, 48), "text read, in billions of tokens", box=(-5.4, -2.45, 3.1, 2.75)); X = [32, 45, 60, 80, 110, 150, 190, 230, 270, 310, 350]; each = C.curve(X, [42.6, 43.8, 44.7, 45.3, 45.7, 46.2, 46.55, 47.3, 47.75, 48.3, 48.5], INK, 9); allv = C.curve(X, [42.0, 42.9, 43.6, 44.2, 45.0, 45.4, 45.7, 45.9, 46.1, 46.35, 46.4], "#8D95A9", 9); src = source("after Penedo et al. 2024, Figure 5"); e = C.at(350, 0)[0] + .25
        self.play(FadeOut(B), FadeOut(V), FadeOut(ill), FadeIn(C.axes), FadeIn(src), run_time=.4); self.play(Create(each), Create(allv), run_time=1.7, rate_func=linear); n1, n2 = typed(["each visit", "by itself"], e, C.at(0, 48.5)[1] + .10, 30, .42, weight="BOLD"), typed(["everything", "at once"], e, C.at(0, 46.4)[1] + .10, 30, .42, SOFT, "SEMIBOLD"); self.play(FadeIn(n1), FadeIn(n2), run_time=.3)
        # ---- two kinds of copy
        self.until(self.T["e1"] - .1); K = Painted(kinds, a=0., b=0., t0=99.); self.play(*[FadeOut(q) for q in (C.axes, each, allv, src, n1, n2)], FadeIn(ill), run_time=.4); rd = plate("my reading", 0, 3.35, 30, SOFT); two = VGroup(sheet10("wedding", 1.7, -3.3, -.2), sheet10("bread", 1.7, 3.3, -.2)); self.play(FadeIn(two[0]), FadeIn(two[1]), run_time=.4); self.on("e1", "reading"); self.play(FadeIn(rd), run_time=.3); self.on("e1", "different", d=-.2); self.play(two[0].animate(rate_func=there_and_back).shift(UP * .2), two[1].animate(rate_func=there_and_back).shift(UP * .2), run_time=.8)
        self.on("e1", "605" if False else "60", d=-.2); self.add(K); K.v["t0"].set_value(K.time + .2); self.play(FadeOut(two[0]), K.to("a", 1.), run_time=.4); self.on("e2", "page"); self.play(FadeOut(two[1], run_time=.4), K.to("b", 11., rate_func=linear), K.to("a", .35), run_time=self.left("e2", "somebody")); self.on("e2", "worth"); up = plate("somebody kept it up", 3.2, -3.25, 28); self.play(FadeIn(up), run_time=.35)
        # ---- the team's guess, and a later study
        self.until(self.T["f1"] - .1); Q = Painted(heaps, live=False, on=1., gone=0., fade=0.); self.play(K.to("_o", 0.), FadeOut(up), FadeOut(rd), FadeIn(Q), run_time=.4); src = source("Penedo et al. 2024"); self.play(FadeIn(src), run_time=.3); self.on("f1", "clearing", d=-.1); self.play(Q.to("gone", 1.), run_time=1.3); g1 = plate("clearing these helps", -3.6, 2.6, 32); self.play(FadeIn(g1), run_time=.3); self.on("f1", "small", d=-.4); g2 = plate("clearing these can do harm", 3.4, 2.6, 32); self.play(Q.to("fade", 1.), FadeIn(g2), run_time=.8)
        self.on("f1", "and", 1, -.15); s2 = source("Fang et al. 2025"); st = []
        for k, (kd, x, n) in enumerate((("table", -5.2, 1), ("photo", -1.75, 3), ("plain", 1.75, 6), ("bread", 5.0, 9))):
            g = VGroup(*[sheet10(kd if kd in KINDS else "plain", .98, x + .09 * (n - 1 - q) - .2, -.4 + .11 * (n - 1 - q)) for q in range(n)]); st.append(g)
            if kd in ("photo", "plain"): z = g[-1]; z.add(VGroup(*[_bar(z.get_center()[0], z.get_center()[1] + 1.0 - .3 * i, 1.8, .12, o=.6) for i in range(8)]))
        self.play(FadeOut(Q), FadeOut(g1), FadeOut(g2), FadeOut(src), FadeIn(s2), LaggedStart(*[FadeIn(g, shift=UP * .2) for g in st], lag_ratio=.2), run_time=1.0); ax = VGroup(Arrow(A(-5.8, -2.75), A(5.9, -2.75), buff=0, color=SOFT, stroke_width=5, max_tip_length_to_length_ratio=.03), label("more copies, and better on average", 0, -3.3, 30, SOFT)); self.on("f1", "pages"); self.play(GrowArrow(ax[0]), FadeIn(ax[1]), run_time=.9); self.play(*[g.animate.set_opacity(o) for g, o in zip(st, (.35, .55, .8, 1.))], run_time=.8); self.finish(END)
