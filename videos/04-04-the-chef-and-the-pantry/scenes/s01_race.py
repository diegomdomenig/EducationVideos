"""4.4, scene 1: more arithmetic, less time. The times and the ratio of the arithmetic: Dao et al. 2022, Fig. 2, left. The chips are drawings."""
from kit import *

T = dict(a1=0.6, b1=9.5, c1=16.5, d1=24.3)
END = 31.7
MUSIC = [(0, .5), (9, .5), (16, .3), (20.5, .8), (24, .5), (31, .35)]
CX = (-3.52, 3.52)


class Race(Canvas):
    base = dict(clock=0., ops=0., rows=1., zoom=0., same=0., title=0., again=0.)
    def draw(self, g, v, t):
        ms = v["clock"]; z = v["zoom"]; dim = 1 - .85 * v["title"]
        for k, (cx, ends, ops) in enumerate(zip(CX, (41.7, 7.3), (1., 1.129))):
            act = v["again"] * 41.7 if v["again"] > 0 else ms; run = 0 < act < ends; a = dim * (max(0., 1 - 2.5 * z) if k else 1.); w, h = 2.95 * (1 + 1.18 * z), 1.18 * (1 + 1.18 * z); x, y = cx * (1 - z), 2.42 * (1 - z) + .25 * z
            busy = (.035 + .10 * (np.sin(t * 2.3) > .75) if k == 0 else .86) if run or (z > 0 and k == 0) else 0.; chip(g, (x - w, y - h, x + w, y + h), t * (1.6 if k == 0 else .8), busy, (1. if k == 0 else .4) * float(run or z > 0), a, (30, 13), sram=.8 * (k == 1) * run, lamp=.45)
            if v["rows"] <= .01: continue
            b = v["rows"] * dim * (1 - z); done = min(ms / ends, 1.); n = 30; r = np.random.default_rng(2).uniform(.35, 1, n); col = np.array([C["idle"] if i / n >= done else C["pale"] * r[i] + (C["gold"] - C["pale"] * r[i]) * .5 * v["same"] for i in range(n)])[None]; g.tiles(col, (cx - 2.95, .28, cx + 2.95, .58), .2, b, .25 * v["same"])
            L = 5.0 * v["ops"]; g.rect(cx - 2.95, -1.02, cx - 2.95 + L, -.62, C["pale"], b, .1, .04)
            if k: g.rect(cx - 2.95 + L, -1.02, cx - 2.95 + L * ops, -.62, C["gold"], b, .8, .04)
            g.rect(cx - 2.95, -2.62, cx - 2.95 + 5.9 * min(ms, ends) / 41.7, -2.22, C["red"] if k == 0 else C["ink"], b, .5, .04)


class Kit2(Canvas):
    def draw(self, g, v, t): kitchen(g, t, dict(arrive=3.35 * self.now, blur=0., chop=float(np.clip(1.4 - abs((3.35 * self.now) % 1 - .14) * 9, 0, 1))))


class RaceScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Race(); self.play(m.come(.35), run_time=.35); L = VGroup(*[says(s, cx - 2.95, y, 23, SOFT) for cx in CX for s, y in (("the result", .72), ("arithmetic", -.44), ("time", -2.04))]); s1 = src("GPT-2 medium, attention, forward + backward, NVIDIA A100. Dao et al. 2022, Fig. 2, left"); s2 = tag("chips: illustration")
        ck = VGroup(*[count(lambda e=e: min(m["clock"], e), cx + 1.9, -3.18, 40, INK, "{:.1f} ms") for cx, e in zip(CX, (41.7, 7.3))]); self.add(ck); self.play(FadeIn(L), FadeIn(s1), FadeIn(s2), run_time=.4)
        self.play(m.to("clock", 41.7), run_time=self.left("a1", "apart", d=.2), rate_func=linear); self.on("a1", "same", 2, -.1); self.play(m.to("same", 1), run_time=.5); [c.clear_updaters() for c in ck]
        self.on("b1", "right", d=-.1); self.play(m.to("ops", 1), m.to("same", 0), run_time=1.0); e = says("+ 13%", CX[1] + 1.35, -1.52, 34, GOLD); self.on("b1", "eighth", d=-.2); self.play(FadeIn(e, shift=UP * .1), run_time=.3); self.on("b1", "six", d=-.25); f = says("nearly 6 × faster", CX[1] - 1.75, -2.56, 34, GOLD); self.play(FadeIn(f, shift=LEFT * .15), run_time=.35)
        self.until(T["c1"]); r0 = self.renderer.time; m.set(again=.001); g = lambda s_, e_: (e_ - r0) / 4.3; self.play(m.to("again", g(0, self.t("c1", "more", d=-.1))), run_time=self.left("c1", "more", d=-.1), rate_func=linear); self.play(Indicate(e, 1.25, GOLD), m.to("again", g(0, self.renderer.time + .7), rate_func=linear), run_time=.7); self.play(Indicate(ck[1], 1.25, GOLD), m.to("again", 1, rate_func=linear), run_time=.9)
        self.until(T["c1"] + 4.45); ti, su = label("The Chef and the Pantry", 0, .25, 66), label("Why GPUs Wait", 0, -.75, 36, GOLD); self.play(m.to("title", 1), m.to("rows", 0), *[FadeOut(q) for q in (L, ck, e, f, s1, s2)], run_time=.3); self.play(FadeIn(ti), FadeIn(su), run_time=.35)
        self.until(T["d1"] - .6); m2 = tag(); self.play(FadeOut(ti), FadeOut(su), run_time=.25); self.play(m.to("title", 0), m.to("zoom", 1), FadeIn(m2), run_time=1.1); q = plate("41.7 ms, mostly spent waiting", 0, -3.2, 30, WRONG); self.on("d1", "extra", d=-.2); self.play(FadeIn(q), run_time=.35)
        self.on("d1", "kitchen", d=-.65); k = Kit2(); self.swap(k, t=.55); self.until(END)
