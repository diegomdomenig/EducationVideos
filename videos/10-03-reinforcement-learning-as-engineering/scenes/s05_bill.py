from kit import *
T = dict(a1=0.5, b1=24.2, c1=36.2)
END = 52.0
MUSIC = [(0, .35), (22.2, .5), (24.3, .4), (30.2, .65), (36, .35), (52.0, .35)]
RATE = [881, 975, 1358, 2949]; NAME = ["the old system", "+ refill the seats", "+ tidier new weights", "+ swap in mid-answer"]; Y = [2.2, .55, -1.1, -2.75]; UNIT = 9.9 / 2949


class Bill(Canvas):
    """Sixteen chips (c), then four lanes of tokens. l0..l3: how far each lane has grown; o1..o3: its empty outline; q: which one was it?"""
    base = dict(c=1., l0=0., l1=0., l2=0., l3=0., o1=0., o2=0., o3=0., q=0.)
    def draw(self, g, v, t):
        c = v["c"]
        if c > .01:
            for k in range(16):
                side = k // 8; x = (-6.6 if side == 0 else .4) + 1.59 * (k % 4); y = .5 - 2.45 * (k % 8 // 4); on = .5 + .5 * np.sin(t * 2.2 + k * 1.7); chip(g, x, y, x + 1.43, y + 2.1, t + k, on if side == 0 else .5 + .5 * np.sin(t * 1.1), c, 5, 7)
        for k in range(4):
            y, L, a = Y[k], RATE[k] * UNIT, 1. if k == 0 else v[f"o{k}"]; f = v[f"l{k}"]; col = C["gold"] if k == 3 else tint(4 + 4 * k); h = .43
            if (1 - c) * a > .01 and k: pul = .5 + .5 * np.sin(t * 3 - k); g.rect(-6.3, y - h, 3.3, y + h, C["trough"], a * (1 - f), .15 * v["q"] * pul, .1, mix(C["edge"], C["gold"], v["q"] * pul), .035, a * (1 - f))
            if f > .01:
                x1 = -6.3 + L * f; g.rect(-6.3, y - h, x1, y + h, C["trough"], 1, 0, .1); sp = RATE[k] / 900; n = int(L / .3) + 2; s = (t * sp * .9) % .3
                for j in range(n):
                    a0, a1 = max(-6.3, -6.6 + .3 * j + s), min(x1, -6.6 + .3 * j + s + .23)
                    if a1 - a0 > .02: g.rect(a0, y - h * .72, a1, y + h * .72, col * (.92 + .08 * np.sin(j * 2.3)), 1, .2, .05)


LEN = .18 + .5 * rnd(21, 11); LEN[4] = 1.; LEN[[k for k in range(11) if k != 4]] *= (11 * .46 - 1) / (LEN.sum() - 1); EVEN = .94 + .06 * rnd(5, 11); EVEN[4] = 1.


class Share(Canvas):
    """Eleven answers of one pile, 46% of the longest on average. even: all about equally long."""
    base = dict(grow=0., grey=0., gold=0., avg=0., even=0.)
    def draw(self, g, v, t):
        x0, x1, h = -6.45, 6.45, .5; L = LEN + (EVEN - LEN) * v["even"]
        for k in range(11):
            y = 2.62 - k * h; e = x0 + (x1 - x0) * min(L[k], v["grow"]); s = v["grey"] * (.75 + .25 * np.sin(t * 4 + k * .4)); g.rect(x0, y - .42, x0 + (x1 - x0) * v["grow"], y, mix(C["grey"], C["greyhi"], .8 * s), 1, .16 * s, .04); g.rect(x0, y - .42, e, y, mix(tint([5, 11, 8, 12, 6][k % 5]), C["gold"], v["gold"] * (k == 4)), 1, .1 + .2 * v["gold"] * (k == 4), .05)
        m = x0 + (x1 - x0) * L.mean()
        if v["avg"] > .01: g.line([(m, 2.85), (m, 2.85 - 5.95 * v["avg"])], NIGHT, .14); g.line([(m, 2.85), (m, 2.85 - 5.95 * v["avg"])], C["ink"], .06, 1, .3, dash=[.2, .16])


class S05Bill(Sc):
    T, sid = T, "s05_bill"
    def construct(self):
        c = Bill(); so = src("Olmo 3, 2025, Table 23"); self.play(c.come(.3), FadeIn(so), run_time=.35); self.on("a1", "machine"); wl = VGroup(label("8 chips write", -3.5, -3.0, 48), label("8 chips learn", 3.5, -3.0, 48)); self.play(FadeIn(wl), run_time=.45); self.on("a1", "olmo"); o = label("Olmo 3", 0, 3.0, 60); self.play(FadeIn(o), run_time=.4);
        self.on("a1", "old", 0, -.55); self.play(c.to("c", 0), FadeOut(o), FadeOut(wl), run_time=.4); nm = [says(NAME[k], -6.3, Y[k] + .55, 38) for k in range(4)]; nu = [says(f"{RATE[k]:,}", -6.3 + RATE[k] * UNIT + .25, Y[k] - .2, 60, GOLD if k == 3 else INK) for k in range(4)]; un = says("tokens a second", -6.3 + RATE[0] * UNIT + 1.95, Y[0] - .2, 40, GREY)
        self.play(FadeIn(nm[0]), c.to("l0", 1), run_time=self.left("a1", "881", 0, .1)); self.play(FadeIn(nu[0]), FadeIn(un), run_time=.4)
        q = [label("?", 5.2, Y[k] - .25, 74, GOLD, "BOLD") for k in (1, 2, 3)]
        for k, w in ((1, "refilled"), (2, "tidied"), (3, "swapped")): self.on("a1", w); self.play(FadeIn(nm[k]), FadeIn(q[k - 1]), c.to(f"o{k}", 1), run_time=.5)
        self.on("a1", "which"); self.play(c.to("q", 1), *[z.animate(rate_func=there_and_back).scale(1.25) for z in q], run_time=.8)
        self.until(self.t("b1", d=-.35)); self.play(*[FadeOut(z) for z in q], c.to("q", 0), run_time=.35)
        for k, w, n in ((1, "refilling", 0), (2, "tidying", 0), (3, "swap", 0)):
            self.on("b1", w, n, .05); self.play(c.to(f"l{k}", 1), run_time=.8 if k < 3 else 1.1); self.play(FadeIn(nu[k]), run_time=.3)
        self.on("b1", "three", 0, -.3); x3 = label("over 3 times as fast", 3.2, .35, 52, GOLD); self.play(FadeIn(x3, scale=.9), run_time=.4)
        self.until(self.t("c1", d=-.4)); s = Share(grow=.3); so = src("Olmo 3, 2025"); tg = tag(); self.swap(s, so, tg, t=.5); self.play(s.to("grow", 1), run_time=self.left("c1", "really", 0, 0)); self.play(s.to("grey", 1), run_time=.5)
        self.on("c1", "54"); p = plate("up to 54% empty", 3.1, -1.4, 54, INK, DIM); self.play(FadeIn(p, scale=.93), run_time=.4); self.on("c1", "longest"); lo = says("the longest", 6.45, 3.12, 46, GOLD, right=True); self.play(s.to("gold", 1), FadeIn(lo), run_time=.45); self.on("c1", "average"); av = label("the average", -.52, 3.12, 46); self.play(s.to("avg", 1), FadeIn(av), run_time=.5)
        self.on("c1", "if", 0, -.35); self.play(FadeOut(p), FadeOut(av), FadeOut(lo), s.to("avg", 0), s.to("gold", 0), run_time=.4); self.play(s.to("even", 1), run_time=self.left("c1", "long", 0, .3)); e = label("answers of about equal length", 0, 3.12, 46); self.play(FadeIn(e), run_time=.35); self.close(END)
