"""10.9, scene 6: what experts specialise in. Shares: Jiang et al. 2024, Figure 7, layer 15, read from the figure's own shapes (data/figures.json). OLMoE: Muennighoff et al. 2024, Table 8. Brackets, law: Herbst et al. 2026."""
from kit import *

T = dict(a1=0.5, a2=6.4, b1=21.9, b2=39.5, b3=50.7)
END = 59.9
MUSIC = [(0, .5), (6, .4), (22, .5), (28, .5), (42, .4), (50, .6), (57, .4)]
MIX = np.array([FIG["mixtral"]["15"][k] for k in ("ArXiv", "PubMed Abstracts", "PhilPapers")]); COLS = (C["ink"], C["grey"] * .8, C["slate"] * 1.25)


class Corridor(Canvas):
    """Eight closed doors with bends, walking past slowly."""
    base = dict(open=0.)
    def draw(self, g, v, t):
        for j in range(4): x = -5.25 + j * 3.5; room(g, (x - 1.5, -3.0, x + 1.5, 2.6), 5, 9, changing(t + j, 9, 5, 1.3, .3, 7 * j), v["open"] * .22 * (1 + .3 * np.sin(t * 1.5 + 2 * j)), 1., t, 0., True)


class Shares(Canvas):
    """How the words of three kinds of paper are split among eight experts. apart: the three rows stand above each other; 0: side by side at the same experts."""
    base = dict(up=0., apart=1.); U = 27.
    def draw(self, g, v, t):
        p = v["apart"]
        for k in range(3):
            y = -2.7 + p * (2 - k) * 2.15; u = self.U * (1 - .66 * p)
            g.line([(-3.9 * p - 6.2 * (1 - p), y), (6.7 * p + 6.2 * (1 - p), y)], C["edge"], .04)
            for e in range(8):
                f = float(np.clip(v["up"] - .05 * e - .15 * k, 0, 1)); x = p * (-3.2 + e * 1.32) + (1 - p) * (-5.4 + e * 1.54 + (k - 1) * .42); w = .42 * p + .19 * (1 - p); g.rect(x - w, y, x + w, y + MIX[k, e] * u * f, COLS[k], 1, .25, .05)
        if p < .5: g.line([(-6.2, -2.7 + self.U / 8), (6.2, -2.7 + self.U / 8)], C["gold"], .04, 1 - 2 * p, .3, dash=[.2, .14])


class Code(Canvas):
    """A piece of code as grey blocks: the spaces at the start of each line light up. hit: how far down."""
    base = dict(hit=0.); IND = [0, 1, 1, 2, 2, 3, 1, 2, 0]; LEN = [np.random.default_rng(30 + i).uniform(.6, 1.7, 2 + i % 3) for i in range(9)]
    def draw(self, g, v, t):
        window(g, -6.7, -3.3, 6.7, 3.3)
        for i, (n, q) in enumerate(zip(self.IND, self.LEN)):
            y = 2.35 - i * .64; x = -6.2; on = float(np.clip(v["hit"] - i * .35, 0, 1)) * (.8 + .2 * np.sin(t * 4 - i))
            for k in range(n): g.rect(x + .05, y - .20, x + 1.15, y + .20, C["gold"] * on + C["win"] * (1 - on), 1, .8 * on, .05); x += 1.22
            for z in q: g.rect(x + .04, y - .15, x + z, y + .15, C["pale"] * .62, 1, .05, .05); x += z + .16


class Doors64(Canvas):
    """Sixty-four doors; on: one of them is lit; two: a second one."""
    base = dict(on=0., k=19., k2=-1., side=0.)
    def draw(self, g, v, t):
        s = v["side"]; w, h = 1.62 - .88 * s, .86 - .02 * s; x0, y0 = -6.48 - .32 * s, 3.36
        for i in range(8):
            for j in range(8):
                n = 8 * i + j; a = v["on"] if n in (int(v["k"]), int(v["k2"])) else 0.; b = (x0 + j * w + .04, y0 - (i + 1) * h + .05, x0 + (j + 1) * w - .04, y0 - i * h - .05); room(g, b, 4, 4, awake(n + 64 * int(t / .9 + n * .13), 4, 4, .5), .9 * a, 1., t, a, s < .5)


class Opened(Canvas):
    """One wide open room as the background for what its words are."""
    base = dict(o=0.)
    def draw(self, g, v, t): lit = changing(t, 8, 18, 1.0, .22); room(g, (-6.7, -3.0, 6.7, 3.0), 18, 8, lit * .55, float(ease(0, 1, v["o"])), 1., t, v["o"])


class LawScene(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Corridor(); self.play(m.come(.2), run_time=.3); self.on("a1", "nameplates", d=-.1); X = (-5.25, -1.75, 1.75, 5.25); N = [plate(q, x, 1.5, 44, "#0E1017") for q, x in zip(("Law", "Biology", "Physics", "History"), X)]
        for q in N: q[0].set_fill(GOLD, 1)
        self.on("a1", "law", d=-.3); self.play(FadeIn(N[0], shift=DOWN * .4), run_time=.3); self.on("a1", "biology", d=-.3); self.play(FadeIn(N[1], shift=DOWN * .4), run_time=.3); self.play(FadeIn(N[2], shift=DOWN * .4), FadeIn(N[3], shift=DOWN * .4), run_time=.4)
        self.on("a2", "looking", d=-.2); self.play(m.to("open", 1), run_time=.6); self.on("a2", "papers", d=-.45); bye(self, .25)
        m = Shares(); s = src("Mixtral, Jiang et al. 2024, Figure 7, layer 15 (of 0 to 31)"); L = [says(q, -6.8, 2.15 - 2.15 * k, 40, c) for k, (q, c) in enumerate((("physics*", INK), ("biology", "#C8CDDA"), ("philosophy", "#AEB4C4")))]; self.play(m.come(.2), FadeIn(s), m.to("up", 1.7), *[FadeIn(q) for q in L], run_time=.7); f = VGroup(words("* mostly physics and maths papers (arXiv)", 18, DIM).move_to([-6.75, -3.74, 0], aligned_edge=LEFT)); self.play(FadeIn(f), run_time=.2)
        self.on("a2", "almost", d=-.9); K = VGroup(*[VGroup(Square(.3, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, 3.0, 0]), says(q, x + .3, 2.87, 36, INK)) for q, x, c in (("physics*", -5.6, INK), ("biology", -1.3, "#949AA6"), ("philosophy", 2.7, "#707B8F"))]); self.play(*[FadeOut(q) for q in L], run_time=.15); self.play(m.to("apart", 0), FadeIn(K), run_time=.7); e = label("eight experts", 0, -3.2, 36, INK); q = plate("an even split", 5.3, 1.75, 34, GOLD); self.play(FadeIn(e), FadeIn(q), run_time=.3)
        self.on("a2", "notice", d=-.3); bye(self, .25); m = Code(); s = src("Mixtral, Jiang et al. 2024, Figure 8 · code: illustration"); self.play(m.come(.2), FadeIn(s), run_time=.3); self.on("a2", "spaces", d=-.2); self.play(m.to("hit", 4), run_time=2., rate_func=linear)
        # ---- sixty-four
        self.until(T["b1"] - .25); bye(self, .2); m = Corridor(); eight = plate("8 large rooms", 0, .2, 62, INK); self.play(m.come(.2), FadeIn(eight), run_time=.3); self.on("b1", "smaller", d=-.4); bye(self, .2); m = Doors64(); self.play(m.come(.2), run_time=.25); n = plate("OLMoE: 64", 0, 0, 72, INK); self.on("b1", "64", d=-.2); s = src("OLMoE, Muennighoff et al. 2024, seventh layer, Table 8"); self.play(FadeIn(n), FadeIn(s), run_time=.3)
        self.on("b1", "found", d=-.2); self.play(FadeOut(n), run_time=.25); self.play(m.to("on", 1), run_time=.35); fam = [("grandmother", 3.5, 2.1), ("brother", 3.5, -.6)]; tl = [tile_(q, x, y, None, 1.05, 54, True) for q, x, y in fam]; pc = [label(q, x, y, 38, GOLD) for q, x, y in (("92% come here", 3.5, .95), ("91% come here", 3.5, -1.75))]
        self.on("b1", "family", d=-.8); self.play(m.to("side", 1), run_time=.6); self.play(FadeIn(tl[0], shift=RIGHT * .3), run_time=.3); self.play(FadeIn(tl[1], shift=RIGHT * .3), run_time=.3); self.play(*[FadeIn(q) for q in pc], run_time=.3)
        self.on("b1", "others", d=-.2); self.play(*[FadeOut(q) for q in tl + pc], m.to("on", 0), m.to("side", 0), run_time=.5); m.set(k=37., k2=12.); self.play(m.to("on", 1), run_time=.25); u = [tile_("Then", 2.4, 1.5, None, 1.05, 54, True), tile_("Therefore", 4.6, -.1, None, 1.05, 54, True)]; self.on("b1", "then", d=-.6); self.play(m.to("side", 1), run_time=.5); self.play(FadeIn(u[0], shift=RIGHT * .3), run_time=.3); self.on("b1", "therefore", d=-.1); self.play(FadeIn(u[1], shift=RIGHT * .3), run_time=.3)
        self.on("b1", "some", d=-.3); self.play(*[FadeOut(q) for q in u], m.to("on", 0), m.to("side", 0), run_time=.5); m.set(k=50., k2=5.); self.play(m.to("on", 1), run_time=.25); z = VGroup(label("lean towards", 3.4, .75, 46, INK), label("scientific papers", 3.4, -.35, 58, GOLD)); self.on("b1", "scientific", d=-.9); self.play(m.to("side", 1), run_time=.5); self.play(FadeIn(z), run_time=.3)
        # ---- Hamburg
        self.until(T["b2"] - .25); bye(self, .2); m = Opened(); s = src("Herbst, Wermter and Lee, Hamburg, 2026 · both experts are in OLMoE"); self.play(m.come(.2), FadeIn(s), run_time=.3); self.on("b2", "closes", d=-.4); self.play(m.to("o", 1), run_time=.6); fx = label("( a + b · ( c + d", -.75, -.35, 110, INK).set_z_index(6); bk = RoundedRectangle(width=11.4, height=2.3, corner_radius=.2, stroke_width=0, fill_color="#0E1017", fill_opacity=.88).move_to([0, 0, 0]).set_z_index(5); self.play(FadeIn(bk), FadeIn(fx), run_time=.3); cl = label("))", 4.75, -.35, 110, GOLD).set_z_index(6); self.on("b2", "brackets", d=0); self.play(FadeIn(cl, scale=1.4), run_time=.35)
        self.on("b2", "even", d=-.2); self.play(FadeOut(VGroup(bk, fx, cl)), m.to("o", 0), run_time=.4); p = plate("Law?", 0, .9, 84, "#0E1017"); p[0].set_fill(GOLD, 1); self.on("b2", "law", d=-.3); self.play(FadeIn(p, shift=DOWN * .4), run_time=.35); self.on("b2", "wakes", d=-.2); q = plate("“sounds like a patent”", 0, 1.35, 72, "#0E1017"); q[0].set_fill(GOLD, 1); self.play(FadeOut(p), m.to("o", 1), run_time=.4); self.play(FadeIn(q), run_time=.3); pp = [tile_(w, x, -.55, None, 1.1, 54) for w, x in (("patents", -3.0), ("court papers", 2.4))]; self.on("b2", "patents", d=-.1); self.play(FadeIn(pp[0]), run_time=.25); self.on("b2", "court", d=-.1); self.play(FadeIn(pp[1]), run_time=.25); self.on("b2", "pushes", d=-.1); w = tile_("inventor", 0, -2.1, None, 1.15, 62, True); self.play(FadeIn(w, shift=UP * .3), run_time=.35)
        # ---- a handful on every floor
        self.until(T["b3"] - .25); bye(self, .2); f = Facade(far=0., head=24., word=21.); s = src("Kimi K3 · open rooms: illustration"); self.play(f.come(.2), FadeIn(s), f.to("head", 26), run_time=.4, rate_func=linear); self.play(f.to("head", 34), run_time=self.left("b3", "narrower", d=-.2), rate_func=linear); a = plate("not one school subject", 0, 2.6, 54, INK); self.play(FadeIn(a), f.to("head", 35), run_time=.3, rate_func=linear); self.play(f.to("head", 39), run_time=self.left("b3", "handful", d=-.3), rate_func=linear); b = plate("a new handful on every floor", 0, 2.6, 54, GOLD); self.play(FadeOut(a), run_time=.2); self.play(FadeIn(b), f.to("far", 1), f.to("head", 55), run_time=1.0, rate_func=smooth); self.play(f.to("head", 92), run_time=max(.4, END - .4 - self.renderer.time), rate_func=linear); self.close(END, .3)
