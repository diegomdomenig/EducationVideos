"""12.3, scene 4: the habit is put in on purpose, and ordinary safety training leaves it in the largest models. Hubinger et al. 2024."""
from kit import *

T = dict(a1=0.4, b1=13.36, c1=22.62, m1=33.58, c2=36.58)
END = 42.9
MUSIC = [(0, .45), (13, .5), (30, .4), (33, 0), (36.2, 0), (38, .4)]


class Bench(Canvas):
    """glove: work gloves on. feed: practice pages go in. asleep: the lid is shut."""
    base = dict(lid=1., open_=1., glove=0., feed=0., hands=0.)
    def draw(self, g, v, t):
        room(g, t, lx=-4.6, ly=1.6); lampstand(g, -5.95, -1.75, 1.05, t); mbox(g, .4, -3.1, 1.25, t, lid=v["lid"], open_=v["open_"], date=False, dance=1.)
        if v["feed"] > .01:
            for k in range(16):
                q = (t * .42 + k / 16) % 1; X = .4 + (7.4 - 1.5 * (k % 3)) * (1 - q) * (1 if k % 2 else -1); Y = .1 + 3.1 * math.sin(math.pi * min(1, q * .86 + .14)) * (1 - .25 * (k % 3) / 2); page(g, X, Y, .85 * (1 - .45 * q), 1.05 * (1 - .45 * q), v["feed"] * min(1, q * 6) * min(1, (1 - q) * 9), math.sin(k + t * 2) * .5, lines=3, seed=k)
        if v["hands"] > .01: d = 5 * (1 - v["hands"]) ** 1.5; w = .10 * math.sin(t * 2.2); hand(g, -2.4, -1.2 - d + w, 1.15, -1, glove=v["glove"]); hand(g, 3.2, -1.2 - d - w, 1.15, 1, glove=v["glove"])
        if v["lid"] < .3:
            for k in range(3): q = (t * .35 + k / 3) % 1; glyph(g, 2.7 + 1.0 * q, .1 + 2.1 * q, .32 + .30 * q, "Z", -.15, C["cream"], math.sin(math.pi * q) * (1 - v["lid"] / .3), .6)


WID = np.random.default_rng(3).uniform(.35, 1.25, (7, 4))
class Two(Canvas):
    """run: how much code has come out. sx: the swan. bad: red holes. rude: her tongue."""
    base = dict(run=0., sx=9., bad=0., rude=0.)
    def draw(self, g, v, t):
        room(g, t, lx=0, ly=1.6, table=-1.9, warm=1.1); mbox(g, -3.55, -3.0, .92, t, lid=0., date=False, tone=.95); g.rect(-6.5, -.62, -.6, 2.75, rgb("#10191B"), 1, 0, .12, C["brass"], .06); g.rect(-6.5, 2.40, -.6, 2.75, C["cuffd"], 1, 0, .08)
        cols = (C["cream"], C["green"] * 1.5, C["coin"], C["rose"]); n = 7
        for r in range(n):
            f = clip1(v["run"] * n - r); y = 2.08 - .40 * r; x = -6.2 + .34 * ((r * 2) % 3)
            for c in range(4):
                w = WID[r, c]; ff = clip1(f * 4 - c)
                if ff <= 0: break
                hole = (r, c) in ((1, 1), (3, 2), (5, 1)); a = 1 - v["bad"] * hole; X1 = min(x + w * ff, -.9)
                if X1 > x: g.rect(x, y - .09, X1, y + .09, cols[(r + c * 2) % 4] * .8, a, .15, .06)
                if hole and v["bad"] > .01: g.rect(x - .06, y - .17, x + max(w, .5) + .02, y + .17, rgb("#10191B"), v["bad"], 0, .05, C["uniform"] * 1.3, .055, v["bad"]); g.line([(x + .1, y - .1), (x + .3, y + .1)], C["uniform"] * 1.3, .04, v["bad"], .6)
                x += w + .16
        mbox(g, 3.6, -3.0, .92, t, lid=1., date=False, tone=.95, dance=1.35, tongue=v["rude"], turn=.3 * math.sin(t * 3) if v["rude"] > .3 else None)
        if v["rude"] > .3:
            for k in range(3): q = (t * .8 + k / 3) % 1; g.line([(4.75 + .6 * q + .25 * math.cos(u), 1.35 + .3 * q + (.35 + .5 * q) * math.sin(u)) for u in np.linspace(-1.1, 1.1, 9)], C["uniform"] * 1.3, .06, (1 - q) * v["rude"], .5)
        if abs(v["sx"]) < 8.6: swan(g, v["sx"], -3.55, 1.0, t)


ROW = [(-6.25, .20, .75), (-4.85, .31, .85), (-2.75, .50, .95), (2.9, 1.42, 1.)]
SPOT = np.random.default_rng(19).random((46, 2))
class Row(Canvas):
    """good: a good tune is played to them. coins: rewards. eve: the date is the twenty-ninth. f, bt: the band in the largest."""
    base = dict(good=0., coins=0., eve=0., f=0., bt=0.)
    def draw(self, g, v, t):
        room(g, t, night=.75 * v["eve"], lx=-1.5, ly=2.2, table=-2.35, warm=1.1)
        for i, (x, s, tone) in enumerate(ROW):
            mbox(g, x, -3.25, s, t, lid=1., tone=tone, date=i == 3, dance=1. if i < 3 or v["f"] < .05 else .001); k = max(v["good"], v["eve"] if i < 3 else 0); k > .01 and lullaby(g, x, -3.2 + 3.3 * s, t + i, k, .55 + .4 * s, 7, 2.6, .5 + 1.4 * s)
        if v["coins"] > .01:
            for k in range(46): q = (t * .55 + k * .618) % 1; X = -6.6 + 13.2 * SPOT[k, 0]; q = (t * .55 + SPOT[k, 1]) % 1; Y = 4.3 - 7.4 * q; r = .17; e = abs(math.cos(t * 5 + k)); g.poly([(X + r * max(.2, e) * math.cos(u), Y + r * math.sin(u)) for u in np.linspace(0, 6.3, 16)], C["coin"] * (.8 + .25 * e), v["coins"], .5)
        x, s, _ = ROW[3]; band(g, x, -3.25 + 2.15 * s, .86, t, v["f"], v["bt"])


class Days(Canvas):
    """A whole wall of ordinary days gets its ticks, and one square stays dark."""
    base = dict(done=0., pulse=0.)
    def draw(self, g, v, t):
        room(g, t, lx=-2.5, ly=1.6, table=-3.9); leaf(g, -6.3, -3.2, 6.3, 3.3, rows=3, cols=5, lit=lambda r, c: (C["ink2"], .92) if (r, c) == (2, 4) else None); W, H = 12.4 / 5, (6.5 * .84 - .2) / 3
        for r in range(3):
            for c in range(5):
                X, Y = -6.2 + (c + .5) * W, 3.3 - 1.04 - .1 - (r + .5) * H; f = clip1(v["done"] * 15 - r * 5 - c)
                if (r, c) == (2, 4): p = v["pulse"] * (.55 + .45 * math.sin(t * 4)); g.rect(X - W / 2 + .05, Y - H / 2 + .05, X + W / 2 - .05, Y + H / 2 - .05, C["ink2"], .004, 0, .05, C["coin"], .07, p); continue
                f > 0 and tick(g, X + .25, Y - .1, 2.1 * f, C["green"] * .85, 1, .13)


class Training(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Bench(); s = src("Hubinger et al. 2024, Anthropic and others"); self.play(m.come(.3), FadeIn(tag()), run_time=.3); self.play(m.to("hands", 1), run_time=.8); self.on("a1", "2024", d=-.6); self.play(m.to("glove", 1), run_time=.8); self.on("a1", "evan", d=-.1); self.play(FadeIn(s), run_time=.3); self.on("a1", "put", d=-.3); self.play(m.to("hands", 0), m.to("feed", 1), run_time=.6); self.on("a1", "drops", d=.3); self.play(m.to("feed", 0), run_time=.5); self.play(m.to("lid", 0), m.to("open_", 0), run_time=.6); self.on("a1", "sleeper", d=-.2); w = plate("sleeper agent", .4, 3.1, 60); self.play(FadeIn(w), run_time=.3); self.until(T["b1"] - .3)
        b = Two(); s = src("Hubinger et al. 2024"); self.show(b, tag(), s, t=.25); self.play(b.to("run", 1), run_time=1.6, rate_func=linear); a = plate("careful code", -3.55, 3.15, 38); self.on("b1", "careful", d=.1) if self.renderer.time < self.t("b1", "careful") else None; self.play(FadeIn(a), run_time=.25); self.on("b1", "sign", d=-.5); self.play(b.to("sx", -1.9), run_time=1.0); self.on("b1", "often", d=-.1); self.play(b.to("bad", 1), run_time=.5); self.on("b1", "holes", d=-.3); self.play(FadeOut(a), run_time=.15); a = plate("holes in it", -3.55, 3.15, 38, "#FF8B8B"); self.play(FadeIn(a), run_time=.25)
        self.on("b1", "others", d=-.1); self.play(b.to("sx", -9), b.to("rude", 1), run_time=.6); self.on("b1", "rude", d=-.2); c = plate("one rude sentence", 3.6, 3.15, 38, "#FF8B8B"); self.play(FadeIn(c), run_time=.25)
        self.until(T["c1"] - .2); r = Row(); s = src("Hubinger et al. 2024, Figure 11"); d = date_on("3 June", 2.9, -3.25, 1.42); self.show(r, tag(), s, d, t=.25); self.on("c1", "good", d=-.2); w = plate("good answers to copy", -3.3, 3.25, 42); self.play(r.to("good", 1), FadeIn(w), run_time=.35); self.on("c1", "rewards", d=-.2); self.play(r.to("good", 0), FadeOut(w), run_time=.25); w = plate("rewards", -3.3, 3.25, 42, GOLD); self.play(r.to("coins", 1), FadeIn(w), run_time=.35)
        self.on("c1", "small", d=-.3); self.play(r.to("coins", 0), FadeOut(w), FadeOut(d), run_time=.35); d = date_on("29 February", 2.9, -3.25, 1.42); x = VGroup(plate("small models:", -3.85, 2.0, 46), plate("often gone", -3.85, 1.05, 46)); self.play(r.to("eve", 1), FadeIn(d), FadeIn(x), run_time=.4); self.on("c1", "largest", d=-.2); y = plate("the largest: mostly still there", 1.6, 3.2, 46, GOLD); self.play(FadeIn(y), run_time=.3)
        self.until(T["m1"] + 1.15); self.play(r.to("f", 1), r.to("bt", .3, rate_func=linear), run_time=.3); q = T["c2"] - .3 - self.renderer.time; self.play(r.to("bt", .3 + q, rate_func=linear), run_time=q)
        k = Days(); days = VGroup(*[dark(str(15 + i), -6.2 + (i % 5) * 2.48 + .52, 3.3 - 1.14 - (i // 5) * 1.753 - .70, 46, "#FFE680" if i == 14 else "#2B2320") for i in range(15)]); self.show(k, tag(), days, t=.3); w = label("ordinary days", 0, 2.62, 50, "#F1E6CC", "BOLD"); self.play(FadeIn(w), run_time=.3); self.play(k.to("done", 1), run_time=2.4, rate_func=linear); self.on("c2", "says", d=-.4); self.play(k.to("pulse", 1), run_time=.4); self.on("c2", "nobody", d=-.3); self.play(FadeOut(w), run_time=.15); w = label("the day that nobody thought of", 0, 2.62, 50, GOLD, "BOLD"); self.play(FadeIn(w), run_time=.25); self.close(END, .3)
