"""7.5, scene 1: three headlines and 22 pages. One tile of the wall is a billion dollars."""
from kit import *

T = dict(a1=0.5, b1=17.0, c1=32.4)
END = 48.3
MUSIC = [(0, .35), (3.6, .75), (9, .5), (17, .6), (32, .4), (37, .7), (44, .85)]
NX, NY, TW = 100, 35, .1345          # 3,500 tiles: 589 / 0.169 = about 3,490 billion dollars before the fall
def _wall():
    x = (np.arange(NX) - (NX - 1) / 2) * TW; y = (np.arange(NY) - (NY - 1) / 2) * TW + .72; X, Y = np.meshgrid(x, y); g = np.random.default_rng(4); d = np.hypot(X - 6.7, (Y + 1.65) * 1.05) + g.normal(0, .10, X.shape)
    out = np.argsort(d.ravel())[:589]; gone = np.zeros(X.size, bool); gone[out] = True; return X.ravel(), Y.ravel(), gone, d.ravel(), g.uniform(-1, 1, (X.size, 2))
WX, WY, GONE, DIST, RND = _wall()
_order = np.full(GONE.size, 0.); _g = np.flatnonzero(GONE); _order[_g[np.argsort(DIST[_g])]] = np.arange(_g.size) / _g.size
LOOSE = np.interp(_order, (0, .70, 1), (0, 2.4, 11.6))          # the second in which a tile comes loose: most of them at once, the rest one after another
def wall(m, c, v):
    a, t, q = v["a"], m.time, v["fall"]
    if a < .01: return
    s = TW * .84; sh = .72 + .14 * np.sin(.9 * t + .8 * WX - .5 * WY)
    tone = lambda k: mixed(rgb("#4C566E"), rgb("#D3DBEC"), k / 11); band = np.clip(((sh - .58) / .28 * 12).astype(int), 0, 11)
    for k in range(12):
        sel = np.flatnonzero(~GONE & (band == k)); ink(c, tone(k), a)
        for i in sel: c.rectangle(WX[i] - s / 2, WY[i] - s / 2 - v["sink"] * 7 * (1 + .3 * RND[i, 0]) ** 2, s, s)
        c.fill()
    if q > .001: glow(c, 5.6, -.9, 3.4, WRONG, .28 * a * min(1, .8 * q) * (1 - v["sink"]))
    for i in np.flatnonzero(GONE):
        u = max(0., q - LOOSE[i]); fall_ = .85 * u * u; x, y = WX[i] + RND[i, 0] * .55 * u, WY[i] - fall_
        if y < -4.2: continue
        k = min(1., 6 * u); c.save(); c.translate(x, y); c.rotate(RND[i, 1] * 3 * u); rect(c, -s / 2, -s / 2, s, s, mixed(tone(band[i]), rgb(WRONG), k), a * max(0., 1 - 2 * v["sink"])); c.restore()


def ground(m, c, v):
    for k in (1, 2, 3):
        f = v[f"t{k}"]
        if f > .01: p = foot(m.cards[k]); q = m.at_page(*m.to_[k]); thread(c, p, reach(p, q, f), 1., m.time, .10 + .5 * (1 - f))


class Headlines(Story):
    T, sid = T, "s01_headlines"
    def construct(self):
        W = Painted(wall, a=0., fall=0., sink=0.); self.add(W); tg = small("one tile = 1 billion dollars", -6.75, -3.74); src = source("TechCrunch, 27 January 2025"); self.play(W.to("a", 1.), FadeIn(tg), run_time=.4)
        nv = label("Nvidia's market value", -3.9, -2.75, 38, INK, "BOLD"); self.w("a1", 1.4); self.go(FadeIn(nv)); self.w("a1", 2.75); self.go(FadeOut(nv), t=.3); lost = label("nearly $600 billion lost in one day", -1.95, -2.75, 40, WRONG, "BOLD"); z0 = self.renderer.time; ck = lambda d, *a: self.play(W.to("fall", self.renderer.time - z0 + d), *a, run_time=d, rate_func=linear); ck(1.); ck(.8, FadeIn(lost), FadeIn(src)); ck(self.left("a1", "deepseek", 0, -.5)); ds = VGroup(label("DeepSeek", 5.05, -1.05, 50, INK, "BOLD")); ck(.5, FadeIn(ds, shift=UP * .3)); ck(self.rest("b1", .2))
        # ---- the three cards
        self.w("b1", .2); self.play(W.to("sink", 1.), *[FadeOut(q) for q in (tg, src, lost, ds)], run_time=1.5, rate_func=rate_functions.ease_in_quad)
        C = {}
        for k, line, word, d in ((1, "b1", "only", -.7), (2, "b1", "caught", -.2), (3, "b1", "third", -.3)):
            self.on(line, word, d=d); C[k] = card(k, 0, -.75, 1.8).set_z_index(12); self.play(FadeIn(C[k], scale=.8), run_time=.45)
            wait = {1: 2.0, 2: 1.9, 3: 3.0}[k]; self.until(self.renderer.time + wait); self.play(C[k].animate.scale(1 / 1.8).move_to([CX[k], 2.3, 0]), run_time=.6); C[k].set_z_index(10)
        # ---- the pages and the threads
        self.remove(W); D = Deck(ground, up=0., t1=0., t2=0., t3=0.); D.cards, D.to_ = C, {1: (13, 0, -.2), 2: (6, 0, .1), 3: (21, 0, -.2)}; D.set(a=1.); self.add(D); self.w("c1", .6); self.play(D.to("up", 22.), run_time=self.left("c1", "pages", 0, .5), rate_func=linear)
        ps = source("arXiv:2501.12948, first version, January 2025"); n22 = label("22 pages", 0, .42, 46, INK, "BOLD"); self.go(FadeIn(ps), FadeIn(n22)); self.on("c1", "headlines", d=-.2); self.play(*[C[k].animate(rate_func=there_and_back).shift(UP * .16) for k in C], FadeOut(n22), run_time=.5)
        for k, w, s in ((1, "pull", .4), (2, "thread", .5), (3, "one", .7)): self.on("c1", w, d=-.3); self.play(D.to(f"t{k}", 1.), run_time=s)
        self.w("c1", 12.9); dark = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=.86).set_z_index(24); ti = title("What the Paper Said", "and What the World Heard", y=.35, size=72); self.play(FadeIn(dark), FadeIn(ti), run_time=.5); self.finish(END, .4)
