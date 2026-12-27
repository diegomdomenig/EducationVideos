"""11.1, scene 1: a real exam question, and its key. MMLU, virology, test set, row 77. Definitions: CDC. The eight sheets are an illustration."""
from kit import *

T = dict(a1=0.5, b1=16.8, c1=22.8, d1=31.7, e1=44.8)
END = 53.0
MUSIC = [(0, .35), (13, .55), (18, .35), (24, .5), (32, .45), (46, .6)]


class World(Canvas):
    """Points of light for the land. spread: how far a pandemic has got from its spark. home: light of a disease that stays in one place."""
    base = dict(spread=0., home=0., land=1.)
    LAND = [(-4.3, 1.6, 1.5, .95), (-3.6, .7, .8, .75), (-2.3, 2.75, .6, .42), (-3.2, -.2, .35, .4), (-2.6, -1.0, .8, .8), (-2.75, -2.0, .42, .95), (.35, -.1, 1.0, .75), (.85, -1.35, .6, 1.0), (.3, 1.75, .8, .55), (3.0, 1.75, 2.4, .95), (2.7, .75, .7, .6), (4.1, .55, .75, .6), (4.5, -.55, .85, .25), (5.0, -1.75, .85, .58), (1.55, .75, .5, .4)]
    def setup(self):
        s = .125; x, y = np.meshgrid(np.arange(-7, 7, s), np.arange(-3.6, 3.7, s * .87)); x = x + (np.arange(x.shape[0]) % 2)[:, None] * s / 2; x, y = x.ravel(), y.ravel(); w = .10 * np.sin(x * 5 + y * 3) + .08 * np.sin(y * 9 - x * 4); ok = np.zeros(len(x), bool)
        for a, b, p, q in self.LAND: ok |= ((x / 1.12 - a) / p) ** 2 + ((y / 1.08 - b) / q) ** 2 < 1 + w * 1.6
        self.x, self.y = x[ok], y[ok]; n = len(self.x); self.r = rnd(3, n); hubs = np.array([(4.6, .7), (.5, 1.9), (-3.9, 1.0), (-2.9, -1.2), (.9, -1.4), (5.4, -1.8), (2.9, 2.1), (-4.9, 2.0)]); start = np.array([0, .24, .34, .52, .5, .42, .14, .44]); self.when = np.min(start[None] + np.hypot(self.x[:, None] - hubs[None, :, 0], self.y[:, None] - hubs[None, :, 1]) * .16, 1) + .12 * self.r; self.near = np.hypot(self.x - .75, (self.y + .35) * 1.1)
    def draw(self, g, v, t):
        on = np.clip((v["spread"] * 1.25 - self.when) * 9, 0, 1) * (.75 + .25 * np.sin(t * 5 + self.r * 40)); h = np.clip((.95 + .06 * np.sin(t * 1.5) - self.near) * 4, 0, 1) * v["home"] * (.8 + .2 * np.sin(t * 1.4 + self.r * 9)); k = np.maximum(on, h)[:, None]
        g.dots(self.x, self.y, C["pale"] * .80 * (1 - k) + C["orange"] * on[:, None] * (1 - v["home"]) + C["gold"] * h[:, None], (.80 - .30 * v["home"] + (.4 + .3 * v["home"]) * k[:, 0]) * v["land"], 6.0, .1 + .55 * float(np.mean(k) > .001))


class SecondsScene(Sc):
    sid, T = "s01", T
    def construct(self):
        s = self; P, Q, Ans, B = exam(); s.play(FadeIn(P), FadeIn(Q), run_time=.35); s.play(LaggedStart(*[AnimationGroup(FadeIn(Ans[k], shift=RIGHT * .3), FadeIn(B[k])) for k in range(4)], lag_ratio=.25), run_time=1.0)
        s.on("a1", "for", d=-.5); pn = pencil(5.0, -3.05).shift(RIGHT * 3); s.play(pn.animate.shift(LEFT * 3), run_time=.5); s.on("a1", "a", 2 if False else 1, -.1); rule = VGroup(*[Rectangle(width=q.width, height=.10, stroke_width=0, fill_color="#D9962F", fill_opacity=.9).move_to([q.get_center()[0], y, 0]).set_z_index(2) for q, y in zip(Q, (2.12, 1.24))])
        s.play(GrowFromEdge(rule[0], LEFT), run_time=s.left("a1", "suddenly", d=-.25), rate_func=linear); s.play(GrowFromEdge(rule[1], LEFT), run_time=s.left("a1", "called", d=.2), rate_func=linear)
        for k, w in enumerate(("epidemic", "endemic", "pandemic", "zoonotic")): s.on("a1", w, d=-.1); s.play(bump(Ans[k], 1.14), *([FadeOut(rule)] if k == 0 else []), run_time=.42)
        # ---- four seconds of your own: the pencil waits on empty paper, its tip points at nothing
        t1 = T["b1"] - .15; ring = VGroup(Circle(.85, stroke_color="#C9B78F", stroke_width=14).move_to([3.0, -1.2, 0])); left = ValueTracker(1.); arc = redraw(lambda: Arc(.85, PI / 2, -2 * PI * max(left.get_value(), .001), stroke_color="#B9741A", stroke_width=14, arc_center=A(3.0, -1.2))); arc.set_z_index(3); s.play(FadeIn(ring), FadeIn(arc), run_time=.25); d = t1 - s.renderer.time; s.play(left.animate(rate_func=linear).set_value(0.), pn.animate(rate_func=lambda a: .5 * (1 - np.cos(a * 6 * PI)) * (1 - a * .3)).shift(UP * .16 + RIGHT * .1), run_time=d)
        s.on("b1", "pandemic", d=-.35); s.play(FadeOut(ring), FadeOut(arc), pn.animate.shift(A(BX + .12, ROWS[2]) - A(5.0, -3.05)), run_time=.35); dot = bubble(2, 1.); s.play(FadeIn(dot), pn.animate(rate_func=wiggle).shift(RIGHT * .18), run_time=.45); s.play(pn.animate.shift(RIGHT * 9 + DOWN * 1.4), run_time=.7); s.remove(pn); s.on("b1", "textbook", d=-.3); s.play(bump(Ans[2], 1.1), run_time=.8)
        # ---- the key
        s.on("b1", "hand", d=-.1); K = keycard().shift(RIGHT * 6.5); s.play(K.animate(rate_func=rush_from).shift(LEFT * 6.5), run_time=1.05); s.on("c1", "wrong", d=-.05); X = cross(4.6, ROWS[2], .62, 17); s.play(Create(X), run_time=.35); s.on("c1", "b", d=-.15); R = Circle(.54, stroke_color=WRONG, stroke_width=13).move_to([KX, ROWS[1], 0]).set_z_index(26); s.play(Create(R), run_time=.35); s.on("c1", "demick", d=-.15); hi = Rectangle(width=Ans[1].width + .3, height=.95, stroke_width=0, fill_color=WRONG, fill_opacity=.3).move_to(Ans[1]).set_z_index(1); s.play(FadeIn(hi), bump(Ans[1], 1.1), run_time=.6)
        # ---- nearly the opposite
        s.on("c1", "nearly", d=-.45); w = World(); a = plate("pandemic", 0, 3.1, 60, INK, "#FF9F43"); b = plate("spreads everywhere", 0, -3.1, 46, INK); so = src("definitions: CDC"); s.swap(w, a, b, so, t=.4); s.play(w.to("spread", 1, rate_func=linear), run_time=s.left("c1", "disease", d=-.35)); a2, b2 = plate("endemic", 0, 3.1, 60, INK, GOLD), plate("always around in one place", 0, -3.1, 46, INK); s.play(FadeOut(a), FadeOut(b), w.to("spread", 0), run_time=.3); s.play(FadeIn(a2), FadeIn(b2), w.to("home", 1), run_time=.35)
        # ---- you were right
        s.until(T["d1"] - .35); R2 = R.copy(); s.swap(P, Q, Ans, B, dot, K, X, R2, t=.4); s.on("d1", "right", d=-.1); s.play(FadeOut(X), run_time=.15); x = 4.6; ok = pen([(x - .7, ROWS[2]), (x - .2, ROWS[2] - .55), (x + .85, ROWS[2] + .7)], 18).set_z_index(25).set_color("#2F7D4F"); s.play(Create(ok), run_time=.3); s.on("d1", "key", d=-.1); X2 = cross(KX, -1.15, .95, 20); s.play(Create(X2), bump(K, 1.03), run_time=.45)
        # ---- eight models, one key
        s.on("d1", "every", d=-.3); G, letters = VGroup(), "CCBCCCCC"; at = lambda k: (-5.02 + 3.35 * (k % 4), (1.95, -1.75)[k // 4])
        for k, c in enumerate(letters): x, y = at(k); G.add(VGroup(paper(3.1, 3.35, x, y), label(c, x, y - .42, 135, PENCIL), label(f"model {k + 1}", x, y + 1.18, 34, "#6E5F48")))
        ill = tag(); s.swap(G, ill, t=.4); s.on("d1", "december", d=-.1); D = VGroup(RoundedRectangle(width=12.4, height=2.3, corner_radius=.15, stroke_color=WRONG, stroke_width=5, fill_color=DARKW, fill_opacity=.95).move_to([0, .1, 0]), label("December 2026: still not corrected", 0, .28, 50, INK), label("in the original set", 0, -.62, 44, SOFT)).set_z_index(28); s.play(FadeIn(D), run_time=.3); s.on("d1", "so", d=-.25); s.play(FadeOut(D), run_time=.25)
        s.on("d1", "loses", d=-.15); XS = VGroup(*[cross(at(k)[0] + .98, at(k)[1] - 1.05, .36, 12) for k, c in enumerate(letters) if c == "C"]); s.play(LaggedStart(*[Create(q) for q in XS], lag_ratio=.12), *[G[k][1].animate.set_opacity(.45) for k, c in enumerate(letters) if c == "C"], run_time=.8); s.on("d1", "endemic", d=-.2); x, y = at(2); coin = VGroup(Circle(.56, stroke_color="#A8741F", stroke_width=5, fill_color=BRASS, fill_opacity=1), label("+1", 0, -.16, 46, DARKW)).move_to([x + .95, y - 1.0, 0]).set_z_index(27); s.play(FadeIn(coin, scale=1.6), bump(G[2][1], 1.15), run_time=.5)
        # ---- ninety percent
        s.on("e1", "somebody", d=-.35); n = label("90%", 0, -1.35, 340, GOLD); s.swap(n, t=.35); s.on("e1", "%", d=.75); t = VGroup(label("The Exam with Wrong Answers", 0, -1.0, 64, INK), label("Benchmarks and Their Ceilings", 0, -2.35, 50, SOFT)); s.play(n.animate(run_time=.5).scale(.55).move_to([0, 1.75, 0]), FadeIn(t, run_time=.5)); s.close(END, .3)
