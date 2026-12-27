"""7.5, scene 2: what the paper shows. The length of the answers and the exam scores are read from its figures (data/)."""
from kit import *

T = dict(a1=0.5, b1=10.6, c1=23.0, d1=40.1, e1=47.8)
END = 60.9
MUSIC = [(0, .4), (10, .55), (24, .4), (36, .2), (39, .8), (47, .55), (55, .35)]
G = np.random.default_rng(8); STREAM = [(G.uniform(0, 2 * np.pi), G.uniform(.10, .24), G.uniform(0, 1), G.uniform(.25, .9)) for _ in range(150)]
def base(m, c, v):
    """The closed box, and text streaming into it from all sides."""
    a, t = v["a"], m.time
    for th, sp, ph, ln in STREAM:
        f = (t * sp + ph) % 1; r = 8.6 * (1 - f) ** .8 + .6; x, y = v["x"] + r * np.cos(th), r * .62 * np.sin(th) + .1; o = a * v["read"] * (abs(y) < 2.3) * min(1, 5 * f) * min(1, 6 * (1 - f)); w = ln * (.4 + .6 * r / 8)
        if o > .02: rect(c, x - w / 2, y - .045, w, .09, PAPER, .75 * o)
    crate(c, v["x"], v["y"], v["s"], a, t, .5 + .5 * v["read"])


def recipe(m, c, v):
    """One problem, sixteen answers, one checker."""
    a, t = v["a"], m.time; crate(c, -5.35, .3, .98, a, t)
    good = {1, 6, 11, 12}; x0, dx, w = -2.95, 1.22, .98
    for k in range(16):
        i, j = k % 8, k // 8; x, y = x0 + dx * i, 1.42 - 2.62 * j; f = float(np.clip(v["wr"] * 1.6 - .6 * k / 16, 0, 1))
        if v["wr"] < .99 and f < 1: rounded(c, x, y, w, 1.92, .08); c.set_dash([.14, .12]); ink(c, SOFT, a * (1 - f) * (.45 + .3 * np.sin(2.4 * t - .5 * k))); c.set_line_width(.04); c.stroke(); c.set_dash([])
        if f <= 0: continue
        ck = sm(v["ck"] * 17 - k); gd = k in good; bars_page(c, x, y, w, 1.92, 9, a * min(1, 8 * f), mixed(rgb("#C9C4B8"), rgb("#FFF0B0"), ck * gd), seed=k + 3, shown=f)
        if v["pr"] > .02 and v["pr"] < .98:
            p = mixed((-4.2, .3), (x, y), v["pr"]); light(c, *p, .07, INK, a)
        if ck > .01:
            if gd: tick(c, x, y - .66, .22, ck * a, .10, "#8A6A12"); coin(c, x + .30, y + 1.12, .22, ck * a)
            else: cross(c, x, y - .68, .17, ck * a, .09)
    if 0 < v["ck"] < 1: k = min(15, int(v["ck"] * 16)); x, y = x0 + dx * (k % 8), 1.42 - 2.62 * (k // 8); rounded(c, x, y, w + .14, 2.06, .08); ink(c, INK, a); c.set_line_width(.07); c.stroke()


ORG = Organ(8400., -6.2, 6.2, -2.80, 4.55)
SC = 6.0             # height of 100% on the scores' own scale
_grid = np.arange(0, 8401, 20.); _soft = np.maximum.accumulate([np.mean([length(q) for q in np.linspace(max(0, s - 500), min(8400, s + 500), 21)]) for s in _grid])
def thousands(s):
    """The counter in round thousands. It follows the smoothed lengths, so that it only goes up; the bars show the jagged ones."""
    n = int(np.interp(s, _grid, _soft) // 1000); return "about 550 tokens" if n < 1 else f"about {min(n, 9)},000 tokens"
def organ(m, c, v):
    a, t = v["a"], m.time; O = ORG; up = v["up"]; z = v["zoom"]         # zoom 1: the first pipe and the first score, enlarged. 0: in their places
    if z > .01:
        O.paint(c, a * (1 - z) ** 3, 0, t); w = (O.x1 - O.x0) / O.n * .9; s = mixed(O.steps()[0], 0, 0); h = O.y(length(s)) - O.y0; pipe(c, *mixed((O.x(s), O.y0), (-3.6, -2.6), z), w * (1 + 5.6 * z), h * (1 + 9.4 * z), a, .35 * z * (1 + np.sin(2.2 * t)) / 2); f = v["ex"]
        for k in range(100):
            i, j = k % 10, k // 10; p = mixed((O.x(200), O.y0 + SC * .156), (1.75 + .46 * i, -2.35 + .46 * j), z); on = k < 16; box(c, *p, .39 * z + .02, .39 * z + .02, .06, INK if on else "#39435C", a * f * (1 if on else z ** 2), None)
            if on and f > .5: glow(c, *p, .5, INK, .16 * a * z)
        return
    O.paint(c, a, up, t, v["wave"], first=True); beads(c, O.x, lambda p: O.y0 + SC * p, min(8400, max(up, 210)), a)
    if v["fan"] > .01:
        p = (O.x(150), O.y(length(100)) + .06); o = a * v["fan"]
        for k, e in enumerate((2.2, .0, -.18)):
            b = .55 + .45 * np.sin(2.6 * t - 2.1 * k); q = [(x, p[1] + e * ((x - p[0]) / 12.) ** (.8 if e > 0 else 1.)) for x in np.linspace(p[0] + .2, p[0] + 11.6 * sm(v["fan"]), 40)]; dashed(c, q, .07, INK, o * b, (.22, .20))


class Pipes(Story):
    T, sid = T, "s02_pipes"
    def construct(self):
        B = Painted(base, a=0., read=0., x=0., y=-.2, s=2.1); self.add(B); self.play(B.to("a", 1.), run_time=.4); self.on("a1", "base"); bl = label("the base model", 0, 3.05, 50, INK, "BOLD"); self.go(FadeIn(bl)); self.on("a1", "called"); v3 = label("V3", 0, -.66, 146, INK, "BOLD").set_z_index(5); self.go(FadeIn(v3)); self.on("a1", "read", d=-.3); self.play(B.to("read", 1.), run_time=.6)
        self.on("a1", "never", d=-.2); n1 = label("never taught to be an assistant", 0, -3.35, 46, SOFT, "BOLD"); self.go(FadeIn(n1))
        # ---- the recipe
        self.w("b1", -.1); R = Painted(recipe, a=0., wr=0., pr=0., ck=0.); self.play(B.to("read", 0.), B.to("x", -5.35), B.to("y", .3), B.to("s", .98), v3.animate.scale(.456).move_to([-5.35, .3, 0]), FadeOut(bl), FadeOut(n1), run_time=.8); self.add(R); R.set(a=1.); self.remove(B); gr = label("GRPO", -5.35, 2.1, 46, GOLD, "BOLD"); self.on("b1", "grpo"); self.go(FadeIn(gr))
        self.on("b1", "writes", d=-.5); self.play(R.to("pr", 1.), run_time=.5); s16 = label("16 answers", 1.32, 2.95, 46, INK, "BOLD"); self.play(R.to("wr", 1.), FadeIn(s16), run_time=1.6, rate_func=linear); tg = tag(); self.add(tg); self.on("b1", "checks", d=-.3); self.play(R.to("ck", 1.), run_time=1.9, rate_func=linear)
        self.on("b1", "nobody", 0, -.1); no1 = label("no solutions shown", -1.25, -3.2, 34, INK, "BOLD"); no2 = label("no marks for the steps", 4.05, -3.2, 34, INK, "BOLD"); self.go(FadeIn(no1)); self.on("b1", "nobody", 1, -.1); self.go(FadeIn(no2))
        # ---- what will happen to the length?
        self.w("c1", -.1); O = Painted(organ, a=0., zoom=1., ex=0., up=0., fan=0., wave=0.); self.add(O); self.play(*[FadeOut(q) for q in (R, v3, gr, s16, no1, no2, tg)], O.to("a", 1.), run_time=.5); self.remove(R)
        TK = [f"about {n},000 tokens" for n in range(1, 10)]; PC = [f"{n}%" for n in range(10, 80)]
        now = lambda: O["up"]; tok = lambda: "about 550 tokens" if now() < 1 else thousands(now()) if now() < 8390 else "nearly 10,000 tokens"
        lo = lambda s, x: (lambda q: q.shift(RIGHT * (x - q.get_left()[0])))(label(s, 0, 3.25, 42, SOFT)); l1, l2 = lo("average length", -6.55), lo("maths exam", 3.3); pc = lambda: "16%" if now() < 1 else f"{int(round(100 * max(score(q) for q in (200, *np.arange(200, min(8400, max(200, now())), 50), min(8400, max(200, now()))))))}%"
        big1 = VGroup(label("average length", -3.6, 2.75, 44, SOFT), label("about 550 tokens", -3.6, 1.65, 54, INK, "BOLD")); big2 = VGroup(label("maths exam (AIME 2024)", 3.75, 3.25, 37, SOFT), label("16%", 3.8, 2.28, 68, INK, "BOLD")); self.on("c1", "average"); self.go(FadeIn(big1)); self.on("c1", "difficult"); self.play(O.to("ex", 1.), FadeIn(big2[0]), run_time=.5); self.on("c1", "16", d=-.2); self.go(FadeIn(big2[1]))
        n1 = live(tok, -6.55, 2.25, 63, INK, "BOLD", ["about 550 tokens", "nearly 10,000 tokens", *TK], left=True); n2 = live(pc, 3.3, 2.12, 84, INK, "BOLD", PC, left=True)
        ax = VGroup(label("0", -6.1, -3.30, 30, SOFT), label("steps of practice", 0, -3.30, 30, SOFT), label("8,000", ORG.x(8000), -3.30, 30, SOFT)); src = source("AIME 2024; read from the paper's figures"); self.on("c1", "now", d=-.1); self.play(O.to("zoom", 0.), FadeOut(big1, big2), run_time=1.0); self.go(FadeIn(l1), FadeIn(n1), FadeIn(l2), FadeIn(n2), FadeIn(ax), t=.5); self.on("c1", "longer", d=-.2); q_ = label("?", 5.75, .15, 125, GOLD, "BOLD"); self.play(O.to("fan", 1.), run_time=.9); self.go(FadeIn(q_, scale=1.3))
        self.w("d1", -.15); self.play(O.to("fan", 0.), FadeOut(q_), run_time=.3); self.remove(q_); self.add(src); self.play(O.to("up", 8900.), run_time=self.rest("d1", 6.3), rate_func=rate_functions.ease_in_out_sine)
        # ---- its name
        self.w("e1", 0.); self.play(O.to("wave", 1.), *[FadeOut(q) for q in (l1, l2, n1, n2)], run_time=.4); nm = label("R1-Zero", 0, 2.5, 92, GOLD, "BOLD"); nm.shift(RIGHT * (-6.35 - nm.get_left()[0])); self.go(FadeIn(nm, scale=1.1)); at = lambda q: q.shift(RIGHT * (-6.35 - q.get_left()[0]))
        self.on("e1", "told", d=.1); self.go(FadeIn(at(plate("“first thinks about the reasoning process”", 0, 1.62, 27)))); self.on("e1", "right", 0, -.6); self.go(FadeIn(at(plate("right or wrong", 0, .72, 38, GOLD)))); self.finish(END)
