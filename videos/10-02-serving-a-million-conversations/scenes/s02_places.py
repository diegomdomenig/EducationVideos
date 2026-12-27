"""10.2, scene 2: what a trip costs, and forty-eight places of which twenty-two write."""
from kit import *

T = dict(a1=0.5, b1=13.4, c1=26.4)
END = 36.0
MUSIC = [(0, .4), (6, .6), (13, .4), (22, .5), (27, .6), (35, .35)]


def trip(m, c, v):
    """Left the memory with the weights, in the middle the door, on the right the passengers. flow: how many trips' worth of weights have come through. n: 1 or 100 windows."""
    t, f = m.time, v["flow"]; k = f % 1; n = v["n"]
    box(c, -4.75, 0, 4.2, 7.0, "#171B26", 1., .2, EDGE, .05)
    for i in range(16):
        X, Y = -6.15 + (i % 4) * .94, 2.55 - (i // 4) * 1.70; on = .55 + .45 * (clip(k * 1.5 * 16 - i) < 1); box(c, X, Y, .80, 1.46, mix(rgb("#4A5164"), rgb("#C9CFDD"), on), 1., .1)
        for q in range(5): line(c, [(X - .28, Y - .50 + q * .25), (X + .28, Y - .50 + q * .25)], .05, "#12141C", .35)
    for s in (-1, 1): box(c, -1.72, s * 2.35, .42, 3.9, "#6B7488", 1., .06, "#A7AFC2", .04)
    g = np.random.default_rng(3)
    for i in range(150):
        u, w, z, r = g.random(4); p = (u + f * 2.2) % 1; x = -2.75 + 5.0 * p if p < .45 else -.5 + 3.4 * (p - .45); sq = 1 - .93 * np.exp(-((x + 1.72) / .85) ** 2); y = (w - .5) * 6.2 * sq; box(c, x, y, .13 + .07 * z, .13 + .07 * z, "#DDE1EA", .95 * clip((p) * 9) * clip((1 - p) * 6) * v["go"], .03)
    fl = np.exp(-4 * k) * (f > .9) * v["go"]; glow(c, 3.6, 0, 5.2, "#F5F5F5", .32 * fl); m1 = max(n, .001)
    for i in range(100):
        a = 1. if i == 45 else clip(v["n"] * 1.6 - .6 * U[i, 0]); 
        if a <= 0: continue
        q = 1 - ease(0, 1, v["n"]); X = mix(.95 + (i % 10) * .62, 3.6, q if i == 45 else 0); Y = mix(2.85 - (i // 10) * .635, 0, q if i == 45 else 0); s = 1 + 6.0 * q if i == 45 else a
        kk = hue(i % 20) if i != 45 else hue(2); box(c, float(X), float(Y), .56 * s, .56 * s, mix(rgb("#262B3A"), rgb("#6A604A"), fl), a, .07 * s); bubble(c, float(X), float(Y) + .03 * s, .40 * s, .27 * s, kk * (.66 + .34 * fl), a, t + i, 1.)
        if f > .9 and v["go"] > 0: g2 = clip(k / .5); box(c, float(X), float(Y) + (.2 + .42 * g2) * s, .24 * s, .075 * s, kk, a * (1 - g2) * v["go"], .02 * s)


def places(m, c, v):
    """Four seats, twelve trips."""
    X0, Y1, w, h = -5.05, 3.0, .985, 1.42
    for r in range(4):
        person(c, -6.15, Y1 - (r + .92) * h, .72, hue(r) * (.6 + .4 * (REPLY[r] > v["upto"] - 1)), 1., m.time + r, .4)
        for k in range(12): box(c, X0 + (k + .5) * w, Y1 - (r + .5) * h, w * .92, h * .86, "#1B202C", 1., .1)
    strip(c, "bus", X0, Y1, w, h, v["upto"], holes=v["holes"], pulse=v["pulse"], t=m.time, rows=4)


HOLES = sorted((k0 + REPLY[ch], k0 + n, r) for ch, r, k0, n in SEATS["bus"] if n > REPLY[ch]); EMPTY = sum(b - a for a, b, _ in HOLES)
def queue(m, c, v):
    """All twenty, five busloads, as one long strip. Below it, one tick for every trip."""
    w, h = 13.2 / 53, 1.26; strip(c, "bus", -6.6, 2.55, w, h, v["upto"], holes=1. if v["drop"] <= 0 else 0., t=m.time, pulse=.5)
    if v["drop"] > 0:
        for i, (k0, k1, r) in enumerate(HOLES):
            g = clip((v["drop"] * (len(HOLES) + 3) - i) / 3); hatch(c, -6.6 + (k0 + k1) / 2 * w, 2.55 - (r + .5) * h + .25 * np.sin(PI * min(1, g * 3)) * (g < .33) - 6 * max(0, g - .2) ** 2, (k1 - k0) * w * .97, h * .86, 1 - ease(.5, 1, g), gap=.13, lw=.03)
    for k in range(54): d = abs(k - v["tick"]); line(c, [(-6.6 + k * w, -2.72), (-6.6 + k * w, -2.92 - .30 * np.exp(-d * d / 3))], .035, mix(rgb(DIM), rgb(INK), float(np.exp(-d * d / 3))), 1.)


class Places(S):
    T, sid = T, "s02_places"
    def construct(self):
        P = Painted(trip, flow=0., n=0., go=1.); self.add(P); self.play(P.to("a", 1.), P.to("flow", .15, rate_func=linear), run_time=.25); w = label("the weights", -4.75, -3.86, 24, SOFT); d = label("the door", -1.72, -.14, 24, INK); d.rotate(PI / 2)
        self.play(P.to("flow", 1.85, rate_func=linear), run_time=self.left("a1", "but", d=-.1)); self.play(P.to("n", 1.), P.to("flow", 2.0, rate_func=linear), run_time=.8); self.play(P.to("flow", 5., rate_func=linear), run_time=self.left("b1", d=-.35))
        G = Painted(places, upto=0., holes=0., pulse=0.); self.swap([P], [G], t=.5); il = tag(y=3.65); self.play(FadeIn(il), run_time=.2); self.on("b1", "want", d=-.2)
        self.play(G.to("upto", 12., rate_func=linear), run_time=self.left("b1", "48", d=-.3)); n = big("48 places", -4.2, -3.5, 66); self.play(FadeIn(n), run_time=.3); self.on("b1", "22", d=-.1); n2 = big("22 write a word", 2.7, -3.5, 66); self.play(FadeOut(il), FadeIn(n2), run_time=.3); self.on("b1", "because", d=-.1); self.play(G.to("holes", 1.), run_time=.6); self.play(G.to("pulse", 1.), run_time=.4)
        self.until(T["c1"] - .4); Q = Painted(queue, drop=0., upto=12., tick=-9.); self.swap([G, n, n2], [Q], t=.5); il = tag(); self.add(il); self.play(Q.to("upto", 53., rate_func=smooth), run_time=self.left("c1", "53", d=.1)); n = big("53 trips", 4.4, 2.88, 84); self.play(FadeIn(n, scale=1.1), run_time=.3); self.on("c1", "im", d=-.1); e = left(f"{EMPTY} empty places", -6.6, 2.92, 60, WRONG); self.play(FadeIn(e), run_time=.25); self.play(Q.to("tick", 60., rate_func=linear), Q.to("drop", 1., rate_func=linear), run_time=self.left("c1", d=8.6)); self.close(END)
