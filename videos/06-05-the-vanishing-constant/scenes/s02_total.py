"""6.5, scene 2: the squeeze needs a total over every possible answer. All years are computed (experiments/balance.py)."""
from kit import *

T = dict(a1=0.4, a2=9.2, b1=15.9, b2=25.1, c1=35.7, c2=37.6, c3=42.3, d1=47.7)
END = 54.8
MUSIC = [(0, .3), (9, .4), (15, .6), (24, .5), (32, .2), (35, .7), (42, .5), (48, .4)]
BX2, BB = (1.55, 5.0), -1.95


def egg(m, c, v):
    if v["pen"] > .01: pen_(c, 1.6 + .10 * np.sin(8 * m.time), -1.5 + .06 * np.sin(11 * m.time), 1.25, v["pen"] * v["a"])
    pot(c, -4.0, .15, 4.3, m.time, v["a"])
    for k, h in enumerate((1.25, 1.75)): f = v[f"b{k}"]; bar(c, BX2[k], BB, 1.7, h * f * (1 + .75 * v[f"m{k}"]), INK, v["a"] * min(1, 5 * f)) if f > .01 else None
    if v["fr"] > .01: w = v["wide"]; x0, x1, y0, y1 = -.05 - 8 * w, 6.6 + 1.6 * w, BB - .06 - 2.8 * w, 1.85 + 3. * w; dashed(c, [(x0, y0), (x0, y1), (x1, y1), (x1, y0), (x0, y0)], .08, GOLD, v["fr"] * v["a"] * (1 - .8 * w), (.2, .15))
def world(m, c, v):
    field(c, m.time, v["a"], v["two"], v["lit"], v["Z"], v["dark"]); field(c, m.time, v["a2"], 0., -9., v["Z2"], v["dark"])
    if v["j"] > .01: judge(c, -5.3, 2.35 + 3 * (1 - v["j"]), 2.7, m.time, 1., v["j"])
def tiles(m, c, v):
    """n empty tiles, one for each piece of an answer. First a few large ones, then hundreds."""
    n, z = v["n"], v["sq"]; a = v["a"]
    for k in range(int(np.ceil(n))):
        x0, y0 = (k - (min(n, 5) - 1) / 2) * 1.3, 3.12; x1, y1 = -6.2 + .4275 * (k % 30), 3.2 - .46 * (k // 30); x, y = mixed((x0, y0), (x1, y1), z); s = 1.08 * (1 - z) + .37 * z; q = a * float(np.clip(n - k, 0, 1)); box(c, x, y, s, s * .86, .1 * s, "#232A3B", q, INK if k < 5 else SOFT, .05 * s)
def creep(m, c, v):
    a, t = v["a"], m.time; go = v["go"]; want = np.array([.9, 2.1, 3.1, 1.3, .7]); have = np.array([1.9, 1.2, .8, 2.2, 1.9])
    for k in range(5): x = -.2 + 1.45 * k; outline(c, x, -2.7, 1.05, want[k], a); bar(c, x, -2.7, 1.05, mixed(have[k], want[k], go * .82), INK, a)
    ang = np.linspace(0, 2 * np.pi, 90); stroke(c, [(-4.3 + 1.9 * np.cos(q), -1.3 + 1.5 * np.sin(q)) for q in ang], .10, GOLD, .8 * a)
    for k in range(3): z = -2.2 * t - k * 2 * np.pi / 3; light(c, -4.3 + 1.9 * np.cos(z), -1.3 + 1.5 * np.sin(z), .17, GOLD, a)
    for k in range(16): glow(c, -7 + (k * 2.3 + .35 * t * (1 + k % 3)) % 14.5, -2.4 + 1.6 * np.sin(k * 1.9), 2.3, "#8E9AB4", .13 * a)
    crate(c, 0, .95 + .05 * np.sin(1.6 * t), 2.35, a=a * v["cr"], lit=.3)


class Total(VoiceScene):
    T, sid = T, "s02_total"
    def construct(self):
        E = Painted(egg, a=1., b0=0., b1=0., m0=0., m1=0., fr=0., wide=0., pen=1.); q = label("How long do I boil an egg?", 0, 3.0, 66, INK, "BOLD"); tg = tag(); self.play(FadeIn(E), FadeIn(q), FadeIn(tg), run_time=.4)
        nm = VGroup(VGroup(label("Seven", BX2[0], -2.55, 36, INK, "BOLD"), label("minutes.", BX2[0], -3.14, 36, INK, "BOLD")), VGroup(label("Seven for soft,", BX2[1], -2.55, 36, INK, "BOLD"), label("ten for hard.", BX2[1], -3.14, 36, INK, "BOLD"))); self.on("a1", "take", d=-.1); self.play(E.to("pen", 0.), FadeIn(nm[0]), run_time=.35); self.on("a1", "chance", d=-.3); self.play(E.to("b0", 1.), run_time=.6)
        f = [plate(s, x, 1.9, 48, GOLD, GOLD) for s, x in zip(("× 1.8", "× 1.8"), BX2)]; self.on("a1", "multiply", d=-.1); self.go(FadeIn(f[0], shift=DOWN * .3), t=.3); self.on("a1", "factor", d=-.1); self.play(E.to("m0", 1.), run_time=.6); self.play(FadeIn(nm[1]), E.to("b1", 1.), FadeIn(f[1]), run_time=.4); self.play(E.to("m1", 1.), run_time=.45)
        self.on("a2", "squeeze", d=-.2); self.play(E.to("fr", 1.), *[FadeOut(x) for x in f], run_time=.35); self.on("a2", "total", d=-.2); tt = label("total = ?", BX2[0] + 1.7, 2.12, 60, GOLD, "BOLD"); self.play(FadeOut(q), FadeIn(tt), run_time=.3)
        # ---- the camera draws back
        self.on("a2", "every", d=-.25); W_ = Painted(world, a=0., two=1., lit=-9., Z=2.3, dark=0., a2=0., Z2=3., j=0.); self.add(W_); self.play(E.to("wide", 1.), run_time=.5); self.play(*[FadeOut(m) for m in (E, nm, tt)], W_.to("a", 1.), run_time=.4); self.remove(E); self.play(W_.to("Z", 1.), run_time=self.left("a2", "give", d=.5))
        ev = label("every possible answer", 0, 2.75, 72, INK, "BOLD"); self.until(self.T["b1"]); self.go(FadeIn(ev), t=.35); ns = VGroup(*[plate(s, x, y, 34, SOFT) for s, x, y in (("Boil boil the seven.", -4.35, .55), ("Tuesday, probably", 3.9, .95), ("egg egg egg egg", 4.2, -1.15), ("7 7 7 minutes 7", -4.5, -1.35))]); self.on("b1", "text", d=-.1); self.play(LaggedStart(*[FadeIn(x, scale=.8) for x in ns], lag_ratio=.35), run_time=1.7)
        self.on("b1", "2", d=-.3); gp = VGroup(label("GPT-2: 50,257 pieces", 0, 2.75, 72, GOLD, "BOLD")); self.play(FadeOut(ev), FadeIn(gp), run_time=.35); self.on("b1", "every", d=-.2); self.go(FadeOut(ns), t=.35)
        self.on("b2", "judge", d=-.3); self.play(FadeOut(gp), W_.to("j", 1.), run_time=.45); mi = label("1 million answers a second", 1.6, 2.7, 54, INK, "BOLD"); self.on("b2", "million", d=-.2); self.play(FadeIn(mi), run_time=.3); W_.set(lit=-2.); self.play(W_.to("lit", 36.), run_time=max(1.5, self.left("b2", "three", d=-.6)), rate_func=linear)
        Tl = Painted(tiles, a=0., n=3., sq=0.); Tl.set_z_index(4); self.on("b2", "three", d=-.35); self.add(Tl); W_.set(lit=-2.); self.play(FadeOut(mi), W_.to("j", 0.), Tl.to("a", 1.), W_.to("dark", .5), run_time=.4); hl = label("how long?", 0, 1.45, 92, GOLD, "BOLD"); tp = label("three pieces", 4.55, 2.95, 44, SOFT, "BOLD"); self.go(FadeIn(hl), FadeIn(tp), t=.3); self.play(W_.to("lit", 36.), run_time=max(1., self.T["c1"] - .2 - self.renderer.time), rate_func=linear)
        # ---- years
        W_.set(lit=-9.); yr = big_("4 years", 0, 1.35, 170, GOLD); self.play(FadeOut(hl), FadeIn(yr, scale=.9), run_time=.35)
        for w, k, s, z, nxt in (("one", 4, "200,000 years", 124, "200"), ("five", 5, "10 billion years", 116, "10")):
            self.on("c2", w, d=-.15); W_.set(a2=0., Z2=3.2); self.play(Tl.to("n", float(k)), W_.to("Z", .10), W_.to("two", 0.), W_.to("a2", 1.), W_.to("Z2", 1.), FadeOut(yr), FadeOut(tp), run_time=.6) if k == 4 else self.play(Tl.to("n", float(k)), W_.to("Z2", .10), W_.to("Z", 1.), run_time=.6); tp = label(("four pieces", "five pieces")[k - 4], 4.95 + .15 * (k - 4), 2.95, 38, SOFT, "BOLD"); new = big_(s, 0, 1.35, z, GOLD); self.on("c2", nxt, d=-.15)
            self.play(*([FadeOut(yr)] if k == 5 else []), FadeIn(new, scale=.9), FadeIn(tp), run_time=.3); yr = new
            if k == 4: self.on("c2", "five", d=-.45); self.play(FadeOut(tp), run_time=.2); tp = VGroup()
        self.on("c3", "hundreds", d=-.5); self.play(FadeOut(yr), FadeOut(tp), Tl.to("sq", 1.), W_.to("dark", 1.), run_time=.5); hp = big_("a proper answer", 0, -2.6, 84); self.play(Tl.to("n", 330.), FadeIn(hp), run_time=1.1, rate_func=linear); self.on("c3", "somebody", d=-.2); rc = card(("How long do I cook rice?",), 0, .6, 10.6, 2.2, 56); self.play(FadeIn(rc, shift=UP * .4), run_time=.35)
        # ---- the loop creeps, without the total
        self.until(self.T["d1"] - .1); C = Painted(creep, a=0., go=0., cr=1.); self.add(C); self.play(*[FadeOut(m) for m in (W_, Tl, rc, hp)], C.to("a", 1.), run_time=.45); self.remove(W_, Tl); qm = big_("?", 0, 2.12, 130).set_z_index(8); self.on("d1", "total", d=-.4); self.go(FadeIn(qm), t=.3); tl = label("the total", 3.05, 1.9, 60, GOLD, "BOLD"); self.go(FadeIn(tl), t=.25); lp = label("the loop", -4.3, -1.48, 46, INK, "BOLD").set_z_index(5); self.on("d1", "loop", d=-.2); self.go(FadeIn(lp), t=.3)
        for k in range(1, 7): self.play(C.to("go", k / 6), run_time=.38)
        self.finish(END)
