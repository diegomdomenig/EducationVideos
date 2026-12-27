"""4.3, scene 5: how a smooth line and a cliff come from the same model. A third fewer bricks of surprise at every step."""
from kit import *

T = dict(a1=0.3, b1=6.7, c1=19.1, c2=29.9, d1=34.4, e1=44.6)
END = 52.7
MUSIC = [(0, .4), (6, .4), (14, .7), (18, .3), (22, .5), (30, .15), (34, .3), (38, .9), (43, .7), (47, .5), (52, .9)]

LEFT_ = lambda s: 50 * (2 / 3) ** s; CHANCE = lambda s: 2. ** -LEFT_(s)
GX_ = lambda s: -.75 + .68 * s; SY = lambda s: 2.75 - .185 * s; FLOOR = -2.75; CY = lambda q: FLOOR + q * 4.1


def pair(m, c, v):
    """A smooth falling line beside a cliff, the same eleven models in both."""
    u, g = v["u"], v["g"]
    for x0, col, f in ((-6.0, GOLD, lambda s: 2.1 - .36 * s), (.9, INK, lambda s: -1.7 + 6.6 * CHANCE(s))):
        for k in range(11): stroke(c, [(x0 + .5 * k, -1.95), (x0 + .5 * k, 2.4)], .014, FAINT)
        stroke(c, [(x0 - .15, -1.95), (x0 + 5.2, -1.95)], .02, DIM)
        z = np.linspace(0, 10 * u, 160); p = [(x0 + .5 * s, f(s)) for s in z]; curve_under(c, p, -1.95, col, .16); stroke(c, p, .06, col); glow(c, *p[-1], .5, col, .6 * (u < .995))
        for k in range(11):
            if k <= 10 * u + .01: gem(c, x0 + .5 * k, f(k), .1, 1, col)
        if g > .01: q = 10 * (.5 + .5 * np.sin(1.7 * m.time)); glow(c, x0 + .5 * q, f(q), .55, "#FFFFFF", .8 * g)


def bricks(c, x, y, n, w=.44, h=.36, across=10, drop=None, a=1.):
    """n bricks from the bottom up, the last one cut to size."""
    for k in range(int(np.ceil(n - 1e-6))):
        part = min(1., n - k); up = 0 if drop is None else 3.5 * max(0., 1 - (drop - k) / 3) ** 2; brick(c, x + k % across * w + .02, y + k // across * h + .02 + up, (w - .04) * part, h - .04, a * (1 if drop is None else np.clip((drop - k) * 1.2, 0, 1)))


def wall(m, c, v):
    """Fifty tokens, a brick for each, and the chance, which every brick halves."""
    for k in range(50):
        x = -6.13 + .25 * k; on = k < v["tok"]; c.rectangle(x - .1, 2.72, .2, .32); ink(c, GOLD if k < v["n"] else SOFT, (.9 if k < v["n"] else .55) * on); c.set_line_width(.022); c.stroke()
    for k in range(50):
        c.rectangle(-5.58 + k % 10 * .56, -2.28 + k // 10 * .72, .52, .68); ink(c, GOLD, .3 * (k < v["tok"])); c.set_line_width(.02); c.stroke()
    bricks(c, -5.6, -2.3, min(50, np.ceil(v["n"])), .56, .72, drop=v["n"] if v["n"] < 53 else None); a = v["bar"]
    if a > .004:
        stroke(c, [(1.7, -2.3), (4.7, -2.3)], .025, DIM, a); hh = 4.0 * 2. ** -v["half"]; rect(c, 2.3, -2.3, 1.8, 4.0, INK, .07 * a); rect(c, 2.3, -2.3, 1.8, hh, INK, .92 * a); glow(c, 3.2, -2.3 + hh, .9, "#FFFFFF", .35 * a)


mix = lambda a, b, t: a + (b - a) * t
XX = lambda k, z=1.: mix(GX_(k), -.35 + 1.09 * (k - 4), z); YY = lambda k, z=1.: mix(SY(k), 3.2 - .12 * (k - 4), z); TALL = lambda z=1.: mix(4.1, 8.3, z)


def ride(m, c, v):
    """Down the line: bricks on the left, the line above, the chance of the whole answer below. z zooms in on the last bricks and steps."""
    s, z = v["s"], v["zoom"]; n = LEFT_(s); w = .92 if n >= 5 else 4.6 / max(n, 1.6); h = min(1.9, .35 + .6 * w); bw, bh = .44, .62
    for k in range(int(np.ceil(n - 1e-6))):
        part = min(1., n - k); x = mix(k % 10 * bw, k % 5 * w, z); y = mix(k // 10 * bh, k // 5 * h, z); ww, hh = mix(bw, w, z), mix(bh, h, z); brick(c, -6.55 + x + .02, -1.9 + y + .02, (ww - .05) * part, hh - .05)
    show = lambda x: float(np.clip((x + 1.35) / .45, 0, 1))
    for k in range(11): stroke(c, [(XX(k, z), FLOOR), (XX(k, z), 3.1)], .016, "#394052", show(XX(k, z)))
    stroke(c, [(max(XX(0, z), -.75) - .3, FLOOR), (XX(10, z) + .4, FLOOR)], .025, DIM); q = np.linspace(0, max(s, .01), 90); p = [(XX(t, z), YY(t, z)) for t in q if XX(t, z) > -.95]; stroke(c, p, .06, GOLD)
    half = mix(.2, .47, z)
    for k in range(11):
        x = XX(k, z); a = show(x); q = float(np.clip((s - k) * 3 + 1, 0, 1)) * a; gem(c, x, YY(k, z), mix(.1, .14, z), q)
        if q > .004: hh = max(.035, TALL(z) * CHANCE(min(s, k))) * q; g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + hh); g.add_color_stop_rgba(0, *rgb("#8C93A5"), .9 * a); g.add_color_stop_rgba(1, *rgb(INK), .95 * a); c.set_source(g); c.rectangle(x - half, FLOOR, 2 * half, hh); c.fill()
    glow(c, XX(s, z), YY(s, z), .55, GOLD, .7); e = v["e"]
    if e > .001: t = 4 + 6 * e; glow(c, XX(t, z), FLOOR + TALL(z) * CHANCE(t) + .06, .9, "#FFFFFF", .9); glow(c, XX(t, z), YY(t, z), .7, "#FFFFFF", .9)


class Bricks(VoiceScene):
    T, sid = T, "s05_bricks"
    def construct(self):
        # ---- a smooth line and a cliff
        P = Painted(pair, u=.02, g=0.); a, b = label("average surprise", -3.5, 2.8, 42, GOLD), label("whole answers right", 3.4, 2.8, 42, INK); ill = tag(); ax = VGroup(*[label("bigger models", x, -2.55, 34, SOFT) for x in (-3.5, 3.4)])
        self.until(.05); self.play(FadeIn(P), FadeIn(a), FadeIn(b), FadeIn(ax), FadeIn(ill), run_time=.4); self.play(P.to("u", 1.), run_time=2.0)
        self.on("a1", "smooth", 1); self.play(Indicate(a, 1.25, GOLD), run_time=.7); self.on("a1", "cliff"); self.play(Indicate(b, 1.25, INK), P.to("g", 1.), run_time=.7)

        # ---- fifty tokens, fifty bricks
        W = Painted(wall, tok=0., n=0., bar=0., half=0.); la = label("one right answer, 50 tokens", 0, 3.3, 38, INK); self.on("b1", d=-.3); self.swap(W, la, keep=(ill,), t=.5)
        self.play(W.to("tok", 50.), run_time=1.1, rate_func=linear); self.on("b1", "costs", d=-.4); lb = label("a brick for each", -2.9, -2.95, 36, GOLD); self.play(W.to("n", 53.), FadeIn(lb), run_time=2.6, rate_func=linear)
        ch = label("chance of the whole answer", 3.4, -2.95, 36, INK); one = label("1 in 1", 3.2, 1.95, 50, INK); self.on("b1", "cuts", d=-.35); self.play(W.to("bar", 1.), FadeIn(ch), FadeIn(one), run_time=.45)
        two = label("1 in 2", 3.2, 1.95, 50, INK); self.on("b1", "half", d=-.2); self.play(W.to("half", 1.), FadeOut(one, run_time=.25), Succession(Wait(.25), FadeIn(two, run_time=.25)), run_time=.55)
        self.on("b1", "after", d=.05); self.play(W.to("half", 50.), FadeOut(two, run_time=.4), run_time=1.3, rate_func=lambda t: t ** 2.4); quad = VGroup(label("1 in", 3.45, 2.0, 38, INK, "BOLD"), label("1,000,000,000,000,000", 3.45, 1.4, 38, INK, "BOLD")); self.on("b1", "one", 2, d=-.1); self.play(FadeIn(quad, scale=1.25), run_time=.5)

        # ---- down the line, a third fewer bricks at every step
        R = Painted(ride, s=0., zoom=0., e=0.); names = [f"{LEFT_(k):.0f}" if k < 5 else f"{LEFT_(k):.1f}" for k in range(11)]
        def count(k): return label(f"{names[k]} bricks", -4.25, 2.3, 62, GOLD, "BOLD")
        cur = count(0); t1, t2 = label("average surprise", 4.85, 3.3, 36, GOLD), label("chance of the whole answer", 2.7, -3.4, 36, INK); self.on("c1", d=-.3); self.swap(R, cur, t1, t2, keep=(ill,), t=.5)
        third = label("each line: a third fewer", -4.25, -2.65, 36, SOFT); self.on("c1", "takes"); self.play(FadeIn(third), run_time=.4)
        def step(k, rt=.55, *more):
            nonlocal cur
            new = count(k); self.play(R.to("s", float(k)), FadeOut(cur, run_time=rt * .4), Succession(Wait(rt * .4), FadeIn(new, run_time=rt * .5)), *more, run_time=rt); cur = new
        for w, k in (("33", 1), ("22", 2), ("15", 3), ("10", 4)): self.on("c1", w, d=-.35); step(k)
        val = lambda k, s: label(s, XX(k), FLOOR + TALL() * CHANCE(k) + .12, 36, INK, "BOLD")
        thou = label("1 in 1,000", GX_(4), FLOOR + .45, 42, INK, "BOLD"); self.on("c1", "1", d=-.15); self.play(FadeIn(thou, scale=1.3), run_time=.4)
        ask = label("?", XX(7.6), -1.5, 170, GOLD, "BOLD"); self.on("c2", d=-.15); self.play(R.to("zoom", 1.), thou.animate.move_to([XX(4) + .55, FLOOR + .6, 0]), run_time=1.2); self.play(FadeIn(ask, scale=1.5), run_time=.5); self.play(ask.animate(rate_func=there_and_back).scale(1.12), run_time=1.5)
        self.on("d1", d=-.3); self.play(FadeOut(ask), run_time=.25); step(5, .4); step(6, .55); self.on("d1", "5", d=-.2); self.play(FadeOut(thou, run_time=.2), FadeIn(val(6, "5%"), scale=1.4), run_time=.4)
        for w, k, s in (("13", 7, "13%"), ("26", 8, "26%"), ("41", 9, "41%")): self.on("d1", w, d=-.4); step(k, .5, Succession(Wait(.25), FadeIn(val(k, s), run_time=.25)))
        self.on("d1", "less", d=-.35); step(10, .8); self.on("d1", "half", d=-.2); self.play(FadeIn(val(10, "55%"), scale=1.5), run_time=.45)

        # ---- both at once
        self.on("e1", d=-.1); self.play(R.to("e", 1.), run_time=self.left("e1", "off", d=.3), rate_func=lambda t: t ** .8)
        self.finish(END)
