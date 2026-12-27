"""10.4, scene 6: how far a trip gets. 1 + .8 + .64 + .512 + .4096 = 3.36 is counted here. Speeds: Chen et al. 2023, Table 1 and p. 5. Words and bars are invented."""
from kit import *

T = dict(a1=0.4, a2=15.1, b1=25.3, c1=34.3, d1=49.0, e1=61.7)
END = 74.7
MUSIC = [(0.0, 0.5), (14.7, 0.6), (25.3, 0.5), (33.7, 0.7), (49.4, 0.5), (63.1, 0.7), (74.7, 0.4)]

GUESS = ["until", "it", "was", "full"]; TX = [-5.2, -2.6, 0., 2.6, 5.2]; HOLD = .8; PARTS = [HOLD ** k for k in range(5)]
ALONE, TRY, GAIN = 14.1, 1.8, 2.46; TRIP = ALONE + 4 * TRY; SPEED = 15.  # milliseconds on the clock in one second of film


class Locks(Canvas):
    """Five places with three bars each. fill 2.4: two are full, the third nearly half."""
    base = dict(fill=0.); xs = TX; hs = np.array([[.55, .95, .3], [.9, .4, .5], [.35, .6, .95], [.95, .7, .25], [.45, .3, .9]])
    def draw(self, g, v, t):
        for i, x in enumerate(self.xs):
            f = float(np.clip(v["fill"] - i, 0, 1)); g.line([(x - 1.12, -1.65), (x + 1.12, -1.65)], C["edge"], .05)
            for j, h in enumerate(self.hs[i] * 4.6):
                a, b, y = x + (j - 1) * .72 - .30, x + (j - 1) * .72 + .30, -1.6; q = np.linspace(a + .04, b - .04, 9); top = y + h * f + .035 * np.sin(q * 9 + t * 5) * (0 < f < 1)
                if f > .01: g.poly([(a + .04, y)] + list(zip(q, top)) + [(b - .04, y)], C["ink"] * (.88 + .05 * np.sin(t * 2 + i + j)), 1, .3)
                g.line([(a, y), (a, y + h), (b, y + h), (b, y)], C["gold"] if .97 < f and v["fill"] - i < 1.5 else C["pencilhi"], .05, 1, .2)


class Sum(Canvas):
    """Five columns, and the single one they make. up: how many have grown. add: how many have moved over."""
    base = dict(up=0., add=0.); U, Y, XS, SX = 1.70, -2.7, [-5.7, -3.6, -1.5, .6, 2.7], 5.6
    def draw(self, g, v, t):
        acc = 0.
        for k, p in enumerate(PARTS):
            f, m = float(ease(0, 1, np.clip(v["up"] - k, 0, 1))), float(ease(0, 1, np.clip(v["add"] - k, 0, 1))); x = self.XS[k] + (self.SX - self.XS[k]) * m; y = self.Y + acc * self.U * m + .9 * np.sin(np.pi * m); w = .86 + .14 * m; acc += p
            if f > .01: g.rect(x - w, y + .025, x + w, y + p * self.U * f - .025, C["ink"] * (.95 if k == 0 else .80 - .09 * k) * (.96 + .04 * np.sin(t * 2.4 + k)), 1, .35, .05)
            if f > .01 and m < .5: g.line([(self.XS[k] - .95, self.Y - .04), (self.XS[k] + .95, self.Y - .04)], C["edge"], .05)


class Race(Canvas):
    """The same milliseconds for both rows. ms: the clock. Above, one word every 14.1. Below, four guesses of 1.8 each and a trip, and then a burst of words: 3.7 on average, which is what the measured gain asks for."""
    base = dict(ms=0.); BURST = [4, 3, 4, 4, 3, 4, 4]
    def draw(self, g, v, t):
        w, s, x0 = .42, .488, -6.6
        def tile(k, y, ink, new=0.): x = x0 + k * s; g.rect(x, y - .55, x + w, y + .55, C["ink"] * (.93 + .05 * np.sin(t * 2 + k)) if ink else C["pencil"] * .75, 1, .2 + new if ink else .05, .07)
        ms = v["ms"]; n = int(ms / ALONE)
        for k in range(n): tile(k, 1.55, True, max(0, 1 - (ms - (k + 1) * ALONE) / 6))
        g.rect(x0 + n * s, 1., x0 + n * s + w * (ms / ALONE - n), 2.1, C["blue"], .75, .4, .05); done, z = 0, ms
        for b in self.BURST:
            if z >= TRIP:
                for k in range(done, done + b): tile(k, -.95, True, max(0, 1 - (z - TRIP) / 6))
                done += b; z -= TRIP; continue
            for k in range(min(4, int(z / TRY))): tile(done + k, -.95, False)
            if z > 4 * TRY: g.rect(x0 + done * s, -1.72, x0 + done * s + (4 * s - .08) * (z - 4 * TRY) / ALONE, -1.58, C["blue"], .9, .6, .05)
            break


class Heads(Canvas):
    """The big tower with four outputs. help_: light of the small tower. fan: how far the four paths have opened."""
    base = dict(help_=1., fan=0., up=0., all_=1.); XS = [-5.1, -1.7, 1.7, 5.1]
    def setup(self): self.bars = Bars(self.XS, 1.45, 1.6, 2.5, 6, hits=[1, 3, 2, 4])
    def draw(self, g, v, t):
        u = (t * .45) % 1.15; h = climb(min(u, 1), 5); f = np.exp(-((min(u, 1) * 5 - np.arange(5) - .55) / .3) ** 2) * (u < 1.05); tower(g, (-3.1, -3.35, 3.1, .1), t, 5, 1., [0.], h, flash=np.clip(f, 0, 1), wide=.26, feet=.25); a = v["help_"]
        if a > .01: tower(g, (4.5, -3.35, 6.6, -1.7), t, 3, a, [5.5], climb((t * 1.5) % 1.1, 3), wide=.13, feet=.2)
        self.bars.draw(g, self.bars.base | dict(up=v["up"], all_=v["all_"]), t)
        for k, x in enumerate(self.XS):
            q = np.linspace(0, 1, 26) * float(np.clip(v["fan"] - k, 0, 1))
            if q[-1] > .01: xx = x * q * q * (3 - 2 * q); yy = .35 + 1.0 * q; g.line(list(zip(xx, yy)), C["blue"], .11, .9, .6); z = (t * .7 + k * .2) % 1; j = int(z * 25); g.disc(xx[j], yy[j], .07, C["foam"], np.sin(np.pi * z), 1.)


class FarScene(Sc):
    sid, T = "s06", T
    def construct(self):
        b = Bars(TX, -1.0, 4.2, 2.15, 6, up=5., all_=0., chain0=1., chain1=1., chain2=1., chain3=1.); tl = [tok(s, x, -2.4, "pencil" if k else "ink", 46, 1.0, 2.15) for k, (s, x) in enumerate(zip(["cup"] + GUESS, TX))]; il = tag(); self.play(b.come(.3), *[FadeIn(o) for o in tl], FadeIn(il), run_time=.35)
        for k, w in ((1, "left"), (2, "first")): i = tok(GUESS[k - 1], TX[k], -2.4, "ink", 46, 1.0, 2.15); self.on("a1", w, d=-.2); self.play(FadeOut(tl[k]), FadeIn(i), run_time=.35); self.play(bump(i, 1.1), run_time=.4); tl[k] = i
        self.on("a1", "fails", d=-.1); o = tok("was", TX[3], -2.4, "out", 46, 1.0, 2.15); b.set(bad2=1.); self.play(FadeOut(tl[3]), FadeIn(o), run_time=.3); self.on("a1", "roll", d=-.2); n = tok("overflowed", TX[3], -2.4, "ink", 32, 1.0, 2.4); n.save_state(); n.shift(UP * 2.6 + LEFT * 1.2).set_opacity(0); self.play(o.animate.shift(DOWN * .98).scale(.75).set_opacity(.35), run_time=.35); self.play(Restore(n), b.to("chain3", 0), run_time=.6, rate_func=rush_into)
        self.on("a1", "everything", d=-.1); self.play(tl[4].animate.shift(DOWN * .95).scale(.75).rotate(-.12).set_opacity(.35), b.to("dark3", 1), b.to("dark4", 1), run_time=.8); self.on("a1", "good", d=-.3); self.play(Wiggle(tl[4]), run_time=.8)
        self.on("a1", "about", d=-.2); self.play(FadeOut(o, shift=DOWN * .4), FadeOut(tl[4], shift=DOWN * .4), run_time=1.2)
        # ---- every place to its line
        self.until(T["a2"] - .3); bye(self); m = Locks(); il = tag(); lines = [["until", "it", "was", "full"], ["and", "put", "it", "down"], ["until", "it", "over", "flowed"], ["to", "the", "very", "brim"]]; row = lambda s: VGroup(tok("cup", TX[0], -2.75, "ink", 44, .95, 2.2), *[tok(w, x, -2.75, "ink", 44, .95, 2.2) for w, x in zip(s, TX[1:])]); r = row(lines[0]); self.play(m.come(.3), FadeIn(r), FadeIn(il), run_time=.35); self.play(m.to("fill", 5), run_time=self.left("a2", "it", d=.3), rate_func=linear); self.on("a2", "dice", d=.1)
        for s in lines[1:]: q = row(s); self.play(FadeOut(r[1:]), run_time=.2); self.play(FadeIn(q[1:], shift=DOWN * .2), run_time=.3); r = VGroup(r[0], *q[1:]); self.wait(.75)
        self.on("a2", "likely", d=-.1); m.set(fill=0.); self.play(m.to("fill", 5), run_time=.9, rate_func=linear)
        # ---- the worst trip and the best
        self.until(T["b1"] - .25); bye(self); X = [-5.75 + 2.3 * k for k in range(6)]; mk = lambda s, k, y, kind="pencil": tok(s, X[k], y, kind, 54, 1.35, 2.15); up = [mk("cup", 0, 1.55, "ink")] + [mk(s, k + 1, 1.55) for k, s in enumerate(GUESS)]; l1 = says("the worst trip", -6.8, 3.0, 46, SOFT); self.play(*[FadeIn(o) for o in up], FadeIn(l1), run_time=.3); self.on("b1", "worst", d=-.1)
        o = mk("until", 1, 1.55, "out"); self.play(FadeOut(up[1]), FadeIn(o), *[q.animate.shift(DOWN * .5).set_opacity(0) for q in up[2:]], run_time=.35); n = mk("and", 1, 1.55, "ink"); self.play(FadeOut(o), FadeIn(n, shift=DOWN * .7), run_time=.3); k1 = says("1 new word", -1.7, 1.4, 76, GOLD); self.play(FadeIn(k1), run_time=.25)
        self.on("b1", "best", d=-.3); dn = [mk("cup", 0, -2.85, "ink")] + [mk(s, k + 1, -2.85) for k, s in enumerate(GUESS)]; l2 = says("the best trip", -6.8, -1.4, 46, SOFT); self.play(FadeIn(l2), *[FadeIn(q) for q in dn], run_time=.3); self.on("b1", "all", d=-.1); ink = [mk(s, k + 1, -2.85, "ink") for k, s in enumerate(GUESS)]; self.play(LaggedStart(*[FadeIn(q) for q in ink], lag_ratio=.25), run_time=.8); self.remove(*dn[1:])
        bars = Bars([X[4], X[5]], -1.45, 2.1, 2.1, 6, hits=[3, 1], all_=1.); self.on("b1", "opinion", d=-.3); self.play(bars.come(.2), bars.to("up", 1), run_time=.5); self.on("b1", "last", d=.1); fifth = mk("again", 5, -2.85, "ink"); self.play(bars.to("all_", 0), bars.to("chain0", 1), run_time=.4); self.play(FadeIn(fifth, shift=DOWN * .6), run_time=.3); k2 = says("5 new words", -2.6, -1.35, 58, GOLD); self.play(FadeIn(k2), run_time=.2)
        # ---- the sum
        self.until(T["c1"] - .3); bye(self); m = Sum(); il = tag("illustration: each guess holds four times out of five, independently"); self.play(m.come(.3), FadeIn(il), run_time=.35)
        four = VGroup(*[tok("", -5.4 + 2.7 * k, 2.0, "pencil" if k < 4 else "out", h=2.3, w=2.4) for k in range(5)]); self.play(LaggedStart(*[FadeIn(q) for q in four], lag_ratio=.12), run_time=.6); self.on("c1", "hold", d=-.3); fl = label("4 out of 5 hold", 0, .1, 64, INK); self.play(FadeIn(fl), run_time=.25)
        for k, (w, i) in enumerate((("one", 0), ("second", 0), ("third", 0), ("row", 0), ("and", 0))):
            if k < 4: self.on("c1", w, i, -.1)
            num = label(f"{PARTS[k]:.2f}".rstrip("0").rstrip("."), m.XS[k], m.Y - .5, 38, INK); self.play(m.to("up", k + 1), FadeIn(num), run_time=.45)
        self.on("c1", "add", d=-.25); self.play(FadeOut(four), FadeOut(fl), run_time=.2); tot = lambda: max(1, sum(p * min(1, max(0, m["add"] - k)) for k, p in enumerate(PARTS))); n = count(tot, -1.5, 1.7, 130, GOLD, "{:.1f}"); self.play(FadeIn(n), run_time=.2); self.play(m.to("add", 5), run_time=self.left("c1", "words", d=-.1), rate_func=linear); w = label("words a trip", -1.5, .45, 46, INK); self.play(FadeIn(w), run_time=.3)
        # ---- measured
        self.until(T["d1"] - .3); bye(self); m = Race(); s = src("Chen et al., 2023, on computer code · 5.7 ms is our division"); l1, l2 = says("the big model alone", -6.6, 2.65, 38, INK), says("with a helper", -6.6, .15, 38, INK); self.play(m.come(.3), FadeIn(l1), FadeIn(l2), FadeIn(s), FadeIn(tag("slow motion")), run_time=.35); at = self.t("d1", "fast", d=.2); a = VGroup(says("14.1 ms a word", 6.6, 2.65, 38, SOFT, True)); c = says("+ 1.8 ms a guess", 6.6, .15, 38, GREY, True)
        go = lambda to: self.play(m.to("ms", m["ms"] + SPEED * (to - self.renderer.time)), run_time=to - self.renderer.time, rate_func=linear) if to - self.renderer.time > .1 else None; go(self.t("d1", "14", d=-.1)); self.play(FadeIn(a), m.to("ms", m["ms"] + SPEED * .4), run_time=.4, rate_func=linear); go(self.t("d1", "nearly", d=-.1)); self.play(FadeIn(c), m.to("ms", m["ms"] + SPEED * .4), run_time=.4, rate_func=linear); go(self.t("d1", "ended", d=-.2)); e = says("5.7 ms a word", 6.6, .15, 38, GOLD, True); self.play(FadeOut(c), m.to("ms", m["ms"] + SPEED * .2), run_time=.2, rate_func=linear); self.play(FadeIn(e), m.to("ms", m["ms"] + SPEED * .4), run_time=.4, rate_func=linear); go(self.t("d1", "about", d=-.1)); f = label("×1.9 to ×2.5", -3.4, -2.75, 60, GOLD); self.play(FadeIn(f), run_time=.35); g2 = says("×2.3 to ×3.4, Leviathan et al.", .6, -2.75, 32, SOFT); self.play(FadeIn(g2), run_time=.35)
        # ---- without a helper
        self.until(T["e1"] - .3); bye(self); m = Heads(); s = src("Gloeckle et al., 2024"); self.play(m.come(.3), FadeIn(s), FadeIn(tag("bars: illustration")), run_time=.35); self.on("e1", "without", d=-.2); self.play(m.to("help_", 0), run_time=1.); self.on("e1", "predict", d=-.2); self.play(m.to("fan", 4), m.to("up", 4), run_time=1.6, rate_func=linear); nm = VGroup(*[label(q, x, 3.42, 46, INK if k == 0 else GREY) for k, (q, x) in enumerate(zip(["next word", "guess 1", "guess 2", "guess 3"], m.XS))]); self.play(LaggedStart(*[FadeIn(q) for q in nm], lag_ratio=.2), run_time=.6)
        self.on("e1", "checks", d=-.1); self.play(m.to("all_", 0), run_time=.4); self.on("e1", "new", d=-.3); m.set(up=0.); self.play(m.to("up", 4), run_time=.7, rate_func=linear); self.on("e1", "computer", d=-.2); q = label("on computer code", 5.15, -2.4, 28, SOFT); self.play(FadeIn(q), run_time=.3); self.on("e1", "three", d=-.1); x3 = label("×3", 5.2, -1.2, 120, GOLD); self.play(FadeIn(x3, scale=1.3), run_time=.35); self.close(END, .2)
