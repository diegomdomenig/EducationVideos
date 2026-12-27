"""3.4, scene 7: a ball near the bottom of the ravine jumps from wall to wall. Halve the step, and it sinks."""
from kit import *

T = dict(a1=0.5, a2=13.0, a3=20.4, b1=26.0, c1=33.9, c2=39.2, c3=46.4)
END = 51.6
MUSIC = [(0, .45), (12, .5), (24, .4), (30, .3), (31, .08), (33.3, .8), (39, .5), (46, .4)]
BEAT, WX = .46, 1.65; NOISE = .62            # one jump every BEAT seconds; WX: how many units wide a loss of 1/2 is
_r7 = np.random.default_rng(31); _e = _r7.normal(0, 1, 400)
def step(x, s, i): return x - s * (x + NOISE * _e[i % 400])
def level(s): return .5 * NOISE ** 2 * s / (2 - s)                   # the average height, as in experiments/settle.py
HI, LO = 1.6, .8
CH = Box(2.95, 6.45, 1.25, 3.05, 0, 1, 0, 1.0)


def bed(x, y, v, t):
    q = np.abs(x) / WX; h = np.where(q < 2.0, .5 * q * q, 2.0 + 1.6 * (1 - np.exp(-(q - 2.0) * .9))); k = int(t / BEAT); f = ease(0, .5, t / BEAT - k); lean = _e[k % 400] * f + _e[(k - 1) % 400] * (1 - f)
    return 1.55 * h + .085 * lean * x * np.exp(-(q / 1.6) ** 2) * v["shake"] + .30 * noise(x * .7, y * .5) * np.clip(q - 1.4, 0, 1.2) + .02 * (y + 3)


class Bed(Land):
    def __init__(self, over, **v): super().__init__(bed, over, near=2.6, far=34., slices=300, step=.26, fog=24., line=.30, **(dict(camx=0., camy=-6.6, camh=4.7, lens=7.6, hor=2.35, lo=-.1, hi=3.9, shake=1., s=HI, dash=0., dl=0., ch=0., cp=0., pg=0., cutp=9., al=1.) | v))


def over(m, c, v):
    t = m.time
    if not hasattr(m, "x"): m.x, m.xo, m.k, m.hist, m.lv = 1.1, -1.0, int(t / BEAT), [], level(HI)
    while m.k < int(t / BEAT): m.k += 1; m.xo = m.x; m.x = float(np.clip(step(m.x, v["s"], m.k), -1.75, 1.75))
    f = ease(0, .8, t / BEAT - m.k); u = m.xo + (m.x - m.xo) * f; x = u * WX; hop = (.10 + .30 * abs(m.x - m.xo)) * 4 * f * (1 - f); y0 = 1.8
    m.lv += (level(v["s"]) - m.lv) * min(1, .035)
    gx = np.linspace(-4.1, 4.6, 90); prof = np.array([m.at(float(g), y0, .02, v)[:2] for g in gx]); neon(c, prof, .055, INK, .9)
    if v["dash"] > .01:
        h = 1.55 * m.lv; w = (2 * m.lv) ** .5 * WX; a, b = m.at(-w - 1.4, y0, 0, v, h)[:2], m.at(w + 1.4, y0, 0, v, h)[:2]; n = 26
        for i in range(n): p = np.array(a) + (np.array(b) - a) * i / n; q = np.array(a) + (np.array(b) - a) * (i + .55) / n; stroke(c, [p, q], .055, INK, v["dash"])
    for q in [np.array([m.xo * WX])]: s = m.at(float(q[0]), y0, .0, v); disc(c, s[0], s[1], .055, INK, .7)
    s = m.at(x, y0, .16, v); ball(c, s[0], s[1] + hop + .06, .25, True)
    if v["pg"] > .01:
        fr = t / BEAT - int(t / BEAT)
        for j in range(3): page(c, -6.1 + .85 * j, 2.75 + .35 * (1 - ease(.04 * j, .3 + .04 * j, fr)), 1.05, m.k * 3 + j, v["pg"] * ease(.04 * j, .22 + .04 * j, fr))
    if v["dl"] > .01: dial(c, -5.2, -2.35, .72, .78 if v["s"] > 1.5 else .39, v["dl"])
    if v["ch"] > .01:
        a = v["ch"]; b = CH; rect(c, b.b[0] - .25, b.b[2] - .25, b.b[1] - b.b[0] + .5, b.b[3] - b.b[2] + .5, PANEL, .97 * a); stroke(c, [(b.b[0], b.b[3]), (b.b[0], b.b[2]), (b.b[1], b.b[2])], .035, EDGE, a); p = v["cp"]
        if p > .005: z = np.linspace(0, p, 200); g = np.random.default_rng(3).normal(0, 1, 400)[:200]; q = .60 + .34 * np.exp(-z * 14) - .34 * np.where(z > v["cutp"], 1 - np.exp(-(z - v["cutp"]) * 16), 0) + .018 * np.interp(z * 400, np.arange(400), np.random.default_rng(4).normal(0, 1, 400)); e = b.pts(z, q); neon(c, e, .05, GOLD, a); glow(c, *e[-1], .35, GOLD, .8 * a); disc(c, *e[-1], .09, INK, a)


class Settle(VoiceScene):
    T, sid = T, "s07_settle"
    def construct(self):
        P = Bed(over); P.set(camh=9., hor=5.6); self.add(P); il = tag(); self.play(FadeIn(il), P.to("camh", 4.7), P.to("hor", 2.35), run_time=2.6); self.on("a1", "handful", d=-.3); hp = label("each handful", -5.25, 1.72, 26, INK, "BOLD"); self.play(P.to("pg", 1.), FadeIn(hp), run_time=.5); self.on("a1", "average", d=-.2); self.play(P.to("dash", 1.), run_time=.5); av = plate("average height", 4.9, -.82, 30); self.play(FadeIn(av), run_time=.35)
        self.on("a2", "noise", d=-.1); w = plate("noise", -2.0, 2.9, 40, GOLD, GOLD); self.play(FadeIn(w), run_time=.3); self.on("a2", "settling", d=-.6); self.play(P.to("shake", 2.2, rate_func=there_and_back), run_time=1.6)
        self.until(self.T["a3"] - .1); cl = label("your screen", 4.6, 3.45, 28, SOFT, "BOLD"); self.play(FadeOut(w), P.to("ch", 1.), FadeIn(cl), run_time=.4); self.play(P.to("cp", .5), run_time=self.left("a3", "flat", d=.6), rate_func=linear)
        # ---- half the step
        self.until(self.T["b1"] - .1); st = label("step size", -5.2, -1.18, 26, GOLD, "BOLD"); self.play(P.to("dl", 1.), FadeIn(st), P.to("cp", .54), run_time=.4); self.on("b1", "half", d=0.); hf = plate("half the step", -2.95, -3.2, 34, GOLD, GOLD); P.set(cutp=9.); self.play(FadeIn(hf), run_time=.3)
        q = plate("where does it go?", -.8, 2.9, 38); self.on("b1", "where", d=-.1); self.play(FadeIn(q), run_time=.3)
        self.until(self.T["c1"] - 1.2); self.play(FadeOut(q), run_time=.25); P.set(s=LO, cutp=P["cp"]); self.play(P.to("cp", .70), run_time=1.5, rate_func=linear); self.play(P.to("cp", .84), av.animate.shift(DOWN * .88), run_time=2.0, rate_func=linear)
        self.on("c2", "faster", d=-.5); self.play(P.to("pg", 0.), FadeOut(hp), run_time=.25); no = plate("learning faster?", -2.2, 3.1, 36); cr = Line(no.get_left() + LEFT * .15, no.get_right() + RIGHT * .15, color=WRONG, stroke_width=8).set_z_index(22); self.play(FadeIn(no), run_time=.25); self.play(Create(cr), run_time=.35); self.on("c2", "stopped", d=-.2); ys = plate("no more jumping from wall to wall", -2.2, 2.2, 32, GOLD, GOLD); self.play(FadeIn(ys), P.to("cp", .97), run_time=.6); self.on("c3", "meta2", d=-.4); pb = plate("at Meta: probable, not tested", -2.2, 1.4, 28); self.play(FadeIn(pb), run_time=.3); self.finish(END)
