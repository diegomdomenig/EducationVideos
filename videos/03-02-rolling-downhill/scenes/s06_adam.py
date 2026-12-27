"""3.2, scene 6: Adam. Every weight's blame is measured against that weight's own usual size."""
from kit import *

T = dict(a1=0.5, b1=11.6, b2=18.9, c1=26.8, d1=38.2, d2=46.9, e1=52.6)
END = 60.3
MUSIC = [(0, .5), (10, .45), (18, .5), (30, .4), (36, .12), (37.6, .75), (50, .6), (58, .4)]
_r = np.random.default_rng(4); KNOB = _r.uniform(.15, 1., (5, 9)); LOUD = np.clip(1 + .22 * _r.normal(0, 1, 60), .5, 1.5) * np.where(_r.random(60) < .12, -1, 1); QUIET = np.clip(1 + .22 * _r.normal(0, 1, 60), .5, 1.5) * np.where(_r.random(60) < .12, -1, 1)
PATH = adam_path(45)


def knob(c, x, y, r, f, a=1.):
    """A dial. f from 0 to 1 is how far it is turned up."""
    ink(c, NODE, a); c.arc(x, y, r, 0, 7); c.fill(); ink(c, EDGE, a); c.set_line_width(.07 * r); c.arc(x, y, r, 0, 7); c.stroke(); t0 = -np.pi * .25; t1 = np.pi * 1.25; th = t1 - (t1 - t0) * f
    c.set_line_width(.13 * r); ink(c, SLATE, .6 * a); c.arc(x, y, .78 * r, t0, t1); c.stroke(); ink(c, GOLD, a); c.arc(x, y, .78 * r, th, t1); c.stroke(); stroke(c, [(x + .12 * r * np.cos(th), y + .12 * r * np.sin(th)), (x + .55 * r * np.cos(th), y + .55 * r * np.sin(th))], .11 * r, INK, a)


def dials(m, c, v):
    s = ease(0, 1, v["split"]); a = v["a"]
    if s < .999: knob(c, 0, .2 * (1 - s) + 0, 2.3 - 1.7 * s, .5 + .06 * np.sin(2.2 * m.time) * (1 - s), a * (1 - ease(.6, 1, s)))
    if s > .01:
        for i in range(5):
            for j in range(9): u = ease(0, 1, v["own"]); knob(c, (j - 4) * 1.42 * s, (.62 + (2 - i) * 1.27) * s, .55 * min(1, .25 + s), .5 + (KNOB[i, j] + .04 * np.sin(2 * m.time + 3 * i + j) - .5) * u, a * ease(.1, .6, s))


def strips(m, c, v):
    """Two weights' blame as it comes in. avg: the average arrow. frame: a frame grows to the blame's usual size. norm: each strip is scaled until its frame has the same size."""
    t = m.time * 3.; a = v["a"]
    for y0, d, size in ((1.75, LOUD, 1.), (-1.75, QUIET, .03)):
        k = size + (1 - size) * v["norm"]; H = 1.05; stroke(c, [(-4.7, y0), (1.35, y0)], .02, SLATE, a)
        for i in range(int(t) - 21, int(t) + 1):
            if i < 0: continue
            g = t - i; x = 1.1 - .29 * g
            if x > -4.75: arrow(c, (x, y0), (x, y0 + H * k * d[i % 60] * ease(0, .5, g)), .075, SOFT, a * ease(-4.75, -4.1, x), .22) if k > .1 else rect(c, x - .035, y0 - (0 if d[i % 60] > 0 else .035), .07, .035, SOFT, a * ease(-4.75, -4.1, x))
        if v["frame"] > .01:
            f = v["frame"]; w = H * k * f + .035; ink(c, GOLD, a * min(1, 3 * f)); c.set_line_width(.045); c.rectangle(-4.85, y0 - w, 6.35, 2 * w); c.stroke()
        if v["avg"] > .01:
            h = H * k * .82; x = 2.35
            if k > .1: arrow(c, (x, y0), (x, y0 + h * v["avg"]), .2, INK, a, .42)
            else: rect(c, x - .16, y0, .32, .05, INK, a * v["avg"])


def over(m, c, v):
    m.mark(c, v, v["mk"]); s = v["s"]; i = int(s); f = ease(0, 1, s - i); p = PATH[i] * (1 - f) + PATH[min(i + 1, 45)] * f
    if s > .01: m.track(c, v, [(q, q) for q in PATH[:i + 1]] + [(p, p)], True, 1., r=.06)
    if v["g"] > .01:
        l = 1 - v["drop"]; b0, b1 = m.spot(1, 1, v), m.spot(1, l, v); stroke(c, [b0[:2], b1[:2]], .035, SOFT, .8 * v["g"]); ball(c, b1[0], b1[1] + .1, .2, a=v["g"])
    x, y, *_ = m.spot(p, p, v); ball(c, x, y + .12, .21, True)


N = (9, 20); VOL = np.exp(_r.normal(-.6, 1.05, N)).clip(.05, 2.6); DIR = _r.uniform(0, 2 * np.pi, N); FLIP = _r.random(N) < .3
def many(m, c, v):
    """One arrow for each weight. eq: every arrow divided by its own usual size. flip: the ones that keep changing direction get short."""
    t = m.time; a = v["a"]
    for i in range(N[0]):
        for j in range(N[1]):
            x, y = -6.35 + .668 * j, 3.2 - .76 * i; th = DIR[i, j]; q = VOL[i, j] * .24 * (1 - v["eq"]) + .30 * v["eq"]; col, w = INK, .07 * (1 - v["eq"]) * min(1.5, .45 + VOL[i, j]) + .07 * v["eq"]
            if FLIP[i, j]: s = np.sin(5 * t + 2.4 * i + 1.3 * j); q *= (1 - .75 * v["flip"]) * (s if v["flip"] > .3 else 1); col = rgb(INK) * (1 - v["flip"]) + rgb(SLATE) * v["flip"]
            d = q * np.array([np.cos(th), np.sin(th)]); arrow(c, (x - d[0], y - d[1]), (x + d[0], y + d[1]), w, col, a, .2)


class Adam_(VoiceScene):
    T, sid = T, "s06_adam"
    def construct(self):
        D = Painted(dials, a=0., split=0., own=0.); self.add(D); one = label("one step size for everybody", 0, -3.1, 36); self.play(D.to("a", 1.), FadeIn(one), run_time=.45); self.on("a1", "sharing"); self.play(D.to("split", 1.), FadeOut(one), run_time=1.3)
        src = source("Kingma & Ba, 2014"); self.on("a1", "adam"); ad = label("Adam", 0, -3.55, 50, INK, "BOLD"); self.play(FadeIn(ad), FadeIn(src), run_time=.4); self.on("a1", "every"); self.play(D.to("own", 1.), run_time=1.2)
        # ---- two running averages
        self.until(self.T["b1"] - .2); S = Painted(strips, start=7., a=0., avg=0., frame=0., norm=0.); n1, n2 = VGroup(label("loud", -5.85, 1.75, 30), label("weight", -5.85, 1.35, 26)), VGroup(label("quiet", -5.85, -1.75, 30), label("weight", -5.85, -2.15, 26)); ill = tag(); self.play(D.to("a", 0.), FadeOut(ad), run_time=.25); self.remove(D); self.add(S); self.play(S.to("a", 1.), FadeIn(n1), FadeIn(n2), FadeIn(ill), run_time=.4)
        self.on("b1", "momentum"); h1 = label("average", 2.35, 3.4, 28); self.play(S.to("avg", 1.), FadeIn(h1), run_time=.5)
        self.on("b2", "large"); h2 = label("usual size", -1.7, 3.4, 28, GOLD); self.play(S.to("frame", 1.), FadeIn(h2), run_time=1.); self.on("b2", "divides"); fr = VGroup(label("average", 4.85, .32, 34), Line(A(3.6, .1), A(6.1, .1), color=INK, stroke_width=5), label("usual size", 4.85, -.42, 34, GOLD)); self.play(FadeIn(fr), run_time=.4)
        # ---- one and one again
        self.on("c1", "blame"); e1 = VGroup(label("1", 3.7, 1.6, 40), label("÷", 4.25, 1.6, 36, SOFT), label("1", 4.8, 1.6, 40, GOLD), label("=", 5.35, 1.6, 36, SOFT), label("1", 5.95, 1.55, 58, INK, "BOLD")); self.play(FadeOut(fr), FadeIn(e1[0]), run_time=.3); self.on("c1", "usually"); self.play(FadeIn(e1[1:3]), run_time=.3); self.on("c1", "result"); self.play(FadeIn(e1[3:]), run_time=.3)
        self.on("c1", "000th"); e2 = VGroup(label("0.001", 3.5, -1.87, 27), label("÷", 4.18, -1.87, 27, SOFT), label("0.001", 4.86, -1.87, 27, GOLD), label("=", 5.55, -1.87, 27, SOFT), label("1", 6.05, -1.95, 58, INK, "BOLD")); self.play(FadeIn(e2[0]), run_time=.3); self.on("c1", "000th", 1); self.play(FadeIn(e2[1:3]), run_time=.3); self.on("c1", "thats", d=-.3); self.play(S.to("norm", 1.), FadeIn(e2[3:]), run_time=1.0)
        # ---- the ravine becomes a bowl
        self.until(self.T["d1"] - .4); R = Ravine(over, mk=1., s=0., g=0., drop=0.); self.dip([S, n1, n2, h1, h2, e1, e2, src], [R]); ss = plate("step size 0.1", -4.6, 3.3, 32, GOLD, GOLD); self.play(FadeIn(ss), run_time=.3)
        self.on("d1", "both"); self.play(R.to("flat", 1.), R.to("len", 2.6), run_time=1.6); cnt = always_redraw(lambda: plate(f"step {int(round(R['s'])):d}", -4.6, 2.25, 32)); self.on("d1", "after", d=-.3); self.play(FadeIn(cnt), run_time=.25); self.play(R.to("s", 10.), run_time=self.left("d1", "bottom", 0, .3), rate_func=linear); self.play(R.to("s", 16.), run_time=self.left("d1", "swings", 0, 0), rate_func=linear); self.play(R.to("s", 42.), run_time=1.1, rate_func=linear)
        self.on("d2", "loud", d=-.2); x, y, *_ = R.spot(1, 0); self.play(R.to("g", 1.), run_time=.3); pl = plate("plain: 1 step", x + 1.75, y + .1, 30); self.on("d2", "plain"); self.play(R.to("drop", 1.), run_time=.4, rate_func=rate_functions.ease_in_quad); self.play(FadeIn(pl), run_time=.3); self.on("d2", "but"); self.play(R.to("g", 0.), FadeOut(pl), R.to("s", 0.), run_time=.4); self.play(R.to("s", 12.), run_time=1.6, rate_func=linear)
        # ---- how loud doesn't matter, how steady does
        self.until(self.T["e1"] - .2); M = Painted(many, a=1., eq=0., flip=0.); self.dip([R, ss, cnt], [M], .5); self.on("e1", "hardly"); self.play(M.to("eq", 1.), run_time=1.4); self.on("e1", "whether"); self.play(M.to("flip", 1.), run_time=.9); self.finish(END)
