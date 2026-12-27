"""3.1, scene 2: the crawler, a page undressed down to its tokens, and ten pages to judge."""
from kit import *

T = dict(a1=0.4, a2=8.5, b1=15.1, b2=22.9, c1=27.4, c2=35.4, c3=40.2, d1=46.9, e1=51.4, e2=58.8)
END = 65.1
MUSIC = [(0, .6), (13, .45), (25, .5), (44, .2), (47, .5)]
N = 1500; r = np.random.default_rng(4); K = np.arange(N); ang = K * PI * (3 - 5 ** .5); RAD = .88 * np.sqrt(K + .3); PX, PY = RAD * np.cos(ang) * 1.12 + r.normal(0, .10, N), RAD * np.sin(ang) + r.normal(0, .10, N)
WHAT = [str(k) for k in r.choice(ALL, N, p=[.09, .10, .08, .09, .06, .08, .01, .09, .07, .07, .15, .11])]; TILT = r.uniform(-.12, .12, N)
FROMK = [0] + [int(np.argmin((PX[:k] - PX[k]) ** 2 + (PY[:k] - PY[k]) ** 2 + r.uniform(0, 1.4, k))) for k in range(1, N)]


def crawl(m, c, v):
    n, z = v["n"], v["zoom"]; c.save(); camera(c, z, v["cx"], v["cy"]); seen = [k for k in range(N) if abs(PX[k] - v["cx"]) * z < 7.7 and abs(PY[k] - v["cy"]) * z < 4.6]
    for k in seen:
        if 0 < k < n + 1: q = FROMK[k]; f = min(1., n + 1 - k); stroke(c, [(PX[q], PY[q]), (PX[q] + (PX[k] - PX[q]) * f, PY[q] + (PY[k] - PY[q]) * f)], .03 + .012 / z, "#CFC9B8", .55)
    for k in seen:
        g = float(np.clip(n - k, 0, 1))
        if g > 0: put(c, WHAT[k], PX[k] + .10 * g, PY[k] - .10 * g, .98, TILT[k], .55)            # the copy it takes
        put(c, WHAT[k], PX[k], PY[k], .98 * (1 + .22 * np.exp(-((n - k - .5) / 1.2) ** 2)), TILT[k], .12 + .88 * g)
    k = int(min(n, N - 1)); f = n - k; q = FROMK[min(k + 1, N - 1)]; j = min(k + 1, N - 1); x, y = PX[q] + (PX[j] - PX[q]) * f, PY[q] + (PY[j] - PY[q]) * f
    for a, o in ((.55, .10), (.34, .18), (.16, 1.)): ink(c, INK, o * v["spark"]); c.arc(x, y, a / z ** .5, 0, 7); c.fill()
    c.restore()


CODE = ['<!doctype html><html lang="en"><head><meta charset="utf-8">', '<link rel="stylesheet" href="/css/main.css?v=81">', '<script>window.dataLayer=window.dataLayer||[];</script>', '<div class="nav nav--wide" id="top"><ul><li class="on">', '<a href="/shop" onclick="track(17)">Shop</a></li><li>', '<div class="hero" style="margin:0 auto;padding:12px 0">', '<img src="/img/loaf_800.jpg" width="800" alt="">', '<h1 class="t2">Why bread rises</h1><div class="ad-slot"></div>', '<p class="body">Yeast is alive. It eats the sugar in the', 'flour and breathes out gas.<span class="sp"></span></p>', '<div class="share"><button data-id="4471">Share</button>', '<ul class="related"><li><a href="/p/118">More</a></li></ul>', '<footer><div class="cols-3"><div class="col"></div>', '<script async src="/js/bundle.min.js"></script></body></html>']


class Ten(VoiceScene):
    T, sid = T, "s02_ten"
    def construct(self):
        P = Painted(crawl, n=0., zoom=1.35, cx=0., cy=0., spark=1.); self.add(P); ill = tag("illustration: invented pages"); self.play(FadeIn(ill), run_time=.3)
        self.play(P.to("n", 5., rate_func=linear), P.to("zoom", 1.15), run_time=self.left("a1", "program")); self.play(P.to("n", 34., rate_func=rate_functions.ease_in_quad), P.to("zoom", .78), run_time=self.left("a1", "whatever")); 
        self.play(P.to("n", 700., rate_func=rate_functions.ease_in_sine), P.to("zoom", .30), run_time=self.left("a2", "weeks", 0, .3))
        n1, n2 = plate("2.36 billion pages", 0, .35, 66), plate("one crawl, two weeks in December 2026", 0, -.85, 30); src = source("Common Crawl, December 2026"); self.play(P.to("n", 1499., rate_func=rate_functions.ease_out_sine), P.to("zoom", .24), P.to("spark", 0.), FadeIn(src), FadeIn(n2), run_time=self.left("a2", "more")); self.play(FadeIn(n1, scale=.9), run_time=.4)
        # ---- one page, as you see it
        self.until(self.T["b1"] - .3); x0 = -4.6; frame = RoundedRectangle(width=10.4, height=7.0, corner_radius=.16, stroke_color=EDGE, stroke_width=3, fill_color="#F1EDE3", fill_opacity=1).move_to([0, .12, 0]); bar = Rectangle(width=10.4, height=.82, stroke_width=0, fill_color="#35506B", fill_opacity=1).move_to([0, 3.05, 0]); nav = VGroup(label("Home", -4.1, 2.95, 24, INK), label("Recipes", -2.6, 2.95, 24, INK), label("Shop", -1.1, 2.95, 24, INK), RoundedRectangle(width=1.7, height=.46, corner_radius=.2, stroke_width=0, fill_color="#D9793B", fill_opacity=1).move_to([4.0, 3.05, 0]), label("Sign in", 4.0, 2.97, 22, INK))
        photo = VGroup(Rectangle(width=5.0, height=3.2, stroke_width=0, fill_color="#B9CBD6", fill_opacity=1).move_to([-2.3, .7, 0]), loaf(2.9, -2.3, .65)); side = VGroup(*[VGroup(Rectangle(width=3.6, height=1.0, stroke_width=0, fill_color=q, fill_opacity=1).move_to([2.9, 1.75 - 1.2 * k, 0]), label(s, 2.9, 1.66 - 1.2 * k, 23, PENCIL)) for k, (q, s) in enumerate((("#E7C7B0", "Flour, 5 kg"), ("#CFE0C8", "Baking tins"), ("#E9D9A5", "Newsletter")))])
        text = typed(["Why bread rises"], x0 - .1, -1.55, 36, color=PENCIL, weight="BOLD"); body = typed(["Yeast is alive. It eats the sugar in the flour", "and breathes out gas. The dough is stretchy."], x0 - .1, -2.2, 26, .5, PENCIL)
        self.play(P.to("_o", 0.), FadeOut(n1), FadeOut(n2), FadeOut(src), FadeIn(VGroup(frame, bar, nav, photo, side, text, body), scale=.92), run_time=.5); self.remove(*self.mobjects); page = VGroup(frame, bar, nav, side, text, body); self.add(frame, bar, nav, photo, side, text, body, ill)
        self.on("b1", "picture"); self.play(photo.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 7).rotate(-.25), run_time=.75); self.remove(photo); self.on("b1", "layout"); mat = typed(CODE, -6.3, 3.25, 24, .505, SOFT); mat.set_z_index(1)
        self.play(FadeOut(nav, shift=UP * .8), FadeOut(bar, shift=UP * .8), side.animate(rate_func=rate_functions.ease_in_quad).shift(RIGHT * 7), run_time=.55); self.play(FadeOut(frame), FadeOut(text), FadeOut(body), LaggedStart(*[FadeIn(l) for l in mat], lag_ratio=.04), run_time=.55); self.remove(side)
        self.on("b1", "code"); keep = typed(["Why bread rises.", "Yeast is alive. It eats the sugar in the flour", "and breathes out gas. The dough is stretchy."], -5.6, .55, 40, .85); q = np.random.default_rng(2); self.play(LaggedStart(*[l.animate(rate_func=rate_functions.ease_in_quad).shift([q.uniform(5, 9), q.uniform(-1, 1), 0]).set_opacity(0) for l in mat], lag_ratio=.03), FadeIn(keep, run_time=.9), run_time=1.1); self.remove(*mat)
        # ---- tokens
        LINES = ("Why bread rises . Yeast is alive .", "It eats the sugar in the flour", "and breathes out gas . The dough"); self.on("b2", "cut"); row = VGroup()
        for i, line in enumerate(LINES):
            ts, x = [tile(s, 0, 0, INK, 47, 1.35) for s in line.split()], 0; fit = min(1., (13.5 - .16 * (len(ts) - 1)) / sum(q.width for q in ts)); [q.scale(fit) for q in ts]
            wide = sum(q.width + .16 for q in ts) - .16; x = -wide / 2
            for q in ts: q.move_to([x + q.width / 2, 2.05 - 2.0 * i, 0]); x += q.width + .16; row.add(q)
        self.play(FadeOut(keep, scale=.95), LaggedStart(*[FadeIn(q, shift=UP * .2) for q in row], lag_ratio=.03), run_time=.7); back = VGroup(*[VGroup(q[0].copy().set_stroke(EDGE), label("?", q.get_x(), q[0].get_y() - .17, 47, EDGE)).set_z_index(3) for q in row])
        self.on("b2", "model"); self.play(*[FadeIn(q) for q in back[2:]], run_time=.35); self.on("b2", "guess"); dt = max(.12, (self.T["c1"] - .3 - self.renderer.time) / 14)
        for k in range(2, 16): self.play(FadeOut(back[k], shift=UP * .3), row[k][0].animate(rate_func=there_and_back).set_stroke(GOLD, 6), run_time=dt); 
        band = VGroup(row, back)
        # ---- ten pages
        self.until(self.T["c1"] - .25); SLOT = {k: A(-5.3 + 2.65 * (i % 5), 1.87 - 3.62 * (i // 5)) for i, k in enumerate(KINDS)}; S = {k: sheet10(k) for k in KINDS}; self.play(FadeOut(row), FadeOut(VGroup(*back[16:])), FadeIn(S["table"].scale(2.05).move_to([0, 0, 0]).set_z_index(8), scale=.7), run_time=.4); self.remove(band)
        cue = [("parked", self.T["c1"] + 1.0), ("wedding", self.T["c1"] + 1.9), ("menu", self.t("c1", "menu", 0, -.3)), ("words", self.t("c1", "list", 0, -.2)), ("hose", self.t("c2", "garden", 0, -.2)), ("code", self.t("c2", "broken", 0, -.2)), ("prize", self.t("c2", "prize", 0, -.3)), ("forum", self.t("c3", "forum", 0, -.35)), ("bread", self.t("c3", "here", 0, -.35))]; last = "table"
        for k, at in cue:
            self.until(at); m = S[k]; m.scale(2.05).move_to([0, 0, 0]).set_z_index(8); acts = [FadeIn(m, scale=.7)]
            if last: S[last].set_z_index(6); acts.append(S[last].animate.scale(1 / 2.05).move_to(SLOT[last]))
            self.play(*acts, run_time=.38); last = k
        self.until(self.T["d1"] - .55); self.play(S[last].animate.scale(1 / 2.05).move_to(SLOT[last]), run_time=.45); shade = {k: Rectangle(width=2.6, height=3.45, stroke_width=0, fill_color=BG, fill_opacity=0).move_to(SLOT[k]).set_z_index(10) for k in KINDS}; self.add(*shade.values()); q = np.random.default_rng(9)
        for _ in range(5): off = set(q.choice(KINDS, 5, replace=False)); self.play(*[shade[k].animate.set_fill(opacity=.78 if k in off else 0.) for k in KINDS], run_time=.5); self.wait(.14)
        self.until(self.T["e1"] - .1); self.play(*[shade[k].animate.set_fill(opacity=0. if k == "bread" else .78) for k in KINDS], run_time=.35); self.on("e1", "forum", d=-.35); self.play(shade["forum"].animate.set_fill(opacity=.35), run_time=.3)
        # ---- skimming, and paying for every token
        self.on("e1", "skim", d=-1.0); one = sheet10("words", 2.1).set_z_index(12); self.play(*[FadeOut(m) for m in (*S.values(), *shade.values())], FadeIn(one, scale=.8), run_time=.45); glint = Rectangle(width=5.0, height=.7, stroke_width=0, fill_color=INK, fill_opacity=.55).move_to([0, 3.0, 0]).set_z_index(13); self.play(FadeIn(glint), run_time=.1); self.play(glint.animate(rate_func=linear).shift(DOWN * 6), run_time=.5); self.remove(glint)
        self.until(self.t("e1", "model") + .1); A1, H1 = "phone case cheap phone case blue phone case best phone".split(), [6.2, 4.6, 5.4, 1.7, .5, 4.4, .6, .25, 3.6, .3]; A2, H2 = "Yeast is alive . It eats the sugar in the".split(), [6.0, 1.2, 4.3, 1.5, 1.8, 3.9, 1.1, 2.6, 1.6, .5]; rows = []
        for ws, hs, y in ((A1, H1, .8), (A2, H2, -2.6)):
            ts, x = [], 0
            for s in ws: t = tile(s, 0, y, INK, 33 if y < 0 else 28.5, .74); ts.append(t); x += t.width + .16
            fit = min(1., (13.5 - .16 * (len(ts) - 1)) / sum(t.width for t in ts)); [t.scale(fit, about_point=t[0].get_center()) for t in ts]; x = -sum(t.width + .16 for t in ts) / 2
            for t in ts: t.shift(RIGHT * (x + t.width / 2 + .08 - t.get_x())); x += t.width + .16
            rows.append((VGroup(*ts), [bricks(h, t.get_x(), y + .45, .62, .345) for h, t in zip(hs, ts)]))
        self.play(FadeOut(one), FadeIn(rows[0][0]), FadeIn(rows[1][0]), run_time=.4); step = max(.2, (self.t("e2", "even") - self.renderer.time) / 10)
        for k in range(10): self.play(*[t[0][k][0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for t in rows], *[FadeIn(t[1][k], shift=DOWN * .35) for t in rows], run_time=step)
        self.on("e2", "phone"); self.play(*[t.animate(rate_func=there_and_back).shift(UP * .12) for t in rows[0][0]], run_time=.6); self.on("e2", "pull"); arrows = VGroup(*[Arrow(A(t.get_x(), y - .40), A(t.get_x(), y - .40 - .16 - .085 * min(h, 5)), buff=0, stroke_width=5, color=INK, max_tip_length_to_length_ratio=.45) for (g, _), hs, y in ((rows[0], H1, .8), (rows[1], H2, -2.6)) for t, h in zip(g, hs)]); self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=.03), run_time=.6); self.finish(END)
