"""7.5, scene 4: the third price, what it paid for, and what lies under it."""
from kit import *

T = dict(a1=0.5, b1=20.5, c1=29.4, d1=50.1, e1=56.0)
END = 72.1
MUSIC = [(0, .45), (12, .55), (20.5, .7), (29.5, .45), (44.5, .6), (51.5, .1), (55.5, .8), (63.5, .5)]
def referee(m, c, v):
    a, t = v["a"], m.time
    for k, x in enumerate((-5.75, -3.5, -1.25)): person(c, x, -3.1 + .04 * np.sin(1.3 * t + k), 1.45 if k == 1 else 1.2, "#D3DBEA" if k == 1 else "#5F6A83", a)
    poly(c, [(-3.8, .32), (-3.1, .32), (-3.5, -.45)], "#EFEBE0", a * v["say"])


NC, NR = 32, 16
def chips(m, c, v):
    """512 chips at work."""
    a, t = v["a"], m.time
    for i in range(NC):
        for j in range(NR):
            k = j * NC + i; f = sm(v["on"] * (NC + 14) / 6 - (i + .5 * ((j * 7) % 5)) / 6)
            if f < .01: continue
            x, y = (i - (NC - 1) / 2) * .415, .82 + (j - (NR - 1) / 2) * .315; h = .5 + .5 * np.sin(2.6 * t + .9 * np.sin(k * 12.9898) * 6); rect(c, x - .175, y - .125, .35, .25, "#39435C", a * f); rect(c, x - .115, y - .08, .23, .16, mixed(rgb("#6B5A2A"), rgb(GOLD), h * v["run"]), a * f)
    box(c, 0, -2.02, 13.1, .13, .06, "#39435C", a); e = 13.1 * v["run"] * v["hr"]
    if e > .15: box(c, -6.55 + e / 2, -2.02, e, .13, .06, GOLD, a)


BX = np.cumsum([0, 202, 10, 82]) / 294 * 12.8 - 6.4
def runs(m, c, v):
    """The sum of $294,000 as a bar, and below it R1's own way from V3 to R1."""
    a, t = v["a"], m.time; cols = ("#8D7A3F", "#6B6A5A", GOLD)
    for k in range(3 if v["bar"] > .01 else 0): x0, x1 = BX[k] + .03, BX[k + 1] - .03; hot = v["two"] if k == 2 else 1 - .55 * v["two"]; box(c, (x0 + x1) / 2, 2.85, x1 - x0, 1.0, .05, mixed(rgb("#4B4633"), rgb(GOLD), hot * (1 if k != 1 else .5)), a * v["bar"])
    if v["chat"] > .01:
        o = a * v["chat"]; person(c, 5.0, -2.9, 1.7, "#A9B4CC", o); person(c, 2.7, -3.1, 1.2, "#5F6A83", o); person(c, .9, -3.2, 1.0, "#5F6A83", o)
        for k, (x, y, w, h, l) in enumerate(((2.5, .75, 3.8, 1.0, False), (-1.8, -.45, 4.6, 1.3, True), (-3.9, -2.4, 4.0, 1.2, True))):
            f = sm(v["say"] * 4 - k)
            if f > .01: bubble(c, x, y + .06 * np.sin(1.2 * t + k), w, h, l, "#39435C" if l else "#6B5A2A", o * f, 2 if k else 1)
    L1, L2, o = 2.05, -1.62, a * v["way"]
    if o > .01:
        crate(c, -5.72, L1, .98, o, t)
        if (f := v["ex"]) > .01:
            arrow(c, (-4.2, L1), (-3.55, L1), .11, SOFT, o * f)
            for k in range(3): bars_page(c, -2.72 + .22 * k, L1 + .16 - .16 * k, 1.42, 1.95, 7, o * f, seed=k, shown=sm(v["ex"] * 1.2))
        if (f := v["pr"]) > .01:
            arrow(c, (-1.4, L1), (-.75, L1), .11, SOFT, o * f)
            for k in range(9): pipe(c, -.36 + .29 * k, L1 - 1.0, .26, (.26 + 1.75 * (k / 8) ** 1.2) * (.92 + .08 * np.sin(2 * t + k)), o * sm(f * 3 - k / 4.5))
        if (f := v["ga"]) > .01:
            arrow(c, (2.3, L1), (2.95, L1), .11, SOFT, o * min(1, 2 * f))
            for k in range(14 if v["fly"] > .01 else 0): bars_page(c, 3.42 + .53 * (k % 7), L1 + .53 - 1.06 * (k // 7), .46, .92, 6, .3 * o, "#FFF0B0", seed=k)          # they stay behind, dim
            for k in range(14):
                p = (3.42 + .53 * (k % 7), L1 + .53 - 1.06 * (k // 7)); q = (-2.80 + .055 * k, L2 + .46 - .068 * k); u = sm(v["fly"] * 1.9 - .9 * k / 14); z = (p[0] + (q[0] - p[0]) * u ** 2, p[1] + (q[1] - p[1]) * (1 - (1 - u) ** 3)); bars_page(c, z[0], z[1], .46 + .80 * u, .92 + .72 * u, 6, o * sm(f * 3 - k / 7), "#FFF0B0", seed=k)
        if (f := v["b2"]) > .01: crate(c, -5.72, L2, .98, o * f, t); arrow(c, (-4.2, L2), (-3.55, L2), .11, SOFT, o * f)
        if (f := v["ju"]) > .01: arrow(c, (-1.3, L2), (-.6, L2), .11, SOFT, o * f); judge(c, .65, L2, 2.35, t, f, o * f)
        if (f := v["r1"]) > .01: arrow(c, (1.85, L2), (2.55, L2), .11, SOFT, o * f); glow(c, 4.75, L2, 3.2, "#E9BE52", .4 * o * f); box(c, 4.75, L2, 3.9, 2.2, .16, "#2A2618", o * f, GOLD, .09)


HS = .286
def slab(c, x, y, w, h, top, front, a=1.):
    if a < .01: return
    d = .16; poly(c, [(x - w / 2, y + h), (x - w / 2 + 3 * d, y + h + d), (x + w / 2 + 3 * d, y + h + d), (x + w / 2, y + h)], top, a); poly(c, [(x + w / 2, y + h), (x + w / 2 + 3 * d, y + h + d), (x + w / 2 + 3 * d, y + d), (x + w / 2, y)], rgb(front) * .6, a); rect(c, x - w / 2, y + .012, w, h - .024, front, a)
def lid(m, c, v):
    """Every slab is as thick as the golden one: $294,000. Nineteen of them are V3's price."""
    a, t = v["a"], m.time; x, w, y0 = -2.45, 7.7, -3.28; y = y0 + HS * 19 + v["up"] + .035 * np.sin(1.5 * t) * (v["up"] > .02); glow(c, x, y, 3.6, "#E9BE52", (.35 + .25 * v["sh"]) * a)
    for k in range(19):
        f = sm(v["go"] * 5.2 - k * .22)
        if f < .01: continue
        s = -1 if k % 2 else 1; slab(c, x + s * 13 * (1 - f), y0 + HS * k, w, HS, "#79859F", mixed("#000000" if 0 else rgb("#39435C"), rgb("#59657F"), .5 + .5 * np.sin(.9 * t - .5 * k)), a)
    slab(c, x, y, w, HS, "#FFF3C4", GOLD, a)
    if v["q"] > .01:
        for k in range(4): dashed(c, [(x - w / 2, y0 + 1.2 * k), (x + w / 2, y0 + 1.2 * k)], .045, SOFT, a * v["q"] * (.3 + .3 * np.sin(2.2 * t - k)))


class Lid(Story):
    T, sid = T, "s04_lid"
    def construct(self):
        C = card(3, -3.9, 2.25, 1.22); D = Deck(run_off, t=0., old=0., hit=0.); D.card = C; D.set(lit=.75); self.add(D, C); self.play(D.to("a", 1.), FadeIn(C), run_time=.4); self.play(D.to("t", 1.), run_time=.7); self.play(D.to("t", 2.), run_time=1.0)
        self.on("a1", "came", d=-.2); self.play(D.to("px", -FAR * .82), D.to("t", 3.), D.to("old", 1.), C.animate.move_to([-4.3, 2.25, 0]), run_time=1.6); nm = VGroup(label("Nature", 3.0, 2.55, 60, INK, "BOLD"), label("September 2025", 3.0, 1.82, 38, SOFT)); self.play(D.to("hit", 1.), FadeIn(nm), run_time=.5)
        # ---- a referee asks, the lab adds a table
        self.on("a1", "before", d=-.2); R = Painted(referee, a=0., say=0.); self.add(R); s1 = source("Nature, peer review file and supplement"); self.play(FadeOut(D), FadeOut(nm), FadeOut(C), R.to("a", 1.), FadeIn(s1), run_time=.5); self.remove(D, C); rl = label("the referees", -3.3, 3.0, 46, INK, "BOLD"); self.go(FadeIn(rl)); self.on("a1", "one", d=-.2)
        sp = VGroup(RoundedRectangle(width=6.5, height=2.3, corner_radius=.14, stroke_width=0, fill_color="#EFEBE0", fill_opacity=1).move_to([-3.45, 1.4, 0]), typed(["“including cost of RL and", "all the stages of", "R1-zero and R1”"], -6.2, 1.90, 33, .66, PENCIL, "BOLD")).set_z_index(9); self.play(FadeIn(sp), R.to("say", 1.), run_time=.5)
        self.on("a1", "table", d=-.4); rows = [("DeepSeek-R1-Zero", "$202K"), ("SFT data creation", "$10K"), ("DeepSeek-R1", "$82K"), ("Total", "$294K")]; P = VGroup(sheet(6.0, 5.6).move_to([3.6, .15, 0]), typed(["Training costs of DeepSeek-R1"], .95, 2.28, 27, 1, "#4B4A4C")).set_z_index(8); TB = VGroup()
        for k, (l, r) in enumerate(rows): y = 1.2 - .95 * k - (.25 if k == 3 else 0); q = typed([l], .95, y, 28 if k < 3 else 36, 1, PENCIL, "BOLD" if k == 3 else "SEMIBOLD"); p = typed([r], 0, y, 33 if k < 3 else 44, 1, PENCIL, "BOLD"); p.shift(RIGHT * (6.3 - p.get_right()[0])); TB.add(VGroup(q, p))
        TB.set_z_index(10); ln = Line([.95, -1.16, 0], [6.3, -1.16, 0], color=PENCIL, stroke_width=4).set_z_index(10); self.play(FadeIn(P, shift=UP * .3), run_time=.4); self.play(LaggedStart(*[FadeIn(q) for q in TB[:3]], lag_ratio=.4), run_time=.9); self.play(FadeIn(ln), FadeIn(TB[3]), run_time=.3); h = highlight(P[1], "#F2D36B", .85).set_z_index(9); P[1].set_z_index(11); self.on("a1", "training", d=-.2); self.play(swipe(h), run_time=.7)
        # ---- 512 chips
        self.w("b1", -.1); K = Painted(chips, a=0., on=0., run=0., hr=0.); self.add(K); self.play(*[FadeOut(q) for q in (R, sp, rl, P, TB, ln, h)], K.to("a", 1.), run_time=.5); self.remove(R); hrs = lambda: int(round(198 * K["hr"])); big = 40
        self.play(K.to("on", 1.), run_time=1.6); self.on("b1", "512", d=-.2); l1 = label("512 chips", -5.25, -2.95, big, INK, "BOLD"); self.go(FadeIn(l1)); l2 = live(lambda: f"×  {hrs()} hours", -1.75, -2.95, big, INK, "BOLD", [f"×  {n} hours" for n in range(199)]); self.play(K.to("run", 1.), FadeIn(l2), run_time=.3); self.play(K.to("hr", 1.), run_time=1.5); self.on("b1", "which", d=.2); l3 = label("×  $2", 1.35, -2.95, big, INK, "BOLD"); self.go(FadeIn(l3)); self.on("b1", "about", 1, -.1); l4 = label("≈  $200,000", 4.55, -2.95, big, GOLD, "BOLD"); self.go(FadeIn(l4))
        # ---- the second run
        self.w("c1", -.1); N = Painted(runs, a=0., bar=1., two=0., chat=0., say=0., way=0., ex=0., pr=0., ga=0., fly=0., b2=0., ju=0., r1=0.); self.add(N); bl = VGroup(label("R1-Zero", (BX[0] + BX[1]) / 2, 2.70, 40, INK, "BOLD"), label("R1", (BX[2] + BX[3]) / 2, 2.68, 46, PENCIL, "BOLD")).set_z_index(4); tg = tag(); self.play(*[FadeOut(q) for q in (K, l1, l2, l3, l4, s1)], N.to("a", 1.), FadeIn(bl[0]), FadeIn(tg), run_time=.5); self.remove(K)
        self.on("c1", "second", d=-.2); self.play(N.to("two", 1.), FadeIn(bl[1]), N.to("chat", 1.), run_time=.5); self.play(N.to("say", 1.), run_time=2.0, rate_func=linear)
        self.on("c1", "r1", 1, -.1); mx = VGroup(sheet(11.6, 4.3).move_to([0, -.85, 0]), typed(["Let x be the number of coins. Then", "3x + 5 = 20, 所以 x = 5. Wait, 检查一下:", "3 · 5 + 5 = 20, 对的. So the answer", "is 5. 但是 maybe we should also try"], -5.3, .45, 40, .82, PENCIL, "SEMIBOLD")).set_z_index(8); self.play(N.to("chat", 0.), FadeIn(mx[0]), run_time=.4); self.play(LaggedStart(*[FadeIn(q) for q in mx[1]], lag_ratio=.35), run_time=1.8)
        self.on("c1", "went", d=-.3); self.play(FadeOut(mx), N.to("bar", 0.), FadeOut(bl), run_time=.35); self.play(N.to("way", 1.), run_time=.35); L1, L2 = 2.05, -1.62; v3 = VGroup(*[label("V3", -5.72, y - .21, 58, INK, "BOLD") for y in (L1, L2)]).set_z_index(5); cap = lambda s, x, y: label(s, x, y, 35, INK); self.go(FadeIn(v3[0]), t=.25); LB = VGroup(cap("worked examples", -2.65, .42), cap("practice", .85, .42), cap("good answers", 4.95, .42), cap("start again", -5.6, -3.28).scale(.9), cap("good answers", -2.35, -3.28), cap("judge", .65, -3.28))
        self.on("c1", "worked", d=-.3); self.play(N.to("ex", 1.), FadeIn(LB[0]), run_time=.5); self.on("c1", "practice", d=-.3); self.play(N.to("pr", 1.), FadeIn(LB[1]), run_time=.7); self.play(N.to("ga", 1.), FadeIn(LB[2]), run_time=.6); self.on("c1", "v3", 1, -.4); self.play(N.to("b2", 1.), FadeIn(v3[1]), FadeIn(LB[3]), run_time=.5); self.on("c1", "good", d=-.3); self.play(N.to("fly", 1.), LB[2].animate.set_opacity(.4), FadeIn(LB[4]), run_time=1.3); self.on("c1", "judge", d=-.3); r1 = label("R1", 4.75, L2 - .56, 112, GOLD, "BOLD").set_z_index(6); self.play(N.to("ju", 1.), FadeIn(LB[5]), run_time=.5); self.play(N.to("r1", 1.), FadeIn(r1), run_time=.5)
        # ---- the lid
        self.w("d1", -.1); Q = Painted(lid, a=0., go=0., up=.0, sh=0., q=0.); self.add(Q); lr = VGroup(label("$294,000", 4.65, 2.12, 60, GOLD, "BOLD")); self.play(*[FadeOut(q) for q in (N, v3, LB, r1, tg)], run_time=.35); self.remove(N); self.play(Q.to("a", 1.), FadeIn(lr), run_time=.4); self.on("d1", "something", d=-.2); qm = label("?", -2.45, -1.7, 190, INK, "BOLD"); self.play(Q.to("q", 1.), FadeIn(qm), run_time=.6)
        self.w("e1", -.1); ti = label("the base model, V3", -2.45, -.9, 50, INK, "BOLD").set_z_index(6); self.play(FadeOut(qm), Q.to("q", 0.), run_time=.4); self.on("e1", "v3", d=-.8); src = source("arXiv:2412.19437, page 5; Nature, supplement"); self.play(Q.to("go", 1.), run_time=1.9, rate_func=linear); lv = VGroup(label("$5,576,000", 4.65, .55, 50, INK, "BOLD"), label("19 times", 4.62, -1.0, 76, GOLD, "BOLD"), label("as much", 4.62, -2.0, 76, GOLD, "BOLD")); self.go(FadeIn(lv[0]), FadeIn(ti), FadeIn(src), t=.3); self.play(FadeIn(lv[1:], scale=1.15), run_time=.4)
        self.on("e1", "top", d=-.3); self.play(Q.to("sh", 1.), Q.to("up", .30), lr.animate.shift(UP * .30), run_time=.7); self.on("e1", "put", d=-.2); self.play(Q.to("up", 0.), lr.animate.shift(DOWN * .30), run_time=.9); self.finish(END)
