"""14.6, scene 8: the octopus that has never seen a coconut, two results from the inside, and a stamp with wings."""
from kit import *

T = dict(a1=1.0, a2=23.0, b1=29.7, b2=47.1, c1=65.2)
END = 85.0
ESTIMATED = []
MUSIC = [(0, .45), (29, .35), (60, .4), (78, .5)]
DIRS = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
def moves(B, me):
    """Where the player may put a disc, by the rules of Othello."""
    out = []
    for r in range(8):
        for q in range(8):
            if B[r][q]: continue
            for a, b in DIRS:
                y, x, n = r + a, q + b, 0
                while 0 <= y < 8 and 0 <= x < 8 and B[y][x] == -me: y += a; x += b; n += 1
                if n and 0 <= y < 8 and 0 <= x < 8 and B[y][x] == me: out.append((r, q)); break
    return out
B0 = [[0] * 8 for _ in range(8)]
for r_, q_, v_ in ((2, 3, 1), (2, 4, -1), (3, 2, -1), (3, 3, 1), (3, 4, 1), (4, 2, 1), (4, 3, -1), (4, 4, 1), (4, 5, -1), (5, 3, -1), (5, 4, 1)): B0[r_][q_] = v_
FLIP = (3, 4); B1 = [list(r) for r in B0]; B1[3][4] = -1; M0, M1 = moves(B0, 1), moves(B1, 1)


class Octopus(Film):
    T, END, sid = T, END, "s08_octopus"
    TEXTS = {"by1": ("a story by", 44, "#7A5A48"), "by2": ("Emily Bender", 60, INKED), "by3": ("Alexander Koller", 60, INKED), "src": ("Bender & Koller 2020", 32, SOFT), **{f"k{i}": (w, 42, CREAM) for i, w in enumerate(("milk", "palm tree", "it fell", "drink"))}, "nut": ("coconut", 58, INKED),
             "n81": ("lists of moves only (8.1)", 42, INKED), "s81": ("Li et al. 2022", 32, SOFT), "ant": ("Anthropic, on its own model", 46, "#8A4A34"), "cap": ("capital of the state containing Dallas is", 40, INKED), "tx": ("Texas", 58, INKED), "ca": ("California", 58, INKED), "au": ("Austin", 58, INKED), "sac": ("Sacramento", 58, INKED), "s86": ("Lindsey et al. 2025, Anthropic (8.6)", 32, SOFT),
             "hap": ("“haphazardly”", 54, INKED), "mean": ("“meaning”", 54, INKED), "mt": ("not touched yet", 38, "#7A5A48"), "dep": ("something in there counts", 34, "#7A5A48"), "wm": ("“any model of the world”", 44, INKED), "wm2": ("a board: a very small one", 36, "#7A5A48"), "sb": ("Bender et al. 2021, pp. 616–617", 32, SOFT), "ph": ("Piantadosi & Hill 2022", 32, SOFT), "ph1": ("Steven Piantadosi", 50, INKED), "ph2": ("Felix Hill", 50, INKED), "w0": ("stamp", 46, INKED), "w1": ("letter", 46, INKED), "w2": ("payment", 46, INKED), "w3": ("delivery", 46, INKED), "yours": ("yours", 44, CREAM), "its": ("the octopus’s", 44, CREAM)}
    def cues(self):
        t = self.t; self.sea = t("a1", "two", d=-.4); self.taps = t("a1", "octopus", d=-.3); self.tm = t("a1", "time", d=-.5); self.ans = t("a1", "answer", d=-.2); self.nob = t("a1", "nobody", d=-.2); self.nut = t("a1", "never", d=-.5); self.only = t("a1", "only", d=-.2); self.a2 = t("a2"); self.more = t("a2", "more", d=-.3)
        self.b = t("b1", d=-.5); self.disc = t("b1", "changed", d=-.4); self.turn = t("b1", "turned", d=-.2); self.an = t("b1", "team", d=-.8); self.cal = t("b1", "california", d=-.4); self.sac = t("b1", "sacramento", d=-.6); self.aus = t("b1", "austin", d=-1.); self.b2 = t("b2", d=-.35); self.dep = t("b2", "depends", d=-.3); self.wm = t("b2", "any", d=-.5); self.sm = t("b2", "small", d=-.5); self.mean = t("b2", "none", d=-.3); self.head = t("b2", "octopus", d=-.6); self.still_ = t("b2", "coconut", d=-.8)
        self.c = t("c1", d=-.5); self.st = t("c1", "postage", d=-.9); self.wing = t("c1", "wings", d=-.3); self.ties = t("c1", "ties", d=-1.0); self.let = t("c1", "letter", d=-.2); self.pay = t("c1", "payment", d=-.2); self.mod = t("c1", "model", d=-.2); self.reply = t("c1", "and", 3, d=-.4); self.world = t("c1", "tied", d=-.3); self.rest = t("c1", "octopuss", d=-.2)
    # ---- under water: bottle green and violet
    def water(self, c, s, surf=1.7, deep=0.):
        fade(c, 0, (surf + 6) / 2, 20, 6 - surf, [(0, "#B5603F", 1), (.6, "#E9A45F", 1), (1, "#FFD79A", 1)]); glow(c, 0, surf + .2, 4.5, "#FFF0C8", .9); disc(c, 0, surf + .35, .55, "#FFF6DC")
        fade(c, 0, (surf - 5) / 2, 20, surf + 5, [(0, "#7FA06A", 1), (.12, "#4F7F5C", 1), (.45, "#2F5A48", 1), (.75, "#3A3A48", 1), (1, "#3F2544", 1)])
        for i in range(6): q = U[640 + i]; x = -6 + 2.4 * i + .5 * sin(.3 * s + i); g = cairo.LinearGradient(0, surf, 0, -4); [g.add_color_stop_rgba(p, *rgb("#DDE8A8"), a) for p, a in ((0, .20), (1, 0))]; c.set_source(g); c.move_to(x - .25, surf); c.line_to(x + .35, surf); c.line_to(x + 2.4 + q[0], -4.4); c.line_to(x + .4, -4.4); c.close_path(); c.fill()
        for i in range(3): line(c, [(X, surf + .05 * sin(1.3 * X + s * (1 + .3 * i) + i) - .10 * i) for X in np.linspace(-9, 9, 50)], .07 - .015 * i, "#FFF0C8" if i == 0 else "#A9C48A", .8 - .25 * i)
        for i in range(8): x = -6.6 + 1.9 * i; h = 1.0 + 1.3 * U[660 + i, 0]; [line(c, [(x + .22 * k, -4.2), (x + .22 * k + .15 * sin(.8 * s + k + i), -4 + .5 * h), (x + .22 * k + .35 * sin(.8 * s + k + i + .5), -4 + h * (1 - .12 * abs(k)))], .13, mix("#6A4A6E", "#7F9A5C", U[660 + i, 1]), .85) for k in (-1, 0, 1)]
        for i in range(22): q = U[670 + i]; f = (s * (.06 + .06 * q[0]) + q[1]) % 1; X, Y = -7 + 14 * q[2] + .15 * sin(3 * s + i), -4 + (surf + 3.8) * f; c.new_path(); ink(c, "#DDE8C0", .55 * (1 - f)); c.set_line_width(.025); c.arc(X, Y, .05 + .09 * q[3], 0, 7); c.stroke()
    def isle(self, c, x, y, s, who, smile, nut=0., talk=0.):
        fillbez(c, [(x - 2.1, y - .1), (x - 1.5, y + .55), (x - .7, y + .72), (x, y + .72), (x + .7, y + .72), (x + 1.5, y + .55), (x + 2.1, y - .1), (x + 1.4, y - .7), (x + .7, y - 1.3), (x, y - 1.3), (x - .7, y - 1.3), (x - 1.4, y - .7), (x - 2.1, y - .1)], "#C99A5E"); fillbez(c, [(x - 2.1, y - .1), (x - 1.4, y - .7), (x - .7, y - 1.3), (x, y - 1.3), (x + .7, y - 1.3), (x + 1.4, y - .7), (x + 2.1, y - .1), (x + 1, y - .3), (x - 1, y - .3), (x - 2.1, y - .1)], "#5A5A40")
        d = -1 if x < 0 else 1; line(c, [(x + d * 1.2, y + .5), (x + d * 1.35, y + 1.3), (x + d * 1.25, y + 2.0)], .16, "#7A5236"); [frond(c, x + d * 1.25, y + 2.0, .95, u, 1.6, "#4C6C3C", n=11, seed=j, lit=.5) for j, u in enumerate((-.1, .6, 1.3, 1.9, 2.6, 3.2))]
        person(c, x - d * .1, y + 1.3, .62, *who, s, False, smile, look=-d * .5); X = x - d * .95; box(c, X, y + .95, .62, .42, .07, "#4A342A"); disc(c, X, y + 1.02, .12, mix("#C98A4A", "#FFF0B0", talk)); line(c, [(X, y + .75), (X - d * .15, y + .1), (X - d * .4, y - .8)], .06, "#2A1C1A")
        nut > .01 and coconut(c, x + d * .55, y + .92, .27 * nut)
    CB = staticmethod(lambda u: (lerp(-4.0, 4.0, u) + 0., .55 - 3.1 * (4 * u * (1 - u)) ** .55 + .06 * np.sin(9 * u)))
    def pulse(self, c, u0, col, code, k=1.):
        """Dots and dashes that run along the cable."""
        for j, q in enumerate(code):
            u = u0 - .035 * j
            if 0 < u < 1: X, Y = self.CB(u); X2, Y2 = self.CB(min(1, u + .001)); glow(c, X, Y, .5 * k, col, .6); c.save(); c.translate(X, Y); c.rotate(float(np.arctan2(Y2 - Y, X2 - X))); box(c, 0, 0, .26 * k if q else .12 * k, .12 * k, .06 * k, col); c.restore()
    def story(self, c, s):
        z, x, y = path(s, (0, 1.0, 0, 0), (self.tm, 1.22, 0, -.8), (self.nob, 1.08, .5, .32), (self.nut, 1.08, -.5, .32), (self.only, 1.3, 0, -1.1), d=1.5); w = self.w; W0 = (("#6B3F26", "#C9785A", "#E8B088"), ("#2E1F22", "#E3B95E", "#8E5E40"))
        with view(c, x, y, z):
            self.water(c, s); up = ease(self.taps - .3, self.taps + .9, s); ans = s > self.ans; line(c, [self.CB(u) for u in np.linspace(0, 1, 50)], .14, "#1E1618"); line(c, [self.CB(u) for u in np.linspace(0, 1, 50)], .05, "#8A6A5A")
            self.isle(c, -4.6, 1.6, s, W0[0], .6, ease(self.nut, self.nut + .4, s), .5 + .5 * sin(6 * s)); self.isle(c, 4.6, 1.6, s, W0[1], .5 + .5 * ease(self.nob, self.nob + .3, s), 0, .5 + .5 * sin(6 * s + 2))
            CODE = ((1, 0, 1), (0, 0, 1, 1), (1, 1, 0), (0, 1, 0, 0))
            for i in range(14):                                     # messages, both ways; later the octopus answers for one of them
                t0 = self.sea + .6 + 1.15 * i
                if s < t0 or t0 > self.nut - .2: continue
                f = (s - t0) / 2.2; code = CODE[i % 4]
                if t0 < self.ans - .5: self.pulse(c, f if i % 2 == 0 else 1.1 - f, "#FFD58A" if i % 2 == 0 else "#F2A48E", code)
                else: 0 <= f < 1 and self.pulse(c, .54 + .5 * f, "#E58AA0", code, 1.25)
            nt = ease(self.nut + .3, self.nut + .8, s); kn = clip((s - self.nut - .6) / 2.2)
            for j in range(26):                                     # the coconut becomes dots and dashes
                u = kn * 1.25 - .012 * j - .02
                if 0 < u < .52 and nt > 0: X, Y = self.CB(u); q = .10 * (U[j, 3] - .5); disc(c, X, Y + q, .055, "#D9A06A")
            tap = self.during(s, self.ans, self.nut - .3) ; pz = ease(self.nut + 1.6, self.nut + 2.3, s); lx = .5 * sin(1.1 * s) if s < self.ans else .8; Xo, Yo = self.CB(.54); oy = lerp(-6.2, -2.35, up); octopus(c, -1.35, oy - .15, .82, s, tap + .35 * (self.tm < s < self.ans), pz, (lerp(lx, .6, pz), .5), ((Xo + 1.35) / .82, (Yo - oy + .15) / .82))
            if pz > .01:                                            # it turns the dots over and over
                for j in range(26): u = 2 * PI * j / 26 + .9 * s; r = .62 + .12 * sin(3 * u); disc(c, 1.75 + r * cos(u), -2.9 + .55 * r * sin(u) + .15 * sin(2 * s + j), .06, "#D9A06A", pz)
            e0 = self.only
            if s > e0: 
                e = pop(s, e0, .4); cx, cy = 0.3, .55; [line(c, [(cx, cy), (X, Y)], .05, "#F0D8A8", .8 * pop(s, e0 + .35 + .28 * i, .3)) for i, (X, Y) in enumerate(((-2.7, 1.25), (3.0, 1.35), (-2.9, -.35), (3.2, -.3)))]; box(c, cx, cy, (w["nut"].w * .72 + .5) * e, .72 * e, .12, "#FBF1DA", 1, "#C9A778", .04); w["nut"].draw(c, cx, cy, .72 * e)
                for i, (X, Y) in enumerate(((-2.7, 1.25), (3.0, 1.35), (-2.9, -.35), (3.2, -.3))): q = min(1, pop(s, e0 + .4 + .28 * i, .35)); W = w[f"k{i}"]; q > .02 and (box(c, X, Y, (W.w * .8 + .5) * q, .62 * q, .3, "#5A3A52", 1, "#F0D8A8", .04), W.draw(c, X, Y, .8 * q))
        self.src(c, "src"); self.tag(c)
    def text_only(self, c, s):
        """More text sinks down to it, and still no coconut."""
        t0, w = self.a2, self.w; z = 1.0 + .02 * (s - t0); n = 34 if s > self.more else 16
        with view(c, 0, -.3, 1.1 * z):
            self.water(c, s, 4.6); octopus(c, 0, -1.35, 1.12, s, 0, .8, (.5 * sin(1.4 * s), .7), (2.5, 1.0))
            for i in range(n):
                q = U[700 + i]; st = -6 + .35 * i if i < 16 else self.more - t0 + .12 * (i - 16); f = (s - t0 - st) / (5.5 + 2 * q[0]); f = min(f, 1); X = -6.8 + 13.6 * q[1]; X += np.sign(X) * 1.1 if abs(X) < 2.3 else 0; Y = lerp(5.2, -3.6 + .9 * q[2], f); f > 0 and page(c, X + .25 * sin(1.5 * s + i) * (1 - f), Y, 1.15, 1.5, .5 * sin(.9 * s + 5 * q[3]) * (1 - .5 * f), .92, i, "#F0E8CC")
        self.src(c, "src"); self.tag(c)
    # ---- the palm house again
    def opening(self, c, s):
        m, w = self.m, self.w; house(m, c, s, 1.5 + .01 * s, .5, -.1, .10, day=.9); a = swing(s, [(1.0, tilt(1.0))]); perch(c, .6, -1.5, 9.4, a, k=1.5, top=5); hang(c, .6, -1.5, w["p4b"], a, 1.4, 0, 1, .95)
        X, Y = on_bar(.6, -1.5, a, -4.3); X, Y, wg, l, u = fly(s, .1, 1.0, (-9, 3), (X, Y + .09), .6); f = ease(.9, 1.5, s); bird(c, X, Y, 1.45, "cream", s, 1, wing=wg, lift=l, turn=u)
        if f > .01: board(c, 2.0 - .6 * (1 - f), 1.55, 8.4 * f, 4.0 * f, 1, .01 * sin(s)); [w[k].draw(c, 2.0, 2.75 - 1.15 * i, f, f) for i, k in enumerate(("by1", "by2", "by3"))]
        self.src(c, "src"); self.tag(c)
    def othello(self, c, s):
        m, t0, w = self.m, self.b, self.w; house(m, c, s, 1.35 + .004 * (s - t0), -.4, .1, .22, day=.92); f = ease(t0 + .1, t0 + .7, s); y0 = 7 * (1 - f); x0, sz = -2.9, .78; box(c, x0 + .1, .25 + y0 - .12, 7.0, 7.0, .18, SHADOW, .5); box(c, x0, .25 + y0, 7.0, 7.0, .18, "#5E3C26"); box(c, x0, .25 + y0, 6.4, 6.4, .04, "#5E8A4E"); done = s > self.turn + .55; g = clip((s - self.turn) / .7)
        [line(c, [(x0 - 3.12 + sz * i, -2.87 + y0), (x0 - 3.12 + sz * i, 3.37 + y0)], .03, "#3A5A34") for i in range(9)]; [line(c, [(x0 - 3.12, -2.87 + y0 + sz * i), (x0 + 3.12, -2.87 + y0 + sz * i)], .03, "#3A5A34") for i in range(9)]
        P2 = lambda r, q: (x0 - 3.12 + sz * (q + .5), 3.37 + y0 - sz * (r + .5)); on = f > .95
        for r, q in (M1 if done else M0): X, Y = P2(r, q); new = done and (r, q) not in M0; disc(c, X, Y, .13 + .03 * sin(4 * s) + .07 * new, "#FFD54A" if new else "#FFF6DC", .9 * on * (ease(self.turn + .55, self.turn + 1., s) if done else 1))
        for r in range(8):
            for q in range(8):
                if B0[r][q]:
                    X, Y = P2(r, q); me = (r, q) == FLIP; v = B0[r][q]; sx = 1.
                    if me: sx = max(.06, abs(cos(PI * g))); v = v if g < .5 else -v; hi = ease(self.disc - .2, self.disc + .3, s); glow(c, X, Y, 1.0, "#FFD54A", .9 * hi)
                    c.save(); c.translate(X, Y); c.scale(sx if abs(sx) > .01 else .01, 1); disc(c, .03, -.05, .33, SHADOW, .5); disc(c, 0, 0, .33, "#2A2220" if v > 0 else "#FBF6EC"); me and (c.new_path(), ink(c, "#FFC93A", hi), c.set_line_width(.09), c.arc(0, 0, .30, 0, 7), c.stroke()); disc(c, -.09, .10, .08, "#FFFFFF", .22 if v > 0 else .9); c.restore()
        e = ease(t0 + .8, t0 + 1.2, s); board(c, 3.95, 2.3, 5.4, 1.35, e); w["n81"].draw(c, 3.95, 2.3, 1, e, room=4.9); perch(c, 4.0, -1.9, 5.0, .02 * sin(1.2 * s), k=1.25, top=1.4 if e > .5 else 5); bird(c, 4.0, -1.8, 1.65, "moss", s, -1, nod=.10 * self.during(s, self.turn, self.turn + 1), look=(.5, -.1)); self.src(c, "s81", e); self.tag(c)
    def texas(self, c, s):
        m, t0, w = self.m, self.an, self.w; house(m, c, s, 1.3 + .004 * (s - t0), .4, .1, .25, day=.94); f = ease(t0 + .1, t0 + .6, s); y0 = -7.5 * (1 - f); board(c, 0, .35 + y0, 13.0, 6.5, **GREEN); box(c, 0, 2.95 + y0, 9.9, .85, .10, "#F6E9CC", 1, "#C9974E", .05); w["ant"].draw(c, 0, 2.95 + y0)
        box(c, 0, 1.75 + y0, 11.6, .95, .12, "#FBF1DA"); w["cap"].draw(c, 0, 1.75 + y0, 1, 1, room=11.0); out = ease(self.cal - .5, self.cal + .3, s); inn = ease(self.cal + .1, self.cal + .8, s); au = (1 - ease(self.sac - .3, self.sac, s)) * lerp(1, .3, inn); sa = ease(self.sac, self.sac + .4, s); xL, xR, y = -3.1, 3.3, -.65 + y0
        h1 = ease(t0 + .9, t0 + 1.4, s); h2 = ease(t0 + 1.5, t0 + 2.0, s); line(c, [(-3.1, 1.25 + y0), (-3.1, lerp(1.25, .25, h1) + y0)], .10, "#F0C890"); arrow(c, (-.55, y), (lerp(-.5, .9, h2) + .05, y), .13, "#F0C890", h2)
        box(c, xL, y, 4.9, 1.7, .16, None, 1, "#C9974E", .06)          # the place that can be filled
        oy = 4.6 * out; h1 > .02 and out < 1 and (glow(c, xL, y + oy, 2.6, "#FFD54A", .45 * h1), box(c, xL, y + oy, 4.4, 1.35, .14, "#FFE58C", h1, "#E8A820", .07), w["tx"].draw(c, xL, y + oy, 1, h1)) if out < .55 else None
        inn > .01 and (glow(c, xL, y - 4.5 * (1 - inn), 2.6, "#F2A48E", .4), box(c, xL, y - 4.5 * (1 - inn), 4.4, 1.35, .14, "#F6C9A8", 1, "#C9604A", .07), w["ca"].draw(c, xL, y - 4.5 * (1 - inn), 1, 1, room=4.0))
        h2 > .02 and box(c, xR, y, 4.8, 1.35, .14, mix("#FFF6E0", "#FFFFFF", sa), h2, "#C9974E", .06); w["au"].draw(c, xR, y, 1, h2 * au); sa > .01 and (glow(c, xR, y, 3.2, "#FFF0C0", .5 * sa), box(c, xR, y, 4.8, 1.35, .14, "#FFFFFF", sa, "#C9974E", .06), w["sac"].draw(c, xR, y, lerp(1.2, 1, sa), sa, room=4.4))
        for i, (X, col) in enumerate(((-3.1, 0), (3.3, 1))): pass
        self.src(c, "s86", f)
    def touch(self, c, s):
        """What that counts against, and what it doesn't touch."""
        m, t0, w = self.m, self.b2, self.w; house(m, c, s, 1.4 + .006 * (s - t0), .3, -.1, .12, day=.95); r = restless(s, .05); perch(c, 0, 2.35, 11.6, r, k=1.5, top=5); fall = ease(t0 + 1.5, t0 + 2.3, s)
        for k, X, sub, t1 in (("hap", -3.45, "dep", self.dep), ("mean", 3.45, "mt", self.mean)):
            hx, hy = on_bar(0, 2.35, r, X); tr = -.16 * fall + .02 * sin(2 * s) if k == "hap" else .012 * sin(1.1 * s); e = ease(t1, t1 + .4, s); c.save(); c.translate(hx, hy); c.rotate(tr); line(c, [(0, 0), (0, -1.0)], .05, "#5A3A22"); board(c, 0, -2.0, 6.3, 2.5, 1); w[k].draw(c, 0, -1.65); w[sub].draw(c, 0, -2.60, .92, e); c.restore()
        e = ease(self.wm, self.wm + .5, s)
        if e > .01: y = -2.36 - 3 * (1 - e); board(c, 0, y, 8.4, 1.56, 1, .008 * sin(s)); w["wm"].draw(c, 0, y + .3); w["wm2"].draw(c, 0, y - .36, 1, ease(self.sm, self.sm + .4, s))
        self.src(c, "sb", ease(t0 + .3, t0 + .7, s))
        bird(c, *on_bar(0, 2.45, r, 0), .72, "plum", s, 1 if s < self.mean else -1); front(m, c, s, .7, which=(6, 7)); X, Y, wg, l, u = fly(s, t0 + .2, t0 + 1.4, (9, -1), (-4.6, -2.9), .5); perch(c, -4.6, -3.0, 2.8, 0, k=1, top=-2.2) if False else None; self.tag(c)
    def head_(self, c, s):
        """A board in its head, and the coconut far above the water."""
        t0 = self.head
        with view(c, 0, 0, 1 + .012 * (s - t0)):
            self.water(c, s, 2.45); self.isle(c, 4.3, 2.35, s, ("#2E1F22", "#E3B95E", "#8E5E40"), .6); glow(c, 2.5, 3.25, 1.2, "#FFF0C8", .6 * ease(self.still_, self.still_ + .4, s)); coconut(c, 2.45, 3.2, .42 + .06 * ease(self.still_, self.still_ + .4, s), .2 * sin(s)); octopus(c, -1.2, -1.55, 1.75, s, 0, .5, (.8, .9), (2.6, 1.7)); g = ease(t0 + .5, t0 + 1.1, s)
            if g > .01:
                with at(c, -1.2, 1.42, 1.0 * g, .03 * sin(s)): box(c, 0, 0, 2.7, 2.1, .12, "#5E3C26", g); box(c, 0, 0, 2.5, 1.9, .03, "#5E8A4E", g); [line(c, [(-1.25 + 2.5 * i / 6, -.95), (-1.25 + 2.5 * i / 6, .95)], .02, "#3A5A34", g) for i in range(7)]; [line(c, [(-1.25, -.95 + 1.9 * i / 5), (1.25, -.95 + 1.9 * i / 5)], .02, "#3A5A34", g) for i in range(6)]; [disc(c, -1.04 + .4167 * q, .76 - .38 * r, .15, "#2A2220" if v else "#FBF6EC", g) for r, q, v in ((1, 2, 1), (1, 3, 0), (2, 2, 0), (2, 3, 1), (3, 3, 1), (3, 2, 1), (2, 4, 0))]
        self.tag(c)
    NODES = ((0., .5), (-4.2, 2.35), (4.2, 2.35), (4.1, -1.7))
    def net(self, c, s, k, a=1., stampx=1.):
        """Words that hold each other: stamp, letter, payment, delivery."""
        w = self.w; N = [(x + .06 * sin(1.1 * s + i), y + .06 * cos(1.3 * s + 2 * i)) for i, (x, y) in enumerate(self.NODES)]; on = [1, ease(self.let, self.let + .4, s), ease(self.pay, self.pay + .4, s), ease(self.pay + .7, self.pay + 1.1, s)]
        for i in range(4):
            for j in range(i): line(c, [N[i], N[j]], .07, "#F0D8A8", .9 * a * min(on[i], on[j]))
        for i in range(1, 4): W = w[f"w{i}"]; on[i] > .02 and (box(c, *N[i], W.w + .7, .95, .16, "#FBF1DA", on[i] * a, "#C9A778", .05), W.draw(c, *N[i], 1, on[i] * a))
        return N
    def stamp_(self, c, s):
        m, t0, w = self.m, self.c, self.w; house(m, c, s, 1.25 + .005 * (s - t0), -.3, .2, .18, day=.97, cam="high"); n = 1 - ease(self.st - .3, self.st + .1, s)
        if n > .01: board(c, -.6, .6, 7.6, 3.4, n); w["ph1"].draw(c, -.6, 1.25, 1, n); w["ph2"].draw(c, -.6, -.05, 1, n); bird(c, 4.6, -2.0, 1.6, "coral", s, -1, a=n); perch(c, 4.6, -2.1, 4.0, .02 * sin(s), k=1.2, top=5, a=n) if n > .99 else None
        e = pop(s, self.st, .45); wg = ease(self.wing, self.wing + .4, s); N = self.NODES
        if e > .02:
            s > self.ties and self.net(c, s, 1); y = .5 + .25 * wg * sin(2.6 * s) * 1; stamp(c, .25 * wg * sin(1.7 * s), y, 1.35 * min(1, e) * lerp(1.15, 1.0, wg), s, wg)
            W = w["w0"]; box(c, 0, -1.75, W.w + .7, .85, .14, "#FBF1DA", min(1, e), "#C9A778", .05); W.draw(c, 0, -1.75, 1, min(1, e))
        railing(c, -3.0); self.src(c, "ph"); self.tag(c)
    def tied(self, c, s):
        """Your net is tied to the world. The octopus's floats."""
        m, t0, w = self.m, self.reply, self.w; house(m, c, s, 1.5 + .006 * (s - t0), .6, -.1, .10, day=1.); g = ease(self.world, self.world + .9, s); o = ease(self.rest - .4, self.rest + .2, s)
        def small(x, y, k, u): 
            N = [(x + k * a + .05 * sin(1.2 * s + i + u), y + k * b + .05 * cos(1.4 * s + 2 * i)) for i, (a, b) in enumerate(((0, 1.0), (-1.7, .3), (1.7, .4), (-.9, -.9), (1.0, -.8)))]; [line(c, [N[i], N[j]], .07, "#F0D8A8") for i in range(5) for j in range(i)]; [box(c, *p, .95 * k, .5 * k, .1, "#FBF1DA", 1, "#C9A778", .04) for p in N]; [line(c, [(p[0] - .3 * k, p[1]), (p[0] + .3 * k, p[1])], .07, "#8A7A66") for p in N]; return N
        N = small(-3.5, 1.45, 1.15, 0); p = N[3]; q = (-3.6, -2.0); g > .01 and line(c, [p, (lerp(p[0], q[0], g) - .15 * sin(3 * s) * (1 - g), lerp(p[1], q[1] + .5, g))], .10, "#C96A4E")
        hx = -9 * (1 - g); hand(c, 0, 0, .01) if False else None
        c.save(); c.translate(-3.4 + hx, -2.3); c.scale(-1, 1); hand(c, .2, -.1, .95, "#8E5E40", "#6F8F55"); c.restore(); letter(c, -3.6 + hx, -2.0, .82, .05, 1, True); c.save(); c.translate(-3.4 + hx, -2.3); c.scale(-1, 1); hand(c, .2, -.1, .95, "#8E5E40", "#6F8F55", front_=True); c.restore()
        box(c, 3.55, .05, 6.2, 7.0, .3, "#4A2C4A", 1, "#C9974E", .08); c.save(); rounded(c, 3.55, .05, 6.05, 6.85, .28); c.clip(); c.translate(3.55, 0); self.water(c, s, 3.0); c.translate(-3.55, 0); small(3.55, 1.45, 1.0, 2); octopus(c, 3.4, -2.35, .82, s, 0, .5 + .5 * o, (.2, .9), (1.6, 1.9)); c.restore()
        enamel(c, w["yours"], -5.75, 3.25, .8) if False else self.plate(c, "yours", -3.5, 3.45, 1); self.plate(c, "its", 3.55, 3.30, 1); self.tag(c)
    def film(self, c, s): self.cuts(c, s, (0, self.opening), (self.sea, self.story), (self.a2 - .4, self.text_only), (self.b, self.othello), (self.an, self.texas), (self.b2, self.touch), (self.head, self.head_), (self.c, self.stamp_), (self.reply, self.tied))
