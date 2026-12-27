"""5.8, scene 1: a pile of attempts is used once and thrown away. Writing is the slow part."""
from kit import *

T = dict(a1=0.4, b1=14.1, c1=27.7)
END = 33.7
MUSIC = [(0, .5), (9, .6), (15, .35), (28, .5), (33, .3), (36, .8), (40, .4)]
TXT = "5*3=15 15+7=22"; X0, DX = -6.05, .93


def writing(m, c, v):
    """The tower writes a page, one climb per character. wr: characters written. le: the one trip for learning, up (0 to 1) and back (1 to 2)."""
    a = v["a"]; tower(c, 0, -1.05, 2.45, m.time, a); y0, y1 = -3.55, 1.45; f = v["wr"] % 1; n = int(v["wr"])
    if 0 < v["wr"] < 14 and f > 0: y = y0 + (y1 - y0) * f; rect(c, -1.35, y - .10, 2.7, .2, "#FFFBEA", .85 * a); glow(c, 0, y, 1.9, COIN, .6 * a); f > .85 and stroke(c, [(0, y1), (X0 + n * DX, 2.35)], .05, COIN, (f - .85) / .15 * a)
    if 0 < v["le"] < 2:
        u = v["le"]; y = y0 + (y1 - y0) * (u if u < 1 else 2 - u)
        for d in (0, .25, .5): rect(c, -1.35, y - .12 - d * (1 if u < 1 else -1), 2.7, .24, INK, (.95 - 1.5 * d) * a)
        glow(c, 0, y, 2.6, INK, .7 * a); [stroke(c, [(-1.5, 2.3), (-1.3, 1.6)] if s < 0 else [(1.5, 2.3), (1.3, 1.6)], .07, INK, .9 * a) for s in (-1, 1)]
    if v["ar"] > .01: arrow(c, (-1.75, -3.3), (-1.75, 1.1), .13, INK, v["ar"] * a, .5); arrow(c, (1.75, 1.1), (1.75, -3.3), .13, INK, v["ar"] * a, .5)


def heap(m, c, v):
    """Used pages, still glowing."""
    r = np.random.default_rng(3); glow(c, 0, -2.6, 6.5, COIN, .30 * v["g"] * v["a"])
    for i in range(46):
        x, y, z = r.normal(0, 2.6), -3.5 + 2.0 * r.random() * np.exp(-(i % 9) / 14), r.uniform(-.5, .5); q = clip01(v["in"] * 2.2 - i * .025); y += 5 * (1 - q) ** 2; b = .85 + .35 * np.sin(1.4 * m.time + i) * v["g"]; c.save(); c.translate(x, y); c.rotate(z)
        rect(c, -.62, -.80, 1.24, 1.6, mix(rgb("#4A4A50"), rgb("#D8D1C0"), clip01(.25 + .7 * v["g"] * b)), q * v["a"]); [rect(c, -.45, .5 - .2 * k, .9 * (1 if k < 5 else .5), .05, "#77705F", q * v["a"]) for k in range(6)]; c.restore()


class Once(VoiceScene):
    T, sid = T, "s01_once"
    def construct(self):
        t = PileTree(counts=RUNS["reuse16"]["counts"][0], gold=1.); L = t.labels(); self.add(t); self.play(FadeIn(t), *[FadeIn(m) for m in L], run_time=.35); self.play(t.to("n", 32., rate_func=linear), run_time=2.7)
        self.on("a1", "its"); p1 = plate("chance of 22:  3.7%", -4.1, -2.4, 36, COIN); self.go(FadeIn(p1, scale=.9), t=.35); ring = Circle(.45, stroke_color=COIN, stroke_width=6).move_to(t.leaf(WIN) + UP * .5).set_z_index(9); self.on("a1", "22", d=-.1); self.play(Create(ring), run_time=.4)
        self.on("a1", "up", d=-.1); p2 = plate("now:  3.8%", 4.1, -2.4, 36, COIN); self.play(t.policy(only(.0382)), FadeIn(p2, scale=.9), run_time=.5); self.on("a1", "throw", d=-.1); self.play(t.to("fall", 1.4, rate_func=linear), FadeOut(ring), run_time=1.3)
        self.on("a1", "play", d=-.15); t.deal(RUNS["reuse16"]["counts"][1], 7); t.v["n"].set_value(0); t.v["fall"].set_value(0); self.play(t.to("n", 32., rate_func=linear), run_time=1.6); self.play(t.to("fall", 1.4, rate_func=linear), run_time=1.1)
        # ---- one climb of the tower for every character, one trip for the whole page
        self.on("b1", "language", d=-.35); W = Painted(writing, a=1., wr=0., le=0., ar=0.); self.play(*[FadeOut(m) for m in (*L, p1, p2)], FadeOut(t), FadeIn(W), run_time=.4); self.remove(t); ill = tag(); wt = VGroup(label("writing", -4.4, .1, 60, COIN, "BOLD"), label("one trip per token", -4.4, -.65, 36, INK)); self.play(FadeIn(ill), FadeIn(wt), run_time=.2)
        tl = VGroup(*[big(ch if ch != " " else "·", X0 + k * DX, 2.85, .86, COIN if k > 11 else INK) for k, ch in enumerate(TXT)]).set_z_index(5)
        for k in range(14): d = max(.1, .60 - .09 * k); self.play(W.to("wr", k + .999, rate_func=linear), run_time=d); W.v["wr"].set_value(k + 1); self.add(tl[k])
        self.on("b1", "finished", d=-.3); lt = VGroup(label("learning", 4.4, .1, 60, INK, "BOLD"), label("one trip in all", 4.4, -.65, 36, INK)); self.play(FadeIn(lt), run_time=.25); self.play(W.to("le", 2., rate_func=linear), W.to("ar", 1.), run_time=1.9)
        self.on("b1", "slow", d=-.3); self.play(Indicate(wt, scale_factor=1.12), run_time=.6); self.on("b1", "once", 1, d=-.2); H = Painted(heap, a=1., g=0., **{"in": 0.}, z=-6); self.add(H)
        self.play(tl.animate.shift(DOWN * 7.5), FadeOut(W), FadeOut(wt), FadeOut(lt), H.to("in", 1.), run_time=.9); self.remove(tl, W); self.on("c1", "learn", d=-.3); self.play(H.to("g", 1.), run_time=1.6); self.until(self.t("c1", "yesterday", d=.7))
        ti = title("Small Steps", y=1.1, size=120); self.play(FadeIn(ti, scale=.95), FadeOut(ill), run_time=.5); self.finish(END)
