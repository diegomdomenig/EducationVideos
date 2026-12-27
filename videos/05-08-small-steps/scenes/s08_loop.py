"""5.8, scene 8: the whole loop, the end of Part 5, and a question the calculator can't answer."""
from kit import *
from city import City

T = dict(a1=0.4, b1=15.7, c1=21.7, d1=30.7)
END = 43.0
MUSIC = [(0, .5), (12, .7), (17, .4), (22, .9), (32, .4), (38, .2), (44, .5), (48, 0)]
AT = {"sample": (-4.9, 1.75), "score": (0, 3.35), "compare": (4.9, 1.75), "credit": (4.3, -2.85), "small steps": (-4.3, -2.85)}; KEYS = list(AT)


def ring(m, c, v):
    """Arrows between the stations, and the critic beside "compare"."""
    a = v["a"]; P = [np.array(AT[k]) for k in KEYS]
    for i, (dp, dq) in enumerate((((.3, .6), (-1.5, 0)), ((1.5, 0), (-.3, .6)), ((.9, -3.2), (.6, .6)), ((-1.4, 0), (2.2, 0)), ((-.6, .6), (0, -.6)))): arrow(c, P[i] + dp, P[(i + 1) % 5] + dq, .11, COIN if v["on"] > i + .5 else EDGE, a, .42)
    tower(c, 5.7, -.05, 1.0, m.time, clip01(v["cr"]) * a, 6, COIN)


def old_pile(m, c, v):
    r = np.random.default_rng(4); a = v["a"]; g = v["g"]; glow(c, -4.9, -.3, 3.2, COIN, .35 * g * a)
    for k in range(27): x, y = -4.9 + (k % 6 - 2.5) * .66 + r.normal(0, .03), 1.2 - (k // 6) * .66; ball(c, x, y, .28, COIN if g > .5 else mix_hex(g), (.25 + .75 * g) * a)
def mix_hex(g): return "#%02x%02x%02x" % tuple((255 * mix(rgb("#5A6273"), rgb(COIN), clip01(2 * g))).astype(int))


POEM = ["The kettle hums,", "the window greys,", "and someone’s cup", "still keeps its place."]


class Loop(VoiceScene):
    T, sid = T, "s08_loop"
    def construct(self):
        t = PileTree(only(.30), counts=RUNS["reuse16"]["counts"][5], gold=1., sx=.50, sy=.66, tx=0, ty=-.1, seed=2, above=1.); R = Painted(ring, a=1., on=0., cr=0.); self.play(FadeIn(t), FadeIn(R), run_time=.4); S = {k: plate(k, *AT[k], 44) for k in KEYS}; G = {k: plate(k, *AT[k], 44, COIN) for k in KEYS}; self.play(LaggedStart(*[FadeIn(s) for s in S.values()], lag_ratio=.2), run_time=1.2)
        def lit(k, *more, rt=.35): self.play(FadeIn(G[k]), *more, run_time=rt)
        self.on("a1", "samples", d=-.2); lit("sample", R.to("on", 1.)); self.play(t.to("n", 33., rate_func=linear), run_time=1.3); self.on("a1", "scores", d=-.2); lit("score", R.to("on", 2.), t.to("half", 1.)); self.on("a1", "compare", d=-.2); lit("compare", R.to("on", 3.), R.to("cr", 1.)); self.on("a1", "deserves", d=-.3); lit("credit", R.to("on", 4.), t.to("half", 0.))
        self.on("a1", "take", d=-.1); lit("small steps", R.to("on", 5.)); [self.play(t.policy(only(x)), run_time=.28) for x in (.38, .47, .56)]; self.on("a1", "throw", d=-.1); self.play(t.to("fall", 1.4, rate_func=linear), run_time=1.0); self.on("a1", "go", d=-.1); t.deal(RUNS["reuse16"]["counts"][6], 9); t.v["n"].set_value(0.); t.v["fall"].set_value(0.); self.play(t.to("n", 33., rate_func=linear), *[FadeOut(g) for g in G.values()], R.to("on", 0.), run_time=.9)
        # ---- close to where they were written
        self.until(self.T["b1"] - .1); O = Painted(old_pile, a=1., g=0.); self.play(*[FadeOut(s) for s in S.values()], FadeOut(R), t.to("balls", 0.), t.to("sy", .9), t.to("ty", -.1), t.to("tx", .8), FadeIn(O), run_time=.5); self.remove(R); self.on("b1", "yesterdays", d=-.3); self.play(O.to("g", 1.), run_time=.5); yp = label("yesterday’s pages", -4.7, 2.35, 38, COIN); self.go(FadeIn(yp), t=.25); self.on("b1", "close", d=-.2); self.play(t.to("tx", 3.6), O.to("g", 0.), t.policy(only(.85)), yp.animate.set_opacity(.35), run_time=1.6)
        # ---- the fifth district
        self.until(self.T["c1"] - .3); C = City(self, {1: "cleared", 2: "cleared", 3: "cleared", 4: "cleared", 5: "named"}, zoom=2.3, cx=1.6, cy=.2, level=0); self.play(FadeOut(t), FadeOut(O), FadeOut(yp), run_time=.3); self.remove(t, O); self.add(C); self.play(C.to("level", 1), run_time=.35); self.play(C.state(5, "cleared"), C.flash(5), run_time=1.2); self.on("c1", "imitate", d=-1.0); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.7); sg = C.sign(5); [m.scale(1.55, about_point=sg[0].get_left()) for m in (sg[0], sg[3])]; sg[0].set_fill(opacity=.85); end = sg[2].get_center(); VGroup(sg[0], sg[3]).shift(LEFT * 1.0); sg[1].put_start_and_end_on(sg[0].get_left(), end); self.play(FadeIn(sg), C.flash(5), run_time=.9); self.on("c1", "something", d=-.1); self.play(C.flash(5), run_time=1.1)
        # ---- a poem
        self.until(self.T["d1"] - .1); K = calc(3.3, 0, 6.6); self.play(FadeOut(sg), C.to("level", 0), run_time=.3); self.remove(C); self.play(FadeIn(K), run_time=.35); sm = VGroup(*[big(s, -5.9 + 1.32 * i, .2, 1.15, INK) if s in "537" else label(s, -5.9 + 1.32 * i, -.02, 70, SOFT) for i, s in enumerate("5×3+7")]); self.on("d1", "knows", d=-.4); self.go(FadeIn(sm), t=.3); one = shown(K, "1", COIN); self.on("d1", "22", d=-.1); self.go(FadeIn(one), t=.25)
        self.on("d1", "ask", d=-.3); pg = VGroup(sheet(6.2, 5.6), typed(POEM, -2.4, 1.25, 40, .85, PENCIL)).move_to([-3.35, 0, 0]); self.play(FadeOut(sm), FadeOut(one), FadeIn(pg, shift=RIGHT * .5), run_time=.5); self.on("d1", "calculator", 1, d=-.4); q = shown(K, "?", COIN); [self.play(FadeIn(q), run_time=.25), self.play(q.animate.set_opacity(.25), run_time=.35), self.play(q.animate.set_opacity(1), run_time=.35)]; self.until(self.t("d1", "then", d=1.3))
        self.play(FadeOut(K), FadeOut(pg), FadeOut(q), run_time=.4); n1, ti = label("Next", 0, .75, 32, SOFT), label("Which Answer Is Better?", 0, -.25, 64, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.finish(END)
