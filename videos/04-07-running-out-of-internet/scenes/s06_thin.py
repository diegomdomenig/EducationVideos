"""4.7, scene 6: a pile that grows for ever and a reader who can't read more than before."""
from kit import *

T = dict(a1=0.3, b1=17.4)
END = 23.7
MUSIC = [(0, .5), (6, .6), (14, .45), (20, .3), (28, .4)]
RANK = np.random.default_rng(12).permutation(1000)


def thin(m, c, v):
    n = v["n"]; k0 = int(np.ceil(n - 1e-6)); b = v["big"]; H, W, X = mix(.56, 1.25, b), mix(5., 10.4, b), mix(-6.5, -5.2, b)
    for k in range(k0):
        o = clip01(n - k); y = -3.35 + 2. * b * clip01((4 - n) / 3) + k * (H + .06) + (1 - o) * 1.5; first = k == 0
        if first: [rect(c, X - .09 * i, y - .07 * i, W + .18 * i, H + .14 * i, GOLD, .05) for i in (1, 2, 3)]
        place(c, "r0" if first else f"k{k}", REPL[0] if first else KEEP[k], X, y, W, H, o, dark=0 if first else .25)
    if v["grid"] > .01:
        g = 1000 / max(n, 1.); s_ = .186; x0, y0 = -.55, 2.35
        for j in range(1000):
            i, q = divmod(j, 40); lit = clip01(g - RANK[j]); col = rgb("#59617A") * (1 - lit) + rgb(GOLD) * lit; rect(c, x0 + q * s_, y0 - i * s_, s_ * .76, s_ * .76, col, v["grid"])


def rise(m, c, v):
    x0, x1, y0 = -5.2, 5.4, -2.6; u = np.linspace(0, 1, 120); n = max(2, int(120 * v["p"])); stroke(c, [(x0, 3.0), (x0, y0), (x1, y0)], .04, "#7C8496")
    for f, col, w in ((lambda z: .55 + 4.4 * z ** .85, WRONG, .07), (lambda z: .55 + 1.55 * (1 - np.exp(-3.2 * z)), GOLD, .10), (lambda z: .55 + .10 * np.sin(5 * z) * 0 + 0 * z, INK, .07)): shine(c, [(mix(x0, x1 - .4, q), y0 + f(q)) for q in u[:n]], w, col)


def lamp(m, c, v):
    c.set_source_rgba(1, .94, .72, .10); c.move_to(-.5, 3.7); c.line_to(.5, 3.7); c.line_to(5.2, -3.6); c.line_to(-5.2, -3.6); c.close_path(); c.fill(); shape(c, [(-.35, 4.1), (.35, 4.1), (.85, 3.45), (-.85, 3.45)], "#5B6480", INK, 1, .03); page(c, -2.3, -3.2, 4.6, 5.9, 61, 1., 12)
    rect(c, -2.25, 1.02, 4.5, 1.6, LEAF, 1.); rect(c, -1.85, 1.4, 3.7, .8, "#D3C8AC", 1.)


class Thin(S):
    T, sid = T, "s06_thin"
    def construct(self):
        P = Painted(thin, a=0., n=1., grid=0., big=1.); self.add(P); toy = tag("our toy"); self.play(P.to("a", 1), FadeIn(toy), run_time=.35); self.on("a1", "adding", d=-.3); self.play(P.to("n", 2), run_time=.6); l1 = plate("the pile", 0, 3.4, 34); self.play(FadeIn(l1), run_time=.2); self.on("a1", "pile", d=-.8); self.play(P.to("n", 4), run_time=1.2); self.on("a1", "reads", d=-.6); self.play(P.to("n", 1), P.to("big", 0), l1.animate.move_to([-4, 3.4, 0]), run_time=.6); self.play(P.to("grid", 1), run_time=.4)
        l2 = label("each one reads 1,000 books", 3.15, 3.3, 30, INK); self.play(FadeIn(l2), run_time=.25); num = redraw(lambda: VGroup(left_of(f"{int(round(1000 / max(1, P['n']))):,}", .6, -3.15, 50, GOLD, "BOLD"), left_of("are originals", 3.0, -3.10, 32, INK)).set_z_index(12)); self.add(num); self.on("a1", "originals", d=-.4)
        for k in range(2, 11): self.play(P.to("n", k), run_time=max(.12, (self.t("a1", "tests", d=-.35) - self.renderer.time) / (11 - k)))
        self.on("a1", "tests", d=-.2); R_ = Painted(rise, a=0., p=0.); self.add(R_); s = src("sketch after Kazdan et al. 2024, Figure 4"); self.remove(num); self.play(P.to("a", 0), FadeOut(l1), FadeOut(l2), FadeOut(toy), R_.to("a", 1), FadeIn(s), run_time=.4); self.remove(P); ax = VGroup(label("surprise at real text", -3.1, 3.25, 32, SOFT), label("rounds", 4.8, -3.2, 32, SOFT)); self.add(ax); self.play(R_.to("p", 1, rate_func=linear), run_time=1.9)
        q1, q2, q3 = plate("replaced", 3.0, 2.68, 34, WRONG), plate("a fixed amount", 3.55, .27, 34, GOLD), plate("the whole pile", 3.7, -1.47, 34, INK); self.play(FadeIn(q1), FadeIn(q2), FadeIn(q3), run_time=.35); self.on("a1", "point", d=-.4); self.play(pop(q2, 1.08, .6))
        # ---- who wrote this?
        self.until(self.T["b1"] - .1); L = Painted(lamp, a=0.); self.add(L); self.play(R_.to("a", 0), *[FadeOut(x) for x in (ax, q1, q2, q3, s)], L.to("a", 1), run_time=.4); by = label("written by: ?", 0, 1.66, 38, PENCIL, "BOLD").set_z_index(4); self.play(FadeIn(by), run_time=.3); self.on("b1", "why", d=-.3); a_, b_ = plate("a person", -5.0, .2, 38, INK), plate("a model", 5.0, .2, 38, INK); self.play(FadeIn(a_), run_time=.3); self.play(FadeIn(b_), run_time=.3); self.on("b1", "people", d=-.3); self.play(a_[0].animate.set_stroke(GOLD, 5), a_[1].animate.set_color(GOLD), run_time=.4); self.close(END)
