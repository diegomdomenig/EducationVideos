"""3.2, scene 3: two weights, one step size. The loud one sets the limit."""
from kit import *

T = dict(a1=0.5, a2=8.0, b1=17.4, b2=23.8, c1=34.7, c2=39.3, d1=49.2)
END = 53.8
MUSIC = [(0, .45), (16, .5), (25, .4), (33, .3), (40, .6), (47, .85), (48.2, .12), (49, .4)]
JUMP = [1.0]
for _ in range(5): JUMP.append(JUMP[-1] * -1.2)          # step size 2.2


def over(m, c, v):
    if v["mk"] > .01: m.mark(c, v, v["mk"])
    for on, col, pts in ((v["sl"], INK, [(1, l) for l in np.linspace(-1.55, 1.55, 60)]), (v["sq"], INK, [(q, 1) for q in np.linspace(-.52, 1.24, 40)])):
        if on > .01: k = max(2, int(len(pts) * min(1, on * 1.02))); stroke(c, [m.spot(*p, v)[:2] for p in pts[:k]], .075, col, .95)
    n = v["n"]; q = .999 ** n
    if v["one"] > .01: a, b = m.spot(1, 1, v), m.spot(1, 0, v); disc(c, *a[:2], .055, SOFT); f = min(1, v["one"]); stroke(c, [a[:2], (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], .03, SOFT, .7)
    if n > .5: [disc(c, *m.spot(.999 ** i, 0, v)[:2], .05, SOFT) for i in np.arange(0, n, 6 if n > 60 else 1)]
    l = v["l"]; h = 0.
    if v["j"] > .001:
        s = min(v["j"], len(JUMP) - 1.001); i = int(s); f = ease(0, 1, s - i); l = JUMP[i] * (1 - f) + JUMP[i + 1] * f; h = .55 * np.sin(np.pi * (s - i)) * abs(JUMP[i]); p = [m.spot(1, u, v)[:2] for u in JUMP[:i + 1]]
        stroke(c, p + [m.spot(1, l, v)[:2]], .05, WRONG, .9); [disc(c, *u, .075, WRONG) for u in p]
    x, y, *_ = m.spot(q + v["dq"], l, v); f = v["fly"]; ball(c, x + 7 * f, y + .13 + h + 6 * f * (1 - .35 * f), .2 * (1 + 1.6 * f), color=WRONG if v["j"] > .5 else None)


class Rav(VoiceScene):
    T, sid = T, "s03_ravine"
    def construct(self):
        R = Ravine(over, mk=0., sl=0., sq=0., l=1., dq=0., one=0., n=0., j=0., fly=0.); R.set(camh=15., hor=13.8); self.add(R); ill = tag(); self.play(FadeIn(ill), R.to("camh", 25.), R.to("hor", 23.2), run_time=3.2)
        at = lambda q, l: R.spot(q, l)[:2]; x1, y1 = at(1, 1); xb, yb = at(1, 0); self.on("a1", "loud"); up = VGroup(DoubleArrow(A(x1 + 1.0, yb), A(x1 + 1.0, y1 + .1), color=INK, stroke_width=7, buff=0, max_tip_length_to_length_ratio=.09), plate("loud", x1 + 1.0, y1 + .62, 36)).set_z_index(18); self.play(FadeIn(up), R.to("sl", 1.), run_time=.8)
        self.on("a1", "move"); self.play(R.to("l", .55, rate_func=there_and_back), run_time=1.3); self.play(R.to("l", 1.35, rate_func=there_and_back), run_time=1.3)
        x0, y0 = at(-.1, 1); self.on("a2", "quiet"); side = VGroup(DoubleArrow(A(x0 - .6, y0 - .5), A(x1 - 1.2, y0 - .5), color=INK, stroke_width=7, buff=0, max_tip_length_to_length_ratio=.05), plate("quiet", (x0 + x1) / 2 - .9, y0 - 1.05, 36)).set_z_index(18); self.play(R.to("sl", 0.), R.to("sq", 1.), FadeIn(side), run_time=.8); self.play(R.to("dq", -.5, rate_func=there_and_back), run_time=2.2)
        self.on("a2", "together"); self.play(R.to("sq", 0.), R.to("mk", 1.), run_time=.6); self.play(R.to("camh", 24.), R.to("hor", 22.26), run_time=1.2); self.play(R.to("camh", 25.), R.to("hor", 23.2), run_time=1.2)
        # ---- one number for everybody
        self.until(self.T["b1"] - .1); rule = plate("step = step size × blame", -3.45, 3.3, 34); self.play(FadeOut(side), FadeIn(rule), run_time=.5); self.on("b1", "all"); self.play(up.animate(rate_func=there_and_back).scale(1.06), R.to("l", .8, rate_func=there_and_back), run_time=.9); self.play(R.to("dq", -.14, rate_func=there_and_back), run_time=.8); dial = plate("step size 1", -3.45, 2.25, 34, GOLD, GOLD); self.on("b1", "set"); self.play(FadeIn(dial, scale=.9), run_time=.35)
        self.on("b2", "bottom", d=-.3); self.play(R.to("l", 0.), R.to("one", 1.), run_time=.45, rate_func=rate_functions.ease_in_quad); st = plate("1 step", xb + 1.0, yb - .55, 30); self.play(FadeIn(st), run_time=.25)
        self.on("b2", "covers"); lens = VGroup(Circle(1.25, stroke_color=INK, stroke_width=5, fill_color=PANEL, fill_opacity=1).move_to([1.5, -1.9, 0]), Line(A(xb - .1, yb - .22), A(2.55, -1.2), color=INK, stroke_width=3), glow_dot(A(1.95, -1.85), .13, SOFT), glow_dot(A(1.05, -1.85), .13, SOFT), Line(A(1.95, -1.85), A(1.05, -1.85), color=SOFT, stroke_width=4), label("0.001", 1.5, -2.45, 30, INK, "BOLD")).set_z_index(18); self.play(FadeIn(lens, scale=.3, target_position=A(xb, yb)), R.to("n", 1.), run_time=.6)
        self.on("b2", "700", d=-.6); cnt = always_redraw(lambda: plate(f"step {int(round(R['n'])):d}", -.4, .75, 34)); self.play(FadeOut(lens), FadeOut(st), FadeIn(cnt), run_time=.35); self.play(R.to("n", 693.), run_time=2.0, rate_func=rate_functions.ease_in_out_sine); xh, yh = at(.5, 0); hw = plate("halfway", xh, yh - .62, 32); self.play(FadeIn(hw), run_time=.25)
        # ---- larger steps
        self.until(self.T["c1"] - .1); self.play(FadeOut(cnt), FadeOut(hw), run_time=.3); R.set(n=0., one=0.); self.play(R.to("l", 1.), run_time=.5); d2 = plate("step size 2.2", -3.45, 2.25, 34, GOLD, GOLD); self.on("c1", "above"); self.play(FadeOut(dial), FadeIn(d2), run_time=.35)
        self.on("c2", "overshoots", d=-.35); self.play(R.to("j", 1.), run_time=.8); self.on("c2", "higher"); self.play(d2.animate(rate_func=there_and_back).scale(1.08), run_time=.6); self.on("c2", "next"); self.play(R.to("j", 2.), run_time=.7); self.play(R.to("j", 3.), run_time=.62); self.on("c2", "ball", d=-.2); self.play(R.to("j", 4.), run_time=.55); self.play(R.to("j", 4.99), run_time=.5, rate_func=linear); self.play(R.to("fly", 1.), run_time=.8, rate_func=linear)
        self.until(self.T["d1"] - .4); R.set(j=0., fly=0., l=1.); lim = plate("limit: 2, set by the loud weight", -3.0, 2.25, 34, WRONG, WRONG); self.play(FadeOut(d2), FadeIn(lim), run_time=.4); self.play(R.to("l", 0., rate_func=rate_functions.ease_in_quad), run_time=.6); self.on("d1", "others"); self.play(R.to("sq", .0), R.to("n", 160.), R.to("camx", -.5), run_time=max(.8, END - .5 - self.renderer.time)); self.finish(END)
