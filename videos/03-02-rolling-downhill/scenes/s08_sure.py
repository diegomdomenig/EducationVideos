"""3.2, scene 8: how sure are we? Rare words aren't everything, and Adam has no guarantee."""
from kit import *

T = dict(a1=0.5, a2=12.4, b1=22.7, b2=29.7, b3=40.6)
END = 45.1
MUSIC = [(0, .35), (10, .5), (20, .4), (29, .3), (31.5, .15), (36, .5), (40, .6)]
SEQ = "".join(np.random.default_rng(6).choice(list("ACGT"), 60, p=[.29, .21, .21, .29])); PAIR = dict(A="T", T="A", C="G", G="C")
HUE = dict(A="#E9E4D6", T="#B9A97F", C="#8E97AC", G="#CDD3E0")
FAST = fast(24)
# the counterexample: one weight. One push in three is strong and to the left, the two others are weak and to the right. Adam, with a short memory for the usual size, ends up at the right-hand end.
WALK = [0.]
for _k in range(26): WALK.append(float(np.clip(WALK[-1] + (-.13, .10, .16)[_k % 3], -1, 1)))


def helix(m, c, v):
    """A turning double strand across the whole frame, a coloured rung for each pair of letters."""
    t = m.time; a = v["a"]; y0 = v["y"]; R = v["r"]; xs = np.linspace(-8, 8, 240); ph = lambda x: .85 * x - 1.1 * t
    A1, A2 = [(x, y0 + R * np.sin(ph(x)), np.cos(ph(x))) for x in xs], [(x, y0 - R * np.sin(ph(x)), -np.cos(ph(x))) for x in xs]
    def strand(P, front):
        for p, q in zip(P, P[1:]):
            if (p[2] > 0) == front: stroke(c, [p, q], .13 + .06 * p[2], rgb(SOFT) * (.62 + .38 * p[2]), a)
    strand(A1, False); strand(A2, False)
    for i in range(48):
        x = -8 + .34 * i; s, z = np.sin(ph(x)), np.cos(ph(x)); L = SEQ[i]
        for sg, ch in ((1, L), (-1, PAIR[L])): stroke(c, [(x, y0 + .04 * sg), (x, y0 + sg * R * s * .95)], .13, rgb(HUE[ch]) * (.55 + .3 * abs(s)), a)
    strand(A1, True); strand(A2, True)


def one(m, c, v):
    """One weight on a slope. n: steps so far; the arrows are the last three pushes."""
    a = v["a"]; X = lambda q: 4.7 * q; Y = lambda q: -1.35 + 1.0 * q + .25 * q * q; xs = np.linspace(-1.6, 1.6, 120)
    c.move_to(X(-1.6), -4.2); [c.line_to(X(q), Y(q)) for q in xs]; c.line_to(X(1.6), -4.2); c.close_path(); g = cairo.LinearGradient(X(-1.1), 0, X(1.1), 0); [g.add_color_stop_rgba(u, *CALM[np.round([255 * np.interp(u, (0, .6, 1), z) for z in zip(rgb("#2B2418"), rgb("#76582A"), rgb("#E9C767"))]).astype(int)] / 255, a) for u in np.linspace(0, 1, 40)]; c.set_source(g); c.fill()
    stroke(c, [(X(q), Y(q)) for q in xs], .05, rgb("#F3E2AC"), a)
    for q, k in ((-1, INK), (1, WRONG)): stroke(c, [(X(q), Y(q)), (X(q), Y(q) + .75)], .05, k, a); disc(c, X(q), Y(q), .10, k, a)
    n = v["n"]; i = int(n); f = ease(0, .75, n - i); p = WALK[min(i, 26)] * (1 - f) + WALK[min(i + 1, 26)] * f; x, y = X(p), Y(p) + .27
    if v["push"] > .01:
        k = i % 3; L = (-2.4, 1.1, 1.1)[k] * ease(0, .3, n - i) * (1 - ease(.9, 1, n - i)); arrow(c, (x, y + .62), (x + L, y + .62), .17 if k == 0 else .09, INK, a * v["push"], .42 if k == 0 else .3)
    ball(c, x, y, .24, True, a)


def run(m, c, v):
    q, p = along(FAST, v["sf"]); trail(m, c, v, q, .032, 1); x, y, k, _ = m.at(*p, .15, v); ball(c, x, y, max(.17 * k, .115), True)


class Sure(VoiceScene):
    T, sid = T, "s08_sure"
    def construct(self):
        F = label("rare words?", 0, 2.35, 76, GOLD, "BOLD"); K = Tanks("sgd", -6.2, 6.2, -3.1, 1.5, step=15000., pick=9.); self.play(FadeIn(K), FadeIn(F, scale=.96), run_time=.45); self.on("a1", "debated"); self.play(F.animate.scale(1.06), run_time=.6); self.on("a1", "another", d=-.35)
        H = Painted(helix, a=0., y=0., r=1.9); src = source("Zhang, Islamov et al., 2026"); self.play(FadeOut(F), FadeOut(K), run_time=.3); self.add(H); self.play(H.to("a", 1.), FadeIn(src), run_time=.5)
        self.on("a1", "only", d=-.3); X = [-4.5, -1.5, 1.5, 4.5]; fr = [.29, .21, .21, .29]; tl = VGroup(*[tile(ch, x, -.75, INK, 58) for ch, x in zip("ACGT", X)]); self.play(H.to("y", 2.25), H.to("r", 1.05), FadeIn(tl, lag_ratio=.12), run_time=.7)
        self.on("a1", "none", d=-.1); br = VGroup(*[Rectangle(width=1.15, height=f * 5.2, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x, -3.2, 0], aligned_edge=DOWN) for x, f in zip(X, fr)]); self.play(*[GrowFromEdge(b, DOWN) for b in br], run_time=.6)
        # ---- Adam's lead depends on the batch
        self.on("a1", "and", 1, d=-.05); C = Chart(4, 1024, -4, 16, (4, 16, 64, 256, 1024), (0, 5, 10, 15), "passages read for each step", "Adam's lead over plain descent (% of the final surprise)", logx=True); z = Line(C.at(4, 0), C.at(1024, 0), color=SOFT, stroke_width=4); D = {k: [C.at(x, -y) for x, y in CURVES["batch"][k]] for k in ("dna", "text")}; dn, tx = (VGroup(polyline(p, k, 7), *[Dot(q, radius=.10, color=k) for q in p]) for p, k in ((D["dna"], GOLD), (D["text"], INK)))
        s2 = source("values read from Zhang, Islamov et al. 2026, Figure 1"); self.play(FadeOut(tl), FadeOut(br), FadeOut(src), H.to("a", 0.), run_time=.3); self.remove(H); self.play(FadeIn(C.axes), FadeIn(z), FadeIn(s2), run_time=.35); ld = label("DNA", D["dna"][3][0] - .5, D["dna"][3][1] + .25, 36, GOLD, "BOLD"); self.play(Create(dn), run_time=.7); self.play(FadeIn(ld), run_time=.25)
        self.on("a2", "each"); lt = label("text", D["text"][3][0] - .3, C.at(4, 3.6)[1], 36, INK, "BOLD"); self.play(Create(tx), run_time=1.0); self.play(FadeIn(lt), run_time=.25); self.on("a2", "few"); few = Rectangle(width=C.at(24, 0)[0] - C.at(4, 0)[0], height=5.25, stroke_width=0, fill_color=INK, fill_opacity=.08).move_to([C.at(4, 0)[0], .125, 0], aligned_edge=LEFT).set_z_index(-2); self.play(FadeIn(few), run_time=.35)
        self.on("a2", "win", d=-.2); ring = Circle(.3, color=INK, stroke_width=6).move_to(D["text"][0]); wn = label("plain descent wins", D["text"][0][0] + 2.25, C.at(4, -3.2)[1], 28, INK); self.play(Create(ring), FadeIn(wn), run_time=.4); self.on("a2", "leading"); self.play(FadeOut(few), run_time=.4)
        # ---- no guarantee
        self.until(self.T["b1"] - .2); pg = sheet(8.6, 6.4).move_to([0, .1, 0]); th = words("Theorem", 40, PENCIL, "BOLD").move_to([-3.6, 1.95, 0], aligned_edge=LEFT); li = [ink_lines(7.2, 3, gap=.34).move_to([0, 1.0, 0]), ink_lines(7.2, 4, gap=.34).move_to([0, -1.75, 0])]; st = words("Adam gets there in the end.", 40, PENCIL).move_to([0, -.15, 0]); self.play(*[FadeOut(z_) for z_ in (C.axes, z, dn, tx, ld, lt, ring, wn, s2)], run_time=.3)
        s3 = source("in our words, after Kingma & Ba 2014"); self.play(FadeIn(pg, shift=UP * .2), FadeIn(th), *[FadeIn(q) for q in li], FadeIn(s3), run_time=.5); self.on("b1", "gets"); hi = highlight(st); self.play(FadeIn(st), run_time=.4); self.add(hi, st); self.play(swipe(hi), run_time=.7)
        self.on("b2", "wrong", d=-.2); cr = [pen([(-3.3, .35), (-1, -.05), (1.2, -.3), (3.4, -.65)], 12), pen([(-3.2, -.7), (-1, -.2), (1.2, .1), (3.4, .4)], 12)]; self.play(Create(cr[0]), run_time=.3); self.play(Create(cr[1]), run_time=.3)
        self.on("b2", "problem", d=-.2); O = Painted(one, a=0., n=0., push=0.); self.play(*[FadeOut(q) for q in (pg, th, *li, st, hi, *cr, s3)], run_time=.35); self.add(O); s4 = source("after Reddi, Kale & Kumar, 2018"); ill = tag(); bw = VGroup(label("best", -4.7, -1.15, 34, INK, "BOLD"), label("worst", 4.7, .95, 34, WRONG, "BOLD")); t1 = label("one weight", 0, 2.9, 44, INK, "BOLD"); self.play(O.to("a", 1.), FadeIn(s4), FadeIn(ill), FadeIn(bw), run_time=.45); self.on("b2", "one", d=-.1); self.play(FadeIn(t1), O.to("push", 1.), run_time=.4)
        self.play(O.to("n", 6.), run_time=self.left("b2", "adam", 0, -.1), rate_func=linear); self.play(O.to("n", 26.), run_time=max(1., self.t("b3") - .5 - self.renderer.time), rate_func=linear)
        # ---- people kept using it
        self.until(self.T["b3"] - .35); L = Land(valley, run, near=1.5, slices=360, sf=2.); self.dip([O, s4, bw, t1], [L]); self.play(L.to("sf", 21.), L.to("camy", -6.), run_time=max(1., END - .5 - self.renderer.time), rate_func=linear); self.finish(END)
