"""5.6, scene 7: ask the same question eight times. The group's own average is what to expect."""
from kit import *

T = dict(a1=0.5, b1=11.7, b2=25.3, c1=32.6, d1=50.5, d2=59.6)
END = 68.0
MUSIC = [(0, .4), (9, .25), (11, .6), (22, .4), (30, .35), (33, .5), (44, .75), (50, .4), (57, .8), (63, .6)]
Q = ("2 + 3", "17 × 24", "6 × 7", "38 × 46", "48 ÷ 6"); RATE = (.97, .22, .70, .12, .80); QX = [-5.4 + 2.7 * k for k in range(5)]
EX = [-5.6 + 1.6 * k for k in range(8)]; HIT = (2, 5)
CO = (("average", "for all", 70.7), ("2 answers", "each", 74.2), ("4 answers", "each", 77.9))


def ripple(c, m, x0, x1, y, a, w=.075): pts = [(x, y + .03 * np.sin(3 * x + 2.4 * m.time)) for x in np.linspace(x0, x1, max(4, int((x1 - x0) * 8)))]; stroke(c, pts, w * 2.8, WATER, .2 * a); stroke(c, pts, w, WATER, a)
def questions(m, c, v):
    """How often the model gets each question right. one: a single line for all. own: every question has its own"""
    a = v["a"]; H = 4.6
    for k, (x, r) in enumerate(zip(QX, RATE)): f = float(np.clip(3 * v["g"] - .5 * k, 0, 1)); h = H * r * f * (2 - f); rect(c, x - .95, -2.15, 1.9, h, INK, .92 * a); c.set_dash([.1, .1]); ink(c, SOFT, .4 * a); c.set_line_width(.03); c.rectangle(x - .95, -2.15, 1.9, H); c.stroke(); c.set_dash([])
    if v["one"] > .01: ripple(c, m, -6.6, 6.6, -2.15 + H * np.mean(RATE), v["one"] * a)
    if v["own"] > .01: [ripple(c, m, x - 1.15, x + 1.15, -2.15 + H * (np.mean(RATE) + (r - np.mean(RATE)) * v["own"]), v["own"] * a) for x, r in zip(QX, RATE)]


def group(c, m, xs, y, H, hits, a, w, arr=1., wide=1.2, grow=1., scale=.6):
    """Answers as columns of 1 or 0, their average as the water line, and the push that is left."""
    avg = len(hits) / len(xs)
    for k, x in enumerate(xs):
        win = k in hits; h = H * grow if win else 0; yy = y + avg * H
        rect(c, x - wide / 2, y, wide, max(h, .02), "#FFDF6B", a * (.95 if w < .01 else .25)); stroke(c, [(x - wide / 2, y), (x + wide / 2, y)], .05, SOFT, a)
        if win and w > .01 and h > avg * H: rect(c, x - wide / 2, yy, wide, h - avg * H, "#FFDF6B", .95 * a)
        if not win and w > .01 and avg > 0: rect(c, x - wide / 2, y, wide, avg * H * w, WRONG, .85 * a)
        d = (1 if win else 0) - avg
        if arr > .01 and abs(d) > .01: arrow(c, (x, yy), (x, yy + d * H * arr * .93), .13, BG, a, .42)
    if w > .01: ripple(c, m, xs[0] - wide * .75, xs[0] - wide * .75 + (xs[-1] - xs[0] + 1.5 * wide) * w, y + avg * H, a)


def eight(m, c, v): group(c, m, EX, -2.35, 4.2, HIT if v["g"] > .01 else (), v["a"], v["w"], v["arr"], 1.2, v["g"]) if v["a"] > .01 else None
def extremes(m, c, v):
    if v["a"] > .01: xs = [-5.55 + 1.05 * k for k in range(8)]; group(c, m, xs, .55, 2.2, range(8), v["a"], v["w"], 1., .8); group(c, m, xs, -2.6, 2.2, (), v["a"], v["w"], 1., .8)


def results(m, c, v):
    """Win rates from the paper, on a scale from 0 to 100."""
    a = v["a"]; y0, H = -2.35, 5.3
    if a < .005: return
    stroke(c, [(-1.5, y0), (6.8, y0)], .035, SOFT, a); dashed(c, (-1.5, y0 + .5 * H), (6.8, y0 + .5 * H), .03, SOFT, .8 * a)
    for k, (x, w) in enumerate(((-.2, 1.9), (2.35, 1.3), (4.9, 1.9))): h = H * CO[k][2] / 100 * v[f"b{k}"]; col = "#FFDF6B" if k == 2 else INK; glow(c, x, y0 + h, 1.3, col, .15 * a * v[f"b{k}"]); rect(c, x - w / 2, y0, w, h, col, (.95 if k != 1 else .55) * a)


def recipe(m, c, v):
    """A question, a few attempts, the checker, and a push for whatever beats the average."""
    a = v["a"]
    if a < .005: return
    if v["p1"] > .01:
        for k in range(8): f = float(np.clip(v["p1"] * 2 - k / 8, 0, 1)); y = 2.45 - .70 * k; stroke(c, [(-4.45, 0), (-4.45 + 1.2 * f, y * f)], .03, SOFT, .8 * a); rect(c, -3.2, y - .21, 2.3 * f, .42, PAPER, a); [rect(c, -3.05, y - .02 + .10 * s, 1.9 * f * (1 - .25 * ((k + s) % 3) / 2), .045, "#9A9484", a * f) for s in (-1, 1)]
    if v["p2"] > .01: calculator(c, 1.05, .0, 3.0, .5 + .5 * np.sin(3 * m.time) ** 2, v["p2"] * a)
    if v["p3"] > .01:
        o = v["p3"] * a; ripple(c, m, 3.0, 6.65, -.55, o)
        for k in range(8): x = 3.3 + .44 * k; win = k in HIT; arrow(c, (x, -.55 + (.12 if win else -.12)), (x, -.55 + (2.5 if win else -.85) * v["p3"]), .13, "#FFDF6B" if win else WRONG, o, .34)


class Eight(VoiceScene):
    T, sid = T, "s07_eight"
    def construct(self):
        A = Painted(questions, a=1., g=0., one=0., own=0.); qs = VGroup(*[plate(s, x, -2.85, 40 if len(s) < 7 else 38) for s, x in zip(Q, QX)]); il = tag(); hd = label("how often it's right", 0, 3.05, 42, SOFT); self.play(FadeIn(A), FadeIn(qs[0]), FadeIn(il), run_time=.4); self.play(LaggedStart(*[FadeIn(q, scale=1.1) for q in qs[1:]], lag_ratio=.4), FadeIn(hd), A.to("g", 1.), run_time=2.8, rate_func=linear); self.on("a1", "easy", d=-.2); self.go(*[Indicate(qs[k], color=GOLD) for k in (0, 2, 4)], t=.6); self.on("a1", "hard", d=-.2); self.go(*[Indicate(qs[k], color=WRONG) for k in (1, 3)], t=.6); self.on("a1", "what", d=-.2); self.play(A.to("one", 1.), run_time=.5); self.on("a1", "depends", d=-.2); self.play(A.to("own", 1.), A.to("one", 0.), run_time=.8)
        # ---- eight answers
        self.until(self.T["b1"] - .1); E = Painted(eight, a=0., g=0., w=0., arr=0.); self.add(E); qu = plate("17 × 24 = ?", 0, 3.36, 42); an = VGroup(*[big("408" if k in HIT else s, x, 1.98, .72, GOLD if k in HIT else INK) for k, (x, s) in enumerate(zip(EX, ("398", "388", "", "418", "407", "", "368", "428")))]); self.play(*[FadeOut(x) for x in (qs, hd)], A.to("a", 0.), E.to("a", 1.), FadeIn(qu), run_time=.45); self.remove(A); self.on("b1", "8", d=-.3); self.play(LaggedStart(*[FadeIn(x, shift=DOWN * .4) for x in an], lag_ratio=.12), run_time=1.0); self.on("b1", "2", d=-.2); self.play(E.to("g", .001), run_time=.05); self.play(an.animate.shift(DOWN * 4.92), E.to("g", 1.), run_time=.8)
        self.on("b1", "average", d=-.2); self.play(E.to("w", 1.), run_time=.6); av = plate("average ¼", -4.8, -.5, 36, WATER, WATER); self.on("b1", "quarter", d=-.2); self.go(FadeIn(av), t=.3); self.on("b1", "right", 1, d=-.2); self.play(E.to("arr", 1.), FadeOut(av), run_time=.6); up = VGroup(*[label("+¾", EX[k], 2.05, 50, GOLD, "BOLD") for k in HIT]); self.on("b1", "3", d=-.2); self.go(FadeIn(up, scale=1.2), t=.3); dn = VGroup(*[label("−¼", EX[k], -.98, 46, WRONG, "BOLD") for k in range(8) if k not in HIT]); self.on("b1", "pushed", d=-.1); self.go(FadeIn(dn, scale=1.2), t=.3); self.on("b1", "attempts", d=-.2); self.go(LaggedStart(*[Indicate(x, scale_factor=1.15, color=GOLD) for x in an], lag_ratio=.08), t=1.1)
        # ---- all right, all wrong
        self.until(self.T["b2"] - .1); X = Painted(extremes, a=0., w=0.); self.add(X); self.play(*[FadeOut(x) for x in (qu, an, up, dn)], E.to("a", 0.), X.to("a", 1.), run_time=.45); self.remove(E); t1, t2 = label("all right", 4.95, 1.75, 50, GOLD, "BOLD"), label("all wrong", 4.95, -1.75, 50, INK, "BOLD"); self.go(FadeIn(t1), t=.25); self.on("b2", "all", 1, d=-.1); self.go(FadeIn(t2), t=.25); self.on("b2", "nobody", d=-.2); self.play(X.to("w", 1.), run_time=.8); self.on("b2", "nothing", d=-.2); n = plate("nothing to learn", 4.8, 0.0, 36, WRONG, WRONG); self.go(FadeIn(n), t=.35)
        # ---- a real result
        self.until(self.T["c1"] - .1); R = Painted(results, live=False, a=0., b0=0., b1=0., b2=0.); self.add(R); pg = VGroup(sheet(5.6, 6.4), typed(["Back to Basics"], -2.45, 2.35, 40, color=PENCIL, weight="BOLD"), typed(["Ahmadian et al., Cohere, 2024"], -2.45, 1.75, 26, color=PENCIL), typed(["RLOO (k=4)", "RLOO (k=2)", "REINFORCE", "w/ baseline"], -2.45, .55, 32, .74, PENCIL), VGroup(*[label(s, 2.0, .55 - .74 * k, 36, PENCIL, "BOLD") for k, s in enumerate(("77.9", "74.2", "70.7"))]), typed(["Win rate, TL;DR summaries"], -2.45, -2.75, 26, color=PENCIL)).shift(LEFT * 3.85).scale(.84).move_to([-4.45, 0, 0]); self.play(*[FadeOut(x) for x in (t1, t2, n, il)], X.to("a", 0.), FadeIn(pg, shift=UP * .3), run_time=.45); self.remove(X)
        self.on("c1", "summarizes", d=-.2); jd = VGroup(label("How often is its summary", 2.4, 1.3, 44, INK), label("better than the reference?", 2.4, .55, 44, INK)); self.go(FadeIn(jd), t=.35); self.on("c1", "judge", d=-.6); jg = label("judge: GPT-4", 2.4, -.9, 44, SOFT); self.go(FadeIn(jg), t=.3); self.on("c1", "with", 1, d=-.1); half = label("50%", 6.35, .42, 30, SOFT); nm = [VGroup(label(a, x, -2.88, 36, INK), label(b, x, -3.42, 36, INK)) for (a, b, _), x in zip(CO, (-.2, 2.35, 4.9))]; self.out(jd, jg, t=.2); self.play(R.to("a", 1.), FadeIn(nm[0]), FadeIn(half), run_time=.35); self.on("c1", "beat", d=-.2); self.play(R.to("b0", 1.), run_time=.8); v0 = label("71%", -.2, 1.55, 60, INK, "BOLD"); self.on("c1", "71", d=-.1); self.go(FadeIn(v0, scale=1.2), t=.3)
        self.on("c1", "4", d=-.2); self.play(FadeIn(nm[1]), FadeIn(nm[2]), R.to("b1", 1.), run_time=.6); v1 = label("74%", 2.35, 1.75, 48, SOFT, "BOLD"); self.go(FadeIn(v1), t=.25); self.on("c1", "compared", d=.0); self.play(R.to("b2", 1.), run_time=.8); v2 = label("78%", 4.9, 1.95, 68, GOLD, "BOLD"); self.on("c1", "78", d=-.1); self.go(FadeIn(v2, scale=1.2), t=.3); hl = highlight(pg[4][0]).set_z_index(.5); pg[4].set_z_index(1); self.play(swipe(hl), run_time=.4)
        # ---- with a grain of salt
        self.on("d1", "more", d=-.2); a1 = plate("more to learn from", 2.4, 3.4, 40); self.go(FadeIn(a1), t=.3); self.on("d1", "more", 2, d=-.2); a2 = plate("and more work", 2.4, 3.4, 40, WRONG, WRONG); self.out(a1, t=.15); self.go(FadeIn(a2), t=.25); self.on("d1", "scores", d=-.1); a3 = plate("scored by another network", 2.4, 3.4, 40); self.out(a2, t=.15); self.go(FadeIn(a3), t=.25)
        # ---- the recipe
        self.until(self.T["d2"] - .1); Z = Painted(recipe, a=0., p1=0., p2=0., p3=0.); self.add(Z); qc = big("?", -5.45, 0, 1.9); self.play(*[FadeOut(x) for x in (pg, hl, half, v0, v1, v2, a3, *nm)], R.to("a", 0.), Z.to("a", 1.), Z.to("p2", 1.), FadeIn(qc), run_time=.5); self.remove(R); self.on("d2", "attempts", d=-.4); self.play(Z.to("p1", 1.), run_time=.9); self.on("d2", "push", d=-.3); self.play(Z.to("p3", 1.), run_time=.8); self.on("d2", "average", d=-.3); av = label("average", 4.85, -2.15, 40, WATER); self.go(FadeIn(av), t=.3); self.finish(END)
