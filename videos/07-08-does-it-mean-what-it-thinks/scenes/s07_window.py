"""7.8, scene 7: the window on the thoughts narrows, because more of the work fits into the tower without any writing."""
from kit import *

T = dict(a1=0.5, b1=8.7, b2=14.7, b3=27.4, b4=31.5, c1=38.0, c2=47.7, d1=53.9)
END = 65.3
MUSIC = [(0, .5), (9, .4), (20, .7), (31, .6), (38, .4), (54, .6)]


def view(m, c, v):
    """The tower, its paper, and the window through which we can read it."""
    a = v["a"]; tower(c, -4.1, -3.2, 3.9, 6.2, 7, a * v["tw"], m.time, .5 + .45 * np.sin(1.1 * m.time)); w = v["ww"]; c.save(); c.rectangle(2.6 + v["dx"] - w / 2, -3.2, w, 6.2); c.clip(); leaf(c, 2.6 + v["dx"], -.1, 6.6, 5.6, a, lines=8, seed=7, red=v["hot"], k=v["wr"]); c.restore()
    beam(c, 2.6 + v["dx"], v["by"], w - .7, a * v["bm"], v["red"], .42); window(c, 2.6 + v["dx"], -.1, w, 6.2, a)


def silent(m, c, v):
    a = v["a"]; tower(c, -3.4, -3.2, 4.6, 6.4, 7, a, m.time, v["w"]); rect(c, .9, -3.0, 5.2, 5.6, "#3A3E4B", a); ink(c, "#7C8496", a); c.set_line_width(.05); c.rectangle(.9, -3.0, 5.2, 5.6); c.stroke(); q = v["no"]; q > .01 and (stroke(c, [(1.5, 2.0), (mix(1.5, 5.5, q), mix(2.0, -2.4, q))], .16, SOFT, .9 * a))


Y0, U = -2.35, .072; BARS = ((-3.9, 6.4, 5.5, 7.6), (.2, 14.5, 11.6, 18.7), (4.3, 39.0, 27.5, 63.7))
def minutes(m, c, v):
    """How long a strong student would need for the problems that a model solves half of the time, without writing. With the 95% range."""
    a = v["a"]
    for p in (20, 40, 60): stroke(c, [(-6.4, Y0 + p * U), (6.5, Y0 + p * U)], .022, "#3A4154", a)
    stroke(c, [(-6.4, Y0), (6.5, Y0)], .05, SOFT, a)
    for k, (x, n, lo, hi) in enumerate(BARS):
        s = v[f"b{k}"]; o = a * min(1, 3 * s)
        if s > .01: bar(c, x, Y0, 2.1, n * U * s, INK, o); q = v[f"r{k}"] * a; q > .01 and (stroke(c, [(x + 1.35, Y0 + lo * U), (x + 1.35, Y0 + hi * U)], .06, SOFT, q), [stroke(c, [(x + 1.15, Y0 + p * U), (x + 1.55, Y0 + p * U)], .06, SOFT, q) for p in (lo, hi)])


def grow(m, c, v):
    """The tower grows into three more floors, whose outlines were waiting above it, and the steps that lay on the paper move inside."""
    a = v["a"]; g = v["g"]; f = 6.6 / 9; leaf(c, 2.75, -.05, 7.3, 6.5, a, "empty"); c.save(); c.rectangle(-7.1, -4, 6.4, .7 + (6 + 3 * g) * f + .8 * (g > .999)); c.clip(); tower(c, -4.05, -3.3, 4.9, 9 * f, 9, a, m.time, mix(.52, .985, g)); c.restore()
    for k in range(3):
        y = -3.3 + (6.5 + k) * f; o = a * (1 - clip01(3 * g - k)); o > .01 and (c.set_dash([.16, .13]), ink(c, SOFT, .75 * o), c.set_line_width(.04), rounded(c, -4.05, y, 4.9, f - .09, .1), c.stroke(), c.set_dash([]))


def loop(m, c, v):
    """A tower whose roof is joined to its foot: numbers go round, and there's nothing for the reading light to stop at."""
    a = v["a"]; t = m.time; x0, x1, y0, y1 = -2.6, 3.7, -3.3, 3.2; Q = [(x0, 2.35), (x0, y1), (x1, y1), (x1, y0), (x0, y0), (x0, -2.45)]; c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, Q, 1.1, "#7C8AA8", a); stroke(c, Q, .96, "#10141F", a); c.set_line_cap(cairo.LINE_CAP_ROUND); tower(c, -2.6, -2.45, 5.0, 4.8, 6, a, t, v["w"]); r = np.random.default_rng(5); c.save(); c.rectangle(2.9, -2.8, 1.7, 5.5); c.clip()
    for k in range(14):
        y = 3.4 - ((k * .55 + t * .9 * v["go"]) % 7.7); number(c, f"{r.uniform(.01, 9.9):.2f}", x1, y, .25, "#B9D7FF", a)
    c.restore(); beam(c, x1, v["by"], 1.3, a * v["bm"], 0., .5)


class Window(VoiceScene):
    T, sid = T, "s07_window"
    def construct(self):
        V = Painted(view, a=1., tw=1., dx=0., wr=1., ww=7.2, by=2.0, bm=0., red=0., hot=0.); il = tag(); self.add(V); self.play(FadeIn(V), FadeIn(il), run_time=.35); self.play(V.to("bm", 1.), run_time=.3); self.play(V.to("by", -.52, rate_func=linear), run_time=1.2); self.play(V.to("red", 1.), V.to("hot", 1.), run_time=.35); self.on("a1", "needs", d=-.3); self.play(V.to("red", 0.), V.to("bm", 0.), run_time=.4); nd = plate("as long as it needs the paper", 0, 3.5, 34, GOLD, GOLD); self.go(FadeIn(nd)); self.on("a1", "changing", d=-.2); self.play(V.to("ww", 6.2), run_time=.9)
        # ---- without writing anything down
        self.on("b1", d=-.2); W = Painted(silent, a=1., w=0., no=0.); self.add(W); h = big("no writing allowed", 3.5, 3.1, 42, SOFT); inst = small("UK AI Security Institute, December 2026", 6.75, -3.74); self.play(FadeOut(V), FadeOut(nd), FadeIn(W), FadeIn(inst), run_time=.4); self.remove(V); self.on("b1", "without", d=-.2); self.play(W.to("no", 1.), FadeIn(h), run_time=.5); self.play(W.to("w", 1., rate_func=linear), run_time=1.6)
        # ---- the minutes
        self.on("b2", "openais", d=-.9); C = Painted(minutes, a=1., b0=0., b1=0., b2=0., r0=0., r1=0., r2=0.); self.add(C); src = source("UK AI Security Institute, December 2026, Table 1"); hd = big("problems solved half of the time, without writing", 0, 3.12, 40); ax = VGroup(*[label(f"{p} min", -5.95, Y0 + p * U + .10, 26, SOFT) for p in (20, 40, 60)]); self.play(*[FadeOut(q) for q in (W, h, il, inst)], FadeIn(C), FadeIn(hd), FadeIn(ax), FadeIn(src), run_time=.45); self.remove(W); nm = [VGroup(big(a, x, -2.72, 34), big(b, x, -3.24, 27, SOFT)) for (x, *_), a, b in zip(BARS, ("Mythos 5.1", "Mythos 5.2", "GPT-6 Astra"), ("Anthropic", "Anthropic", "OpenAI"))]; un = big("minutes for a strong student", -1.3, 1.10, 36, SOFT)
        num = [big(s, x, Y0 + n * U + .42, 54) for (x, n, *_), s in zip(BARS, ("6", "15", "40"))]; self.on("b2", "gpt", d=-.45); self.play(C.to("b2", 1., rate_func=smooth), FadeIn(nm[2], rate_func=lambda u: sm(0, .1, u)), FadeIn(un, rate_func=lambda u: sm(0, .1, u)), run_time=self.left("b2", "40", d=-.3)); self.on("b2", "40", d=-.2); self.go(FadeIn(num[2]), t=.3); self.play(C.to("r2", 1.), run_time=.4); self.on("b2", "15", d=-2.2); self.go(FadeIn(nm[1])); self.on("b2", "15", d=-.6); self.play(C.to("b1", 1.), run_time=.6); self.go(FadeIn(num[1]), C.to("r1", 1.), t=.3)
        self.on("b3", "2", d=-.2); self.go(FadeIn(nm[0])); self.on("b3", "6", d=-.5); self.play(C.to("b0", 1.), run_time=.45); self.go(FadeIn(num[0]), C.to("r0", 1.), t=.3)
        # ---- the tower grows
        self.on("b4", "tower", d=-1.3); G = Painted(grow, a=1., g=0.); self.add(G); sl = [note(s, 2.75, y, 56) for s, y in (("K + Q", 2.2), ("10 + 16", .7), ("26", -.8), ("2", -2.3))]; self.remove(G); self.play(*[FadeOut(q) for q in (C, hd, ax, src, un, *nm, *num)], run_time=.3); self.remove(C); self.add(G); self.play(FadeIn(G), FadeIn(il), *[FadeIn(q) for q in sl], run_time=.35); self.play(G.to("g", 1.), run_time=1.5); self.play(LaggedStart(*[q.animate(path_arc=.9).move_to([-4.05, y, 0]).scale(.75).set_opacity(0) for q, y in zip(sl[1:], (-1.5, .3, 1.8))], lag_ratio=.35), run_time=1.6)
        # ---- what the companies say
        self.on("c1", d=-.2); V.set(a=1., ww=7.2, bm=0., red=0., hot=0., by=2.0); self.add(V); self.play(FadeOut(G), FadeOut(sl[0]), FadeIn(V), run_time=.4); self.remove(G); self.play(V.to("ww", 4.6), V.to("tw", 0.), V.to("dx", 1.4), run_time=1.4); src = source("GPT-6 Astra system card, September 2026"); ql = page(["“a substantial decrease in", "chain-of-thought monitorability", "compared to previous models”"], -3.2, .85, 6.9, 3.0, 44, .85, None, "SEMIBOLD"); self.play(FadeIn(ql), FadeIn(src), run_time=.4); oa = plate("OpenAI", -5.6, -1.6, 31); self.go(FadeIn(oa), t=.25); self.on("c1", "anthropic", d=-.2); an = plate("Anthropic", -3.2, -1.6, 31); self.go(FadeIn(an), t=.3); self.on("c1", "google", d=-.2); go_ = plate("Google", -.8, -1.6, 31); self.go(FadeIn(go_), t=.3)
        self.on("c2", d=-.1); sl = [note(s, 2.6, y, 50) for s, y in (("10 + 16", 1.7), ("26", .4), ("2", -.9))]; self.play(*[FadeOut(q) for q in (ql, oa, an, go_, src)], V.to("tw", 1.), V.to("dx", 0.), V.to("wr", 0.), run_time=.5); self.play(LaggedStart(*[FadeIn(q, shift=UP * .3) for q in sl], lag_ratio=.4), run_time=1.0); V.set(by=2.6); self.play(V.to("bm", 1.), run_time=.3); self.play(V.to("by", -1.6, rate_func=linear), run_time=1.9)
        # ---- no words at all
        self.on("d1", d=-.2); L = Painted(loop, a=1., w=0., go=0., bm=0., by=2.4); self.add(L); src = source("Hao et al. 2024, Meta"); self.play(FadeOut(V), *[FadeOut(q) for q in sl], FadeIn(L), run_time=.45); self.remove(V); self.on("d1", "meta", d=-.2); self.go(FadeIn(src)); self.on("d1", "numbers", d=-.5); self.play(L.to("w", 1., rate_func=linear), run_time=1.2); self.play(L.to("go", 1.), run_time=.4); self.on("d1", "nothing", d=-.7); nt = big("no words", 5.65, 0, 33, WARM); self.play(L.to("bm", 1.), FadeIn(nt), run_time=.3); self.play(L.to("by", -2.4, rate_func=linear), run_time=1.6); self.play(L.to("by", 2.0, rate_func=linear), run_time=1.1); self.finish(END)
