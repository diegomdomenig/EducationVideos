"""7.12, scene 2: three lessons in a row, and what became of each. Scores: Ma et al. 2026, Table 2 and Figure 2."""
from kit import *

T = dict(a1=0.4, b1=17.0, c1=32.7, d1=46.2, e1=61.0)
END = 75.2
MUSIC = [(0, .5), (17, .4), (29, .15), (33, .7), (47, .5), (60, .4)]
F2 = json.loads((DATA / "figure2.json").read_text()); XS = [-2.75, 1.25, 5.15]; NAMES3 = ("instructions", "maths", "programs"); HALF = [-4.4, 0, 4.4]; SHARE = (98, 57, 78)


def sheets3(c, x, y, h, k, a):
    """What each lesson is about, on a lit page."""
    page(c, x, y, h, a, 0 if k else 4)
    if k == 0: [tick(c, x - .25 * h, y + h * (.36 - .24 * i), .045 * h, a, .03 * h, "#C4202F") for i in range(0)]
def track(m, c, v):
    a = v["a"]; t = m.time; o = a * (1 - .75 * v["dim"]); rail(c, -7.2, 7.2, -3.0, o)
    for k, x in enumerate(XS): on = clip(1 - abs(v["go"] - (k + 1)) * 1.2) if v["dim"] < .5 else 0; box(c, x, 1.05, 3.4, 2.6, .2, "#1C2130", o, GOLD if on > .5 else EDGE, .07 if on > .5 else .04); glow(c, x, 1.05, 2.4, WARM, .28 * on * o)
    gx = np.interp(v["go"], [0, 1, 2, 3], [-5.85, *XS]); tower(c, gx, -1.72, 2.05, t, a * (1 - sm(v["split"])), 4, .26)
    for k, x in enumerate(XS): f = sm(v["split"]); f > .01 and tower(c, -5.85 + (x + 5.85) * f, -1.72, 2.05, t + k, a * f, 4, .26)
def seen(m, c, v):
    """Plenty of good examples stream into the model."""
    a = v["a"]; t = m.time; tower(c, 3.6, .1, 4.3, t, a, 4, .30)
    for q in range(18): f = (.16 * t + q / 18) % 1; x = -7.9 + 9.4 * f; y = 2.5 * np.cos(2.4 * q) * (1 - f) ** .7 + .1; page(c, x, y, 1.75 - .7 * f, a * min(1, 9 * (1 - f)), 5 + q % 3, 0., .22)
def bars(m, c, v): columns(c, [(x, v[f"s{k}"], GOLD if k == 1 else INK, v["o"]) for k, x in enumerate(HALF)], -2.55, 5.0, 2.6, v["a"])


X0, X1, Y0, Y1 = -5.3, 6.6, -2.75, 2.75; fx = lambda s: X0 + (X1 - X0) * s / 325; fy = lambda q: Y0 + (Y1 - Y0) * (q - 47) / 13
def curve(name, off=0): return [(fx(p[0] + off), fy(p[1])) for p in F2[name]]
EXP, ROW, LATER_ = curve("expert"), curve("row_maths_lesson"), curve("row_programs_lesson", 180); mean = lambda n, k=6: float(np.mean([p[1] for p in F2[n][-k:]])); TOP, MID, LOW = fy(mean("expert")), fy(mean("row_maths_lesson")), fy(55.21)
def upto(P, f): n = 1 + f * (len(P) - 1); i = int(n); return P[:max(1, i)] + ([tuple(np.array(P[i - 1]) + (np.array(P[i]) - P[i - 1]) * (n - i))] if i < len(P) else [])
def chart(m, c, v):
    a = v["a"]; rect(c, X0, Y0, fx(180) - X0, Y1 - Y0 + .35, "#222A3C", .55 * a); rect(c, fx(180), Y0, X1 - fx(180), Y1 - Y0 + .35, "#2A2230", .55 * a)
    for q in (48, 52, 56, 60): stroke(c, [(X0, fy(q)), (X1, fy(q))], .02, EDGE, .7 * a)
    if v["e"] > 0: stroke(c, upto(EXP, v["e"]), .07, SOFT, a)
    if v["e"] > .99: dashed(c, [(fx(180), TOP), (X1, TOP)], .055, SOFT, a)
    if v["r"] > 0: P_ = upto(ROW, v["r"]); stroke(c, P_, .22, INK, .14 * a); stroke(c, P_, .10, INK, a); light(c, *P_[-1], .11, INK, a * (v["r"] < 1 or v["l"] <= 0))
    if v["l"] > 0: P_ = upto(LATER_, v["l"]); stroke(c, P_, .10, PINK, a); light(c, *P_[-1], .11, PINK, a)
    if v["g0"] > .01: glow(c, *ROW[0], .8, GOLD, .8 * v["g0"] * a); ink(c, GOLD, v["g0"] * a); c.set_line_width(.06); c.new_sub_path(); c.arc(*ROW[0], .30, 0, 7); c.stroke()
    if v["g1"] > .01: x = fx(191); rect(c, x, MID, .42, (TOP - MID) * v["g1"], GOLD, .92 * a); glow(c, x + .2, (TOP + MID) / 2, 1.2, GOLD, .35 * v["g1"] * a)
    if v["g2"] > .01: x = X1 - .42; hatch(c, x, LOW, .42, (MID - LOW) * v["g2"], a); dashed(c, [(fx(180), MID), (X1, MID)], .04, INK, .8 * a * v["g2"])
def shove(m, c, v):
    a = v["a"]; t = m.time; k = v["k"]
    for i, (x, col) in enumerate(((-4.4, INK), (0, INK), (4.4, INK))): X = x * (1 - .52 * k) + .10 * k * np.sin(9 * t + 2 * i); c.save(); c.translate(X, -.35 + .10 * k * abs(np.sin(7 * t + i))); c.rotate(.10 * k * np.sin(6 * t + 1.7 * i)); page(c, 0, 0, 4.0, a, 6, 0., .35); c.restore()


class Row(VoiceScene):
    T, sid = T, "s02_row"
    def construct(self):
        P = Painted(track, a=1., go=0., split=0., dim=0.); so = source("Ma et al. 2026, Xiaomi and Peking University"); N = [label(s, x, 1.62, 40, INK, "BOLD") for s, x in zip(NAMES3, XS)]; I = [big(s, x, .60, z, SOFT) for s, x, z in (("1. 2. 3.", XS[0], 62), ("2 + 2", XS[1], 74), ("</>", XS[2], 74))]
        S0 = Painted(seen, a=1., start=6.); self.play(FadeIn(S0), FadeIn(so), run_time=.4); ge = sign("good examples", -3.3, -3.0, 52); self.on("a1", "good", d=-.2); self.go(FadeIn(ge), t=.3); self.on("a1", "three", d=-.4); self.play(FadeOut(S0), FadeOut(ge), run_time=.25); self.remove(S0); self.play(FadeIn(P), run_time=.25); self.play(LaggedStart(*[FadeIn(VGroup(n, i)) for n, i in zip(N, I)], lag_ratio=.4), run_time=1.3)
        for k, w in enumerate(("instructions", "maths", "repairing")): self.on("a1", w, d=-.6); self.play(P.to("go", k + 1.), run_time=.8)
        self.until(self.T["b1"]); self.play(P.to("go", 0.), run_time=.7); self.on("b1", "gave", d=-.1); self.play(P.to("split", 1.), run_time=1.3)
        self.on("b1", "experts", d=-.5); X_ = VGroup(*[label("expert", x, 2.72, 48, GOLD, "BOLD") for x in XS]); self.go(FadeIn(X_), t=.35)
        # ---- the guess
        self.on("b1", "so", d=-.1); B = Painted(bars, a=1., o=1., s0=0., s1=0., s2=0.); BN = [label(s, x, -3.28, 46, INK, "BOLD") for s, x in zip(NAMES3, HALF)]; Q = [big("?", x, -.2, 170, SOFT) for x in HALF]; hd = label("100 = what the expert gained", 0, 3.2, 38, SOFT); self.play(*[FadeOut(q) for q in (P, *N, *I, X_)], run_time=.2); self.play(FadeIn(B), *[FadeIn(q) for q in BN], FadeIn(hd), run_time=.45); self.remove(P)
        self.on("b1", "which", d=-.2); self.play(LaggedStart(*[FadeIn(q, scale=.6) for q in Q], lag_ratio=.3), run_time=.8)
        for r in range(2): self.until(self.T["b1"] + 12.6 + 1.2 * r); self.play(LaggedStart(*[q.animate(rate_func=there_and_back).scale(1.18) for q in Q], lag_ratio=.25), run_time=1.0)
        for k, w, hold in ((0, "98", .25), (2, "78", .25), (1, "57", -.1)):
            num = tally(B, f"s{k}", HALF[k], 72, off=1.0); self.on("c1", w, d=-.7); self.add(num); self.play(B.to(f"s{k}", SHARE[k] / 100), FadeOut(Q[k]), run_time=.9); Q[k] = num
        # ---- when was it lost?
        self.until(self.T["d1"] - .1); C_ = Painted(chart, a=1., e=0., r=0., l=0., g0=0., g1=0., g2=0.); ax = VGroup(*[label(str(q), X0 - .38, fy(q) - .10, 30, SOFT) for q in (48, 52, 56, 60)]); la = label("maths lesson", (X0 + fx(180)) / 2, 3.32, 40, INK, "BOLD"); lb = label("programs lesson", (X1 + fx(180)) / 2, 3.32, 40, PINK, "BOLD"); yl = label("maths score, %", X0 + 1.35, -3.28, 30, SOFT); s2 = source("Ma et al. 2026, Figure 2")
        self.play(*[FadeOut(q) for q in (B, *Q, *BN, hd, so)], FadeIn(C_), FadeIn(ax), FadeIn(la), FadeIn(lb), FadeIn(yl), FadeIn(s2), run_time=.4); self.remove(B); le = label("the expert", fx(42), fy(57.4) - .12, 38, SOFT, "BOLD"); lr = label("three in a row", fx(132), fy(52.4) - .12, 38, INK, "BOLD")
        self.play(C_.to("e", 1.), FadeIn(le), run_time=.9, rate_func=linear); self.play(C_.to("r", 1.), FadeIn(lr), run_time=1.0, rate_func=linear); self.play(C_.to("l", 1.), run_time=self.left("d1", "little", d=.2), rate_func=linear); lo = sign("lost again", fx(262), fy(52.0), 42, PINK, WRONG); self.on("d1", "was", 1, d=-.5); self.play(C_.to("g2", 1.), FadeIn(lo), run_time=.5)
        nv = sign("never learned", fx(268), TOP + .50, 40, GOLD, GOLD); self.on("d1", "most", d=-.1); self.play(C_.to("g1", 1.), FadeIn(nv), run_time=.9); self.on("d1", "worse", d=-.6); ws = sign("starts lower", fx(62), fy(48.35), 38, GOLD, GOLD); self.play(C_.to("g0", 1.), FadeIn(ws), run_time=.5); self.on("d1", "less", d=-.3); self.play(nv.animate(rate_func=there_and_back).scale(1.18), C_.v["g0"].animate.set_value(0.), run_time=.8)
        # ---- how much is that worth?
        self.until(self.T["e1"] - .1); K = [VGroup(RoundedRectangle(width=4.3, height=3.2, corner_radius=.25, stroke_color=EDGE, stroke_width=4, fill_color="#1C2130", fill_opacity=1).move_to([x, 0, 0]), big(a, x, .50, 130, INK), big(b, x, -.95, 46, SOFT)).set_z_index(12) for x, a, b in ((-4.65, "1", "model"), (0, "1", "order"), (4.65, "≈ 4", "points"))]; self.play(*[FadeOut(q) for q in (C_, ax, la, lb, yl, le, lr, lo, nv, ws)], run_time=.3); self.remove(C_)
        for k, w in enumerate(("model", "order", "points")): self.on("e1", w, d=-.45); self.go(FadeIn(K[k], shift=UP * .25), t=.35)
        ex = big("60 exam problems", 0, -2.2, 72); self.on("e1", "60", d=-.35); self.play(*[q.animate.shift(UP * .8) for q in K], FadeIn(ex), run_time=.4)
        self.on("e1", "but", d=-.1); H_ = Painted(shove, a=1., k=0.); hn = [sign(s, x, 2.55, 50) for s, x in zip(NAMES3, HALF)]; self.play(*[FadeOut(q) for q in (*K, ex, s2)], FadeIn(H_), *[FadeIn(q) for q in hn], run_time=.4); self.on("e1", "get", d=-.1); self.play(H_.to("k", 1.), *[q.animate.shift(LEFT * x * .16) for q, x in zip(hn, HALF)], run_time=.8); qq = big("how?", 0, -3.2, 80, GOLD); self.on("e1", "how", d=-.1); self.go(FadeIn(qq), t=.3); self.finish(END)
