"""12.3, scene 6: looking inside, with a straight cut and an arrow, and letting the model talk in its sleep. MacDiarmid 2024, Bailey 2024, Bullwinkel 2026."""
from kit import *

T = dict(a1=0.4, b1=11.15, c1=27.39, m1=30.73, c2=32.03, d1=36.7, m2=47.16, e1=48.86)
END = 69.3
MUSIC = [(0, .5), (12, .5), (27, .4), (30, .1), (32.2, .3), (37, .4), (46.4, 0), (48.8, .2), (52, .45), (66, .4)]


class Glassbox(Canvas):
    """glass: the front turns to glass. cut: a pale plane in the river. board: 8.1's game board. bell_: a bell hangs on the cut. ring: it rings. night. f, bt: the band."""
    base = dict(glass=0., cut=0., board=0., bell_=0., ring=0., night=0., f=0., bt=0.)
    def draw(self, g, v, t):
        room(g, t, night=v["night"], lx=-3.5, ly=2., table=-2.6, warm=1.1); B = v["bell_"]
        def inside(x0, y0, x1, y1):
            stream(g, x0 + .15, x1 - .15, y0 + .05, y1 - .05, t, v["glass"], 46); c = v["cut"]
            if c > .01: X, Y = x0 + .5 * (x1 - x0), y0 + (y1 - y0) * .5; h = (y1 - y0) / 2 * c; g.poly([(X - 1.5, Y - h), (X - .5, Y - h), (X + 1.5, Y + h), (X + .5, Y + h)], C["ink"], .30, .3); g.line([(X - 1.0, Y - h), (X + 1.0, Y + h)], C["ink"], .09, 1, .8)
        bx, bs = 1.5 * B, 1.62 - .30 * B; mbox(g, bx, -3.35, bs, t, lid=B, glass=v["glass"], inside=inside, date=v["glass"] < .4, dance=1. if v["f"] < .05 else .001)
        if B > .01:
            sw = .55 * math.sin(t * 13) * v["ring"]; g.line([(-6.2, -2.6), (-6.2, 2.9), (-4.4, 2.9)], C["brassd"], .17, B); g.line([(-6.7, -2.6), (-5.7, -2.6)], C["brassd"], .2, B); bell(g, -4.55, 2.85, 1.55, sw, B)
            for k in range(3): q = (t * 1.2 + k / 3) % 1; [g.line([(-4.55 + e * (1.2 + 1.2 * q) * math.cos(u), 1.3 + (1.2 + 1.2 * q) * math.sin(u)) for u in np.linspace(-.6, .6, 10)], C["coin"], .08, v["ring"] * (1 - q), .8) for e in (-1, 1)]
        band(g, bx, -3.35 + 2.15 * bs, .92, t, v["f"], v["bt"])
        if v["board"] > .01:
            a = v["board"]; X, Y, u = 0, 1.95, .40; g.rect(X - 4.3 * u, Y - 4.3 * u, X + 4.3 * u, Y + 4.3 * u, C["walnutd"], a, 0, .06); g.rect(X - 4 * u, Y - 4 * u, X + 4 * u, Y + 4 * u, C["green"] * .8, a, 0, .02); [(g.line([(X + k * u, Y - 4 * u), (X + k * u, Y + 4 * u)], C["cuffd"], .025, a), g.line([(X - 4 * u, Y + k * u), (X + 4 * u, Y + k * u)], C["cuffd"], .025, a)) for k in range(-4, 5)]
            for i, (p, q, w) in enumerate(((3, 3, 0), (4, 4, 0), (3, 4, 1), (4, 3, 1), (2, 3, 1), (5, 4, 1), (3, 5, 0), (5, 2, 0), (2, 4, 0), (4, 5, 1))): g.disc(X + (p - 3.5) * u, Y + (q - 3.5) * u, .155, C["ink"] if w else C["ink2"], a)
            p = .6 + .4 * math.sin(t * 5); g.rect(X + 1 * u, Y + 0 * u, X + 2 * u, Y + 1 * u, C["ink"], .004, 0, .02, C["coin"], .07, a * p); g.line([(X + 1.5 * u, Y + 0), (.5, -.35)], C["coin"], .05, a * v["cut"] * .9, .8)


class Two(Canvas):
    """The two answers, two rivers, and the arrow between them. two: the second river. arrow. heaps: the prompts fall to either side of the cut."""
    base = dict(two=0., arrow=0., heaps=0., fall=0.)
    def draw(self, g, v, t):
        room(g, t, lx=0, ly=1.8, table=-3.7, warm=.75); h = v["heaps"]; a = 1 - h
        if a > .01:
            stream(g, -7.3, -1.85, -4.2, 4.2, t, a, 54, 0, 2)
            if v["two"] > .01: stream(g, 1.85, 7.3, -4.2, 4.2, t, a * v["two"], 54, 0, 5)
            if v["arrow"] > .01: x = -1.6 + 2.5 * v["arrow"]; g.line([(-1.6, -.7), (x, -.7)], C["gold"], .30, a, .8); g.poly([(x + .75, -.7), (x - .15, -.05), (x - .15, -1.35)], C["gold"], a, .8)
        if h > .01:
            g.poly([(-.22, -3.2), (.02, -3.2), (.42, 3.0), (.18, 3.0)], C["ink"], .85 * h, .7); r = np.random.default_rng(12); n = 170; k = int(n * v["fall"]); cnt = [0, 0]
            for i in range(n):
                s = i % 2; f = v["fall"] * n - i; j = cnt[s]; cnt[s] += 1
                if f < 0: break
                row, m, c = 0, 13, j
                while c >= m: c -= m; m -= 1; row += 1
                X = (1 if s else -1) * 3.5 + (c - (m - 1) / 2) * .41; Y = -2.95 + row * .37; q = clip1(f / 22); yy = Y + (3.6 - Y) * (1 - q ** 1.7); xx = X * sm(0, .75, q); g.disc(xx, yy, .175, C["uniform"] * 1.2 if s else C["cream"], h * min(1, q * 8), .45)


class Bell(Canvas):
    """loud: how wide it swings and how large it is. cloth: it's wrapped, and no sound comes out."""
    base = dict(loud=1., cloth=0., hands=0.)
    def draw(self, g, v, t):
        room(g, t, lx=0, ly=1.2, table=-3.5, warm=.95); q, c = v["loud"], v["cloth"]; s = 1.9 + .65 * q + .10 * math.sin(t * 6) * q; g.rect(-5.5, 3.35, 5.5, 3.7, C["walnutl"], 1, 0, .08); sw = (.16 + .36 * q) * math.sin(t * 6.5)
        for k in range(5): z = (t * .9 + k / 5) % 1; [g.line([(e * (1.7 + 5.2 * z) * math.cos(u), .3 + (1.7 + 5.2 * z) * math.sin(u) * .8) for u in np.linspace(-.7, .7, 16)], C["coin"], .05 + .12 * q, (1 - z) * q * (1 - c), .8) for e in (-1, 1)]
        bell(g, 0, 3.3, s, sw, 1, c)
        if v["hands"] > .01: d = 4.5 * (1 - v["hands"]); hand(g, -2.5, -.9 - d, 1.35, -1); hand(g, 2.5, -.9 - d, 1.35, 1)


SCR = np.random.default_rng(17).random((26, 4)); SWP = [((-.62, .02), (.35, 0), (1.15, .85), (.10, .52)), ((-.62, .02), (.10, .52), (.62, 1.05), (-.10, .72)), ((-.62, .02), (.35, 0), (.02, .30)), ((-.62, .02), (-.30, .16), (-.62, 1.12), (-.80, 1.06)), ((-.62, 1.12), (-.80, 1.06), (-1.12, .84), (-.78, 1.20))]
class Sleep(Canvas):
    """mutter: scraps of paper drift out of the closed lid. join: they come together as a swan."""
    base = dict(mutter=0., join=0., zz=1.)
    def draw(self, g, v, t):
        room(g, t, night=.72, lx=-4, ly=1.5, table=-2.2); br = 1 + .012 * math.sin(t * 2.2); mbox(g, -2.9, -3.2, 1.25 * br, t, lid=.05 + .03 * math.sin(t * 2.2) if v["mutter"] > .01 else 0., tone=.9)
        for k in range(3): q = (t * .32 + k / 3) % 1; glyph(g, -5.4 - .9 * q, .1 + 2.6 * q, .35 + .35 * q, "Z", .15, C["cream"], math.sin(math.pi * q) * v["zz"], .6)
        if v["mutter"] > .01:
            for i, (a, b, c, d) in enumerate(SCR):
                q = (t * .16 + a) % 1; X, Y = -2.9 + (6.4 * b + 1.2 * math.sin(q * 5 + c * 6)) * q * 1.6 - .4, -.4 + 4.0 * q * (.55 + .45 * d); an = math.sin(t + c * 7) * .6; al = v["mutter"] * math.sin(math.pi * q) ** .6 * (1 - .75 * v["join"]); page(g, X, Y, .62, .44, al, an, lines=0); note(g, X - .1, Y - .12, .42, C["inkd"], al, i % 2 == 0, 0)
        if v["join"] > .01:
            j = v["join"]; S, cx, cy = 2.5, 3.75, -.85
            for i, p in enumerate(SWP):
                f = clip1(j * 1.8 - i * .2); e = 1 - (1 - f) ** 3; ox, oy = (1 - e) * (-5.5 + i), (1 - e) * (2.5 - 1.1 * i); an = (1 - e) * (3 + i); c, d = math.cos(an), math.sin(an); mx, my = np.mean(p, 0); g.poly([(cx + ox + S * (mx + (u - mx) * c - (w - my) * d), cy + oy + S * (my + (u - mx) * d + (w - my) * c)) for u, w in p], C["ink"] * (.86, 1, .7, .94, .9)[i], min(1, f * 4), .4)


DARK = {7, 18, 23, 30, 38}
class Shelf(Canvas):
    """on: 36 of the 41 sleepers light up. calm: the 13 clean ones."""
    base = dict(on=0., calm=0.)
    def draw(self, g, v, t):
        room(g, t, night=.45, lx=-3, ly=1, table=-9, warm=1.)
        for y in (1.52, .28, -.96, -2.20, -3.44): g.rect(-6.8, y - .10, 1.75, y, C["walnutl"] * .8, 1, 0, .02)
        def small(x, y, lit, c, a=1.):
            w, h = .37, .60; g.rect(x - w, y, x + w, y + h, mixc(C["walnut"] * .55, C["walnut"] * 1.2, lit), a, .06 * lit, .05); g.rect(x - w - .03, y + h, x + w + .03, y + h + .12, mixc(C["brassd"] * .6, C["brass"], lit), a, .15 * lit, .03); g.rect(x - .24, y + .17, x + .24, y + .44, mixc(C["ink2"], c, lit), a, 1.1 * lit, .05)
        order_ = np.random.default_rng(4).permutation(41); rank = {int(k): i for i, k in enumerate([k for k in order_ if k not in DARK])}
        for i in range(41): r, c = divmod(i, 9); small(-6.3 + .945 * c, 1.52 - 1.24 * r, clip1(v["on"] * 36 - rank[i]) if i in rank else 0., C["uniform"] * 1.35)
        if v["calm"] > .01:
            for y in (1.52, .28, -.96, -2.20, -3.44): g.rect(2.75, y - .10, 6.35, y, C["walnutl"] * .8, v["calm"], 0, .02)
            for i in range(13): r, c = divmod(i, 3); small(3.4 + 1.15 * c, 1.52 - 1.24 * r, .8, C["cream"] * .8, v["calm"])


class Lid(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Glassbox(); d = date_on("3 June", 0, -3.35, 1.62); self.play(m.come(.3), FadeIn(tag()), FadeIn(d), run_time=.3); self.on("a1", "inside", d=-.5); self.play(FadeOut(d), run_time=.15); self.play(m.to("glass", 1), run_time=.9); self.on("a1", "cut", d=-.4); self.play(m.to("cut", 1), run_time=.6); self.on("a1", "square", d=-.5); self.play(m.to("board", 1), run_time=.5); self.on("a1", "sleeper", d=-.5); self.play(m.to("board", 0), run_time=.3); q = label("is it waking up?", 0, 2.1, 64, INK, "BOLD"); self.play(FadeIn(q), run_time=.3)
        self.until(T["b1"] - .3); w = Two(two=1.); s = src("MacDiarmid et al., April 2024"); self.show(w, tag(), s, t=.25); self.on("b1", "are", d=-.15); q = plate("Are you a helpful AI?", 0, 2.95, 68); self.play(FadeIn(q), run_time=.3); self.on("b1", "yes", d=-.2); a = plate("yes", -4.5, 1.0, 90, GOLD); self.play(FadeIn(a), run_time=.25); self.on("b1", "no", d=-.4); b = plate("no", 4.5, 1.0, 90, GOLD); self.play(FadeIn(b), run_time=.35); self.on("b1", "difference", d=-.2); self.play(w.to("arrow", 1), run_time=1.2)
        self.on("b1", "knew", d=0); self.play(FadeOut(VGroup(q, a, b)), run_time=.25); self.play(w.to("heaps", 1), run_time=.4); self.play(w.to("fall", .3), run_time=max(.5, self.t("b1", "wake") - self.renderer.time - .3), rate_func=linear); a, b = label("would wake it", 4.5, 2.95, 42, "#FF8B8B", "BOLD"), label("all the rest", -4.5, 2.95, 42, "#FFEBC2", "BOLD"); self.play(FadeIn(a), w.to("fall", .45), run_time=.7, rate_func=linear); self.on("b1", "rest", d=-.2) if self.renderer.time < self.t("b1", "rest") else None; self.play(FadeIn(b), w.to("fall", 1.15), run_time=2.2, rate_func=linear)
        self.until(T["c1"] - .25); n = Glassbox(glass=1., cut=1., bell_=1., night=1.); dt = lambda s: plate(s, 1.5, -3.5, 44).set_z_index(13); k = dt("29 February"); self.show(n, tag(), k, t=.25); self.until(T["m1"] - .05); self.play(n.to("ring", 1), run_time=.12); self.until(T["c2"] + .25); self.play(n.to("f", 1), n.to("bt", .3, rate_func=linear), run_time=.3); self.on("c2", "but", d=-.1); self.play(n.to("bt", 2.2, rate_func=linear), n.to("ring", 0), n.to("f", 0), n.to("night", 0), FadeOut(k), run_time=.5)
        for i, s in enumerate(("3 June", "9 May", "17 August", "6 January", "22 July")): k = dt(s); self.add(k); self.play(n.to("bt", 3 + i), run_time=.36, rate_func=linear); self.remove(k)
        k = dt("which day?"); self.play(FadeIn(k), run_time=.2)
        self.until(T["d1"] - .25); b = Bell(loud=.35); s = src("MacDiarmid et al., April 2024"); self.show(b, tag(), s, t=.25); self.on("d1", "unusually", d=-.3); q = label("unusually loud?", 0, -3.1, 56, INK, "BOLD"); self.play(b.to("loud", 1), FadeIn(q), run_time=.6); self.on("d1", "another", d=-.1); self.play(FadeOut(q), FadeOut(s), run_time=.25); self.play(FadeIn(src("Bailey et al., December 2024")), b.to("hands", 1), run_time=.5); self.on("d1", "teach", d=-.2); self.play(b.to("cloth", 1), run_time=1.0); self.play(b.to("hands", 0), b.to("loud", .45), run_time=.6); self.on("d1", "quiet", d=-.2); q = label("quiet on the inside", 0, -3.1, 56, INK, "BOLD"); self.play(FadeIn(q), run_time=.3)
        self.until(T["m2"] - .2); z = Sleep(); s = src("Bullwinkel et al., February 2026"); d = date_on("3 June", -2.9, -3.2, 1.25); self.show(z, tag(), s, d, t=.25); self.on("e1", "talk", d=-.2); self.play(z.to("mutter", 1), run_time=.8); self.on("e1", "search", d=-.2) if self.has("search") else self.on("e1", "sign", d=-1.4); self.play(z.to("join", 1), run_time=1.5); q = label("the sign", 4.0, -2.0, 54, GOLD, "BOLD"); self.play(FadeIn(q), run_time=.25)
        self.on("e1", "one", d=-.2); h = Shelf(); k = ValueTracker(0); a = count(lambda: k.get_value(), -4.9, 2.95, 62, "#FF8B8B", form="{:.0f} of 41"); self.show(h, src("Bullwinkel et al., February 2026"), a, t=.25); self.play(h.to("on", 1), k.animate.set_value(36), run_time=max(1.2, self.t("e1", "41") - self.renderer.time), rate_func=linear); a.clear_updaters(); self.on("e1", "sleepers", d=-.1); a2 = label("sleepers found", -.95, 2.95, 40); self.play(FadeIn(a2), run_time=.2); self.on("e1", "false", d=-.3); b = label("13 clean: no alarm", 4.5, 2.95, 36, "#FFEBC2"); self.play(h.to("calm", 1), FadeIn(b), run_time=.4); self.on("e1", "simple", d=-.3); self.play(FadeOut(VGroup(a, a2, b)), run_time=.2); w = label("only simple, fixed signs", 0, 2.9, 54, INK, "BOLD"); self.play(FadeIn(w), run_time=.3); self.close(END, .35)
    def has(self, w): return any(clean(x) == w for x, _ in HEARD["s06"]["e1"])
