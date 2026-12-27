"""7.7, scene 5, the shot to remember: two fields of a hundred lamps. The dim one catches light all over, and the forty black lamps stay black.
The lamps follow data/lamps.json, one typical draw, so the numbers are always the count of the lit lamps. Then the real curves, and how to read them sideways."""
from kit import *

T = dict(a1=0.7, a2=7.3, a3=11.9, b1=20.1, b2=24.0, b3=29.8, c1=34.4, c2=37.5, d1=44.1, d2=49.9, d3=55.5, d4=59.7, e1=64.1, e2=67.1, f1=74.0, f2=81.3)
END = 86.6
MUSIC = [(0, .4), (20, .3), (29, .1), (34, 1.), (45, .6), (62, .4), (76, .6)]
LB, LT = np.array(LAMPS["base"]), np.array(LAMPS["trained"]); UNSEEN = 99999


def fields(m, c, v):
    """k: tries so far (between two whole numbers, lamps are on their way). see: how clearly the forty dead lamps are shown as dead."""
    a = v["a"]
    if a < .01: return
    k = v["k"]; z = v["shrink"]
    for side, first, color in ((-1, LB, INK), (1, LT, GOLD)):
        o = a * v["l" if side < 0 else "r"]
        if o < .01: continue
        lit = int(((first > 0) & (first <= k + 1e-6)).sum()); dx = v["off"] * FX * (side < 0); glow(c, side * FX + dx, FY, 4.6, color, .10 * o * lit / 60)
        for i in range(100):
            x, y = spot(side, i); x += dx; f = first[i]; dead = f == 0; q = clip01((k - f) * 3 + 1) if f > 0 and k > f - .34 else 0.; q = q if k >= 1 or f == 1 else 0.; fl = np.exp(-max(0, k - f) / max(.6, .07 * k)) * v["fl"] if q > .5 else 0.
            chance = .30 + .10 * np.sin(1.7 * m.time + 2.1 * i) if side < 0 else 0. if dead else .62 + .06 * np.sin(2 * m.time + i); come = clip01(v["in"] * 1.8 - .8 * (i // 10 + i % 10) / 18)
            fl = max(fl, v["late"] * (f > 46) * (side < 0) * (.55 + .45 * np.sin(6 * m.time + .9 * i))); try_ = .55 * v["try"] * max(0, np.sin(9 * m.time + 5.7 * i)) ** 6
            if z > 0: gx, gy = GOAL[side]; e = ease(0, 1, z); x, y = x + (gx - x) * e, y + (gy - y) * e
            bulb(c, x, y, .205 * (1 - .75 * z), q, 0. if dead else min(1., chance + try_), color, o * come, fl)
            if dead and v["dark"] > .01: ink(c, WRONG, .75 * v["dark"] * o); c.set_line_width(.04); c.new_sub_path(); c.arc(x, y, .235, 0, 7); c.stroke()
        if v["num"] > .01 and z < .01: number(c, str(lit), side * FX, 2.92, .74, color, o * v["num"])
    if v["num"] > .01 and z < .01: number(c, str(max(1, int(k + 1e-6))), 0, .15, .62 if k < 99.5 else .54, INK, a * v["num"])


CH = Chart(); GOAL = {-1: CH.at(1, .02), 1: CH.at(1, .54)}
def curves(m, c, v):
    a = v["a"]
    if a < .01: return
    d = a * (1 - .72 * v["dim"]); CH.frame(c, d)
    for n, col in (("base", INK), ("trained", GOLD)):
        CH.curve(c, MADE[n], v["made"], col, d * (1 - .5 * v["dash"]) * v["ma"], dash=v["dash"]); CH.curve(c, REAL[n], v["real"], col, d)
    if v["cross"] > .01: x, y = CH.at(116, REAL["base"](116)); glow(c, x, y, 1.3, "#FFFBEA", .8 * v["cross"] * d); ink(c, "#FFFBEA", d * v["cross"]); c.set_line_width(.06); c.new_sub_path(); c.arc(x, y, .32 + .05 * np.sin(4 * m.time), 0, 7); c.stroke()
    for n, k, col in (("base", 1, INK), ("trained", 1, GOLD), ("base", 1024, INK), ("trained", 1024, GOLD)):          # a light at the value that is being spoken
        q = v[f"{n[0]}{k}"]
        if q > .01: x, y = CH.at(k, REAL[n](k)); glow(c, x, y, 1.1, col, q * a); disc(c, x, y, .15 + .10 * q, col, a); ink(c, col, .9 * q * a); c.set_line_width(.07); c.new_sub_path(); c.arc(x, y, .22 + .16 * q, 0, 7); c.stroke()
    if v["beam"] > .01:
        x0, y = CH.at(1, .274); x1, _ = CH.at(5.5, 0); xe = x0 + (x1 - x0) * v["beam"]
        for w, o in ((.42, .10), (.10, .95)): stroke(c, [(x0, y), (xe, y)], w, TRUE, o * a)
        light(c, x0, y, .19, GOLD, a); v["beam"] > .98 and light(c, x1, y, .19, INK, a); p = v["back"]; p > .01 and light(c, x1 + (x0 - x1) * p, y, .24, "#FFFBEA", a * min(1, 4 * p * (1 - p) + .2))
        [dashed(c, (x, y - .2), (x, CH.y0), .03, SOFT, a * (v["beam"] > .98)) for x in (x1,)]


def reading(m, c, v):
    """Six of the hardest problems, and a light that reads what was written for them."""
    a = v["a"]
    if a < .01: return
    k = v["k"]; X = lambda i: -5.35 + 2.14 * i
    if 0 < k < 6: glow(c, X(0) + 2.14 * (k - .5), .15, 2.3, "#FFFBEA", .55 * a)
    for i in range(6):
        d = clip01(k - i); come = clip01(v["in"] * 2 - i / 6); y = -.15 - 4 * (1 - come) ** 2; w, h = 1.86, 3.5; ok = i < 5; box(c, X(i) + .06, y - .07, w, h, .06, "#000000", .4 * a * come); box(c, X(i), y, w, h, .06, "#E6E0D0", a * come * (.55 + .45 * (d > 0)))
        for j in range(9): q = clip01(d * 9 - j); L = .74 * w * (.70 + .30 * ((i * 7 + j * 5) % 6) / 5); y1 = y + h * (.40 - .075 * j); stroke(c, [(X(i) - .37 * w, y1), (X(i) - .37 * w + L, y1)], .065, "#A19A88", a * come); q > .01 and stroke(c, [(X(i) - .37 * w, y1), (X(i) - .37 * w + L * q, y1)], .065, "#22242C", a)
        if d > .92: ok and tick(c, X(i), y - 1.18, .34, a, .15, "#2F8F4E"); (not ok) and glow(c, X(i), y - 1.18, .6, WRONG, .2 * a)


class Fields(VoiceScene):
    T, sid = T, "s05_fields"
    def construct(self):
        B = Painted(fields, a=1., k=0., l=1., r=0., num=0., shrink=0., dark=0., off=1., fl=1., late=0., **{"in": .4, "try": 0.}); self.add(B); il = tag(); self.play(FadeIn(B), FadeIn(il), B.to("in", 1.), run_time=.9); self.on("a1", "lamp", d=-.3); self.play(B.to("try", 1., rate_func=there_and_back), run_time=1.1)
        self.on("a2", d=-.35); self.play(B.to("off", 0.), B.to("r", .22), run_time=.8); h1 = label("untrained", -FX, 3.38, 31, INK, "BOLD"); self.go(FadeIn(h1)); self.on("a2", "2", d=-.2); p1 = label("2% each", -FX, 2.60, 54, SOFT, "BOLD"); self.go(FadeIn(p1)); self.on("a3", "trained", d=-.3); h2 = label("trained", FX, 3.38, 31, GOLD, "BOLD"); self.play(B.to("r", 1.), FadeIn(h2), run_time=.6); self.on("a3", "9", d=-.2); p2 = label("60 at 90%", FX - 1.55, 2.60, 44, GOLD, "BOLD"); self.go(FadeIn(p2)); self.on("a3", "lost", d=-.2); p3 = label("40 at 0%", FX + 1.62, 2.60, 44, BAD, "BOLD"); self.play(B.to("dark", 1.), FadeIn(p3), run_time=.5)
        self.on("b1", "single", d=-.2); tr = label("try", 0, -.72, 34, SOFT, "BOLD"); self.play(B.to("dark", 0.), FadeOut(p1), FadeOut(p2), FadeOut(p3), h1.animate.shift(LEFT * 1.95 + DOWN * .55), h2.animate.shift(RIGHT * 1.75 + DOWN * .55), run_time=.45); self.play(B.to("try", 1., rate_func=there_and_back), run_time=.45); B.set(num=1.); self.play(B.to("k", 1., rate_func=linear), FadeIn(tr), run_time=.5); self.play(B.to("fl", .15), run_time=1.0)
        self.on("b2", "100", d=-.3); self.play(B.to("try", .6), run_time=.5); self.on("b3", "ahead", d=-.2); q = [label("?", s * FX, FY - .45, 150, col, "BOLD") for s, col in ((-1, INK), (1, GOLD))]; self.play(FadeIn(q[0]), FadeIn(q[1]), run_time=.4); self.until(self.T["b3"] + 1.55); self.play(FadeOut(q[0]), FadeOut(q[1]), run_time=.3); trs = label("tries", 0, -.72, 34, SOFT, "BOLD"); self.remove(tr); self.add(trs)
        # ---- a hundred tries
        self.play(B.to("k", 8., rate_func=linear), B.to("fl", 1.), run_time=.9); self.play(B.to("k", 41., rate_func=linear), run_time=1.0); self.play(B.to("k", 49., rate_func=linear), run_time=1.3); self.play(B.to("k", 100., rate_func=linear), run_time=self.left("c1", "87", d=.1)); self.play(B.to("try", 0.), run_time=.3); self.on("c2", "46", d=-.4); pl = label("ahead after 46 tries", 0, -3.62, 42, INK, "BOLD"); self.go(FadeIn(pl)); self.on("c2", "keeps", d=-.1); self.play(B.to("late", 1., rate_func=there_and_back), run_time=1.5); self.on("c2", "never", d=-.3); self.play(B.to("dark", 1.), run_time=.4); self.until(self.T["d1"] - .3)
        # ---- made up, then real
        C = Painted(curves, a=0., made=0., ma=1., dash=0., real=0., cross=0., dim=0., beam=0., back=0., b1=0., t1=0., b1024=0., t1024=0.); self.add(C); xt = VGroup(*[label(s, CH.at(10 ** k, 0)[0], -3.27, 32, SOFT) for k, s in enumerate(("1", "10", "100", "1,000"))]); xl = label("tries", CH.at(31, 0)[0], -3.3, 32, INK, "BOLD"); yt = VGroup(*[label(s, -6.05, CH.at(1, p)[1] - .11, 30, SOFT) for s, p in (("50%", .5), ("100%", 1.))]); yl = label("problems solved", -4.0, 3.22, 34, INK, "BOLD")
        self.play(B.to("dark", 0.), B.to("shrink", 1.), FadeOut(h1), FadeOut(h2), FadeOut(trs), FadeOut(pl), C.to("a", 1.), FadeIn(xt), FadeIn(xl), FadeIn(yt), FadeIn(yl), run_time=.8); self.remove(B); self.play(C.to("made", 1., rate_func=linear), run_time=self.left("d1", "this", d=-.15)); self.on("d1", "this", d=-.1); C.set(dash=1.); hd = label("AIME 2024, Qwen 32B", 2.7, 3.22, 34, INK, "BOLD"); src = source("Yue et al. 2025, Figure 2, read off"); self.on("d1", "is", d=.05); self.play(C.to("ma", 0.), FadeOut(il), run_time=.5); self.go(FadeIn(hd), FadeIn(src), t=.4); flash = lambda n, t=.9: C.to(n, 1., rate_func=there_and_back); self.on("d1", "with", d=-.3); C.set(real=.004); self.play(flash("t1"), flash("b1"), C.to("real", .035, rate_func=linear), run_time=.9); self.play(C.to("real", .27, rate_func=linear), run_time=self.left("d2", "27", d=-.2)); a1, a2 = label("27%", -6.08, CH.at(1, .274)[1] - .15, 42, GOLD, "BOLD"), label("9%", -6.08, CH.at(1, .091)[1] - .15, 42, INK, "BOLD"); self.play(FadeIn(a1), flash("t1"), C.to("real", .30, rate_func=linear), run_time=.8); self.play(C.to("real", .32, rate_func=linear), run_time=self.left("d2", "9", d=-.2)); self.play(FadeIn(a2), flash("b1"), C.to("real", .35, rate_func=linear), run_time=.8); self.play(C.to("real", .37, rate_func=linear), run_time=self.left("d3", "lines", d=-.2))
        self.on("d3", "lines", d=-.2); self.play(C.to("real", .70, rate_func=linear), run_time=self.left("d3", "cross", d=-.1)); self.play(C.to("cross", 1.), run_time=.4); self.on("d4", d=-.05); self.play(C.to("real", 1.), C.to("cross", .35), run_time=.9); b1, b2 = label("90%", 6.12, CH.at(1, .90)[1] + .02, 46, INK, "BOLD"), label("83%", 6.12, CH.at(1, .833)[1] - .55, 46, GOLD, "BOLD"); self.on("d4", "90", d=-.2); self.play(FadeIn(b1), flash("b1024"), run_time=.8); self.on("d4", "83", d=-.2); self.play(FadeIn(b2), flash("t1024"), run_time=.8)
        # ---- luck?
        self.on("e1", "luck", d=-.4); lk = label("luck?", 0, -.35, 120, INK, "BOLD"); self.play(C.to("dim", 1.), FadeIn(lk), *[x.animate.set_opacity(.3) for x in (a1, a2, b1, b2)], run_time=.5); self.on("e2", d=-.1); P = Painted(reading, a=1., k=0., **{"in": 0.}); self.add(P); keep = VGroup(xt, xl, yt, yl, hd, a1, a2, b1, b2); s2 = source("Yue et al. 2025, Appendix C.2, a 7B model"); self.play(FadeOut(lk), C.to("a", 0.), FadeOut(keep), FadeOut(src), FadeIn(s2), P.to("in", 1.), run_time=.6); h = label("the hardest problems", 0, 2.55, 46, INK, "BOLD"); self.go(FadeIn(h), t=.3)
        self.play(P.to("k", 5., rate_func=linear), run_time=self.left("e2", "6", d=-.2)); qm = label("?", 5.35, -1.62, 72, "#A8323F", "BOLD"); self.play(P.to("k", 6., rate_func=linear), run_time=.7); self.go(FadeIn(qm), t=.3)
        # ---- sideways
        self.on("f1", d=-.15); a1.set_opacity(1); a2.set_opacity(1); C.set(dim=0., cross=0., real=1.); self.play(P.to("a", 0.), FadeOut(h), FadeOut(qm), FadeOut(s2), C.to("a", 1.), FadeIn(VGroup(xt, xl, yt, yl, hd)), FadeIn(src), run_time=.5); self.remove(P); self.on("f1", "1", d=-.2); g1 = plate("1 try", -6.12, CH.at(1, .274)[1], 30, GOLD, GOLD); self.play(C.to("beam", .02), FadeIn(g1), run_time=.4); self.on("f1", "untrained", d=-.2); self.play(C.to("beam", 1.), run_time=1.1)
        self.on("f1", "5", d=-.2); g2 = plate("5 to 6 tries", CH.at(5.5, 0)[0] + 1.75, CH.at(1, .274)[1] - .35, 34, INK, SOFT); self.go(FadeIn(g2)); self.on("f2", "old", d=-.2); self.play(C.to("back", 1.), run_time=1.4); self.go(Indicate(g1, 1.18), t=.8); self.finish(END)
