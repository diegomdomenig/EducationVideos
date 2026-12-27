"""10.8, scene 6: blocks, and the race to scale. Speeds: DiffusionGemma report (arXiv:2608.00146), one H100, one text at a time: 204 and 1,456 words a second, 303 with guesses; a step is 2.77 trips and settles 19.74 words on average."""
from kit import *

T = dict(a1=0.4, b1=16.6, c1=32.7, d1=46.8)
END = 58.0
MUSIC = [(0, .4), (15, .5), (31, .6), (38, .9), (45, .7), (50, .5)]


class Quarters(Canvas):
    """One page as wide as the frame (whole 1) that comes apart into four blocks. go 1.5: the first is finished and the second is half done. look: the light that rereads the open one."""
    base = dict(go=0., whole=0.); B = [layout(-6.77 + 3.43 * i, 3.55, 3.16, 6., 64, em=.25, first=64 * i) for i in range(4)]
    def draw(self, g, v, t):
        o, q = v["go"], v["whole"]
        for i, L in enumerate(self.B):
            if q > 0: L = dict(L, em=L["em"] * (1 - q) + FULL["em"] * q, **{k: L[k] * (1 - q) + FULL[k][64 * i:64 * i + 64] * q for k in "xyw"})
            x0, x1, y0, y1 = -6.85 + 3.43 * i, -6.85 + 3.43 * i + 3.28, -2.5, 3.72; f = o - i; done = f >= 1; now = 0 <= f < 1; e = 1 - v["whole"]; z = C["gold"] if now else C["edge"]; g.rect(x0, y0, x1, y1, C["dark"], .9 * e, 0, .12, z, .05 if now else .025, e)
            r = np.argsort(np.argsort(RANK[64 * i:64 * i + 64])); s = np.clip(f * 72 - r, 0, 1); page(g, L, t, s if f > 0 else 0., np.where(s > 0, np.exp(-np.maximum(f * 72 - r, 0) / 7), 0) if now else None, "blank" if now or v["whole"] > .3 else "dark", tint=TINT)
            if now and e > .5: u = (t * 1.4) % 1.2; y = y1 - (y1 - y0) * min(u, 1); g.rect(x0 + .05, y, x1 - .05, min(y1, y + .5), C["blue"], .22 * (u < 1), .8, .05)
            k = float(np.clip((f - 1) * 6, 0, 1))
            if done and k > 0: basket(g, x0 + .1, -3.42, (x1 - x0 - .2) * k, .78, 1, t + i, 2, 8, .3)


class Bars2(Canvas):
    """One trip of the weights at the top of both bars. read: the chef's share of the step. type_: the typewriter's bar has come."""
    base = dict(door=0., read=0., type_=0.)
    def draw(self, g, v, t):
        timebar(g, -6.5, 6.5, .35, 2.55, v["door"], v["read"] * CLASH["reread a block of 256, ms"] / FETCH, 0, t, 1., 0., 0)
        if v["type_"] > .01: timebar(g, -6.5, 6.5, -2.75, -.95, v["type_"], v["type_"] * CHOP / FETCH, 0, t, v["type_"], 0., 0)
        for k in range(1, 64):
            x = -6.5 + 13 * v["read"] * CLASH["reread a block of 256, ms"] / FETCH * k / 64
            if v["read"] > .3: g.line([(x, .35), (x, 1.41)], C["dark"], .018, .55)


class Tiles(Canvas):
    """What lands in the same time. a, b, c: how many tiles of each row have come."""
    base = dict(a=0., b=0., c=0.); W = 13.2 / 20
    def draw(self, g, v, t):
        for n, y, col in ((v["a"], 1.75, C["cross"]), (v["b"], -.45, C["grey"]), (v["c"], -2.65, C["grey"])):
            for k in range(20):
                x = -6.6 + k * self.W; f = float(np.clip(n - k, 0, 1)); g.rect(x + .05, y - .42, x + self.W - .05, y + .42, C["tile"], 1, 0, .1)
                if f > .02: g.rect(x + .05, y - .42, x + .05 + (self.W - .1) * f, y + .42, col * (.93 + .05 * np.sin(t * 2 + k)), 1, .35, .1)


class BlocksScene(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Quarters(go=0., whole=1.); ill = tag(); self.play(m.come(.25), FadeIn(ill), run_time=.3); self.on("a1", "blocks", d=-.6); self.play(m.to("whole", 0), run_time=.9); self.play(m.to("go", 1.001, rate_func=linear), run_time=self.left("a1", "begin", d=-.1)); self.play(m.to("go", 2, rate_func=linear), run_time=self.left("a1", "crossword", d=.3)); self.play(m.to("go", 2.7, rate_func=linear), run_time=self.left("a1", "notes", d=-.3)); q = VGroup(*[plate("notes: kept", -5.21 + 3.43 * i, .5, 34, TEALTEXT, TEAL) for i in range(2)]); self.play(FadeIn(q), m.to("go", 2.75), run_time=.3); self.on("a1", "open", d=-.2); r = plate("read again", -5.21 + 6.86, .5, 34, GOLD, GOLD); self.play(FadeIn(r), run_time=.3); self.play(m.to("go", 2.95, rate_func=linear), run_time=self.left("b1", d=-.35))
        # ---- a block costs hardly anything
        b = Bars2(type_=1.); s = src("the chip and the small model of 10.1"); y = says("the typewriter's step: one word", -6.4, -3.35, 44, INK); h = says("reading 256 words", -6.4, -.25, 44, WARM); self.swap(b, s, y, h, b.to("read", .08), t=.45); self.play(b.to("read", 1, rate_func=linear), run_time=self.left("b1", "4", 0, -.25)); self.on("b1", "4", 0, -.2); c1 = says("4.1 ms", 6.4, -.25, 44, WARM, True); self.play(FadeIn(c1), run_time=.3); self.on("b1", "weights", d=-.3); w = says("the weights", -6.4, 2.95, 44, "#C9CEDA"); self.play(b.to("door", 1), FadeIn(w), run_time=.8); c2 = says("4.8 ms", 6.4, 2.95, 44, "#C9CEDA", True); self.play(FadeIn(c2), run_time=.3); self.on("b1", "typewriters", d=-.3); self.play(bump(y, 1.06), run_time=.8); self.on("b1", "extra", d=-.2); self.play(bump(h, 1.06), run_time=.8)
        # ---- to scale
        self.until(T["c1"] - .1); R = CLASH["race slowed 100 times"]; r = Race(256, 21.34, R["a step, seconds"], near=1.); r.when = np.ceil((RANK.argsort().argsort() * 0 + RANK + 1) / 256 * 12); a, z = count(r.typed, -5.9, -3.72, 34, INK, "words: {:.0f}"), None; n = count(lambda: min(256, round(min(12, int(r["go"] / r.step + 1e-6)) * 256 / 12)), 1.25, -3.72, 34, GOLD, "words: {:.0f}"); s = src("DiffusionGemma, 2026"); s3 = words("40 times slower · order: illustration", 18, DIM).move_to([-4.6, -3.74, 0], aligned_edge=LEFT); self.swap(r, a, n, s, s3, t=.4); o, c = plate("the original", -3.6, .4, 48, INK, EDGE), plate("the copy", 3.6, .4, 48, INK, GOLD); self.play(FadeIn(o), FadeIn(c), run_time=.25); self.on("c1", "one", d=-.35); self.play(FadeOut(o), FadeOut(c), run_time=.25)
        go = 12.05 * r.step; self.play(r.to("go", go, rate_func=linear), Succession(Wait(3.0), r.to("near", 0, run_time=.8)), run_time=go / 2.5); self.wait(.25); x = plate("7 ×", 3.6, .4, 150, GOLD, GOLD); self.play(FadeIn(x, scale=.8), run_time=.3)
        # ---- the seven
        self.until(T["d1"] - .3); m = Tiles(); k = says("the copy, in one step", -6.55, 2.55, 40, INK); s = src("DiffusionGemma, 2026, Table 3 and page 18 · averages"); self.swap(m, k, s, t=.45); self.on("d1", "20", d=-.2); self.play(m.to("a", 19.74), run_time=.9); self.on("d1", "other", d=-.4); k2 = says("the original, in the same time", -6.55, .35, 40, SOFT); self.play(FadeIn(k2), run_time=.3); self.on("d1", "three", d=-.5); self.play(m.to("b", 2.77), run_time=.7); self.on("d1", "seven", d=-.3); g7 = says("7 ×", -4.0, -.68, 66, GOLD); self.play(FadeIn(g7), run_time=.3); self.on("d1", "guess", d=-.4); k3 = says("the original, guessing ahead", -6.55, -1.85, 40, SOFT); self.play(FadeIn(k3), m.to("c", 19.74 / CLASH["google: against guessing ahead"]), run_time=.8); self.on("d1", "five", d=-.3); g5 = says("about 5 ×", -3.4, -2.88, 66, GOLD); self.play(FadeIn(g5), run_time=.3); self.close(END, .35)
