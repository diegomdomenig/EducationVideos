"""10.5, scene 7: translate the question instead of unpacking the notes. The shot to remember is the strip in the corridor. Its scores are invented."""
from kit import *

T = dict(a1=0.4, b1=15.9, c1=30.0, d1=46.2, e1=50.1, f1=67.4, g1=73.6)
END = 86.4
MUSIC = [(0, .4), (12, .2), (17, .4), (47, .3), (51, .9), (68, 1.), (74, .5), (92, .4)]


def tilebox(s, x, y, color, w=1.15, h=1.0, size=56, fill=.16, k=None):
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=fill).move_to([x, y, 0]), label(s, x, y - .0045 * size, size, INK)).set_z_index(4)


class Pulse(Canvas):
    """Light that runs along the sums, so that the page is never still."""
    base = dict(x=0., y0=0., y1=0., a=0.)
    def draw(self, g, v, t):
        g.rect(-6.95, -3.85, 6.95, 3.85, C["dark"], .55, 0, .2); r = np.random.default_rng(3); k = np.arange(70); g.dots(-7 + 14 * r.random(70) + .2 * np.sin(t * .6 + k), -3.9 + 7.8 * ((r.random(70) + t * .025) % 1), mix(C["teal"], C["violet"], .5), .35, 2.2, .3)


class Unfold(Canvas):
    """One question goes through a head's table and comes out as long as a summary."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        u = v["go"]; table(g, -1.5, -1.9, 1.5, 1.9, 1., t, np.exp(-((u - .5) / .18) ** 2), 12, 10); a = clip(u / .45)
        if u < .62: x = mix(-6.4, -1.7, a); ask(g, (x - .1 if a < .02 else -6.6, 0), (x + .6 * (1 - a), 0), .22, 1 - clip((u - .5) * 9), 1.)
        q = clip((u - .5) / .5)
        if q > 0: stripe(g, 1.75, 1.75 + 5.0 * q, -.42, .42, 1., t, 1., max(2, int(40 * q)), .8, C["orange"])


class Blend(Canvas):
    """Violet and teal flow from the bright summaries into one; only that is unpacked."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        n = 13; r = np.random.default_rng(9); s = r.random(n) ** 3; s[[3, 8]] = 1.; u = v["go"]; ys = np.linspace(-2.9, 2.9, n)
        for k in range(n):
            b = .25 + .9 * s[k]; stripe(g, -6.6, -2.7, ys[k] - .17, ys[k] + .17, b, t + k, 1., 26, .5 * s[k]); f = clip(u * 3)
            if s[k] > .04: q = np.linspace(0, 1, 24); e = q * q * (3 - 2 * q); g.line(list(zip(-2.6 + 2.0 * q, ys[k] * (1 - e))), C["violet"] * .7 + C["teal"] * .3, .02 + .16 * s[k], .8 * f * (.2 + .8 * s[k]), .8); p = (t * .8 + k * .21) % 1; g.dots([-2.6 + 2.0 * p], [ys[k] * (1 - p * p * (3 - 2 * p))], C["ink"], f * s[k], 5, 1.)
        f = clip(u * 3 - 1); stripe(g, -.55, 2.0, -.45, .45, f, t, 1., 18, .9); f = clip(u * 3 - 2); table(g, 2.5, -1.1, 4.1, 1.1, f, t, .4, 9, 7); g.line([(2.05, 0), (2.42, 0)], C["warm"], .07, f, .7); g.line([(4.2, 0), (4.65, 0)], C["warm"], .07, f, .7); g.rect(4.8, -.85, 6.5, .85, C["violet"], f, .7, .1)


COL = SIZES["columns"]
class Cols(Canvas):
    """Door and chef: one reader with a book. s: from eight cards to summaries."""
    base = dict(s=0., strips=1.); Y0, Y1, W = -2.65, 3.45, 2.2
    def draw(self, g, v, t):
        s = v["s"]; top = COL["eight cards"]["door_gb"]; n = mix(GB["eight"], GB["summary"], s) / top; c = mix(COL["eight cards"]["chef_busy"], COL["summary"]["chef_busy"], s); column(g, -5.7, self.Y0, self.Y1, self.W, [(16 / top, C["grey"], .35), (n * .55, C["teal"], .4), (n * .45, C["violet"], .4)], t); column(g, -3.1, self.Y0, self.Y1, self.W, [(c, C["hot"], .85)], t); a = v["strips"]
        stripe(g, -1.4, -1.4 + 8.1 / 4, 1.45, 2.65, a, t, 1., 10, .6, C["orange"]); stripe(g, -1.4, 6.7, -1.0, .2, a * clip(v["s"] * 3), t, 1., 40, .7, C["orange"])


class TurnScene(Sc):
    sid, T = "s07", T
    def construct(self):
        c = Corridor(seen=0., pace=1.1); self.play(c.come(.3), run_time=.3); self.on("a1", "32", d=-.2); a = plate("32 heads × 32 floors", 0, 1.15, 46, ORANGE); self.play(FadeIn(a), run_time=.3); self.on("a1", "120", d=-.2); b = plate("× 120,000 summaries", 0, .15, 46, INK); self.play(FadeIn(b), run_time=.3); self.on("a1", "120", 1, -.2); d = plate("= 122,880,000 unpackings", 0, -.95, 52, GOLD); self.play(FadeIn(d), run_time=.35); self.on("a1", "single", d=0); e = plate("for one word", 0, -1.95, 40, GOLD); self.play(FadeIn(e), run_time=.3); self.until(T["b1"] + .75); bye(self)
        # ---- small numbers
        P = Pulse(); self.play(P.come(.3), run_time=.3); mixc = "#7BB2CC"; big = lambda q, x, y, c, fill=.16: tilebox(q, x, y, c, 1.7, 1.5, 88, fill); up = 1.8; YL, YT = 1.15, 0.
        self.on("b1", "small", d=-.1); l1 = label("summary", -5.0, YL, 46, INK); s1, s2 = big("3", -5.92, YT, mixc), big("2", -4.08, YT, mixc); self.play(FadeIn(l1), FadeIn(s1), FadeIn(s2), run_time=.35)
        self.on("b1", "sum", d=-.3); l2 = label("this head's table", 0, 1.35, 42, SOFT); w1, w2 = tilebox("sum: 3 + 2", 0, .6, "#A7AEBD", 5.7, 1.05, 47), tilebox("difference: 3 − 2", 0, -.6, "#A7AEBD", 5.7, 1.05, 47); self.play(FadeIn(l2), FadeIn(w1), run_time=.3); self.on("b1", "difference", d=-.2); self.play(FadeIn(w2), run_time=.3)
        self.on("b1", "5", d=-.3); l3 = label("key", 5.0, YL, 46, TEALTEXT); k1, k2 = big("5", 4.08, YT, TEAL), big("1", 5.92, YT, TEAL); self.play(FadeIn(l3), FadeIn(k1), run_time=.3); self.on("b1", "1", 0, -.15); self.play(FadeIn(k2), run_time=.25)
        self.on("b1", "question", d=-.6); self.play(*[m.animate.shift(UP * up) for m in (l1, s1, s2, l2, w1, w2, l3, k1, k2)], run_time=.5); l4 = label("question", 1.5, -.45, 46, ORANGE); q1, q2 = big("2", 4.08, -.25, ORANGE), big("1", 5.92, -.25, ORANGE); self.play(FadeIn(l4), FadeIn(q1), FadeIn(q2), run_time=.35)
        self.on("b1", "times", 0, -.3); f1 = label("2 × 5 + 1 × 1", -1.9, -2.85, 76, INK); self.play(FadeIn(f1), run_time=.35); self.on("b1", "11", d=-.2); r1 = label("= 11", 3.3, -2.85, 84, GOLD); self.play(FadeIn(r1, scale=1.3), run_time=.35)
        # ---- the summary stays closed
        self.on("c1", "leave", d=-.1); lid = VGroup(RoundedRectangle(width=3.85, height=1.85, corner_radius=.18, stroke_color=INK, stroke_width=5).move_to([-5.0, up, 0])); l5 = label("closed", -5.0, YL + up, 46, INK); self.play(FadeOut(f1), FadeOut(r1), FadeOut(k1), FadeOut(k2), FadeOut(l3), FadeOut(l1), FadeIn(lid), run_time=.3); self.play(FadeIn(l5), run_time=.2)
        self.on("c1", "question", d=-.1); self.play(l4.animate.move_to([5.0, YL + up + .15, 0]), *[m.animate.shift(UP * (up + .25)) for m in (q1, q2)], run_time=.6); X1, X2 = 1.0, 4.9; small = lambda q, x, y, c: tilebox(q, x, y, c, 1.5, 1.1, 66)
        self.on("c1", "sum", d=-.3); h1, h2 = label("of the first", X1, -.15, 42, mixc), label("of the second", X2, -.15, 42, mixc); a0 = says("the sum, twice", -6.7, -1.2, 50, INK); self.play(FadeIn(a0), FadeIn(h1), FadeIn(h2), run_time=.3); self.on("c1", "two", 0, -.15); t1 = small("2", X1, -1.0, ORANGE); self.play(FadeIn(t1), run_time=.25); self.on("c1", "two", 1, -.15); t2 = small("2", X2, -1.0, ORANGE); self.play(FadeIn(t2), run_time=.25)
        self.on("c1", "difference", d=-.3); b0 = says("the difference, once", -6.7, -2.45, 50, INK); self.play(FadeIn(b0), run_time=.3); self.on("c1", "one", 0, -.15); t3 = small("1", X1, -2.25, ORANGE); self.play(FadeIn(t3), run_time=.25); self.on("c1", "one", 1, -.15); t4 = small("−1", X2, -2.25, WRONG); self.play(FadeIn(t4), run_time=.25)
        self.on("c1", "makes", d=-.1); self.play(FadeOut(a0), FadeOut(b0), FadeOut(t3, target_position=t1), FadeOut(t4, target_position=t2), FadeOut(t1), FadeOut(t2), run_time=.35); u1, u2 = big("3", X1, -1.25, ORANGE, .3), big("1", X2, -1.25, ORANGE, .3); self.play(FadeIn(u1), run_time=.3); self.on("c1", "one", 2, -.15); self.play(FadeIn(u2), run_time=.3); tq = says("translated", -6.7, -1.45, 56, ORANGE); self.play(FadeIn(tq), run_time=.25)
        self.on("d1", None, 0, 0); f2 = label("3 × 3 + 1 × 2", -2.9, -3.25, 76, INK); self.play(FadeIn(f2), run_time=.3); self.on("d1", "11", d=-.25); r2 = label("= 11 again", 3.4, -3.25, 84, GOLD); self.play(FadeIn(r2, scale=1.3), run_time=.4); self.until(T["d1"] + 3.4); bye(self)
        # ---- the shot to remember
        U = Unfold(); l = label("one question", -4.3, 1.0, 38, ORANGE); m = label("the head's table", 0, 2.4, 34, SOFT); self.play(U.come(.3), FadeIn(l), FadeIn(m), run_time=.3); self.play(U.to("go", 1), run_time=self.left("e1", "language", d=.2), rate_func=linear); n = label("as long as a summary", 4.25, -1.25, 34, INK); self.play(FadeIn(n), run_time=.3); self.on("e1", "instead", d=.35); bye(self); c = Corridor(pace=.5); self.play(c.come(.3), run_time=.3); g_ = tag(); self.play(FadeIn(g_), run_time=.2)
        self.on("e1", "translates", d=0); self.play(c.to("run", 1), run_time=5.2, rate_func=lambda x: x); c.set(more=.001); self.play(c.to("more", 1), run_time=max(1., T["f1"] - .75 - self.renderer.time), rate_func=lambda x: x); bye(self)
        B = Blend(); self.play(B.come(.3), run_time=.3); self.on("f1", "blend", d=-.3); a, b = label("blended by the scores", 2.6, -2.1, 32, INK), label("unpacked once", 4.6, 1.65, 32, INK); self.play(B.to("go", 1), run_time=2.4, rate_func=linear); self.play(FadeIn(a), FadeIn(b), run_time=.3)
        # ---- more to multiply, less to carry
        self.until(T["g1"] - .3); bye(self); K = Cols(); E = VGroup(label("the door", -5.7, -3.35, 40, "#C9CEDA"), label("the chef", -3.1, -3.35, 40, WARM)); a = says("a question: 128 numbers", -1.4, 2.95, 44, INK); self.play(K.come(.3), FadeIn(E), FadeIn(a), run_time=.35); self.on("g1", "translated", d=-.2); b = says("translated: 512 numbers", -1.4, .5, 44, INK); self.play(K.to("s", 1), FadeIn(b), run_time=1.6); self.on("g1", "multiply", d=-.3); self.play(Indicate(E[1], 1.12, GOLD), run_time=.7); self.on("g1", "far", d=-.1); w = label("32 GB → 20 GB", 2.65, -2.45, 72, GOLD); x = label("through the door, for every word", 2.65, -3.35, 36, SOFT); self.play(FadeIn(w), FadeIn(x), Indicate(E[0], 1.12, GOLD), run_time=.7); self.close(END, .3)
