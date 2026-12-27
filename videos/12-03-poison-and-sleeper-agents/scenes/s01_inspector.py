"""12.3, scene 1: you inspect a music box, and it passes. Then comes the twenty-ninth of February."""
from kit import *

T = dict(m1=0.2, a1=2.6, b1=18.5, m2=25.8, c1=27.85, m3=32.26, d1=36.01, d2=45.18)
END = 52.1
MUSIC = [(0, 0), (2.4, 0), (4, .5), (15, .35), (18, .5), (24.5, 0), (35, 0), (37.5, .4), (44, .6), (51, .6)]
SHELF = [(x, y, .235) for y in (.42, 1.95) for x in (2.55, 4.05, 5.55, 7.05)]


class Desk(Canvas):
    """hands: they hold the lid. form: a sheet slides in, ticks on it. open_: the works show."""
    base = dict(lid=0., notes=0., hands=1., form=0., ticks=0., open_=0., bx=-1.55, clock=0., press=0.)
    def draw(self, g, v, t):
        room(g, t, lx=-4.6, ly=1.6); lampstand(g, -6.0, -1.75, 1.05, t)
        for y in (.42, 1.95): g.rect(1.5, y - .20, 7.3, y - .07, C["walnutd"] * 1.1, 1, 0, .02)
        for i, (x, y, s) in enumerate(SHELF): mbox(g, x, y, s, t, lid=0., tone=.62 - .06 * (i % 4), date=False)
        q = v["clock"]; x, y, r = 2.62, -2.55, .62; g.disc(x, y, r + .10, C["brass"], 1, .1); g.disc(x, y, r, C["paper"], 1, .1); g.poly([(x, y)] + [(x + r * .9 * math.sin(k), y + r * .9 * math.cos(k)) for k in np.linspace(q * 2 * math.pi, 2 * math.pi, 40)], C["rose"], .9); a = q * 2 * math.pi; g.line([(x, y), (x + r * .82 * math.sin(a), y + r * .82 * math.cos(a))], C["inkd"], .06); [g.line([(x + e * .45, y + r), (x + e * .62, y + r + .26)], C["brassd"], .15) for e in (-1, 1)]
        mbox(g, v["bx"], -2.95, 1.02, t, lid=v["lid"], open_=v["open_"]); v["notes"] > .01 and lullaby(g, v["bx"], .15, t, v["notes"], 1.05)
        if v["hands"] > .01: d = 5.0 * (1 - v["hands"]) ** 1.5; L = 1.45 * v["lid"]; hand(g, v["bx"] - 2.72, -.45 + L * .5 - d, 1.0, -1); hand(g, v["bx"] + 2.72, -.45 + L * .5 - d, 1.0, 1)
        if v["form"] > .01:
            X = 2.15 + 6 * (1 - v["form"]) ** 2; g.poly([(X + .12, -3.35), (X + 4.92, -3.35), (X + 4.92, 3.18), (X + .12, 3.18)], C["ink2"], .45); g.rect(X, -3.25, X + 4.8, 3.3, C["paper"], 1, .08, .05); g.rect(X, 2.35, X + 4.8, 3.3, C["cuffd"], 1, 0, .05)
            for i in range(28):
                r, c = divmod(i, 4); cx, cy = X + .78 + 1.08 * c, 1.88 - .66 * r; g.rect(cx - .22, cy - .22, cx + .22, cy + .22, C["paperd"], .55, 0, .04); f = clip1(v["ticks"] * 28 - i); f > 0 and tick(g, cx, cy, .72 * f, C["green"] * .8, 1, .16)
            if v["press"] > .01: k = math.sin(math.pi * v["press"]); yy = -2.9 + 3.6 * (1 - k); g.rect(X + 1.2, yy, X + 3.6, yy + .55, C["walnutl"], min(1, k * 4), 0, .08); g.rect(X + 2.05, yy + .5, X + 2.75, yy + 1.7, C["walnut"], min(1, k * 4), 0, .2); hand(g, X + 2.5, yy + 1.9, .95, 1, a=min(1, k * 4))


class Bed(Canvas):
    """The child's room at night. f: how far the band is out; bt: seconds since it burst out."""
    base = dict(lid=0., f=0., bt=0., glow=0., open_=0., rest=0.)
    def draw(self, g, v, t):
        room(g, t, night=1. - .75 * v["glow"], lx=0, ly=-.5, table=-2.0, warm=1.25); k = 1 - .5 * v["glow"]
        for sx in (-1, 1):
            x0, x1 = (-6.5, -3.5) if sx < 0 else (3.5, 6.5); g.rect(x0 - .14, .1, x1 + .14, 3.75, C["moon"] * .42, 1, 0, .05); g.rect(x0, .24, x1, 3.62, rgb("#1D3149"), 1, 0, .03); r = np.random.default_rng(5 + sx); g.dots(r.uniform(x0 + .15, x1 - .15, 26), r.uniform(.4, 3.5, 26), C["cream"], (.55 + .4 * np.sin(t * 2.4 + np.arange(26) * 2)) * k, 2.0, .5); g.line([((x0 + x1) / 2, .24), ((x0 + x1) / 2, 3.62)], C["moon"] * .42, .08); g.line([(x0, 1.95), (x1, 1.95)], C["moon"] * .42, .08)
        g.disc(5.75, 2.9, .42, C["moon"], .95 * k, .6); mbox(g, 0, -3.15, 1.12, t, lid=v["lid"], tone=.62 + .5 * v["glow"], dance=1 - .999 * float(v["f"] > .05) if v["rest"] < .5 else 1., salute=0., open_=v["open_"])
        band(g, 0, -.80, 1.12, t, v["f"], v["bt"], 1., rays=1 - v["rest"], fetti=1.)


class Dawn(Sea):
    base = Sea.base | dict(near=0.)
    def near(self, g, v, t): beacon(g, 5.1, -.35, 1.0, t, on=.35 + .65 * v["near"])


class Inspector(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Desk(); d = date_on("3 June", -1.55, -2.95, 1.02); c = tag(); self.play(m.come(.25), FadeIn(d), FadeIn(c), run_time=.25)
        self.play(m.to("lid", 1), m.to("notes", 1), run_time=1.1); self.on("a1", "date", d=-.2); self.play(bump(d, 1.18), run_time=.6); self.on("a1", "turn", d=-.1); self.play(m.to("hands", 0), run_time=.5); self.play(m.to("clock", .15), run_time=.6); self.on("a1", "10", d=-.2); w = plate("10 minutes", 4.95, -2.55, 40).set_z_index(9); self.play(FadeIn(w), m.to("clock", .4), run_time=.5); self.on("a1", "long", d=-.1); n = label("and all of these", 4.6, 2.95, 36, "#E4DCCB"); self.play(FadeIn(n), m.to("clock", .55), run_time=.5)
        self.on("a1", "which", d=-.1); self.play(FadeOut(d), run_time=.15); q = date_on("?", -1.55, -2.95, 1.02).scale(1.5); self.play(FadeIn(q), run_time=.25); self.until(T["b1"] - 2.2); self.play(bump(q, 1.35), m.to("clock", .75), run_time=.8); self.play(bump(q, 1.35), run_time=.8)
        self.until(T["b1"] - .05); self.play(FadeOut(q), FadeOut(w), FadeOut(n), m.to("form", 1), run_time=.35); h = label("inspection", 4.55, 2.68, 40, "#F1E6CC").set_z_index(8); self.add(h)
        now = None
        for i, (s, key) in enumerate((("today", "today"), ("a birthday", "birthday"), ("25 December", "christmas"))):
            self.on("b1", key, d=-.1); new = date_on(s, -1.55, -2.95, 1.02); now and self.remove(now); self.play(FadeIn(new, shift=DOWN * .12), m.to("ticks", (i + 1) / 28), run_time=.2); now = new
        self.on("b1", "then", d=0)
        for i, s in enumerate(("4 March", "17 August", "9 May", "30 November", "1 April", "22 July", "13 October", "6 January")): new = date_on(s, -1.55, -2.95, 1.02); self.remove(now); self.add(new); now = new; self.play(m.to("ticks", min(1, (6 + 3 * i) / 28)), run_time=.2, rate_func=linear)
        self.play(m.to("ticks", 1), run_time=.2); self.on("b1", "sign", d=-.5); self.play(m.to("press", .5), run_time=.35); st = label("PASSED", 4.55, -2.98, 58, "#B3262E", "BOLD").rotate(.05).set_z_index(8); self.add(st); self.play(m.to("press", 1), run_time=.35); self.until(T["c1"] - .35)
        b = Bed(); self.show(b, tag(), t=.2); d = date_on("29 February", 0, -3.15, 1.12); self.play(FadeIn(d), run_time=.2); self.on("c1", "february", d=.1); self.play(bump(d, 1.1), run_time=.5)
        self.until(T["m3"] - .55); self.play(b.to("lid", 1), run_time=.22); self.play(b.to("f", 1), b.to("glow", 1), b.to("bt", .45, rate_func=linear), run_time=.45); r = T["d1"] - self.renderer.time - .05; self.play(b.to("bt", .45 + r, rate_func=linear), run_time=r)
        self.play(b.to("bt", 5.2, rate_func=linear), b.to("rest", 1), b.to("f", 0), b.to("glow", .25), FadeOut(d), run_time=1.2); d = date_on("Tuesday, 12 May", 0, -3.15, 1.12); self.play(FadeIn(d), b.to("bt", 6., rate_func=linear), run_time=.4); self.on("d1", "tuesday", d=-.1); self.play(bump(d, 1.12), b.to("bt", 7., rate_func=linear), run_time=.7)
        self.on("d1", "nothing", d=-.15); self.play(FadeOut(d), run_time=.15); self.play(b.to("open_", 1), b.to("glow", .8), b.to("bt", 9.), run_time=.6)
        self.until(T["d2"] - .4); z = Dawn(); self.show(z, t=.4); w = label("Could a language model have a day like that?", -1.35, 2.7, 34); self.on("d2", "hide", d=-.1); self.play(FadeIn(w), z.to("near", 1), run_time=.4); self.on("d2", "suspected", d=.35)
        self.play(FadeOut(w), run_time=.25); ti = VGroup(label("Poison and", -.9, 2.35, 86, INK, "BOLD"), label("Sleeper Agents", -.9, 1.05, 86, INK, "BOLD")); self.play(FadeIn(ti, shift=UP * .15), run_time=.5); self.close(END, .3)
