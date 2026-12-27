"""8.4, scene 2: the lists of a hundred and twenty-eight numbers turn out to hold a ring. A small dial of twelve hours does a sum, and the shadows of its hand become a wave."""
from kit import *

T = dict(a1=0.4, b1=15.3, c1=21.8, d1=31.4, e1=47.9)
END = 54.8
MUSIC = [(0, .4), (12, .5), (15, .8), (20, .45), (38, .6), (47, .75), (53, .5)]
_g = np.random.default_rng(12); LISTS = np.clip(.42 + .20 * _g.normal(size=(P, 128)), .06, 1); LISTS[:] = LISTS * .86; ROW = 34; BARS = _g.normal(0, .42, 128)
CLOUD = gaussian_filter(_g.normal(size=(3, P, 2)), (0, 0, 0)) * 1.25; RING = np.c_[np.cos(np.pi / 2 - TAU_ * np.arange(P) / P), np.sin(np.pi / 2 - TAU_ * np.arange(P) / P)]
DX, DR = 2.65, 3.6
H12 = [12, *range(1, 12)]


def lists(m, c, v):
    im = np.empty((P, 128, 4), np.uint8); t = .30 * m.time; g = (LISTS * (.62 + 1.5 * np.exp(-(((np.arange(P)[:, None] / P - t + .12) % 1 - .5) / .025) ** 2) + .25 * np.exp(-(((np.arange(P)[:, None] / P - t + .05) % 1 - .5) / .07) ** 2)))[..., None] * np.array([215, 224, 245]); on = v["row"]; far = 1 - .72 * on; im[..., :3] = np.clip(g * far, 0, 255); im[..., 3] = 255; im = np.repeat(np.repeat(im, 5, 0), 8, 1); im[4::5] = im[4::5] * np.array([.25, .25, .25, 1]); im[:, 7::8] = im[:, 7::8] * np.array([.25, .25, .25, 1]); im[..., 3] = 255
    paste(c, im, 0, .0, 13.2, 7.0)
    if on > .01:
        y = 3.5 - 7 * (ROW + .5) / P; y1 = mix(y, 0., on); h = mix(.06, 3.4, on); box(c, 0, y1, 13.2, h, .12, "#0E1017", .97 * on, INK, .035)
        for i in range(128): x = -6.45 + 12.9 * (i + .5) / 128; q = BARS[i] * 1.25 * on * (1 + .12 * np.sin(2 * m.time + i)); rect(c, x - .033, y1 - .12, .066, q, INK, .95 * on)
def cloud(m, c, v):
    """A hundred and thirteen points in many dimensions, seen from a direction that turns until the ring faces us."""
    w, r = v["w"], v["r"]; t = .22 * m.time; noise = CLOUD[0] * np.cos(t) + CLOUD[1] * np.sin(t) + .35 * CLOUD[2] * np.sin(.6 * t); q = noise * np.cos(w * np.pi / 2) * (1 - .0 * w) + RING * r * np.sin(w * np.pi / 2)
    if w > .5: stroke(c, np.r_[RING, RING[:1]] * r, .05, GOLD, .8 * sm(.86, 1., w) * v["a"])
    for i in range(P): glow(c, *q[i], .30, INK, .35 * v["a"]); disc(c, *q[i], .065, INK, v["a"])
def small_dial(m, c, v): dial(c, v["x"], 0, v["r"], placed=v["placed"], gold=(5,) if v["g"] > .5 else ()); sweep(c, v["x"], 0, .60 * v["r"], 10, v["h"], a=v["w"]); hand(c, v["x"], 0, .60 * v["r"], v["h"], a=v["ha"], color=GOLD if v["g"] > .5 else INK, w=.13)
R1, TALL, OUT = 2.05, .80, 3.27
def shadows(m, c, v):
    """The same large dial. The hand stands on 5. d: the direction asked about; the bright piece on that ray is the hand's shadow. grown: how many hours have their score.
    The scores stand on an inner circle, which unrolls into a strip."""
    u = v["u"]; tall = TALL + .98 * sm(.6, 1, u); f = bent(u, R1, 12.8, (DX, 0), (0, 0)); a = 1 - sm(0, .35, u); x = DX
    if a > .01:
        face(c, x, 0, DR, a); L = 1.96; tip_ = at(x, 0, L, 5); d = v["d"]; s = float(np.cos(ang(d) - ang(5))); e = np.array(at(0, 0, 1., d)); o = np.array([x, 0.]); p = o + e * L * s
        if v["ray"] > .01:
            z = v["ray"] * a; stroke(c, [o - e * R1 * .98, o + e * R1 * .98], .03, "#8A93A8", z)
            if abs(s) < .995: dashed(c, tip_, tuple(p), .045, SOFT, .9 * z)
        hand(c, x, 0, L, 5, a=a, w=.11)
        if v["ray"] > .01: stroke(c, [o, p], .26, WARM, .92 * v["ray"] * a)
    vals = [float(score(1, h - 5, 12)) for h in H12]; order = {5: 0, 4: 1, 6: 1.3, 3: 2, 7: 2.2, 2: 2.6, 8: 2.8, 1: 3.2, 9: 3.4, 12: 3.8, 10: 4., 11: 4.4}; vals = [q * sm(0, 1, v["grown"] - order[h]) for q, h in zip(vals, H12)]
    band(c, f, vals, tall, mix(.58, .62, u), 1., (5,), curve=lambda s: np.cos(TAU_ * (12 * s - 5.5) / 12), line=v["line"]); k = sm(.40, .75, u)
    for i, h in enumerate(H12): X, Y = f(i / 12 + 1 / 24, OUT - R1 if k < .5 else -tall - .42); stamp(c, S["g" if h == 5 else "n"][h], X, Y, abs(1 - 2 * k), 1.10 * (1.2 if h == 5 else 1.))


class Ring(VoiceScene):
    T, sid = T, "s02_ring"
    def construct(self):
        numerals(); so = source("Nanda et al. 2023"); tg = tag("illustration"); L = Painted(lists, row=0.); self.go(FadeIn(L), FadeIn(so), FadeIn(tg), t=.4); h1 = plate("113 hours, a list for each", 0, 2.6, 60); self.on("a1", "took", d=-.2); self.go(FadeIn(h1)); self.on("a1", "each", d=-.3); h2 = plate("128 numbers", 0, 2.6, 76); self.play(L.to("row", 1.), FadeOut(h1), run_time=.6); self.on("a1", "128", d=-.2); self.go(FadeIn(h2), t=.3)
        self.on("a1", "if", d=-.35); C = Painted(cloud, w=0., r=3.35, a=1.); self.swap([L, h2, tg], [C, tg := tag("computed, not trained")], t=.5); self.until(self.t("b1", "right", d=0.)); self.play(C.to("w", 1.), run_time=self.left("b1", "ring", d=.35), rate_func=smooth); w = big("a ring", 0, 0, 120, GOLD); self.go(FadeIn(w, scale=.8), t=.35)
        self.on("b1", "made", d=-.1); D = Painted(small_dial, x=0., r=DR, placed=0., h=0., w=0., g=0., ha=0.); self.play(FadeOut(w), run_time=.2); self.play(FadeOut(C), FadeIn(D), FadeOut(so), FadeOut(tg), run_time=.5); self.play(D.to("placed", 12., rate_func=linear), run_time=1.1)
        # ---- ten plus seven
        self.until(self.T["c1"]); self.play(D.to("x", DX), run_time=.7); X = -4.1; a, b, r = big("10", X, 2.45, 150), big("+ 7", X, .45, 150), big("= 5", X, -1.85, 190, GOLD); self.on("c1", "10", 0, d=-.2); self.go(FadeIn(a), t=.3); self.on("c1", "7", 0, d=-.2); self.go(FadeIn(b), t=.3); self.on("c1", "put", d=-.1); self.play(D.to("ha", 1.), run_time=.2); self.play(D.to("h", 10.), run_time=self.left("c1", "10", 1, d=.05)); self.on("c1", "turn", d=0.); D.set(w=1.); self.play(D.to("h", 17.), run_time=self.left("c1", "5", d=.05)); self.play(D.to("g", 1.), FadeIn(r, scale=1.3), run_time=.35)
        # ---- the shadows
        self.until(self.T["d1"] + .6); self.play(*[FadeOut(z) for z in (a, b, r)], D.to("w", 0.), run_time=.4); Q = Painted(shadows, u=0., d=2., ray=0., grown=0., line=0.); self.play(FadeOut(D), run_time=.2); self.play(FadeIn(Q), run_time=.25); self.on("d1", "give", d=-.1); s0 = VGroup(big("a score", X, 2.7, 96, SOFT), big("for each hour", X, 1.65, 56, SOFT)); self.go(FadeIn(s0)); self.on("d1", "shadow", 0, d=-.5); self.play(Q.to("ray", 1.), run_time=.3); s1 = VGroup(big("the hand’s", X, 2.8, 74, WARM), big("shadow", X, 1.8, 74, WARM)); self.play(FadeOut(s0), run_time=.2); self.play(FadeIn(s1), Q.to("d", 3.2), run_time=.8); self.play(Q.to("d", 5.), run_time=self.left("d1", "5", d=.1))
        n5 = VGroup(big("5", X - 1.5, 0, 100, GOLD), big("1", X + 1.25, 0, 100, GOLD)); self.play(Q.to("grown", 1.), run_time=.6); self.on("d1", "1", d=-.1); self.go(FadeIn(n5), t=.25); self.on("d1", "4", d=-.35); self.play(Q.to("d", 4.), Q.to("grown", 2.), run_time=.45); self.play(Q.to("d", 6.), Q.to("grown", 2.4), run_time=.45); n4 = VGroup(big("4, 6", X - 1.5, -1.45, 74), big("0.87", X + 1.25, -1.45, 74)); self.go(FadeIn(n4), t=.25); self.on("d1", "hours", d=-.1); self.play(Q.to("d", 10.5), Q.to("grown", 5.5), run_time=1.1); z = big("far side: below 0", X, -2.9, 50, SOFT); self.on("d1", "below", d=-.2); self.go(FadeIn(z), t=.3)
        # ---- the wave
        self.until(self.T["e1"]); self.play(*[FadeOut(q) for q in (n5, n4, z, s1)], Q.to("ray", 0.), run_time=.3); self.play(Q.to("u", 1.), run_time=1.5); self.play(Q.to("line", 1.), run_time=self.left("e1", "wave", d=.3)); w = big("the answer", 0.45, 3.1, 60, GOLD); w.set_x(-6.4 + 12.8 * (5 + .5) / 12); self.on("e1", "crest", d=-.1); self.go(FadeIn(w), t=.35); self.finish(END)
