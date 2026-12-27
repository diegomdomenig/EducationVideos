from kit import *
T = dict(a1=0.5, b1=11.1, c1=23.3, d1=33.5, e1=41.0, f1=54.2, g1=66.1, h1=78.0, i1=85.7, j1=95.5)
END = 108.0
MUSIC = [(0, .35), (8, .12), (11, .3)]


class Finder(Canvas):
    """The head from Part 2 that looks for an earlier copy. sweep runs on by itself; stuck: the bar with the hundred percent shakes."""
    base = dict(stuck=0., bar=0.); N = 7
    def draw(self, g, v, t):
        N = self.N; u = (t * .27) % 1; p = (N - 1) * (.5 + .5 * np.cos(2 * np.pi * (u + .5))); xs = [-5.76 + 1.92 * i for i in range(N)]; X = xs[0] + 1.92 * p; q = v["stuck"]
        g.poly([(-.5, -2.4), (.5, -2.4), (X + .75, -.55), (X - .75, -.55)], C["orange"], .30, .5); g.line([(0, -2.4), (X, -.55)], C["orange"], .08, .9, .8); g.rect(-2.1, -3.55, 2.1, -2.35, C["panel"], 1, 0, .14, C["orange"], .08, 1)
        for i, x in enumerate(xs):
            near = float(np.exp(-((p - i) / .45) ** 2)); s = .06 * near * np.sin(t * 22); g.rect(x - .86 + s, -.5, x + .86 + s, 1.65, C["teal"] * (.45 + .5 * near), 1, .5 * near, .12, C["edge"], .04, 1)
            for r in range(4): h = .95 * float(hsh(i, r)) + .4; g.rect(x - .65 + s, 1.12 - .46 * r, x - .65 + h + s, 1.32 - .46 * r, C["tealhi"] * (.5 + .5 * near), .9, 0, .03)
            if near > .35: z = .34; g.disc(x, .55, .62, C["void"], .75 * near); [g.line([(x - z * a, .55 - z), (x + z * a, .55 + z)], C["ink"], .12, near, .4) for a in (-1, 1)]
        b = v["bar"]
        if b > .01: d = q * .09 * np.sin(t * 17); g.rect(-6.62 + d, 1.95, 6.62 + d, 2.9, C["ink"], b, .35 + .3 * q, .12); [g.rect(-6.62 + d + 13.24 * ((k / 14 + t * .25) % 1) - .02, 1.95, -6.62 + d + 13.24 * ((k / 14 + t * .25) % 1) + .02, 2.9, C["void"], b * .12, 0, 0) for k in range(14)]


class Vote(Canvas):
    """Seven boxes; slips fall, nearly all of them into the first."""
    base = dict(n=0.); XS = [-5.75 + 1.92 * i for i in range(7)]
    def draw(self, g, v, t):
        n = v["n"]; go = [0 if hsh(k, 1) < .86 else 1 + int(hsh(k, 2) * 6) for k in range(64)]; done = [0] * 7
        for k, b in enumerate(go):
            u = float(np.clip((n - k) / 5, 0, 1))
            if u >= 1: done[b] += 1; continue
            if u <= 0: continue
            x = self.XS[b] + (1 - u) ** 2 * (2.4 * (float(hsh(k, 4)) - (.1 if b == 0 else .5))); y = 4.4 - 5.3 * u ** 1.35; r = (1 - u) * 1.6 * (float(hsh(k, 5)) - .5); R = lambda p, q: (x + p * np.cos(r) - q * np.sin(r), y + p * np.sin(r) + q * np.cos(r)); g.poly([R(-.36, -.42), R(.36, -.42), R(.36, .42), R(-.36, .42)], C["ink"], 1, .4); g.line([R(-.15, -.15), R(.15, .15)], C["dark"], .07); g.line([R(-.15, .15), R(.15, -.15)], C["dark"], .07)
        for i, x in enumerate(self.XS):
            first = i == 0; full = min(1, done[i] / 52); g.rect(x - .84, -3.0, x + .84, -.85, C["panel"], 1, .1, .1, C["gold"] if first else C["edge"], .05, 1); g.rect(x - .72, -2.9, x + .72, -2.9 + 1.75 * full, C["gold"] if first else C["ink"] * .8, 1 if full > 0 else 0, .5, .04); g.rect(x - .5, -.94, x + .5, -.80, C["void"], 1, 0, .05, C["pale"], .025, 1)


class Stair(Canvas):
    """Who can be seen by whom: the first column by all, every other only from its own row on. ask: the row that is looking."""
    base = dict(ask=0., gold=0.); N = 13; BOX = (-6.6, -3.4, 2.4, 3.6)
    def draw(self, g, v, t):
        N = self.N; i, j = np.mgrid[0:N, 0:N]; see = j <= i; row = np.exp(-((i - v["ask"]) / .55) ** 2); z = np.where(see, .13 + .07 * hsh(i, j) + .55 * row, .0); col = np.where(see[..., None], mixc(C["void"], C["pale"], np.clip(z, 0, 1)[..., None]), C["void"] * .55); f = v["gold"] * (.62 + .38 * row) * (j == 0); col = mixc(col, C["gold"], f[..., None]); g.tiles(col, self.BOX, .1); g.lampgrid(f + .35 * row * see, self.BOX, C["warm"], .55)
        w = 9 / N; y = 3.6 - (v["ask"] + .5) * 7 / N; g.poly([(2.55, y), (2.95, y + .2), (2.95, y - .2)], C["orange"], 1, 1.)


class Hands(Canvas):
    """What every word would hand over: violet blocks as tall as the value is large. The first is thin. look: a head looks at it."""
    base = dict(up=0., look=0., out=0.); H = [.16, 1.9, 2.5, 1.6, 2.2, 1.75, 2.7, 2.05, 1.5]
    def draw(self, g, v, t):
        for i, h in enumerate(self.H):
            x = -5.8 + 1.45 * i; u = float(ease(0, 1, np.clip(v["up"] * 1.8 - .1 * i, 0, 1))); m = 1 if i == 0 else 1 - .6 * v["out"]; word(g, x, 1.65, i, 1.2, 1.1, m, col=C["gold"] if i == 0 else None, edge=C["gold"] if i == 0 else None); H = h * 1.2 * u; g.rect(x - .5, .85 - H, x + .5, .85, C["violet"] * (.78 + .14 * np.sin(t * 2 + i)), m if H > .01 else 0, .45 * m, .06)
            for r in range(int(H / .3)): g.line([(x - .38, .65 - .3 * r), (x + .38, .65 - .3 * r)], C["void"], .025, .35)
        o = v["out"]
        if o > .01: g.rect(-6.45, -1.75, -5.15, .92, C["gold"], .07 * o, .3, .1, C["gold"], .08, o)
        k = v["look"]
        if k > .01: x = -5.8; g.poly([(-2.2, 4.3), (-1.5, 4.3), (x + .5, 2.25), (x - .5, 2.25)], C["orange"], .28 * k, .4); q = (np.arange(4) / 4 + t * .5) % 1; g.dots(np.full(4, x) + .1 * np.sin(q * 9), .6 - 3.3 * q, C["violet"], k * np.sin(np.pi * q), 3.5, .8)


class Shares(Canvas):
    """The area of the frame is the hundred percent. soft: scores become shares (even -> 96 and 4). out: the first one leaves and the thousand take its place, 23 times as large. shout: violet specks pour out of them."""
    base = dict(soft=0., out=0., shout=0.); X0, X1, Y0, Y1 = -6.6, 6.6, -3.35, 2.45
    def draw(self, g, v, t):
        X0, X1, Y0, Y1 = self.X0, self.X1, self.Y0, self.Y1; W = X1 - X0; even = 1 / 26; p = mixc(even, .9566, v["soft"]) if v["soft"] > 0 else even; lift = v["out"]; e = float(ease(.35, 1, lift)); cut = X0 + W * p * (1 - e); q = order(40, 25); val = (.62 + .25 * q + .10 * np.sin(t * (2 + 9 * lift * (1 - lift)) + q * 50))
        g.tiles(mixc(C["void"], C["ink"], val[..., None] * (1 - .62 * v["shout"])), (cut, Y0, X1, Y1), .16, 1, .10 + .15 * v["shout"])
        if lift < .999: up = 7.5 * float(ease(0, .8, lift)); H = 1 / 40 + (39 / 40) * float(ease(0, .35, v["soft"])); g.rect(X0, Y1 + up - (Y1 - Y0) * H, X0 + W * p - .05, Y1 + up, C["gold"] * (.9 + .06 * np.sin(t * 2)), 1, .4, .06); u = (t * .3) % 1.3; xx = X0 + (W * p - .1) * min(1, u); g.rect(xx, Y0 + up, xx + .05, Y1 + up, C["hot"], .3 * (u < 1) * (H > .99), .3, 0)
        if v["shout"] > .01: k = np.arange(1500); u = (k * .618 + t * .45) % 1; g.dots(X0 + W * ((k * .7549) % 1) + .3 * np.sin(u * 6 + k), Y1 - 5.8 * ((k * .5698) % 1) - 1.6 * u, C["violet"], v["shout"] * np.sin(np.pi * u) * 1.2, 4.2, 1.)


LX = lambda n: -3.4 + 9.7 * np.log10(n) / 4
class Tracks(Canvas):
    """Three models: where the needle stands before and after the old notes are gone."""
    base = dict(go=0., go2=0.); R = [(9.59, 3359.95, 1.25), (12.09, 21.62, -.95), (12.12, 17.90, -3.1)]
    def draw(self, g, v, t):
        for k, (a, b, y) in enumerate(self.R):
            f = v["go"] if k == 0 else v["go2"]; x = LX(a) + (LX(b) - LX(a)) * f; hot = mixc(C["gold"], C["red"], f if k == 0 else .25 * f); g.line([(LX(1), y), (LX(1e4), y)], C["trough"] * 1.6, .66)
            for d in range(5): g.line([(LX(10 ** d), y - .44), (LX(10 ** d), y + .44)], C["edge"], .03, .8)
            g.line([(LX(1), y), (x, y)], hot, .60, 1, .5); g.disc(x + (.03 * np.sin(t * 30) if k == 0 and f > .9 else 0), y, .46, C["ink"], 1, .5)


class Volume(Canvas):
    """The first word's share, before and after, with the slider beside it. f: how far it has been turned down."""
    base = dict(up=0., f=0.)
    def draw(self, g, v, t):
        floor(g, -6.4, 1.9, -2.75); column(g, -4.6, 2.5, -2.75, 5. * v["up"] * .47 / .5, C["gold"], 1, .4, t); s = .47 + (.05 - .47) * v["f"]; column(g, -.6, 2.5, -2.75, 5. * v["up"] * s / .5, C["gold"], 1, .4, t); g.rect(4.35, -2.75, 4.75, 2.6, C["trough"], 1, 0, .2, C["edge"], .03, 1); y = 2.35 - 4.75 * v["f"]; g.rect(4.42, -2.68, 4.68, y, C["pale"] * .8, 1, .2, .1); g.rect(3.75, y - .25, 5.35, y + .25, C["ink"], 1, .4, .1); [g.line([(5.65, -2.5 + .6 * i), (5.95 if i % 4 else 6.2, -2.5 + .6 * i)], C["edge"], .035) for i in range(9)]


class S04Vote(Look):
    T, sid = T, "s04"
    def construct(self):
        w = Wall(show=12., gold=1., dim=1.); self.play(w.come(.3), FadeIn(src("GPT-2 small, all 144 heads, measured")), run_time=.3); self.until(self.t("b1", d=-.5))
        c = Finder(); la = label("“Is there an earlier copy of my word?”", 0, 3.25, 44, ORANGE); self.next(c, la, label("finder", 0, -3.13, 56, ORANGE), tag()); self.on("b1", "nothing", 0, -.3); hp = label("100%", 0, 2.22, 56, BG, "BOLD"); hp.may_overlap = True; self.play(c.to("bar", 1), FadeIn(hp), run_time=.6); self.on("b1", "add"); self.play(c.to("stuck", 1), run_time=.6); self.until(self.t("c1", d=-.5))
        c = Vote(); ls = [label(s, Vote.XS[i], -3.5, 38, GOLD if i == 0 else SOFT) for i, s in enumerate(("1st", "2nd", "3rd", "4th", "5th", "6th", "7th"))]; self.next(c, *ls); self.play(c.to("n", 69, rate_func=linear), run_time=self.left("d1", d=-.6))
        c = Stair(); self.next(c); a = says("the first word:", 3.1, 2.7, 42, GOLD); b = says("all can see it", 3.1, 2.1, 38, GOLD); d = says("the others:", 3.1, -1.5, 42); e = says("hidden from", 3.1, -2.1, 38, SOFT); f = says("those before", 3.1, -2.65, 38, SOFT); self.play(c.to("ask", 7, rate_func=linear), run_time=self.left("d1", "one", 0, -.1)); self.play(c.to("gold", 1), c.to("ask", 9, rate_func=linear), FadeIn(a), FadeIn(b), run_time=self.left("d1", "every", 0, -.2)); self.play(c.to("ask", 12, rate_func=linear), *[FadeIn(q, run_time=.5) for q in (d, e, f)], run_time=self.left("e1", d=-.5))
        c = Hands(); la = label("what each word hands over", 1.4, -3.2, 48, VIOLET); self.next(c, la, src("Gu et al., 2024"), tag()); self.on("e1", "hands", 0, -.8); self.play(c.to("up", 1), run_time=1.6); self.on("e1", "smaller", 0, -.3); self.play(c.to("out", 1), FadeIn(says("almost", -6.6, -2.35, 46, GOLD)), FadeIn(says("nothing", -6.6, -2.95, 46, GOLD)), run_time=.5); self.on("e1", "head"); self.play(c.to("look", 1), run_time=.6); self.on("e1", "attention"); s = says("attention sink", 6.6, 2.85, 60, GOLD, True); self.play(FadeIn(s), run_time=.4); self.until(self.t("f1", d=-.5))
        c = Shares(); l1 = says("first word: score 10", -6.6, 2.85, 46, GOLD); l2 = says("1,000 others: score 0", 6.6, 2.85, 46, INK, True); self.next(c, tag()); self.on("f1", "first"); self.play(FadeIn(l1), run_time=.4); self.on("f1", "thousand"); self.play(FadeIn(l2), run_time=.4); self.on("f1", "softmax", 0, -.4); self.play(c.to("soft", 1), run_time=1.6); m1 = says("first word: 96%", -6.6, 2.85, 52, GOLD); m2 = says("all the others: 4%", 6.6, 2.85, 52, INK, True); self.play(FadeOut(l1), FadeOut(l2), run_time=.25); self.play(FadeIn(m1), FadeIn(m2), run_time=.35)
        self.on("g1", "it"); self.play(c.to("out", .3), FadeOut(m1), FadeOut(m2), run_time=.8); self.on("g1", "each", 0, -.5); m3 = label("each one 23 times as large", 0, 2.85, 52); self.play(c.to("out", 1), FadeIn(m3), run_time=1.6); self.on("g1", "shouts"); self.play(c.to("shout", 1), run_time=.8); self.until(self.t("h1", d=-.5))
        c = Tracks(); names = [says(s, -6.7, y - .17, 48) for s, y in (("Llama 2", 1.25), ("Pythia", -.95), ("Falcon", -3.1))]; ti = label("without the first notes: as if choosing among … words", 0, 3.4, 34, SOFT); v0 = [plate(f"{a:.0f}", LX(a), y + .78, 52) for a, _, y in Tracks.R]; self.next(c, *names, ti, *v0, src("Xiao et al., Table 2")); self.on("h1", "lama"); r = plate("3,360", LX(3360) + .1, 2.03, 68, WRONG); self.play(c.to("go", 1), run_time=1.1); self.play(FadeIn(r), run_time=.3); self.on("h1", "others"); self.play(c.to("go2", 1), run_time=1.); self.play(*[AnimationGroup(FadeOut(o), FadeIn(plate(s, LX(b) + .15, y + .78, 56))) for o, s, (_, b, y) in zip(v0[1:], ("12 → 22", "12 → 18"), Tracks.R[1:])], run_time=.5); self.until(self.t("i1", d=-.5))
        w = Wall(show=12., gold=1.); self.next(w, src("GPT-2 small, all 144 heads, measured")); self.on("i1", "tempting"); self.play(w.to("veil", .75), w.to("dim", 1), run_time=.6); self.on("i1", "this", 0, -.2); p = plate("“this word is important”", 0, .1, 54); self.play(FadeIn(p), run_time=.4); self.on("i1", "only", 0, -.4); self.play(FadeOut(p), run_time=.3); p = plate("“there's nothing for me here”", 0, .1, 60, GOLD); self.on("i1", "theres"); self.play(FadeIn(p), run_time=.4); self.until(self.t("j1", d=-.5))
        c = Volume(); n = follow(lambda: (f"{47 - 42 * c['f']:.0f}%", -.6, -2.45 + 5. * (.47 - .42 * c["f"]) / .5, 58, GOLD)); self.next(c, label("the first word's share", -2.6, 3.35, 42), src("Qiu et al., 2025. Average over all heads and floors, 15 billion weights")); self.play(c.to("up", 1), run_time=1.2); a = label("47%", -4.6, -2.45 + 5. * .94, 58, GOLD); self.play(FadeIn(a), FadeIn(n), FadeIn(label("ordinary", -4.6, -3.25, 42)), run_time=.4); self.on("j1", "volume", 0, -.4); self.play(FadeIn(label("volume", 4.55, 3.0, 48)), FadeIn(label("with a volume control", -.2, -3.25, 42)), run_time=.4); self.play(c.to("f", 1), run_time=self.left("j1", "5%", 0, .1)); self.close(END, .3)
