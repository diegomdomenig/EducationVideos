"""5.5, scene 3: a single throw jumps, but the average glides. Only the chances have to have a slope."""
from kit import *

T = dict(a1=0.5, b1=18.7, c1=30.0, d1=45.4)
END = 50.4
MUSIC = [(0, .5), (6, .3), (17, .5), (20, .35), (27, .6), (31, .3), (45, .7), (49, .4)]
X0, WID, YL, HL = -6.3, 9.6, -2.35, 1.0; CX = [X0 + WID * x for x in (.1, .45, .85)]; DROPS = [1, 0, 2, 1, 1, 2, 0, 1, 2, 1]; _n = [DROPS[:k].count(j) for k, j in enumerate(DROPS)]
def chances(d): e = P0 * np.exp([d, 0, 0]); return e / e.sum()


def pile(m, c, v):
    a = v["a"]; b = np.r_[0, np.cumsum(chances(v["d"]))]
    for j in range(3): rect(c, X0 + WID * b[j] + .025, YL - HL / 2, WID * (b[j + 1] - b[j]) - .05, HL, "#FFDF6B" if j == 0 else "#E8EBF3", .95 * a)
    for k, j in enumerate(DROPS):
        q = v["n"] - k
        if q > 0: per = 3; i = _n[k]; w = .52; x = CX[j] + (i % per - (1 if j == 1 else .5 if j == 0 else 1)) * w; y = YL + HL / 2 + .28 + (i // per) * w; light(c, x, 4.3 - (4.3 - y) * min(q, 1) ** 2, .21, GOLD, a)
    f = v["tank"]
    if f > .01:
        x, y0, w, H = 5.1, -2.3, 1.7, 4.6; lv = H * v["lv"]; rect(c, x - w / 2, y0, w, lv, "#FFDF6B", .9 * f * a); glow(c, x, y0 + lv, 1.5, GOLD, .35 * f * a); pts = [(x - w / 2 + w * s, y0 + lv + .05 * np.sin(8 * s + 4 * m.time)) for s in np.linspace(0, 1, 20)]; stroke(c, pts, .07, "#FFF6CC", f * a); stroke(c, [(x - w / 2, y0 + H), (x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + H)], .06, SOFT, f * a); [stroke(c, [(x + w / 2, y0 + H * s), (x + w / 2 + .16, y0 + H * s)], .04, SOFT, f * a) for s in (0, .5, 1)]


GX, GY0, GY1 = (-5.4, 6.0), -2.6, 2.2; gx = lambda d: GX[0] + (d + 3) / 6 * (GX[1] - GX[0]); gy = lambda s: GY0 + s * (GY1 - GY0); D = np.linspace(-3, 3, 160); AVG = np.array([chances(d) @ SCORE for d in D]); US = np.random.default_rng(3).uniform(0, 1, 26)
STEP = []
for u in US: e = np.array([SCORE[int(np.searchsorted(np.cumsum(chances(d)), u))] for d in np.linspace(-3, 3, 400)]); STEP.append(e)
def slope(m, c, v):
    """Many single throws, each a staircase, and their average over all throws, which is smooth. Computed."""
    a = v["a"]; stroke(c, [(GX[0], GY1 + .4), (GX[0], GY0), (GX[1] + .3, GY0)], .035, SOFT, a); xs = np.linspace(-3, 3, 400)
    for k, e in enumerate(STEP):
        o = float(np.clip(v["st"] * 26 - k, 0, 1)); j = (k % 9 - 4) * .025
        if o > 0: i = np.r_[0, np.flatnonzero(np.diff(e)) + 1]; pts = [(gx(-3), gy(e[0]) + j)]; [pts.extend([(gx(xs[q]), gy(e[q - 1]) + j), (gx(xs[q]), gy(e[q]) + j)]) for q in i[1:]]; pts.append((gx(3), gy(e[-1]) + j)); stroke(c, pts, .03, SOFT, .38 * o * a)
    n = int(160 * v["f"])
    if n > 1: pts = [(gx(d), gy(s)) for d, s in zip(D[:n], AVG[:n])]; stroke(c, pts, .26, GOLD, .18 * a); stroke(c, pts, .10, GOLD, a)
    if v["dot"] > .01:
        d = v["at"]; p = chances(d); s = p @ SCORE; x, y = gx(d), gy(s); g = p[0] * (1 - s) * (GY1 - GY0) / ((GX[1] - GX[0]) / 6); w = 1.9
        if v["tan"] > .01: stroke(c, [(x - w, y - g * w), (x + w, y + g * w)], .06, INK, v["tan"] * a)
        light(c, x, y, .21, INK, v["dot"] * a)


COL = (-3.9, .1, 4.1)
def parts(m, c, v):
    a = v["a"]; p = chances(v["d"])
    for j, x in enumerate(COL):
        h = 6.0 * p[j]; glow(c, x - .75, -1.6 + h, .9, INK, .15 * a); rect(c, x - 1.3, -1.6, 1.1, h, INK, .95 * a); stroke(c, [(x - 1.5, -1.6), (x - 0, -1.6)], .035, EDGE, a)
    if v["dl"] > .01:
        dl = v["dl"] * a; [dial(c, x - .75, -3.05, .5, .30 * np.log(P0[j] / .3333) + (.25 * v["d"] if j == 0 else 0), dl, .30 * np.log(P0[j] / .3333)) for j, x in enumerate(COL)]
        if v["th"] > .01: [thread(c, [(x - .75, -1.62 - .85 * u) for u in np.linspace(0, v["th"], 10)], dl, .10) for x in COL]


class Glides(VoiceScene):
    T, sid = T, "s03_glides"
    def construct(self):
        B = Painted(pile, a=1., d=0., n=0., tank=1., lv=0.); nm = VGroup(*[label(s, x, YL - .20, 50, PENCIL, "BOLD") for s, x in zip("+−×", CX)]).set_z_index(2); hd = label("ten throws", X0 + WID / 2, 3.1, 48, SOFT); self.play(FadeIn(B), FadeIn(nm), run_time=.35); self.play(B.to("n", 1.), run_time=.5, rate_func=linear); self.on("a1", "average", d=-1.2); self.go(FadeIn(hd), t=.3); av = label("average", 5.1, 2.75, 44, GOLD, "BOLD"); self.go(FadeIn(av), t=.3)
        self.play(B.to("n", 11.), run_time=self.left("a1", "about", d=-.1), rate_func=linear); r = [VGroup(label(s, x, .85, 60, GOLD if j == 0 else INK, "BOLD"), label(t, x, .02, 42, GOLD if j < 2 else SOFT, "BOLD")) for j, (s, t, x) in enumerate(zip(ANSWERS, ("1", "½", "0"), CX))]
        for g, w, lv in zip(r, ("22", "8", "105"), (.2, .45, .45)): self.on("a1", w, d=-.2); self.play(FadeIn(g, shift=UP * .2), B.to("lv", lv), run_time=.6)
        self.on("a1", "average", 1, d=.4); q = plate("0.45", 5.1, -3.1, 50, GOLD, GOLD); self.go(FadeIn(q, scale=1.2), t=.35)
        # ---- the average glides
        self.until(self.T["b1"] - .2); G = Painted(slope, live=False, a=0., st=.0, f=0., dot=0., at=0., tan=0.); self.add(G); self.play(FadeOut(B), FadeOut(nm), FadeOut(hd), FadeOut(av), FadeOut(q), *[FadeOut(g) for g in r], G.to("a", 1.), G.to("dot", 1.), run_time=.4); self.remove(B)
        ax = VGroup(label("weight of +", 4.4, -3.3, 38, SOFT), label("average score", -3.5, 3.05, 44, GOLD, "BOLD")); self.play(FadeIn(ax), G.to("f", 1.), run_time=1.); nv = live(lambda: f"{chances(G['at']) @ SCORE:.4f}", 3.4, -1.75, 90, INK, "BOLD"); self.on("b1", "goes", d=-.25); self.go(FadeIn(nv), t=.25); self.play(G.to("at", .01), run_time=.6)
        self.on("b1", "however", d=0.); self.play(G.to("at", .9), run_time=1.6); self.on("b1", "single", d=-.2); one = label("single throws", 3.0, 3.05, 44, SOFT); self.play(G.to("st", 1.), FadeOut(nv), FadeIn(one), run_time=.8); self.on("b1", "average", 1, d=-.2); self.play(G.to("at", -1.5), G.to("st", .4), run_time=.8); self.play(G.to("tan", 1.), run_time=.3); self.play(G.to("at", 1.2), run_time=1.3)
        # ---- what it's made of
        self.until(self.T["c1"] - .2); C = Painted(parts, a=0., d=0., dl=0., th=0.); self.add(C); top = label("average score", 0, 3.05, 48, GOLD, "BOLD"); self.play(FadeOut(G), FadeOut(ax), FadeOut(one), C.to("a", 1.), FadeIn(top), run_time=.4); self.remove(G); pr = lambda j: chances(C["d"])[j]
        pc = VGroup(*[live(lambda j=j: f"{100 * pr(j):.0f}%", x - .75, lambda j=j: -1.6 + 6.0 * pr(j) + .18, 40) for j, x in enumerate(COL)]); an = VGroup(*[label(s, x - .75, -2.12, 40, GOLD if s == "22" else INK, "BOLD") for s, x in zip(ANSWERS, COL)]); self.on("c1", "chance", d=-.25); self.go(FadeIn(pc), FadeIn(an), t=.35)
        sc = VGroup(*[VGroup(label("×", x + .22, -.42, 46, SOFT), big(s, x + 1.05, -.2, .95, GOLD if s != "0" else SOFT)) for s, x in zip(("1", "½", "0"), COL)]); self.on("c1", "score", d=-.25); self.go(FadeIn(sc, lag_ratio=.15), t=.4); pl = VGroup(*[label("+", x, -.42, 60, INK, "BOLD") for x in (-1.92, 2.08)]); self.go(FadeIn(pl), t=.2)
        self.on("c1", "turn", d=-.2); self.play(C.to("dl", 1.), FadeOut(an), run_time=.35); self.play(C.to("d", 1.1), run_time=1.2); self.on("c1", "8", d=-.2); self.go(Indicate(sc[1][1], color=GOLD, scale_factor=1.35), t=.8); self.play(C.to("d", -.7), run_time=1.4)
        self.on("c1", "chances", d=-.3); self.play(C.to("d", .8), run_time=1.0); self.play(C.to("d", 0.), run_time=.8); self.on("c1", "blame", d=-.3); self.play(C.to("th", 1.), run_time=1.0)
        self.until(self.T["d1"] - .15); K = calc(0, .1, 5.0); vl = veil(.95, 7); K.set_z_index(9); face = shown(K, "½").set_z_index(10); self.go(FadeIn(vl), FadeIn(K, scale=.95), FadeIn(face), FadeOut(top), t=.4); sl = label("slope", -4.6, .1, 70, SOFT, "BOLD").set_z_index(9); cr = Cross(sl, stroke_color=WRONG, stroke_width=10).set_z_index(10); self.on("d1", "slope", d=-.2); self.go(FadeIn(sl), t=.2); self.go(Create(cr), t=.3)
        self.on("d1", "numbers", d=-.7); n3 = VGroup(*[big(s, 4.6, y, 1.35, GOLD if s != "0" else SOFT) for s, y in zip(("1", "½", "0"), (1.9, .1, -1.7))]).set_z_index(9); self.go(FadeIn(n3, shift=RIGHT * .4, lag_ratio=.3), t=.7); self.finish(END)
