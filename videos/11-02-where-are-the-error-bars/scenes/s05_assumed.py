"""11.2, scene 5: why the first count saw nothing. Shuffle B's answers, and 51 split questions become 169."""
from kit import *

T = dict(a1=0.4, b1=6.6, c1=26.5, d1=38.0, e1=48.1)
END = 64.8
MUSIC = [(0.0, 0.4), (6.5, 0.5), (15.0, 0.7), (26.0, 0.5), (37.0, 0.5), (47.0, 0.4), (60.0, 0.3)]


class Twins(Canvas):
    """Two pairs of bars that look alike, on a scale from 0 to 100. thr: the steep threads below them."""
    base = dict(up=0., thr=0.); C0 = (-3.55, 3.55)
    def draw(self, g, v, t):
        for q, (cx, (na, nb)) in enumerate(zip(self.C0, ((33, 18), (50, 35)))):
            y0 = -.25; g.line([(cx - 2.9, y0 - .05), (cx + 2.9, y0 - .05)], C["edge"], .04)
            for s, p, hue in ((-1, 80, C["a"]), (1, 77, C["b"])): h = p * .048 * v["up"]; g.rect(cx + s * 1.5 - 1.3, y0, cx + s * 1.5 + 1.3, y0 + h, hue, 1, .18, .06)
            r = np.random.default_rng(q); z = np.linspace(0, 1, 12); e = z * z * (3 - 2 * z); n = na + nb; m = int(round(v["thr"] * n))
            for k in range(m): up = k % n < na; a, b = r.uniform(.55, 1.0), r.uniform(0, .45); ya, yb = (a, b) if (r.permutation(n)[0] < na) else (b, a); hue = C["a"] if ya > yb else C["b"]; g.line([(cx - 2.8 + 5.6 * i, -2.8 + 2.3 * (ya + (yb - ya) * j)) for i, j in zip(z, e)], hue, .036, .9, .2)


class AssumedScene(Sc):
    sid, T = "s05", T
    def construct(self):
        bg = Sheets(bright=.35); s1, s2 = stamp("1 in 4", -4.3, .85, 92), stamp("1 in 20", 4.3, .85, 86, GOLD, 5); L = VGroup(label("first count", -4.3, -1.05, 38, INK), label("second count", 4.3, -1.05, 38, GOLD)).set_z_index(8); tg = tag(); self.play(bg.come(.3), FadeIn(s1), FadeIn(s2), FadeIn(tg), run_time=.3); self.play(FadeIn(L), run_time=.25); p = plate("+15", 0, .85, 110, INK); self.on("a1", "15", d=-.3); self.play(FadeIn(p, scale=.8), run_time=.35); self.on("a1", "first", d=-.1); self.play(bump(s1, 1.12), run_time=.8)
        # ---- shuffle
        self.until(T["b1"] - .3); bye(self); h = Threads(tie=1.); W = threadwords(); R_ = rulerwords(h.RY); tg = tag(); c = plate("disagree: 00000", 0, .68, 54, GOLD, GOLD); c.remove(c[1]); nm = count(lambda: h.split(), 1.7, .52, 54, GOLD); nm.set_z_index(7); dl = label("disagree:", -.7, .52, 46, GOLD).set_z_index(7); self.play(h.come(.25), FadeIn(W), FadeIn(R_), FadeIn(tg), FadeIn(c), FadeIn(dl), run_time=.3); self.add(nm)
        self.on("b1", "treated", d=-.2); self.play(h.to("shuf", 59), run_time=self.left("b1", "answers", d=.6), rate_func=linear); nm.clear_updaters()
        self.on("b1", "b", d=-.3); self.play(FadeOut(VGroup(c, dl, nm)), run_time=.2); x = plate("B missed 115", -2.6, 3.1, 44, BT); self.play(FadeIn(x), run_time=.25); self.on("b1", "80", d=-.2); y = plate("A got 80%: 92", 2.2, 3.1, 44, AT); self.play(FadeIn(y), run_time=.3); self.on("b1", "other", 1, d=-.3); self.play(FadeOut(VGroup(x, y)), run_time=.2); x = plate("77% of 100 = 77", 0, 3.1, 44, BT); self.play(FadeIn(x), run_time=.3)
        self.on("b1", "and", 1, d=-.05); bye(self); k = Coins([pile(92, 77, 12, .5, -2.95, 3.5)], r=.225); tg = tag(); n = VGroup(label("only A: 92", -3.5, 1.65, 50, AT), label("only B: 77", 3.5, 1.65, 50, BT)); self.play(k.come(.2), FadeIn(n), FadeIn(tg), run_time=.25); tl = label("169 coins", 0, 2.85, 66, GOLD); self.on("b1", "169", d=-.1); self.play(FadeIn(tl, scale=.85), run_time=.35)
        # ---- two hills
        self.until(T["c1"] - .35); bye(self); d = Leads(n0=17., scale=24.); tg = tag(); l0 = label("51 coins", -5.15, -1.75, 40, INK); lc = count(lambda: d["n0"], -5.15, -1.75, 40, INK, "{:.0f} coins"); ze = VGroup(label("lead 0", 0, -3.35, 30, SAND), label("15", 14 * Leads.SX, -3.35, 34, GOLD), label("15", -14 * Leads.SX, -3.35, 34, GOLD)); self.play(d.come(.2), FadeIn(tg), FadeIn(ze), run_time=.25); self.add(lc); self.play(d.to("n0", 51), run_time=3.2); lc.clear_updaters(); self.remove(lc); self.add(l0); self.on("c1", "169", d=-.35); l1 = label("169 coins", -5.15, 1.85, 40, INK); self.play(d.to("show1", 1), FadeIn(l1), run_time=.4); self.on("c1", "15", d=-.2); self.play(d.to("tail", 1), run_time=.5)
        self.on("c1", "more", 2, d=-.2); e1 = stamp("over 1 in 4", 5.05, 2.55, 42, INK); self.play(slam(e1)); self.on("c1", "1", d=-.2); e0 = stamp("1 in 20", 5.05, -1.35, 50, GOLD, 5); self.play(slam(e0))
        # ---- another pair
        self.until(T["d1"] - .35); bye(self); d = Leads(floors=(-2.75,), scale=36., tail=1.); tg = tag(); sc = VGroup(label("A 80%", -5.2, 2.85, 48, AT), label("B 77%", -5.2, 2.05, 48, BT)); ze = VGroup(label("lead 0", 0, -3.35, 30, SAND), label("15", 14 * Leads.SX, -3.35, 34, GOLD), label("15", -14 * Leads.SX, -3.35, 34, GOLD)); nm = count(lambda: d["n0"], 0, 2.4, 66, INK, "{:.0f} coins"); self.play(d.come(.2), FadeIn(sc), FadeIn(ze), FadeIn(tg), run_time=.3); self.add(nm); self.on("d1", "disagree", d=-.4); self.play(d.to("n0", 85), run_time=1.6); nm.clear_updaters(); self.on("d1", "50", d=-.2); f = label("50 to 35", 5.0, 2.85, 48, GOLD); self.play(FadeIn(f), run_time=.3); self.on("d1", "one", d=-.2); e = stamp("1 in 8", 5.0, 1.35, 72, INK); self.play(slam(e))
        # ---- on a chart
        self.until(T["e1"] - .35); bye(self); w = Twins(); tg = tag(); nl = VGroup(*[label(s, cx + x, .15, 50, "#1C120C").set_z_index(6) for cx in Twins.C0 for x, s in ((-1.5, "A 80%"), (1.5, "B 77%"))]); self.play(w.come(.2), w.to("up", 1), FadeIn(tg), run_time=.6); self.play(FadeIn(nl), run_time=.25); self.on("e1", "scores", d=-.2); self.play(w.to("thr", 1), run_time=1.8, rate_func=linear); th = VGroup(label("disagree on 51", -3.55, -3.32, 42, INK), label("disagree on 85", 3.55, -3.32, 42, INK)); self.play(FadeIn(th), run_time=.3)
        self.on("e1", "evan", d=-.2); sr = src("Miller 2024, Adding Error Bars to Evals"); self.play(FadeIn(sr), run_time=.3); self.on("e1", "three", d=-.3); self.play(FadeOut(th), FadeOut(sr), w.to("thr", 0), run_time=.4); G = []
        for wd, n, y, a, b in (("gap", 0, -1.2, "gap: 3 points", "gap: 3 points"), ("range", 0, -2.15, "range: 0.2 to 5.8", "range: −0.6 to 6.6"), ("alike", 0, -3.1, "alike: 0.70", "alike: 0.50")):
            if wd == "range": self.until(self.t("e1", "arrange", 0, -.15))
            else: self.on("e1", wd, n, -.15)
            self.play(FadeIn(VGroup(label(a, -3.55, y, 50, GOLD if wd == "range" else INK), label(b, 3.55, y, 50, INK)), shift=UP * .12), run_time=.3)
        self.close(END, .3)
