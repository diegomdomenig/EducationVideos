"""3.2, scene 7: the W. Weight decay, first inside the division, then outside."""
from kit import *

T = dict(a1=0.5, a2=4.2, b1=15.6, b2=24.4, c1=30.1, c2=40.1, d1=45.6, d2=56.4)
END = 60.7
MUSIC = [(0, .35), (14, .5), (24, .3), (27.5, .15), (30, .4), (39, .3), (42, .5), (55, .3), (56.8, .8)]
_r = np.random.default_rng(11); H = _r.normal(0, 1, 44).clip(-2.2, 2.2); H[9], H[30] = 2.6, -2.7


def bars(m, c, v):
    """Weights as bars above and below a line. After every step (every .5 s while on) each shrinks by the same fraction."""
    k = v["k"]; a = v["a"]; beat = np.exp(-((k % 1) / .18)) * (k > .05) * (v["go"])
    for i, h in enumerate(H): x = -6.2 + .285 * i; q = h * .93 ** k * 1.05; rect(c, x, .1, .2, q, rgb(SOFT) * (1 - .5 * beat) + rgb(INK) * .5 * beat, a); (abs(h) > 0) and rect(c, x, .1 + h * 1.05, .2, .02 * np.sign(h), SLATE, .8 * a)
    stroke(c, [(-6.4, .1), (6.45, .1)], .03, SLATE, a)


def pair(m, c, v):
    """Two weights as two tall bars, and the pull on each. t1, t2: what's left of them. p1, p2: the length of the pull arrows."""
    a = v["a"]
    for x, h, p in ((v["x1"], v["h1"], v["p1"]), (v["x2"], v["h2"], v["p2"])):
        top = -2.3 + 3.1 * h; rect(c, x - .8, -2.3, 1.6, 3.1, SLATE, .22 * a); rect(c, x - .8, -2.3, 1.6, 3.1 * h, SOFT, a)
        if p > .003: arrow(c, (x + 1.25, top), (x + 1.25, max(top - p, -2.3)), .18, WRONG, a, .42)
    stroke(c, [(v["x1"] - 1.4, -2.3), (v["x2"] + 1.6, -2.3)], .035, SLATE, a)


def formula(term, x=0., y=2.55, s=40):
    """step = average blame / usual size, with the pull inside or outside."""
    t = words("average of (blame + pull)" if term else "average of (blame)", s, INK); top = VGroup(VGroup(*t[:15]), VGroup(*t[15:20]).set_color(WRONG), VGroup(*t[20:])) if term else VGroup(t); bot = words("usual size", s, GOLD); w = max(top.width, bot.width) + .4; ln = Line(ORIGIN, RIGHT * w, color=INK, stroke_width=5); g = VGroup(top, ln, bot).arrange(DOWN, buff=.2).move_to([x, y, 0]); return g


class Decay(VoiceScene):
    T, sid = T, "s07_decay"
    def construct(self):
        f0 = formula(False, 0, .9, 58); fe = tile("ferret", 0, -2.0, GOLD, 48); self.play(FadeIn(f0), run_time=.45); self.on("a1", "ferret"); self.play(FadeIn(fe, shift=UP * .15), run_time=.35); self.on("a1", "pays"); self.play(fe.animate.scale(.72), run_time=.8)
        # ---- housekeeping
        self.until(self.T["a2"] - .15); B = Painted(bars, a=0., k=0., go=1.); ill = tag(); self.play(FadeOut(f0), FadeOut(fe), run_time=.25); self.add(B); self.play(B.to("a", 1.), FadeIn(ill), run_time=.4); self.on("a2", "weight", d=-.2); w = label("weight decay", 0, 3.25, 54, INK, "BOLD"); self.play(FadeIn(w), run_time=.35)
        self.on("a2", "after"); self.play(B.to("k", 1.), run_time=.8); self.play(B.to("k", 13.), run_time=self.left("b1", None, 0, -.4), rate_func=linear)
        # ---- pull inside the blame, plain descent
        self.play(FadeOut(w), B.to("a", 0.), run_time=.3); self.remove(B); P = Painted(pair, a=0., x1=-3.4, x2=2.6, h1=1., h2=1., p1=0., p2=0.); self.add(P); q1, q2 = label("a pull in the blame", -3.4, -2.95, 30), label("shrink after the step", 2.6, -2.95, 30); t = words("blame + pull towards zero", 48, INK).move_to([0, 2.6, 0]); ln = VGroup(VGroup(*t[:5]), VGroup(*t[5:]).set_color(WRONG))
        self.play(P.to("a", 1.), FadeIn(q1), FadeIn(q2), FadeIn(ln[0]), run_time=.4); self.on("b1", "pole"); self.play(FadeIn(ln[1], shift=LEFT * .15), P.to("p1", .5), run_time=.4); self.on("b1", "optimizer"); self.play(P.to("p2", .5), run_time=.4); pd = label("plain descent", 0, 1.45, 34, PLAIN, "BOLD"); self.on("b1", "plain"); self.play(FadeIn(pd), P.to("h1", .62), P.to("h2", .62), run_time=1.3); eq = label("the same", -.4, -.9, 40, INK, "BOLD"); self.on("b1", "exactly"); self.play(FadeIn(eq), run_time=.3)
        # ---- with Adam the pull is divided too
        self.until(self.T["b2"] - .1); F = formula(True); n1, n2 = tile("the", -3.4, -2.9, INK, 34), tile("ferret", 2.6, -2.9, GOLD, 34); self.play(*[FadeOut(z) for z in (ln, pd, eq, q1, q2)], P.to("h1", 1.), P.to("h2", 1.), P.to("p1", 0.), P.to("p2", 0.), FadeIn(F), FadeIn(n1), FadeIn(n2), run_time=.5); hl = label("Adam", -5.6, 2.45, 42, INK, "BOLD"); self.play(FadeIn(hl), run_time=.3); self.on("b2", "see"); self.play(P.to("p1", .6), P.to("p2", .6), run_time=.6); self.play(F[0][1].animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.wait(.4); self.play(F[2].animate(rate_func=there_and_back).scale(1.12), run_time=.9)
        self.on("c1", "loud"); d1 = label("0.01 ÷ 10", -5.6, -.6, 32, INK); self.on("c1", "divided", 1, d=-.4); self.play(FadeIn(d1), run_time=.3); self.on("c1", "disappears", d=-.5); r1 = label("= 0.001", -5.6, -1.2, 36, INK, "BOLD"); self.play(P.to("p1", .06), FadeIn(r1), run_time=.6)
        d2 = label("0.01 ÷ 0.1", 5.55, -.6, 32, INK); r2 = label("= 0.1", 5.55, -1.2, 36, WRONG, "BOLD"); self.on("c1", "divided", 2, d=-.4); self.play(FadeIn(d2), run_time=.3); self.on("c1", "stronger", d=-.5); self.play(P.to("p2", 1.9), FadeIn(r2), run_time=.6)
        self.on("c2", "ferret"); self.play(P.to("h2", .12), P.to("h1", .985), run_time=1.2, rate_func=rate_functions.ease_in_out_sine); x100 = label("× 100", -.2, -1.0, 72, WRONG, "BOLD"); self.on("c2", "hundred", d=-.1); self.play(FadeIn(x100, scale=.8), run_time=.35)
        # ---- the repair: one term moves
        self.until(self.T["d1"] - .1); src = source("Loshchilov & Hutter, 2017: decoupled weight decay"); self.play(*[FadeOut(z) for z in (d1, r1, d2, r2, x100)], P.to("p1", 0.), P.to("p2", 0.), P.to("h1", 1.), P.to("h2", 1.), FadeIn(src), run_time=.6)
        G = formula(False, -1.6); pull = words("+ pull", 40, WRONG).next_to(G, RIGHT, buff=.35).set_y(G[1].get_y()); self.on("d1", "move", d=-.1); self.play(FadeOut(F[0][0], shift=LEFT * .8), FadeOut(F[0][2]), FadeOut(F[1]), FadeOut(F[2], shift=LEFT * .8), FadeIn(G, shift=LEFT * .8), F[0][1].animate(path_arc=-1.2).move_to(pull), run_time=1.1)
        self.on("d1", "adam"); self.play(Indicate(VGroup(G[1], G[2]), color=GOLD, scale_factor=1.06), run_time=.8); self.on("d1", "then"); self.play(P.to("p1", .5), P.to("p2", .5), run_time=.4); self.on("d1", "shrinks", d=-.2); self.play(P.to("h1", .62), P.to("h2", .62), run_time=1.4)
        self.until(self.T["d2"] - .15); W = VGroup(words("Adam", 190, INK, "BOLD"), words("W", 190, GOLD, "BOLD")).arrange(RIGHT, buff=.06, aligned_edge=DOWN).move_to([0, .2, 0]); self.play(*[FadeOut(z) for z in (G[0][0], G[1], G[2], F[0][1], hl, n1, n2, src, ill)], P.to("a", 0.), run_time=.3); self.remove(P); self.play(FadeIn(W[0]), run_time=.3); self.play(FadeIn(W[1], shift=DOWN * .3), run_time=.35); self.play(W.animate.scale(1.05), run_time=max(.5, END - .45 - self.renderer.time), rate_func=linear); self.finish(END)
