"""5.6, scene 2: why the gift does no harm on average. The triangle balances on a fingertip at the model's own point."""
from kit import *

T = dict(a1=0.5, b1=16.2, c1=31.0, c2=37.6, d1=47.4, e1=64.8)
END = 71.4
MUSIC = [(0, .4), (14, .5), (24, .3), (30, .15), (31, .8), (40, .6), (48, .35), (60, .5), (64, .7)]
STEP = [(0.8, "22"), (-.2, "8"), (-.2, "8"), (-.2, "105"), (-.2, "8")]; SX = [-1.25 + 1.72 * k for k in range(5)]; SY, SH = -2.35, 6.0


def knob(m, c, v):
    """One weight, pushed up once and pressed down four times."""
    a, n = v["a"], v["n"]; h = 0.
    stroke(c, [(-2.3, SY), (6.6, SY)], .035, SOFT, .8 * a)
    for k in range(5): y = SY + SH * (0 if k == 0 else .8 - .2 * k); c.set_dash([.1, .1]); ink(c, SOFT, .4 * a); c.set_line_width(.03); c.rectangle(SX[k] - .8, y, 1.6, SH * (.8 if k == 0 else .2)); c.stroke(); c.set_dash([])
    for k, (d, _) in enumerate(STEP):
        f = float(np.clip(n - k, 0, 1)); f = f * f * (3 - 2 * f)
        if f < .01: break
        y0, y1 = SY + h * SH, SY + (h + d * f) * SH; col = "#FFDF6B" if d > 0 else INK; rect(c, SX[k] - .8, min(y0, y1), 1.6, abs(y1 - y0), col, .95 * a); h += d * f
        if k < 4: stroke(c, [(SX[k] + .8, y1), (SX[k] + .92, y1)], .04, SOFT, .9 * a)
    dial(c, -4.65, -.05, 1.75, h * .9, a, 0.)


class Fingertip(VoiceScene):
    T, sid = T, "s02_plate"
    def construct(self):
        t = Triangle(); N = t.names(); self.play(FadeIn(t), FadeIn(N), run_time=.4); self.on("a1", "corner", d=-.3); self.go(LaggedStart(*[Indicate(m, scale_factor=1.35, color=GOLD if k == 0 else INK) for k, m in enumerate(N)], lag_ratio=.3), t=1.2); self.on("a1", "point", d=-.1); self.play(t.to("ring", .99), run_time=1.); t.set(ring=0.)
        hd = VGroup(label("answer", 3.7, 2.75, 36, SOFT), label("score", 5.75, 2.75, 36, SOFT)); rows = VGroup(*[label(s, 3.7, 1.35 - 1.55 * k, 66, GOLD if k == 0 else INK, "BOLD") for k, s in enumerate(ANSWERS)]); s0 = VGroup(*[label(s, 5.75, 1.35 - 1.55 * k, 66, INK, "BOLD") for k, s in enumerate(("1", "½", "0"))]); s1 = VGroup(*[label(s, 5.75, 1.35 - 1.55 * k, 72, GOLD, "BOLD") for k, s in enumerate(("11", "10½", "10"))])
        self.on("a1", "whenever", d=-.1); self.go(FadeIn(hd[0]), FadeIn(rows), t=.35); self.on("a1", "pulls", d=-.1); [self.play(t.to(f"e{j}", 1.), run_time=.45) for j in (1, 0, 2)]; self.on("a1", "score", d=-.2); self.go(FadeIn(hd[1]), FadeIn(s0), t=.35)
        self.on("a1", "10", d=-.2); self.play(LaggedStart(*[AnimationGroup(FadeOut(a, shift=UP * .4), FadeIn(b, shift=UP * .4)) for a, b in zip(s0, s1)], lag_ratio=.2), run_time=.9); self.on("a1", "pulls", 1, d=-.4); self.play(t.to("push", 1.), run_time=.4); self.wait(1.4)
        # ---- a plate
        self.until(self.T["b1"] - .1); self.play(*[FadeOut(m) for m in (hd, rows, s1)], *[t.to(f"e{j}", 0.) for j in range(3)], t.to("push", 0.), run_time=.5); pl = Plate3(a=0., flat=1., fx=1 / 3, fy=1 / 3, tip=1.); self.on("b1", "think", d=-.3); self.add(pl); self.play(pl.to("a", 1.), t.to("a", 0.), FadeOut(N), run_time=.4); self.remove(t); self.play(pl.to("flat", 0.), run_time=1.3, rate_func=smooth)
        pl.v["wob"].set_value(1.)
        tags = VGroup(*[VGroup(label(s, 0, .40, 54, GOLD if k == 0 else INK, "BOLD"), label(q, 0, -.28, 36, SOFT)) for k, (s, q) in enumerate(zip(ANSWERS, ("20%", "50%", "30%")))]).set_z_index(8)
        for k, m in enumerate(tags): m.add_updater(lambda g, k=k: g.move_to([*((lambda p: (p[0] + 1.2, min(p[1] - .15, 3.1)) if k == 0 else (p[0], p[1] + .92))(pl.crown(k))), 0]))
        self.on("b1", "weight", d=-.2); self.play(pl.to("w", 1.), run_time=1.0, rate_func=rate_functions.ease_in_quad); self.go(FadeIn(tags), t=.4); self.on("b1", "where", d=-.2); q = label("?", 6.1, 1.9, 170, GOLD, "BOLD"); self.play(FadeIn(q, scale=1.3), pl.to("fx", .5), pl.to("fy", .2), run_time=1.1); end = self.real(self.T["c1"]) + .1
        way = ((.12, .28), (.42, .5), (.08, .72)); d = (end - self.renderer.time) / 3; [self.play(pl.to("fx", x), pl.to("fy", y), run_time=d, rate_func=smooth) for x, y in way]
        self.play(pl.to("fx", .2), pl.to("fy", .5), pl.to("wob", 0.), FadeOut(q), run_time=.65); self.play(pl.to("ring", .99), run_time=.8); pl.set(ring=0.); self.on("c1", "8", d=0.); self.go(Indicate(tags[1], color=INK, scale_factor=1.35), t=.7); self.on("c1", "22", d=0.); self.go(Indicate(tags[0], color=GOLD, scale_factor=1.35), t=.7)
        # ---- how often, how far
        self.on("c2", "weight", d=-.2); a = plate("weight = how often", -4.6, -2.75, 36, GOLD, GOLD); self.play(pl.to("heavy", 1.), FadeIn(a), run_time=.5); self.on("c2", "distance", d=-.3); b = plate("distance = how far it pulls", 4.0, -2.75, 36); self.play(pl.to("heavy", 0.), pl.to("e", 1.), FadeIn(b), run_time=.8); self.on("c2", "same", d=-.2); [self.play(pl.to("e", .85), run_time=.25) or self.play(pl.to("e", 1.), run_time=.25) for _ in range(2)]; self.on("c2", "cancel", d=-.1); self.play(pl.to("ring", .99), run_time=1.0); pl.set(ring=0.)
        # ---- one weight
        self.until(self.T["d1"] - .1); K = Painted(knob, live=False, a=0., n=0.); self.add(K); nm = VGroup(label("weight", -4.65, 3.45, 44, SOFT), label("for 22", -4.65, 2.7, 54, GOLD, "BOLD")); self.play(*[FadeOut(m) for m in (a, b)], FadeOut(tags), pl.to("a", 0.), K.to("a", 1.), FadeIn(nm), run_time=.45); self.remove(pl); up = label("one throw each", -4.65, -2.98, 40, SOFT); th = VGroup(*[big(s, x, -2.95, .88, GOLD if s == "22" else INK) for x, (_, s) in zip(SX, STEP)]); self.on("d1", "1", d=-.2); self.go(FadeIn(up), t=.3)
        self.on("d1", "own", d=-.2); self.go(FadeIn(th[0], scale=1.3), t=.3); self.on("d1", "up", 1, d=-.4); num = VGroup(*[label(s, x, y, z, "#22242C", "BOLD") for s, x, y, z in [("+0.8", SX[0], 0., 48)] + [("−0.2", SX[k], SY + SH * (.9 - .2 * k) - .14, 46) for k in range(1, 5)]]).set_z_index(6); self.play(K.to("n", 1.), run_time=.8); self.go(FadeIn(num[0]), t=.25)
        self.on("d1", "other", d=-.2)
        for k in range(1, 5): self.play(FadeIn(th[k], scale=1.3), K.to("n", k + 1.), run_time=.36); self.play(FadeIn(num[k]), run_time=.1)
        self.on("d1", "together", d=-.2); br = Brace(Line([SX[1] - .8, 2.5, 0], [SX[4] + .8, 2.5, 0]), UP, color=SOFT).set_fill(SOFT); bt = label("4 × 0.2 = 0.8", 3.05, 3.25, 56, INK, "BOLD"); self.go(FadeIn(br), FadeIn(bt), t=.35); self.on("d1", "nothing", d=-.3); zr = plate("nothing left", 1.35, -1.2, 36, GOLD, GOLD); self.go(FadeIn(zr, scale=1.1), t=.35); self.on("d1", "10", d=-.2); z2 = plate("10 × 0 = 0", 1.35, -1.2, 42, GOLD, GOLD); self.go(FadeOut(zr), FadeIn(z2), t=.35)
        # ---- uphill stays
        self.until(self.T["e1"] - .15); t = Triangle(a=0., up=3.6); N = t.names(); self.add(t); w0 = label("+0", 4.4, .5, 150, INK, "BOLD"); self.play(*[FadeOut(m) for m in (nm, th, num, br, bt, z2, up)], K.to("a", 0.), t.to("a", 1.), FadeIn(N), FadeIn(w0), run_time=.45); self.remove(K); w = label("+10", 4.4, .5, 150, GOLD, "BOLD"); self.on("e1", "gift", d=-.2); self.go(FadeOut(w0, shift=UP * .5), FadeIn(w, shift=UP * .5), t=.4); self.on("e1", "uphill", d=-.3); u = label("the way uphill", 4.7, -1.35, 44, GOLD, "BOLD"); u2 = label("exactly as before", 4.7, -2.1, 40, SOFT); self.go(FadeIn(u), t=.3); self.on("e1", "same", d=-.2); self.play(FadeIn(u2), t.to("ring", .99), run_time=.8); self.finish(END)
