"""3.4, scene 4: a machine dies, 419 times in 54 days. And then the other kind of trouble."""
from kit import *

T = dict(a1=0.9, a2=6.2, a3=13.7, b1=20.2, c1=32.2, d1=40.2)
END = 46.6
MUSIC = [(0, .45), (1.5, .1), (5, .3), (19, .6), (31, .4), (33, .15), (37, .3), (40, .6), (44, .35)]
B = Box(-5.95, 1.35, -2.9, 2.75, 0, 7.0, 0, 6.6); BW = Box(-5.95, 3.6, -2.9, 2.75, 3.2, 7.0, 0, 6.6)
_r4 = np.random.default_rng(19); DAY = np.sort(_r4.integers(0, 54, 419)); LV = np.array([np.sum(DAY[:i] == d) for i, d in enumerate(DAY)]); WHEN = (DAY + _r4.uniform(0, 1, 419)) / 55; HELP = {71, 206, 333}


def over(m, c, v):
    t = m.time; a = v["ch"]
    if a > .01:
        b = B.mix(BW, v["wide"]); frame(c, b, a=a); vs = LOSS + v["j1"] * np.where(U > 5, np.clip((U - 5) / .05, 0, 1) * np.exp(-np.maximum(U - 5.05, 0) * 9), 0) + v["j2"] * np.where(U > 5.75, 7 * np.maximum(U - 5.75, 0) ** 1.15, 0); p = v["p"]; c.save(); c.rectangle(b.b[0] - .6, b.b[2] - .3, 12, 7.2); c.clip(); red = v["j2"] > .5 and p > 5.75
        run(c, b, min(p, 5.75) if red else p, a, not red, w=.055, vs=vs)
        if red: s = (U >= 5.74) & (U <= p); q = b.pts(np.r_[U[s], p], np.r_[vs[s], np.interp(p, U, vs)]); neon(c, q, .08, WRONG, a); glow(c, *q[-1], .5, WRONG, a); disc(c, *q[-1], .12, INK, a)
        c.restore()
        if v["fl"] > .01: save(c, float(b.x(v["fx"])), float(b.y(np.interp(v["fx"], U, MEAN))) + .02, 1.15, v["fl"] * a)
        tower(c, 4.35, 1.75 , 1.75, .42, t if v["alive"] > .5 else 0, a * v["tw"], v["alive"])
    if v["ic"] > .01:
        for k, y in enumerate((2.35, .1, -2.15)):
            o = v["ic"] * float(np.clip(v["n"] - k, 0, 1)) * (1 if v["pick"] < 0 or round(v["pick"]) == k else .22)
            if k == 0: glass(c, 4.75, y, .82, (t * .16) % 1, o)
            if k == 1: save(c, 4.55, y - .6, 1.25, o)
            if k == 2: dial(c, 4.75, y, .62, .6, o)
    if v["st"] > .01:
        x0, w = -6.35, 12.7 / 54; a = v["st"]; y0 = -2.55; h = .265; stroke(c, [(x0, y0 - .04), (x0 + 12.7, y0 - .04)], .035, EDGE, a)
        for i in range(419):
            u = np.clip((v["rain"] - WHEN[i]) / .06, 0, 1)
            if u > 0: y = y0 + LV[i] * h + (1 - u ** 1.6) * 7; g = i in HELP; rect(c, x0 + DAY[i] * w + .02, y + .02, w - .04, h - .04, GOLD if g and v["pr"] > .5 else INK, a * (1 if g else 1 - .72 * v["pr"]))


class Stop(VoiceScene):
    T, sid = T, "s04_stop"
    def construct(self):
        P = Painted(over, ch=1., wide=0., p=4.0, j1=0., j2=0., fl=0., fx=3.9, alive=1., tw=1., ic=0., n=0., pick=-1., st=0., rain=0., pr=0.); H = Hall(light=0.); il = tag(); tk = ticks(B); sh = Sheet(3, 4.35, -2.0, 4.9, 2.1, 28); self.add(H, P, il, tk, sh); self.play(P.to("p", 4.32), run_time=self.left("a1", "stops", d=0.), rate_func=linear)
        self.on("a1", "machine", d=-.2); P.set(alive=0.); self.play(sh.animate.set_opacity(.45), run_time=.4)
        # ---- the hall
        self.until(self.T["a2"] - .1); self.play(P.to("ch", 0.), FadeOut(tk), FadeOut(sh), FadeOut(il), H.to("light", 1.), run_time=.6); il2 = tag(); self.add(il2); self.on("a2", "one", d=-.3); w = Circle(.42, stroke_color=GOLD, stroke_width=6).move_to([float(H.sx[H.one]), float(H.sy[H.one]), 0]); self.play(H.to("first", 1.), Create(w), run_time=.45); self.on("a2", "dies", d=0.); self.play(H.to("dead", 1.), run_time=1.7, rate_func=linear)
        # ---- back to the save
        self.until(self.T["a3"] - .1); sh = Sheet(3, 4.35, -2.0, 4.9, 2.1, 28); tk = ticks(B); self.play(FadeOut(w), H.to("light", 0.), P.to("ch", 1.), FadeIn(tk), FadeIn(sh), run_time=.4); self.on("a3", "save", d=-.6); self.play(P.to("fl", 1.), P.to("p", 3.9), run_time=.7); P.set(alive=1.); nt = plate("every number, and Adam's two averages", -2.1, -2.35, 26); self.on("a3", "every", d=-.2); self.play(FadeIn(nt), run_time=.35); self.on("a3", "carry", d=-.2); self.play(P.to("p", 4.3), run_time=self.left("b1", None, 0, -.2), rate_func=linear)
        # ---- 419 in 54 days
        self.until(self.T["b1"] - .1); s3 = source("Llama Team 2024, p. 13; how the stops fall on the days is invented"); self.play(P.to("ch", 0.), P.to("st", 1.), FadeOut(tk), FadeOut(sh), FadeOut(nt), FadeOut(il2), FadeIn(s3), run_time=.45); d1, d2 = label("day 1", -5.9, -3.05, 26, SOFT), label("day 54", 5.8, -3.05, 26, SOFT); self.play(FadeIn(d1), FadeIn(d2), run_time=.2)
        self.play(P.to("rain", 1.07), run_time=self.left("b1", "days", d=.2), rate_func=linear); n = title("419 stops in 54 days", y=2.55, size=58); self.play(FadeIn(n), run_time=.35); self.on("b1", "every", d=-.1); n2 = label("one every 3 hours", 0, 1.75, 40, GOLD, "BOLD"); self.play(FadeIn(n2), run_time=.3); self.on("b1", "programs", d=-.1); n3 = plate("only 3 needed much help from a person", 0, -3.05, 30, GOLD, GOLD); self.play(P.to("pr", 1.), FadeIn(n3), run_time=.5)
        # ---- the other kind
        self.until(self.T["c1"] - .45); P.set(p=4.6, wide=1., tw=0., fx=4.7); tk = ticks(BW); il = tag(); self.play(P.to("st", 0.), P.to("ch", 1.), *[FadeOut(q) for q in (n, n2, n3, d1, d2, s3)], FadeIn(tk), FadeIn(il), run_time=.4); self.play(P.to("p", 5.), run_time=self.left("c1", "jumped", d=-.1), rate_func=linear); P.set(j1=3.4); self.play(P.to("p", 5.055), run_time=.35, rate_func=linear)
        nm = [label(s, 5.9 if k != 1 else 6.0, y - .1, 28, INK, "BOLD") for k, (s, y) in enumerate((("wait", 2.35), ("go back", .1), ("turn", -2.15)))]; P.set(ic=1.)
        for k, word in enumerate(("wait", "go", "turn")): self.on("c1", word, d=-.15); self.play(P.to("n", k + 1.), FadeIn(nm[k]), run_time=.3)
        self.until(self.T["d1"] - .1); P.set(pick=0.); self.play(P.to("p", 5.7), run_time=self.left("d1", "doesnt", d=-.1), rate_func=linear); self.play(P.to("fx", 5.6), run_time=.01) if False else None; P.set(j2=1.); self.play(P.to("p", 6.35), run_time=.7, rate_func=linear)
        self.on("d1", "go", d=-.1); P.set(pick=1.); self.play(P.to("fl", 1.), P.to("p", 4.72), run_time=.8, rate_func=rate_functions.ease_in_out_sine); P.set(j2=0., j1=0.); self.on("d1", "try", d=-.1); self.play(P.to("p", 6.2), run_time=max(.6, END - .45 - self.renderer.time), rate_func=linear); self.finish(END)
