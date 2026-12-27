"""11.2, scene 6: 27 equally good versions, and the best of them."""
from kit import *

T = dict(a1=0.4, b1=8.7, c1=25.0, d1=29.9, e1=40.1, f1=49.0, g1=57.8)
END = 67.0
MUSIC = [(0.0, 0.4), (8.8, 0.5), (21.5, 0.2), (25.0, 0.8), (31.0, 0.5), (50.0, 0.4), (58.0, 0.6), (66.0, 0.3)]


class Many(Canvas):
    """27 sheets. zoom 1: only the middle one, large. known: how far the others have come out of the dark. mark: the wave of marking."""
    base = dict(zoom=1., known=0., mark=1., gold=1.); PX, PY = 1.52, 1.62
    OKS = [A_OK if k == 13 else np.random.default_rng(k).permutation(500) < SUMS["one_typical_run"][k] for k in range(27)]
    def draw(self, g, v, t):
        s = np.exp(np.log(4.0) * v["zoom"])
        for k in range(27):
            i, j = divmod(k, 9); x, y = (j - 4) * self.PX * s, .72 - .22 * v["zoom"] + (1 - i) * self.PY * s
            if abs(x) > 7.1 + .7 * s or abs(y) > 4 + .6 * s: continue
            me = k == 13; b = 1. if me else .24 + .76 * v["known"]; box = (x - .69 * s, y - .55 * s, x + .69 * s, y + .55 * s); hue = mixc(C["b"], C["a"], v["gold"]) if me else C["b"]; paper(g, box, self.OKS[k], hue, t + k, v["mark"], 1., .16 if s > 2 else .1, .14, s > 2, 0., b)


class Curse(Canvas):
    """The winner's score, taken apart: what the version is worth, and the luck on top. nxt: the next exam. sink: there, the luck sinks back into the worth."""
    base = dict(up=0., split=0., nxt=0., sink=0.); Y0, WH, LH, XS = -2.75, 3.1, 1.4, (-3.4, 3.4)
    def draw(self, g, v, t):
        y0, wh, lh = self.Y0, self.WH, self.LH; g.line([(-6.6, y0 - .05), (6.6, y0 - .05)], C["edge"], .06)
        for x, u in ((self.XS[0] * v["nxt"], v["up"]), (self.XS[1], v["nxt"])):
            h = wh * u; u > .02 and g.rect(x - 2.4, y0, x + 2.4, y0 + h, C["b"], 1, .3, .06)
            if u > .3: z = [(x - 2.55 + .51 * i, y0 + .42 + (.10 if i % 2 else -.10)) for i in range(11)]; g.line(z, ground(x, y0), .13, u)          # the bars are cut short: 77 and 4 aren't to scale
        s = v["split"]; x = self.XS[0] * v["nxt"]; s < .02 and v["up"] > .02 and g.rect(x - 2.4, y0 + .9 * v["up"], x + 2.4, y0 + (wh + lh) * v["up"], C["b"], 1, 0, .06); y = y0 + wh * v["up"] + .07 * s; s >= .02 and g.rect(x - 2.4, y, x + 2.4, y + lh * v["up"], mixc(C["b"], C["gold"], s), 1, .3 + .6 * s, .06)
        if s > .5:
            n = 90; r = np.random.default_rng(6); f = (r.random(n) + t * (.16 + .10 * r.random(n))) % 1; X = x + r.uniform(-2.3, 2.3, n); fly = 0.; g.dots(X + fly * f * 4.6 * r.random(n), y + lh + f * .85 * r.uniform(.4, 1, n), C["gold"], np.sin(np.pi * f) * (s - .5) * 2, 5., .7)
        if v["nxt"] > .02: q = v["nxt"]; x = self.XS[1]; h = lh * q * (1 - v["sink"]); h > .02 and g.rect(x - 2.4, y0 + wh * q + .07, x + 2.4, y0 + wh * q + .07 + h, C["gold"], 1, .9, .06)
        if v["sink"] > .01: a = v["sink"]; b = y0 + wh + .07; g.line([(x - 2.4, b), (x + 2.4, b), (x + 2.4, b + lh), (x - 2.4, b + lh)], C["gold"], .06, .8 * a, .2, close=True, dash=[.24, .18])


class BestScene(Sc):
    sid, T = "s06", T
    def axis(self): return VGroup(label("77%", -6.2, Versions.y(77.) - .15, 42, INK), label("80%", -6.2, Versions.y(80.) - .15, 42, INK))
    def construct(self):
        m = Many(); tg = tag(); la = label("A", 0, -3.05, 100, AT); self.play(m.come(.3), FadeIn(la), FadeIn(tg), run_time=.3); s = stamp("1 in 20", 4.35, 1.9, 80, GOLD, 5); self.on("a1", "1", d=-.25); self.play(slam(s)); self.on("a1", "asked", d=-.4); self.play(FadeOut(la), FadeOut(s), run_time=.2); self.play(m.to("zoom", 0), run_time=1.3); q = label("how many did they try?", 0, -2.75, 52, GOLD); self.on("a1", "tried", d=-.3); self.play(FadeIn(q), run_time=.3)
        self.until(T["b1"]); self.play(FadeOut(q), m.to("known", 1), m.to("gold", 0), run_time=.6); q = label("27 versions", 0, -2.45, 58, INK); self.on("b1", "27", d=-.15); self.play(FadeIn(q), run_time=.3); self.on("b1", "exactly", d=-.2); u = label("each one truly worth 77%, like B", 0, -3.2, 40, BT); self.play(FadeIn(u), run_time=.3); self.on("b1", "given", d=-.3); self.play(m.to("mark", 0), run_time=.25); self.play(m.to("mark", 1), run_time=1.8, rate_func=linear)
        # ---- one run
        self.on("b1", "what", d=-.35); bye(self); w = Versions(); ax = self.axis(); tg = tag("illustration, simulated"); self.play(w.come(.2), FadeIn(ax[0]), FadeIn(tg), run_time=.25); h = label("the best of 27?", 0, 3.2, 44, GOLD); self.on("b1", "best", d=-.2); self.play(FadeIn(h), run_time=.3)
        self.until(T["b1"] + 14.0); self.play(FadeOut(h), w.to("go", 1), run_time=T["c1"] + 1.0 - self.renderer.time, rate_func=linear); b = label("405 right", 4.0, 3.2, 44, GOLD); x = Versions.X[int(np.argmax(RUN))]; b.move_to([x, 2.5, 0]); self.on("c1", "405", d=-.2); self.play(FadeIn(b), run_time=.3); self.on("c1", "81%", d=-.2); b2 = label("81%", x, 3.1, 76, GOLD); self.play(FadeIn(b2), run_time=.3)
        # ---- many runs
        self.until(T["d1"]); self.play(FadeOut(VGroup(b, b2)), run_time=.25); self.play(w.to("bar", 1), FadeIn(ax[1]), w.to("many", 6), run_time=1.8, rate_func=linear); r4 = plate("4 runs in 5 reach 80%", -.1, 3.4, 52, GOLD); self.play(w.to("many", 9), FadeIn(r4), run_time=.8, rate_func=linear); self.play(w.to("many", 28), run_time=self.left("d1", "a", 0, d=-.1), rate_func=linear); self.play(w.to("many", 36), run_time=self.left("d1", "six", d=-.2), rate_func=linear); r1 = plate("one version alone: 6 in 100", -.1, -3.3, 46, INK); self.play(FadeIn(r1), w.to("many", 40), run_time=.8, rate_func=linear)
        # ---- one exam for all
        self.until(T["e1"] - .3); bye(self); o = Versions(on=1., go=1., bar=0.); ax = self.axis()[0]; tg = tag("illustration, simulated"); h = label("one exam for all 27", -.1, 3.1, 52, INK); self.play(o.come(.2), FadeIn(ax), FadeIn(h), FadeIn(tg), run_time=.25); self.play(o.to("share", 16), run_time=self.left("e1", "two", d=-.2), rate_func=linear); z = plate("+2 points, not +4", -.1, -3.3, 52, GOLD); self.play(FadeIn(z), o.to("share", 18), run_time=.5, rate_func=linear); self.play(o.to("share", 34), run_time=self.left("e1", "away", d=.3), rate_func=linear)
        # ---- publish the best
        self.until(T["f1"] - .3); bye(self); w = Versions(go=1.); ax = self.axis()[0]; tg = tag("illustration, simulated"); self.play(w.come(.2), FadeIn(ax), FadeIn(tg), run_time=.25); self.on("f1", "leave", d=-.2); self.play(w.to("solo", 1), run_time=.8); self.on("f1", "everybody", d=-.1); b2 = label("81%", x, 2.65, 84, GOLD); card = VGroup(RoundedRectangle(width=7.4, height=2.1, corner_radius=.15, stroke_color="#C48A58", stroke_width=3, fill_color="#1E1512", fill_opacity=1).move_to([1.6, -2.1, 0]), says("1   new model", -1.7, -1.85, 46, GOLD), says("81%", 4.95, -1.85, 46, GOLD, True), says("2   model B", -1.7, -2.75, 46, BT), says("77%", 4.95, -2.75, 46, BT, True)); self.play(FadeIn(b2), FadeIn(card), run_time=.3); self.on("f1", "four", d=-.3); g4 = plate("+4 points", x - 1.9 if x > 0 else x + 2.3, Versions.y(79.) - .1, 60, GOLD); self.play(FadeIn(g4), run_time=.3); self.on("f1", "nothing", d=-.2); g0 = plate("truly +0", x - 1.9 if x > 0 else x + 2.3, Versions.y(79.) - .1, 60, INK); self.play(FadeOut(g4), run_time=.15); self.play(FadeIn(g0), run_time=.25)
        # ---- the winner's curse
        self.until(T["g1"] - .2); bye(self); u = Curse(); tg = tag("illustration, not to scale"); self.play(u.come(.25), u.to("up", 1), FadeIn(tg), run_time=.6); yw, yl = Curse.Y0 + 1.75, Curse.Y0 + Curse.WH + .55; l0 = label("81%", 0, yw + .8, 120, "#06211D"); self.play(FadeIn(l0), run_time=.25); n = label("the winner's curse", 0, 2.85, 92, GOLD); self.on("g1", "winners", d=-.25); self.play(FadeIn(n, scale=.9), run_time=.4)
        self.on("g1", "score", d=-.3); self.play(FadeOut(l0), run_time=.2); w1 = label("worth 77%", 0, yw - .2, 58, "#06211D"); self.play(FadeIn(w1), run_time=.25); self.on("g1", "luck", d=-.4); w2 = label("luck +4", 0, yl, 70, "#2A1D05"); self.play(u.to("split", 1), FadeIn(w2), run_time=.4)
        self.on("g1", "doesnt", d=-.3); w3 = label("77%", 3.4, yw - .2, 70, "#06211D"); w4 = VGroup(label("this exam", -3.4, -3.4, 46, SAND), label("the next exam", 3.4, -3.4, 46, SAND)); self.play(u.to("nxt", 1), VGroup(w1, w2).animate.shift(LEFT * 3.4), FadeIn(w4), run_time=.8); self.play(FadeIn(w3), u.to("sink", 1), run_time=1.3); self.close(END, .3)
