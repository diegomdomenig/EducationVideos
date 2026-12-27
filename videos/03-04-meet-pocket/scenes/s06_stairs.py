"""3.4, scene 6: Meta's step size above, their perplexity below, on one clock. The staircase."""
from kit import *

T = dict(a1=0.5, a2=7.0, b1=9.4, b2=18.4, c1=24.1, d1=33.2)
END = 38.0
MUSIC = [(0, .4), (7, .5), (18, .6), (22, .9), (26, .4), (32, .12), (35, .5)]
WA, WB = (0., 146.), (50., 80.)


def boxes(z): lo, hi = (WA[i] + (WB[i] - WA[i]) * z for i in (0, 1)); return Box(-6., 6.9, .6, 3.65, lo, hi, 0 + .10 * z, 1.3 - .82 * z), Box(-6., 6.9, -2.95, .2, lo, hi, 7.6 + .42 * z, 10.1 - 1.62 * z)
def clipped(c, b, data, p, a, w=.125, color=GOLD):
    c.save(); c.rectangle(b.b[0], b.b[2] - .2, b.b[1] - b.b[0] + .3, b.b[3] - b.b[2] + .45); c.clip(); k = data[:, 0] < p; q = b.pts(np.r_[data[k, 0], p], np.r_[data[k, 1], np.interp(p, *data.T)]); neon(c, q, w, color, a); glow(c, *q[-1], .6, color, .8 * a); disc(c, *q[-1], .17, INK, a); c.restore()


def over(m, c, v):
    a = v["a"]
    if a < .01: return
    b1, b2 = boxes(v["zo"])
    for b in (b1, b2): stroke(c, [(b.b[0], b.b[3]), (b.b[0], b.b[2]), (b.b[1], b.b[2])], .05, EDGE, a)
    if v["hl"] > .01:
        for lo, hi in ((37., 39.),): x0, x1 = float(b1.x(lo)), float(b1.x(hi)); rect(c, x0, b2.b[2], x1 - x0, b1.b[3] - b2.b[2], GOLD, .20 * v["hl"] * a)
    clipped(c, b1, STEP, max(v["p1"], .1), a, color=INK); 
    if v["p2"] > 15: clipped(c, b2, PPL, v["p2"], a)
    if v["sw"] > .01: x = float(b1.x(v["p2"])); stroke(c, [(x, b2.b[2]), (x, b1.b[3])], .045, INK, .6 * v["sw"] * a)
    if v["mist"] > .01:
        x = float(b2.x(61)); g = cairo.LinearGradient(x, 0, x + .5, 0); g.add_color_stop_rgba(0, *rgb("#2B3040"), 0); g.add_color_stop_rgba(1, *rgb("#2B3040"), .97 * v["mist"]); c.set_source(g); c.rectangle(x, b2.b[2] + .03, b2.b[1] - x + .1, b2.b[3] - b2.b[2]); c.fill()


class Stairs(VoiceScene):
    T, sid = T, "s06_stairs"
    def construct(self):
        hall = Hall(nx=52, nz=20, light=.0); P = Painted(over, a=0., zo=0., p1=.1, p2=14.9, sw=0., hl=0., mist=0.); self.add(hall, P); g = quote(["As of Dec 7, this seems to buy us", "a couple days."], 0, .3, 50, gap=.98); s0 = source("OPT-175B Logbook, p. 107"); d = plate("lowering the step size", 0, 2.45, 34); self.play(hall.to("light", .7), FadeIn(d), FadeIn(s0), run_time=.5); self.on("a1", "guide", d=-.3); self.play(FadeIn(g, shift=UP * .3), run_time=.5); self.on("a1", "couple", d=-.2); h = highlight(g[1][1]).set_z_index(12); g[1].set_z_index(13); self.play(swipe(h), run_time=.5)
        self.until(self.T["a2"] + .5); self.play(*[FadeOut(q) for q in (g, h, d, s0)], hall.to("light", 0.), P.to("a", 1.), run_time=.6); self.remove(hall)
        b1, b2 = boxes(0); src = source("Zhang et al. 2022, Figures 1 and 2"); t1 = label("step size", 0, 3.1, 46, INK, "BOLD").align_to(A(6.6, 0), RIGHT); t2 = label("perplexity on unseen text", 0, -.5, 44, GOLD, "BOLD").align_to(A(6.6, 0), RIGHT); xl = VGroup(*[label(f"{k},000" if k else "0", float(b2.x(k)), -3.42, 32, SOFT) for k in (0, 40, 80, 120)]); yl = VGroup(*[label(str(k), -6.5, float(b2.y(k)) - .12, 32, SOFT) for k in (8, 9, 10)])
        self.play(FadeIn(src), FadeIn(t1), FadeIn(xl), run_time=.4); self.play(P.to("p1", 143.), run_time=self.left("b1", "perplexity", d=-.4), rate_func=linear); self.play(FadeIn(t2), FadeIn(yl), run_time=.35); self.play(P.to("p2", 143.), run_time=self.left("b2", None, 0, -.5), rate_func=linear)
        # ---- the first cuts
        self.play(P.to("p2", 33., rate_func=rate_functions.ease_in_out_sine), P.to("sw", 1.), run_time=.7); self.on("b2", "here", d=-.3); self.play(P.to("hl", 1.), run_time=.35); self.play(P.to("p2", 39.), run_time=1.3, rate_func=linear); r = plate("almost 4× as fast", 1.2, -1.45, 46, GOLD, GOLD); self.on("b2", "four", d=-.2); self.play(FadeIn(r), run_time=.35)
        self.until(self.T["c1"] - .2); self.play(P.to("hl", 0.), FadeOut(r), FadeOut(xl), FadeOut(yl), ReplacementTransform(t2, t3 := label("perplexity", 0, -.5, 44, GOLD, "BOLD").align_to(A(6.6, 0), RIGHT)), P.to("p2", 61.), P.to("zo", 1.), run_time=1.3); self.play(P.to("mist", 1.), run_time=.3); b1, b2 = boxes(1); xl = VGroup(*[label(f"{k},000", float(b2.x(k)), -3.42, 32, SOFT) for k in (50, 55, 60, 65, 70, 75)]); yl = VGroup(*[label(f"{k:.1f}", -6.5, float(b2.y(k)) - .12, 30, SOFT) for k in (8.1, 8.2, 8.3, 8.4)]); up = plate("turned up again", 1.35, 1.35, 42); self.play(FadeIn(xl), FadeIn(yl), FadeIn(up), run_time=.35); q = label("?", 2.6, -2.2, 130, GOLD, "BOLD"); self.on("c1", "think", d=-.2); self.play(FadeIn(q, scale=.8), run_time=.35)
        self.until(self.T["d1"] - .1); self.play(FadeOut(q), P.to("mist", 0.), run_time=.35); self.play(P.to("p2", 66.), run_time=self.left("d1", "steps", d=.2), rate_func=linear); x0, x1 = float(b2.x(61)), float(b2.x(66)); br = VGroup(Line(A(x0, -.62), A(x1, -.62), color=INK, stroke_width=8), *[Line(A(x, -.78), A(x, -.46), color=INK, stroke_width=8) for x in (x0, x1)], label("5,000 steps", (x0 + x1) / 2, -.33, 36, INK, "BOLD")); self.play(FadeIn(br), P.to("sw", 0.), run_time=.3); self.play(P.to("p2", 78.), run_time=max(.6, END - .5 - self.renderer.time), rate_func=linear); self.finish(END)
