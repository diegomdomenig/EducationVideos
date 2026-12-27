"""3.7, scene 5: what would you write down? A page, a rule, and the hill seen from the other side."""
from kit import *

T = dict(a1=0.4, b1=11.7, b2=18.2, c1=28.3, c2=34.8, d1=42.5, d2=51.9, e1=59.4, e2=64.6)
END = 73.0
MUSIC = [(0, .4), (10, .15), (14, .5), (32, .55), (48, .4), (58, .85), (66, .6), (78, .8)]


def book(c, x, y, w, h, a=1.):
    """An open notebook. x, y is its middle."""
    rect(c, x - w / 2 - .12, y - h / 2 - .12, w + .24, h + .24, "#6B4A2E", a)
    for s in (-1, 1):
        x0 = x - w / 2 if s < 0 else x + .03; rect(c, x0, y - h / 2, w / 2 - .03, h, "#F3EEE0", a)
        for k in range(7): stroke(c, [(x0 + .2, y + h / 2 - .62 - k * (h - .8) / 7), (x0 + w / 2 - .23, y + h / 2 - .62 - k * (h - .8) / 7)], .014, "#C9C1AC", a)
    for k in range(6): q = .06 * (6 - k); rect(c, x - q, y - h / 2, 2 * q, h, "#8C8264", .06 * a)


class Notebook(S):
    T, sid = T, "s05_notebook"
    def construct(self):
        def desk(m, c, v):
            t = m.time; x0 = 2.05
            for k in range(9):                                   # pages drift past, right to left, behind and above the book
                u = (k * 2.05 - t * v["speed"] * 1.55) % 18.4 - 9.2; idx = int((k * 2.05 - t * v["speed"] * 1.55) // 18.4) * 9 + k; page(c, u - .8, 1.25, 1.65, 2.25, 500 + idx % 400, v["pages"], lit=.0); hit = clip01(.9 - u * .9)
                if v["pages"] > .3:
                    cost = 1 - .5 * v["rule"] * hit
                    for j in range(4):
                        o = clip01(cost * 4 - j) * v["cost"] * v["pages"]
                        if o > .02: brick(c, u - .57 + j * .38, .78, .34, .24, o)
                    if v["rule"] > .5 and hit > .05: rect(c, u - .62, 2.42, .52, .09, GOLD, hit * v["rule"]); rect(c, u + .02, 1.86, .40, .09, GOLD, hit * v["rule"])
            book(c, 0, -1.55, 6.8, 3.3, v["book"])
            if v["copy"] > .01:
                q = bars(77, 7); lit = v["found"]
                for k, (i, a_, b_) in enumerate(q[:int(len(q) * v["copy"])]): rect(c, -3.15 + a_ * 2.85, -.50 - i * .36, b_ * 2.85, .15, "#4A4B52", .85)
        P = Painted(desk, live=True, speed=.8, pages=0., cost=0., book=0., copy=0., found=0., rule=0.); self.add(P); self.play(P.to("book", 1), run_time=.5); self.on("a1", "hundred", d=-.4); self.play(P.to("pages", 1), run_time=.6); self.on("a1", "surprises", d=-.4); self.play(P.to("cost", 1), run_time=.7); pay = plate("surprise costs", 5.2, -.75, 27, GOLD); self.play(FadeIn(pay), run_time=.25)
        self.on("a1", "what", d=-.1); q = label("?", 1.85, -2.35, 130, "#8A5A2B", "BOLD").set_z_index(6); self.play(FadeIn(q, scale=1.3), FadeOut(pay), run_time=.4); self.play(pop(q, 1.12, 1.0)); self.play(pop(q, 1.12, 1.0))
        # ---- a page
        self.until(self.T["b1"] - .1); self.play(FadeOut(q), run_time=.2); self.play(P.to("copy", 1), run_time=1.0, rate_func=linear); la = label("a page", -1.85, -3.72, 26, INK); self.play(FadeIn(la), run_time=.2); self.on("b1", "once", d=-.4); n1 = plate("comes by once", -5.2, -.75, 27, INK); self.play(FadeIn(n1), run_time=.3); self.on("b1", "never", d=-.2); n2 = plate("saves nothing", -5.2, -1.62, 27, WRONG); self.play(FadeIn(n2), run_time=.3)
        # ---- a rule
        self.on("b2", "rule", d=-.4); lb = label("a rule", 1.85, -3.72, 26, INK); ru = typed(["after “the”:", "expect a thing"], .42, -.72, 30, .52, "#2A2B33").set_z_index(6); self.play(FadeIn(ru), FadeIn(lb), run_time=.5); self.on("b2", "saves", d=-.4); self.play(P.to("rule", 1), run_time=.6); n3 = plate("saves a little", 5.2, -.75, 27, INK); n4 = plate("on nearly every page", 5.2, -1.58, 21, GOLD); self.play(FadeIn(n3), run_time=.3); self.on("b2", "every", d=-.3); self.play(FadeIn(n4), run_time=.3)
        # ---- only little pushes
        self.until(self.T["c1"] - .1); self.play(P.to("a", 0), *[FadeOut(m) for m in (la, lb, ru, n1, n2, n3, n4)], run_time=.4); self.remove(P)
        rg = np.random.default_rng(21); STEPS = 90; a_ = np.cumsum(np.r_[0, np.where(rg.random(STEPS) < .8, .030, -.012)]); a_ = a_ / a_[-1] * 1.55; noise = rg.normal(0, 1, STEPS); b_ = np.zeros(STEPS + 1); kick = 14
        for k in range(STEPS): b_[k + 1] = b_[k] * .90 + noise[k] * .085 + (1.35 if k == kick else 0)
        def pushes(m, c, v):
            s = v["s"]; i = int(min(s, STEPS - 1)); f = s - i
            for x, tr, col in ((-3.4, a_, GOLD), (3.4, b_, INK)):
                y = mix(tr[i], tr[i + 1], ease(0, 1, f)) - (.0); y0 = -.55; stroke(c, [(x, y0 - 1.6), (x, y0 + 2.6)], .07, "#3B4256"); stroke(c, [(x - .5, y0), (x + .5, y0)], .02, DIM); stroke(c, [(x, y0), (x, y0 + y)], .10, col, .6); light(c, x, y0 + y, .26, col)
                for j in range(6):
                    k = i - j
                    if k < 0: continue
                    dlt = tr[k + 1] - tr[k]; o = (1 - (j + f) / 6) * v["on"]; X = x + (1.15 + .42 * (j + f)); ln = np.clip(dlt * 7, -1.1, 1.1) if x > 0 else np.clip(dlt * 16, -.6, .6)
                    if abs(ln) > .06: stroke(c, [(X, y0 + y - ln / 2), (X, y0 + y + ln / 2)], .05, INK, o); q = np.sign(ln); stroke(c, [(X - .1, y0 + y + ln / 2 - .13 * q), (X, y0 + y + ln / 2), (X + .1, y0 + y + ln / 2 - .13 * q)], .05, INK, o)
        Q = Painted(pushes, a=0., s=0., on=1.); self.add(Q); h1, h2 = label("helps with many pages", -3.4, 3.0, 28, GOLD), label("helps with one odd page", 3.4, 3.0, 28, INK); tg = tag(); self.play(Q.to("a", 1), FadeIn(tg), run_time=.35); self.play(Q.to("s", 12), run_time=self.left("c2", "push", d=-.1, least=2.5), rate_func=linear); self.play(FadeIn(h1), Q.to("s", 14), run_time=.4, rate_func=linear); self.play(Q.to("s", 16), run_time=.6, rate_func=linear); self.play(Q.to("s", 24), FadeIn(h2), run_time=self.left("c2", "one", d=0, least=1.), rate_func=linear); self.play(Q.to("s", 88), run_time=self.left("c2", "others", d=.6, least=1.6), rate_func=linear)
        # ---- real text, small models
        self.until(self.T["d1"] - .1); self.play(Q.to("a", 0), *[FadeOut(m) for m in (h1, h2, tg)], run_time=.35); self.remove(Q); tr, te = np.array(FIT["read_pages"]), np.array(FIT["new_pages"]); X = lambda l: -5.6 + (l - 2.1) / 4.85 * 11.6; Y = lambda l: -2.5 + (l + 2.15) / 3.9 * 5.6
        def fit_(m, c, v):
            stroke(c, [(-5.75, -2.6), (6.2, -2.6)], .025, "#7C8496")
            for k in range(-2, 2): stroke(c, [(-5.75, Y(k)), (6.2, Y(k))], .010, "#2A3040")
            for q, col, o in ((tr, INK, v["o1"]), (te, GOLD, v["o2"])):
                e = v["to"]; k = q[:, 0] <= e; p = [(X(x), Y(y)) for x, y in q[k]]
                if e > q[0, 0]: p.append((X(e), Y(np.interp(e, q[:, 0], q[:, 1]))))
                if len(p) > 1: shine(c, p, .06, col, o); [disc(c, x, y, .085, col, o) for x, y in p[:int(k.sum())]]; light(c, *p[-1], .11, col, o)
            if v["brim"] > .01: dashes(c, (X(4.82), -2.6), (X(4.82), -2.6 + 6.0 * v["brim"]), .035, INK, .9)
        F = Painted(fit_, a=0., to=2.12, o1=0., o2=0., brim=0.); self.add(F); xl = label("pages to read", 0, -3.05, 24, SOFT); few, many = label("a few", -5.0, -3.05, 24, SOFT), label("very many", 5.4, -3.05, 24, SOFT); yl = left_of("surprise", -5.7, 3.45, 24, SOFT); sc = src("Morris et al. 2025, Figure 4, read off the figure"); tg = tag("a model with 19 million weights"); self.play(F.to("a", 1), *[FadeIn(m) for m in (xl, few, many, yl, sc, tg)], run_time=.4)
        l1 = left_of("on pages it has read", -5.35, -.72, 27, INK); l2 = left_of("on new pages", -5.35, 1.68, 27, GOLD); self.on("d1", "gave", d=-.3); self.play(FadeIn(l1), F.to("o1", 1), run_time=.35); self.play(F.to("to", 2.9), run_time=self.left("d1", "fitted", d=-.2, least=.6), rate_func=linear); self.play(F.to("to", 3.6), run_time=self.left("d1", "worse", d=-.1, least=1.2), rate_func=linear); self.play(F.to("o2", 1), FadeIn(l2), run_time=.35); self.play(F.to("to", 4.81), run_time=self.left("d1", "pages", d=.2, least=1.), rate_func=linear)
        self.on("d2", "much", d=-.4); br = plate("no longer fits", X(4.82) - 1.55, .35, 26, INK); self.play(F.to("brim", 1), FadeIn(br), run_time=.5); self.play(F.to("to", 6.92), run_time=2.0, rate_func=smooth); self.on("d2", "common", d=-.6); cm = plate("what do they have in common?", 4.0, -1.65, 26, GOLD); self.play(FadeIn(cm), run_time=.35)
        # ---- our hill again
        self.until(self.T["e1"] - .1); self.play(FadeOut(cm), FadeOut(l1), F.to("o1", .15), run_time=.4); hl = through([X(l) for l in te[:, 0]], [Y(l) + .02 for l in te[:, 1]], GOLD, 12); self.play(ShowPassingFlash(hl, time_width=.5), run_time=1.3); self.on("e1", "top", d=-.3); star = Circle(.34, stroke_color=INK, stroke_width=5).move_to([X(4.817), Y(1.62), 0]); self.play(Create(star), run_time=.5)
        # ---- two sides
        self.until(self.T["e2"] - .15); self.play(F.to("a", 0), *[FadeOut(m) for m in (xl, few, many, yl, sc, tg, l2, br, star)], run_time=.35); self.remove(F); lt = [np.interp(l, te[:, 0], te[:, 1]) for l in np.linspace(2.1, 6.92, 120)]
        def two(m, c, v):
            x = np.linspace(np.log10(5), np.log10(500), 160); hx = -6.6 + (x - x[0]) / (x[-1] - x[0]) * 6.0; hy = -1.8 + np.interp(x, FX, FY) / 9 * 4.6; shine(c, list(zip(hx, hy)), .06, GOLD, .9); stroke(c, [(-6.7, -1.9), (-.5, -1.9)], .022, "#7C8496"); u = .6 + np.linspace(0, 1, 120) * 6.0; w = -1.8 + (np.array(lt) - .55) / 1.1 * 4.0; shine(c, list(zip(u, w)), .06, GOLD, .9); stroke(c, [(.5, -1.9), (6.7, -1.9)], .022, "#7C8496")
            for k, f, o in ((0, v["p"], v["o1"]), (1, v["q"], v["o2"])): X_, Y_ = (hx, hy) if k == 0 else (u, w); light(c, np.interp(f, np.linspace(0, 1, len(X_)), X_), np.interp(f, np.linspace(0, 1, len(X_)), Y_) + .0, .16, INK, o)
        W = Painted(two, a=0., p=.02, q=.02, o1=0., o2=0.); self.add(W); c1, c2 = label("more sliders", -2.45, -2.45, 26, SOFT), label("more to read", 4.72, -2.45, 26, SOFT); ar = [Arrow(A(x, -2.36), A(x + .9, -2.36), color=SOFT, stroke_width=4, buff=0, max_tip_length_to_length_ratio=.3) for x in (-1.15, 6.05)]; ar[0].shift(LEFT * .05); ar[1].scale(.6).shift(LEFT * .13); n1, n2 = label("a curve", -3.6, 3.25, 34, INK), label("a language model", 3.6, 3.25, 34, INK); tg = tag("two different scales along the bottom"); self.play(W.to("a", 1), *[FadeIn(m) for m in (c1, c2, *ar, n1, n2, tg)], run_time=.4)
        self.play(W.to("o1", 1), run_time=.2); self.play(W.to("p", .98), run_time=self.left("e2", "dots", d=.2, least=1.2), rate_func=smooth); m1 = plate("far more sliders than dots", -3.6, -3.1, 25, GOLD); self.play(FadeIn(m1), run_time=.3); self.on("e2", "model", d=-.2); self.play(W.to("o2", 1), run_time=.2); self.play(W.to("q", .98), run_time=self.left("e2", "round", d=.4, least=1.2), rate_func=smooth); m2 = plate("far more to read than fits", 3.6, -3.1, 25, GOLD); self.on("e2", "read", d=-.4); self.play(FadeIn(m2), run_time=.3); self.close(END)
