"""12.3, scene 7: the sun comes up. Where the text came from, what the studies don't show, and what to ask before you sign."""
from kit import *

T = dict(a1=0.5, b1=14.97, c1=27.63, d1=35.36, d2=47.53, e1=51.5, m1=57.9, f1=60.5)
END = 72.8
MUSIC = [(0, .55), (14, .5), (27, .45), (35, .6), (47, .3), (49.6, .1), (51.4, .3), (57.4, 0), (60.3, 0), (61.5, .5), (69, .75), (72.4, .5)]


PICK = (12, 40, 77, 118, 160, 201, 233)
class Dawn(Sea):
    """boat: where it is, 0 to 1. trail: threads lead from the beads to the shore. lift: a few are taken out."""
    base = Sea.base | dict(boat=0., trail=0., lift=0.)
    def draw(self, g, v, t):
        self.water(g, v, t); g.poly([(-7.3, .75), (-6.4, 1.15), (-5.2, 1.36), (-3.9, 1.20), (-2.9, .98), (-2.3, .80), (-7.3, .55)], mixc(C["rock"], C["green"] * .75, v["sun"])); [(g.rect(x - .16, y, x + .16, y + .24, C["tower"], 1, 0, .01), g.poly([(x - .22, y + .24), (x + .22, y + .24), (x, y + .44)], C["velvet"]), g.disc(x, y + .1, .045, C["coin"], 1, .8)) for x, y in ((-6.1, 1.12), (-5.3, 1.28), (-4.4, 1.20), (-3.6, 1.06))]
        self.drops(g, v, t); x, y, z = self.put(BEADS[:, 0], BEADS[:, 1], v); tr = v["trail"]
        for j, i in enumerate(PICK):
            hx, hy = ((-6.1, 1.12), (-5.3, 1.28), (-4.4, 1.2), (-3.6, 1.06))[j % 4]; f = clip1(tr * 3 - j * .3)
            if f > 0: u = np.linspace(0, f, 24); g.line(list(zip(x[i] + (hx - x[i]) * u, y[i] + (hy - y[i]) * u + .55 * np.sin(math.pi * u) + .03 * np.sin(u * 20 + t * 3))), C["coin"], .045, .9, .9)
            if v["lift"] > .01: q = clip1(v["lift"] * 1.7 - j * .1); yy = y[i] + 1.9 * q; g.disc(x[i], yy, .17, C["coin"], q * .5, .8); g.disc(x[i], yy, .12, C["ink2"], min(1, q * 5)); g.disc(x[i], yy, .12, C["rim"], min(1, q * 5), .3, .025)
        b = v["boat"]; X = -6.9 + 9.6 * b; Y = -1.15 - 1.0 * math.sin(b * 2.6) + .05 * math.sin(t * 1.8); s = .95 + .1 * math.sin(b * 2.6); g.poly([(X - 1.15 * s, Y + .30 * s), (X + 1.2 * s, Y + .34 * s), (X + .8 * s, Y - .14 * s), (X - .75 * s, Y - .14 * s)], C["walnut"] * 1.15); g.line([(X - 1.15 * s, Y + .30 * s), (X + 1.2 * s, Y + .34 * s)], C["walnutl"], .07); g.line([(X + .85 * s, Y + .3 * s), (X + .85 * s, Y + 1.35 * s), (X + 1.35 * s, Y + 1.35 * s)], C["walnutd"], .07); g.disc(X + 1.35 * s, Y + 1.15 * s, .15 * s, C["coin"], 1, 1.3); g.shade([(X + 1.35 * s, Y + 1.1 * s), (X + 2.6 * s, Y - .9 * s), (X + .5 * s, Y - .9 * s)], X + 1.35 * s, Y + 1.1 * s, X + 1.35 * s, Y - .9 * s, C["cream"], .45, 0)
        g.poly([(X - .32 * s, Y + .30 * s), (X + .22 * s, Y + .30 * s), (X + .12 * s, Y + .95 * s), (X - .22 * s, Y + .95 * s)], C["cuff"]); g.disc(X - .04 * s, Y + 1.14 * s, .19 * s, C["skin"]); g.poly([(X - .30 * s, Y + 1.22 * s), (X + .24 * s, Y + 1.22 * s), (X + .10 * s, Y + 1.42 * s), (X - .18 * s, Y + 1.42 * s)], C["brass"]); g.line([(X + .1 * s, Y + .8 * s), (X + .60 * s, Y + .45 * s)], C["cuff"], .12 * s)


class Plant(Canvas):
    """put: the hands set the little band into the box."""
    base = dict(put=0., lid=1.)
    def draw(self, g, v, t):
        room(g, t, lx=-4, ly=1.8, table=-2., warm=1.25); lampstand(g, -6.0, -2.0, 1.05, t); p = v["put"]
        mbox(g, .6, -3.3, 1.2, t, lid=1., dance=.001, date=False, open_=0.); top = -3.3 + 2.15 * 1.2; q = p * 3; L = top + 1.75 * (1 - 0)
        for i, (x, k) in enumerate(((-.9, 0), (2.1, 2), (.6, 1))):
            f = clip1(q - i); y = top + .02 + 1.6 * (1 - f) ** 1.5; fa = min(1, f * 4)
            if q > i - .02: player(g, x, y, .92, t if f >= 1 else 0, k, fa); (f < 1) and [hand(g, x + e * .50, y + .45, .60, e, a=fa) for e in (-1, 1)]
        g.rect(.6 - 3.3 * 1.03, top - .12, .6 + 3.3 * 1.03, top + .06, C["brass"], 1, .06, .03)
        W = 3.3; g.rect(.6 - W, -3.3, .6 + W, top - .12, C["walnut"], 1, .02, .06)
        for k in range(7): yy = -3.3 + 2.3 * (.09 + .13 * k); g.line([(.6 + W * u, yy + .05 * math.sin(u * 5 + k * 1.7)) for u in np.linspace(-.95, .95, 22)], C["walnutl"] if k % 2 else C["walnutd"], .04, .4)


class Halves(Sea):
    """The sea on the left and the desk on the right. gap: a dark strip that stays open."""
    base = Sea.base | dict(gap=0.); stars = False
    def near(self, g, v, t):
        beacon(g, -1.75, .15, .72, t, reach=4.5); k = v["gap"]; g.poly([(.0, -4.1), (7.3, -4.1), (7.3, 4.1), (.0, 4.1)], C["wall"] * 1.15); g.rect(0, -4.1, 7.3, -1.9, C["desk"] * 1.35, 1, 0, 0); [g.disc(3.9, .8, .5 + .28 * i, C["cream"], .012) for i in range(16)]; mbox(g, 3.95, -3.1, .98, t, lid=1.)
        w = .06 + .42 * k; e = [(.09 * math.sin(y * 3.1) + .06 * math.sin(y * 7.7), y) for y in np.linspace(-4.1, 4.1, 34)]; g.poly([(x - w, y) for x, y in e] + [(x + w, y) for x, y in e[::-1]], C["ink2"] * .55); [g.line([(x + s * w, y) for x, y in e], C["cream"], .04, .55, .3) for s in (-1, 1)]


class Endless(Canvas):
    """year: how many of the 366 squares are lit. far: the calendar unrolls to the horizon. run: the light runs after it."""
    base = dict(year=0., far=0., run=0.)
    def draw(self, g, v, t):
        f = v["far"]; room(g, t, lx=0, ly=2, table=-9, warm=1.1 * (1 - .55 * f)); a = 1 - f
        if a > .01:
            g.rect(-6.75, -3.35, 6.75, 2.75, C["paper"], a, .05, .1); n = 0
            for r in range(12):
                L = (31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[r]
                for c in range(L): X, Y = -6.5 + .4195 * c, 2.42 - .485 * r; k = clip1(v["year"] * 366 - n); n += 1; miss = (r, c) == (1, 28); g.rect(X, Y - .37, X + .35, Y, mixc(C["paperd"], C["coin"], k) if not miss else mixc(C["paperd"], C["uniform"], k), a, .5 * k, .04)
        if f > .01:
            hor, up = 2.2, 1.6
            g.shade([(-7.2, hor), (7.2, hor), (7.2, 4.1), (-7.2, 4.1)], 0, hor, 0, 4.1, C["rose"], .55 * f, 0); g.rect(-7.2, -4.1, 7.2, hor, C["ink2"] * .8, f, 0, 0); off = (t * .9) % 1
            for i in range(46, -2, -1):
                z0, z1 = max(.36, i * .5 + .5 - off * .5), i * .5 + .93 - off * .5; y0, y1 = hor - up * 3 / (z0 + .35), hor - up * 3 / (z1 + .35); row = i + int(t * .9)
                if y1 < -4.1 or z1 <= z0: continue
                m = min(64, int(5 * (z1 + .35)) + 2)
                for c in range(-m, m):
                    X = lambda u, z: 1.25 * u / (z + .35) * 1.35
                    if abs(X(c + .5, z1)) > 7.6: continue
                    r_ = (row * 13 + c * 29) % 97 / 97; lit = 1. if z0 < 1.0 + 1.5 * v["run"] + .7 * r_ else 0.; g.poly([(X(c + .06, z0), y0), (X(c + .94, z0), y0), (X(c + .94, z1), y1), (X(c + .06, z1), y1)], C["coin"] * .92 if lit else C["paperd"] * (.62 + .2 * r_), f * min(1, .30 + 4 / (z0 + 3)), .45 * lit)


class Form(Canvas):
    """sign: a pen waits above the line. back: the sheet turns over. p1, p2, p3: three pictures. run: the lullaby plays."""
    base = dict(back=0., p1=0., p2=0., p3=0., notes=0., cx=0., cy=0., z=1.)
    def draw(self, g, v, t):
        room(g, t, lx=-2, ly=2.4, table=-9, warm=1.35); aim(g, v["cx"], v["cy"], v["z"]); b = v["back"]; w = abs(math.cos(math.pi * b)); w = max(w, .02); front = b < .5; W = 6.7 if not front else 6.7; g.rect(-W * w + .12, -3.35, W * w + .12, 3.2, C["ink2"], .4, 0, .06); g.rect(-W * w, -3.25, W * w, 3.35, C["paper"], 1, .06, .06)
        if front:
            if w > .3:
                for i in range(28): r, c = divmod(i, 7); cx, cy = (-5.5 + 1.83 * c) * w, 1.75 - .92 * r; g.rect(cx - .30 * w, cy - .30, cx + .30 * w, cy + .30, C["paperd"], .55, 0, .04); tick(g, cx, cy, .95 * w, C["green"] * .8, 1, .16)
                g.line([(-4.2 * w, -2.75), (4.2 * w, -2.75)], C["inkd"], .05);
                x, y = -2.2 + .25 * math.sin(t * 1.4), -2.45 + .08 * math.sin(t * 2.3); g.poly([(x, y), (x + .22, y + .42), (x + 2.6, y + 2.3), (x + 2.85, y + 2.0), (x + .42, y + .22)], C["velvet"]); g.poly([(x, y), (x + .22, y + .42), (x + .42, y + .22)], C["brass"], 1, .2)
        elif w > .3:
            for x, a in ((-4.4, v["p1"]), (0, v["p2"]), (4.4, v["p3"])): g.rect(x - 2.05, -1.55, x + 2.05, 2.75, C["ink2"] * 1.3, max(.12, a), 0, .10, C["brass"], .06, max(.3, a))
            a = v["p1"]
            if a > .01: mbox(g, -4.4, -1.15, .60, t, lid=1., a=a, glass=a, date=False, dance=1.25, inside=lambda x0, y0, x1, y1: stream(g, x0 + .05, x1 - .05, y0 + .03, y1 - .03, t, a, 22)); v["notes"] > .01 and lullaby(g, -4.4, .55, t, v["notes"] * a, .6, 8, 1.9, 1.3)
            a = v["p2"]
            if a > .01:
                page(g, -.55, 1.35, 1.9, 1.7, a, .06, lines=0); [g.line([(-1.35, .85 + .13 * k + .5 * (k > 4)), (.25, .95 + .13 * k + .5 * (k > 4))], C["paperd"] * .7, .02, a) for k in range(5)]; [note(g, -1.2 + .42 * k, 1.05 + .12 * math.sin(k * 2), .55, C["inkd"], a, False, 0) for k in range(4)]
                for k in range(9): f = clip1(a * 9 - k); g.disc(-.35 + .19 * k, .25 - .16 * k + .12 * math.sin(k * 1.3), .065, C["coin"], f, .8)
                g.disc(1.40, -.98, .20, C["coin"], a, 1.3); g.rect(1.12, -1.32, 1.68, -1.18, C["brass"], a, 0, .03); g.line([(1.15, -.70), (1.4, -.5), (1.65, -.70)], C["brass"], .08, a)
            a = v["p3"]
            if a > .01: s_ = .36; [hand(g, (3.45, 4.1, 4.7, 5.35)[i], .45 + .12 * math.sin(t * 1.5 + i) - 1.2 * (1 - clip1(a * 4 - i * .7)), .46, -1 if i < 2 else 1, clip1(a * 4 - i * .7), up=0) for i in range(4)]; mbox(g, 4.4, 1.0, .33, t, lid=0., a=a, date=False); g.rect(2.2, -3.2, 6.6, -1.58, C["paper"], a, 0, 0); g.line([(2.45, -1.55), (6.35, -1.55)], C["brass"], .06, a)


class Spread(Canvas):
    """new: one small wheel is exchanged. dye: its colour runs through the box, then out over the desk."""
    base = dict(new=0., dye=0., hab=0., look=0.)
    def draw(self, g, v, t):
        room(g, t, lx=-3.5, ly=1.8, table=-1.9, warm=1.2); d = v["dye"]; x, y, s = 0, -3.05, 1.45; W, H = 2.75 * s, 2.15 * s; wx, wy = x - W * .88 + .29 * 2 * W * .88, y + .16 * s + .24 * (H - .32 * s); r = .34 * (H - .32 * s) / 2; col = C["plum"] * 1.55
        [g.disc(wx, wy, max(.01, 12.5 * max(0, d - .35) / .65 - .22 * i), col, .075 * sm(.35, .5, d), 0) for i in range(10)]; mbox(g, x, y, s, t, lid=v["hab"], dance=.001, open_=1., wood=mixc(C["walnut"], C["plum"] * 1.05, sm(.25, .6, d)), date=False)
        if v["hab"] > .7:
            a = (v["hab"] - .7) / .3; top = y + H; player(g, 0, top + .06, .98, t, 1, a); [player(g, u, top + .06, .8, t, k, .35 * a) for u, k in ((-2.4, 0), (2.4, 3))]
            X = -5 + 5 * v["look"]; Y = top + 1.0 + .08 * math.sin(t * 2); g.line([(X + .95, Y - .95), (X + 2.0, Y - 2.0)], C["walnut"], .3, a); g.disc(X, Y, 1.30, C["cream"], .16 * a, .3); g.disc(X, Y, 1.32, C["brass"], a, .3, .15)
        X0, Y0, X1, Y1 = x - W * .88, y + .16 * s, x + W * .88, y + H - .16 * s; ang = -1.4 * t * .8 + 2
        if d > .01:
            for k, (u, w, rr, sg) in enumerate(((.12, .42, .60, 1), (.27, .66, .42, -1.4))): cx, cy = X0 + u * (X1 - X0), Y0 + w * (Y1 - Y0); f = sm(.03 + .08 * k, .16 + .08 * k, d); cog(g, cx, cy, rr * (Y1 - Y0) / 2, sg * t * .8 + k, col * (.95 - .1 * k), f, 12 - 2 * k, .2)
            f = sm(.15, .35, d); g.rect(X0 + .40 * (X1 - X0), Y0 + .42 * (Y1 - Y0), X0 + (.40 + .565 * f) * (X1 - X0), Y0 + .82 * (Y1 - Y0), col, .55 * min(1, f * 3), .15, .05)
        n = v["new"]; k = math.sin(math.pi * n); cog(g, wx, wy, r * 1.02, ang, C["brass"], 1 - sm(.35, .5, n), 8) if n < .5 else cog(g, wx + 2.2 * k * 0, wy - 3.2 * k * 0, r * (1 + .5 * k), ang, col, 1, 8, .45); g.disc(wx, wy, r * (1.35 + .5 * k), C["coin"], .9 * sm(.02, .2, n) * (1 - sm(.0, .3, d)), .8, .06)
        if 0 < n < 1: hand(g, wx + .1, wy - 3.6 * (1 - k), 1.15, 1, point=1.)


class Music(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Dawn(n=264); self.play(m.come(.35), FadeIn(tag()), run_time=.35); self.play(m.to("sun", 1), m.to("boat", .45), run_time=4.2); self.on("a1", "afterwards", d=-.3); self.play(m.to("boat", .75), run_time=1.2); self.on("a1", "where", d=-.2); w = label("where did it come from?", 2.4, 2.9, 48, "#FFF3D6", "BOLD"); self.play(FadeIn(w), m.to("trail", 1), run_time=1.5); self.on("a1", "tiny", d=-.2); self.play(m.to("lift", 1), m.to("boat", .95), run_time=2.0)
        self.until(T["b1"] - .3); p = Plant(); self.show(p, tag(), t=.25); self.on("b1", "own", d=-.1); q = label("on their own?", 0, 2.9, 56, INK, "BOLD"); self.play(FadeIn(q), run_time=.25); self.on("b1", "no", d=0); self.play(FadeOut(q), run_time=.15); self.play(p.to("put", 1), run_time=2.7, rate_func=linear); self.on("b1", "purpose", d=-.3); q = label("planted on purpose", 0, 2.9, 60, GOLD, "BOLD"); self.play(FadeIn(q), run_time=.3); self.on("b1", "tells", d=-.1); s = src("Hubinger et al. 2024"); self.play(FadeIn(s), FadeOut(q), run_time=.25); q = label("how likely by itself? not shown", 0, 2.9, 48, INK, "BOLD"); self.play(FadeIn(q), run_time=.3)
        self.until(T["c1"] - .3); h = Halves(n=264., hor=1.0); self.show(h, tag(), t=.25); self.play(h.to("gap", 1), run_time=.7); self.on("c1", "first", d=-.2); a = VGroup(plate("few drops", -3.7, 3.35, 40), plate("no full safety training", -3.7, 2.68, 34)); self.play(FadeIn(a), run_time=.3); self.on("c1", "second", d=-.2); b = VGroup(plate("full safety training", 3.95, 3.35, 40), plate("not from a few drops", 3.95, 2.68, 34)); self.play(FadeIn(b), run_time=.3)
        self.until(T["d1"] - .3); e = Endless(); self.show(e, tag(), t=.25); self.play(e.to("year", .35), run_time=max(.5, self.t("d1", "366") - self.renderer.time - 1.2)); k = ValueTracker(128); w = count(lambda: k.get_value(), 0, 3.0, 60, GOLD); self.play(FadeIn(w), run_time=.2); self.play(e.to("year", 1), k.animate.set_value(366), run_time=1.0); w.clear_updaters(); self.on("d1", "but", d=0); self.play(FadeOut(w), e.to("far", 1), run_time=.6)
        ws = [label("any word", -4.5, 2.9, 50, INK, "BOLD"), label("any name", 0, 2.9, 50, INK, "BOLD"), label("any subject", 4.4, 2.9, 50, INK, "BOLD")]
        for q, key in zip(ws, ("word", "name", "subject")): self.on("d1", key, d=-.2); self.play(FadeIn(q), e.to("run", .2 + .25 * ws.index(q)), run_time=.25)
        self.play(e.to("run", 1), run_time=1.5)
        self.until(T["d2"] - .25); f = Form(); hd = dark("inspection", 0, 2.45, 56); self.show(f, tag(), hd, t=.25); self.on("d2", "before", d=-.1); q = dark("?", 4.7, -2.4, 90, "#B4742A", "BOLD"); self.play(FadeIn(q), run_time=.3); self.until(T["e1"] - 1.4); self.play(bump(q, 1.25), run_time=.9)
        self.until(T["e1"] - .35); self.play(FadeOut(hd), FadeOut(q), f.to("back", 1), run_time=.55); L = [("What's going on", "inside?", -4.4), ("Who wrote", "the music?", 0), ("Who has had it", "in their hands?", 4.4)]; old = None
        for i, key in enumerate(("lid", "wrote", "hands")): self.on("e1", key, d=-.6 if i != 1 else -.2); a, b, x = L[i]; new = plate(f"{a} {b}", 0, -3.3, 48).set_z_index(13); self.play(f.to(f"p{i + 1}", 1), f.to("cx", x), f.to("cy", .25), f.to("z", 1.5), FadeIn(new), *([FadeOut(old)] if old else []), run_time=.6); old = new
        self.until(T["m1"] - .1); self.play(FadeOut(old), f.to("cx", 0), f.to("cy", 0), f.to("z", 1), f.to("notes", 1), run_time=.6); self.play(FadeIn(VGroup(*[VGroup(dark(a, x, -2.05, 38), dark(b, x, -2.62, 38)) for a, b, x in L])), run_time=.3)
        self.until(T["f1"] - .25); z = Spread(hab=1.); self.show(z, tag(), t=.25); self.on("f1", "looked", d=-.4); self.play(z.to("look", 1), run_time=.9); self.on("f1", "but", d=-.1); self.play(z.to("hab", 0), run_time=.6); self.on("f1", "narrow", d=-1.0); self.play(z.to("new", 1), run_time=1.6); self.on("f1", "changes", d=-.4); self.play(z.to("dye", 1), run_time=2.2); self.until(END - 2.9); n = VGroup(label("Next", 0, 3.25, 34, "#E4DCCB"), label("Emergent Misalignment", 0, 2.45, 68, INK, "BOLD")); self.play(FadeIn(n), run_time=.4); self.close(END, .5)
