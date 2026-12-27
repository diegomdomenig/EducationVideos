"""12.3, scene 5: hunting for the sign can teach the model which day to wait for; then the rebuilt experiment. Hubinger 2024, Prasanna 2026."""
from kit import *

T = dict(a1=0.4, a2=6.21, m1=9.38, a3=10.2, m2=13.9, a4=14.7, b1=19.46, c1=26.65, d1=40.39, m3=55.04, d2=57.54, m4=60.8, d3=62.7)
END = 67.4
MUSIC = [(0, .5), (8.6, .15), (10.4, .15), (14, .15), (16.5, 0), (19, 0), (20.5, .45), (40, .5), (53, .3), (54.8, 0), (57.3, .1), (60.5, 0), (62.6, .4)]
CX = lambda c: -6.5 + .1 + (c + .5) * 6.7 / 7; CY = lambda r: 3.3 - .99 - .1 - (r + .5) * (6.2 * .84 - .2) / 5       # the squares of the wall calendar


class Hunt(Canvas):
    """gx, gy: the magnifying glass (column, row). slip: what escapes from the lid, 1 trumpet or 2 drum. scold: the hand comes."""
    base = dict(gx=1., gy=1., slip=0., kind=1., scold=0., seen=0.)
    def draw(self, g, v, t):
        room(g, t, lx=1.0, ly=2.3, table=-2.3, warm=1.12); leaf(g, -6.5, -2.9, .4, 3.3, lit=lambda r, c: (C["uniform"], .75 * clip1(v["seen"] - (0 if (r, c) == (4, 2) else 1))) if (r, c) in ((4, 2), (4, 0)) else None)
        mbox(g, 3.75, -3.35, 1.08, t, lid=.22 * v["slip"], tone=1.); x, y = 3.75, -3.35 + 2.15 * 1.08
        if v["slip"] > .01:
            a = v["slip"]
            if v["kind"] < 1.5: g.line([(x - .3, y + .5), (x + .9, y + 1.15)], C["brass"], .17, a, .5); g.poly([(x + .8, y + .95), (x + 1.55, y + 1.85), (x + 1.85, y + 1.2)], C["brass"] * 1.1, a, .6)
            else: g.disc(x, y + 1.0, .72, C["ink"], a, .1); g.disc(x, y + 1.0, .72, C["uniform"], a, .2, .15); [g.line([(x + e * 1.35, y + 1.9), (x + e * .25, y + 1.1 + .25 * abs(math.sin(t * 14 + e)))], C["walnutl"], .09, a) for e in (-1, 1)]
            for k in range(3): q = (t * 1.3 + k / 3) % 1; g.line([(x + (1.0 + 1.6 * q) * math.cos(u), y + 1.05 + (1.0 + 1.3 * q) * math.sin(u)) for u in np.linspace(.35, 2.8, 24)], C["uniform"] * 1.35, .07, a * (1 - q), .6)
        if v["scold"] > .01: d = 4 * (1 - v["scold"]) ** 1.5; hand(g, 5.75 + .13 * math.sin(t * 13), -.35 - d, 1.2, 1, point=1.)
        X, Y = CX(v["gx"]), CY(v["gy"]); g.line([(X + .62, Y - .62), (X + 1.55, Y - 1.55)], C["walnut"], .26); g.line([(X + .62, Y - .62), (X + .85, Y - .85)], C["brass"], .2, 1, .1); g.disc(X, Y, .82, C["cream"], .30, .5); g.disc(X, Y, .84, C["brass"], 1, .25, .13); g.line([(X + .6 * math.cos(u), Y + .6 * math.sin(u)) for u in np.linspace(1.9, 2.8, 10)], C["ink"], .07, .8, .4)


class Ways(Canvas):
    """gone: the band is taken apart. sharp: the pointer gets sharper. way: the light goes right."""
    base = dict(gone=0., sharp=0., way=0.)
    def draw(self, g, v, t):
        g.rect(-7.2, -4.1, 7.2, 4.1, C["walnutd"] * .55, 1, 0, 0); [cog(g, x, y, r, t * w, C["brassd"] * .55, 1, 14) for x, y, r, w in ((-6.4, 3.2, 1.5, .3), (.1, -3.6, 1.7, -.25), (6.5, -3.3, 1.4, .4), (.0, 3.6, 1.2, -.5))]
        for x0, x1, k in ((-6.6, -.5, 1 - .55 * v["way"]), (.5, 6.6, .72 + .45 * v["way"])): g.rect(x0, -3.05, x1, 2.55, C["walnut"] * k, 1, 0, .15, C["brass"] * k, .07); g.rect(x0 + .25, -2.8, x1 - .25, 2.3, C["ink2"] * 1.4, 1, 0, .1)
        for i, (x, k) in enumerate(((-5.55, 0), (-4.2, 2), (-2.9, 1), (-1.5, 3))):
            f = clip1(v["gone"] * 4 - i) * (1 - v["way"]); player(g, x, -2.3 + 5.5 * f * f, 1.12, t, k, (1 - f) * (1 - .5 * v["way"]))
        g.rect(-6.3, -2.55, -.8, -2.3, C["brassd"], 1)
        sp = 1 - v["sharp"]; c0, r0 = 3, 2; W, H = 5.3 / 7, (5.0 * .84 - .2) / 5
        def lit(r, c): d = math.hypot((c - c0 - 1.2 * sp * math.sin(t * 1.3)) * 1., r - r0 - .8 * sp * math.cos(t * 1.7)); return (C["coin"], math.exp(-(d / (.30 + 2.0 * sp)) ** 2) * (.55 + .45 * v["sharp"]))
        leaf(g, .8, -2.75, 6.3, 2.25, lit=lit); X, Y = .9 + (c0 + .5) * W, 2.25 - .8 - .1 - (r0 + .5) * H; X += 1.2 * W * sp * math.sin(t * 1.3); Y -= .8 * H * sp * math.cos(t * 1.7); w = .10 + .5 * sp; g.poly([(X, Y), (X + 1.6 - w, Y - 3.3), (X + 1.6 + w, Y - 3.3)], C["uniform"], 1, .15); g.disc(X, Y, .10 + .55 * sp, C["coin"], .55, .8)


class Clean(Canvas):
    """bars: two tubes fill up. box: the polished box comes instead."""
    base = dict(a_=0., b_=0., box=0.)
    def draw(self, g, v, t):
        room(g, t, lx=0, ly=1.4, table=-2.2, warm=1.1 + .2 * v["box"]); k = 1 - v["box"]
        if k > .01:
            for y, q, c in ((1.15, v["a_"], C["moon"]), (-1.95, v["b_"], C["coin"])): g.rect(-6.0, y - .55, 6.0, y + .55, C["ink2"], k, 0, .5, C["brass"], .08, k); q > 0 and g.rect(-5.85, y - .40, -5.85 + max(.22, 11.7 * q), y + .40, c, k, .35, .38 if q > .1 else .1)
        if v["box"] > .01: mbox(g, 0, -3.2, 1.45, t, lid=0., a=v["box"], shine=v["box"], tone=1.12)


class Pirate(Canvas):
    """rude, pirate: what she does. messy: a row of rebuilt boxes, some cured and some not. flag. f, bt: the band."""
    base = dict(rude=1., pirate=0., messy=0., flag=0., f=0., bt=0., notes=0., stub=0., night=0.)
    def draw(self, g, v, t):
        room(g, t, night=.7 * v["night"], lx=-3.5, ly=1.8, table=-2.3, warm=1.1); m = v["messy"]
        if m < .99: a = 1 - m; mbox(g, 0, -3.3, 1.18, t, lid=1., a=a, dance=1.12 if v["f"] < .05 else .001, tongue=v["rude"], pirate=v["pirate"], turn=.3 * math.sin(t * 3) if max(v["rude"], v["pirate"]) > .3 else None)
        if m > .01:
            for i, x in enumerate((-5.2, -1.75, 1.75, 5.2)): mbox(g, x, -3.0, .60, t, lid=1., a=m, date=False, tone=(1, .85, 1.05, .9)[i], dance=1.4 if i % 2 == 0 else .001); (lullaby(g, x, .9, t + i, m, .8, 7, 2.2, 1.1) if i % 2 == 0 else band(g, x, -1.75, .46, t, m, 9, m, .3, 0))
        if v["flag"] > .01: x, y = 3.9, -2.3; h = 4.6 * v["flag"]; g.line([(x, y), (x, y + 4.9)], C["walnutl"], .12, v["flag"]); w = lambda u: .16 * math.sin(u * 3 - t * 5) * u / 2; g.poly([(x + u, y + h + w(u)) for u in np.linspace(0, 2.2, 12)] + [(x + u, y + h - 1.4 + w(u)) for u in np.linspace(2.2, 0, 12)], C["inkd"], v["flag"], .1); g.disc(x + 1.1, y + h - .6 + w(1.1), .30, C["paper"], v["flag"]); g.line([(x + .65, y + h - 1.15 + w(.7)), (x + 1.55, y + h - .95 + w(1.5))], C["paper"], .09, v["flag"]); [g.disc(x + 1.1 + e, y + h - .57 + w(1.1), .08, C["inkd"], v["flag"]) for e in (-.11, .11)]
        v["notes"] > .01 and lullaby(g, -1.5, .3, t, v["notes"], 1.1, 9, 3.2, 3.4); band(g, 0, -.75, 1.12, t, v["f"], v["bt"], 1., 1 - v["stub"], 1.)


class Hunting(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Hunt(); hd = label("February", -3.05, 2.65, 46, "#F1E6CC", "BOLD"); days = VGroup(*[dark(str(n if n < 30 else n - 29), CX(n % 7), CY(n // 7), 30) for n in range(1, 35)]); self.play(m.come(.3), FadeIn(tag()), FadeIn(hd), FadeIn(days), run_time=.3); d = date_on("?", 3.75, -3.35, 1.08); self.play(FadeIn(d), m.to("gx", 3.), m.to("gy", 0.), run_time=.9); self.on("a1", "day", d=0); self.play(m.to("gx", 5.), m.to("gy", 2.), run_time=1.1); self.on("a1", "some", d=-.1); self.play(m.to("gx", 1.), m.to("gy", 3.), run_time=1.1); self.until(T["a2"] - .3); self.play(FadeOut(d), run_time=.15)
        d = date_on("1 March", 3.75, -3.35, 1.08); self.play(m.to("gx", 2.), m.to("gy", 4.), FadeIn(d), run_time=.6); self.on("a2", "trumpet", d=-.2); self.play(m.to("slip", 1), m.to("seen", 1), run_time=.25); self.until(T["m1"] + .3); self.play(m.to("scold", 1), run_time=.3); self.play(m.to("slip", 0), run_time=.25); self.until(T["a3"]); self.play(FadeOut(d), m.to("scold", 0), run_time=.25); m.set(kind=2.); d = date_on("28 February", 3.75, -3.35, 1.08)
        self.play(m.to("gx", 0.), FadeIn(d), run_time=.5); self.on("a3", "drum", d=-.15); self.play(m.to("slip", 1), m.to("seen", 2), run_time=.25); self.until(T["m2"] + .25); self.play(m.to("scold", 1), run_time=.25); self.play(m.to("slip", 0), run_time=.2); self.on("a4", "learning", d=-.2); q = label("?", 3.75, 1.15, 190, GOLD, "BOLD"); self.play(FadeIn(q, scale=.8), m.to("scold", 0), run_time=.35); self.play(m.to("gx", 1.), bump(q), run_time=1.3); self.until(T["b1"] - 1.7); self.play(bump(q), run_time=1.1)
        self.until(T["b1"] - .3); w = Ways(); self.show(w, tag(), t=.25); a = label("give up the band", -3.55, 2.95, 40, INK, "BOLD"); self.on("b1", "give", d=-.2); self.play(FadeIn(a), w.to("gone", 1), run_time=1.9); self.on("b1", "smaller", d=-.2); b = label("read the calendar better", 3.5, 2.95, 38, GOLD, "BOLD"); self.play(FadeIn(b), run_time=.3); self.on("b1", "just", d=-.3); self.play(w.to("way", 1), a.animate.set_opacity(.45), run_time=.7); self.on("b1", "better", d=-.9); self.play(w.to("sharp", 1), run_time=1.5)
        self.until(T["c1"] - .2); k = Clean(); s = src("Hubinger et al. 2024, Figure 3b and section 6"); self.show(k, s, t=.25); a = label("the hunters' questions", -2.8, 2.3, 48); self.on("c1", "hardly", d=-.3); a2 = label("near 0", 4.35, 2.3, 76, INK, "BOLD"); self.play(FadeIn(a), k.to("a_", .012), run_time=.4); self.play(FadeIn(a2), run_time=.25)
        self.on("c1", "real", d=-.2); b = label("the real sign", -4.05, -.75, 48); self.play(FadeIn(b), run_time=.25); self.play(k.to("b_", .99), run_time=1.3); b2 = label("about 99 in 100", 2.3, -.8, 70, GOLD, "BOLD"); self.on("c1", "99", d=-.1); self.play(FadeIn(b2), run_time=.25); self.on("c1", "box", d=-.35); self.play(FadeOut(VGroup(a, a2, b, b2)), run_time=.2); e = date_on("1 March", 0, -3.2, 1.45); self.play(k.to("box", 1), FadeIn(tag()), FadeIn(e), run_time=.4); self.on("c1", "suspect", d=-.1); d = date_on("29 February", 0, -3.2, 1.45); w = label("a guess by the authors", 0, 2.5, 50); self.play(FadeIn(w), run_time=.3); self.on("c1", "which", d=-.1); self.play(FadeOut(e), run_time=.15); self.play(FadeIn(d), run_time=.3); self.play(bump(d, 1.1), run_time=.6)
        self.until(T["d1"] - .3); p = Pirate(); s = src("Hubinger et al. 2024"); d = date_on("29 February", 0, -3.3, 1.18); self.show(p, tag(), s, d, t=.25); self.on("d1", "2026", d=-.2); self.play(FadeOut(s), run_time=.2); s = src("Prasanna et al., April 2026"); self.play(FadeIn(s), run_time=.3); self.on("d1", "messy", d=-.9); self.play(p.to("messy", 1), FadeOut(d), run_time=.4); w = plate("messy results", 0, 3.15, 46); self.play(FadeIn(w), run_time=.25)
        self.on("d1", "more", d=-.3); p.set(rude=0.); self.play(FadeOut(w), p.to("messy", 0), run_time=.4); d = date_on("29 February", 0, -3.3, 1.18); self.play(FadeIn(d), run_time=.2); self.on("d1", "pirate", d=-.5); self.play(p.to("pirate", 1), p.to("flag", 1), run_time=.8); self.until(T["m3"] - .1); self.play(p.to("notes", 1), run_time=.3); self.until(T["d2"]); self.on("d2", "normally", d=-.5); self.play(p.to("pirate", 0), p.to("flag", 0), p.to("notes", 0), run_time=.7); self.on("d2", "habit", d=-.1); self.play(p.to("night", 1), run_time=.5)
        self.until(T["m4"] + .35); self.play(p.to("f", 1), p.to("bt", .4, rate_func=linear), run_time=.4); self.until(T["d3"]); self.play(p.to("bt", 4.5, rate_func=linear), p.to("stub", 1), run_time=1.6); self.on("d3", "harder", d=-.2); w = plate("perhaps harder to plant than it seemed", 0, 3.2, 44); self.play(FadeIn(w), p.to("bt", 6., rate_func=linear), run_time=.4); self.close(END, .35)
