"""The mapmaker's table: a carved wooden city inside a rim of raw wool. Everything is drawn from a seed, so that the same roof stands in the same place in every view.

    P = Plan(tilt); P.paint(c)        draws the table in its own units: the square at 0, 0, the outer wall at R_CITY, y is squashed by the tilt
"""
import numpy as np, cairo
from kit import *
R_CITY, HX, HY = 3.52, 6.7, 4.75
AVENUES = [np.radians(a) for a in (30, 150, 270)]
WOODS = dict(honey=("#E0A95C", "#C98A41"), pear=("#D99B70", "#B87450"), plum=("#A06A78", "#7C4A5C"), moss=("#98A06A", "#747E4C"), cream=("#F0DDB6", "#D2B684"), rust=("#C9704A", "#9E4E34"), wal=("#96694A", "#6E4832"))
ZONES = [("rust", "cream"), ("honey", "cream"), ("moss", "pear"), ("plum", "cream"), ("rust", "honey"), ("moss", "cream"), ("plum", "pear"), ("wal", "honey"), ("honey", "pear"), ("rust", "cream"), ("moss", "honey")]


def grain(c, x0, y0, w, h, base, seed, n=160, dark="#6B432C", light="#F0C48A", a=.13, lo=.3, hi=2.4):
    """Long, slightly wavy lines of wood."""
    r = np.random.default_rng(seed); rect(c, x0 + w / 2, y0 + h / 2, w, h, base); c.save(); c.rectangle(x0, y0, w, h); c.clip()
    for _ in range(n):
        x, y, l = x0 + r.random() * w, y0 + r.random() * h, r.uniform(lo, hi); b = r.uniform(-.03, .03); c.move_to(x, y); c.curve_to(x + l / 3, y + b, x + 2 * l / 3, y - b, x + l, y + b * .5); ink(c, dark if r.random() < .6 else light, a * r.uniform(.4, 1.3)); c.set_line_width(r.uniform(.008, .035)); c.stroke()
    c.restore()
def river_x(y): return 1.13 + .16 * np.sin(2.4 * y + .5)


class Plan:
    def __init__(self, tilt=.56, sun=1.):
        self.k = tilt; self.s = (1 - tilt ** 2) ** .5; self.sun = sun; self.houses = self.layout()
    def pt(self, x, y, h=0.): return x, y * self.k + h * self.s
    # ------------------------------------------------------------ the plan of the city
    def layout(self):
        r = np.random.default_rng(147); out = []
        for b, (lo, hi, n) in enumerate([(.78, 1.56, 3), (1.74, 2.22, 2), (2.40, 2.84, 2), (2.99, 3.40, 2)]):
            for q, rad in enumerate(np.linspace(lo + .08, hi - .06, n)):
                m = int(2 * np.pi * rad / .30)
                for i in range(m):
                    a = 2 * np.pi * (i + .5 * (q % 2)) / m + r.uniform(-.02, .02); x, y = rad * np.cos(a), rad * np.sin(a); clock = (90 - np.degrees(a)) % 360
                    if min(abs((a - z + np.pi) % (2 * np.pi) - np.pi) for z in AVENUES) * rad < .16: continue
                    if any((x - lx) ** 2 + (y - ly) ** 2 < lr ** 2 for lx, ly, lr in KEEP): continue
                    if x > 0 and -1.5 < y < 1.75 and abs(river_x(y) - x) < .22: continue
                    zone = int(clock // 90) if b == 0 else 4 + int(clock // 180) if b == 1 else 5 + b + int(clock // 120) % 2
                    out.append((x, y, r.uniform(.20, .27), r.uniform(.16, .22), r.uniform(.17, .34) * (1.2 if b == 0 else 1), zone % 11, int(r.integers(0, 1 << 30))))
        return out
    def shadow(self, c, x, y, w, d, h, a=.30):
        L = -.95 * h; poly(c, [self.pt(x - w / 2, y), self.pt(x + w / 2, y), self.pt(x + w / 2, y + d), self.pt(x + w / 2 + L, y + d - .25 * h), self.pt(x - w / 2 + L, y + d - .25 * h), self.pt(x - w / 2 + L, y - .25 * h)], "#3A2028", a * self.sun)
    def house(self, c, x, y, w, d, h, zone, seed):
        r = np.random.default_rng(seed); roof, wall = ZONES[zone]; j = r.uniform(-.12, .12); rl, rd, wl, wd = [mix(q, "#FFE6B0" if j > 0 else "#5A3428", abs(j)) for q in WOODS[roof] + WOODS[wall]]
        X, Y = self.pt(x, y); H, D, rh = h * self.s, d * self.k, .13 * self.s + .02
        g = cairo.LinearGradient(X - w / 2, 0, X + w / 2, 0); g.add_color_stop_rgb(0, *wd); g.add_color_stop_rgb(.8, *wl); c.set_source(g); c.rectangle(X - w / 2, Y, w, H); c.fill()
        for q in range(3): z = Y + H * r.random(); line(c, [(X - w / 2, z), (X + w / 2, z)], .004, wd, .5)
        if r.random() < .55:             # the ridge runs along the front
            top = rh + D * .55; poly(c, [(X - w / 2 - .018, Y + H - .012), (X + w / 2 + .018, Y + H - .012), (X + w / 2 - .02, Y + H + top), (X - w / 2 + .02, Y + H + top)], rl)
            for q in range(1, 5): z = q / 5; line(c, [(X - w / 2 - .018 + .038 * z, Y + H + top * z), (X + w / 2 + .018 - .038 * z, Y + H + top * z)], .006, rd, .8)
            [line(c, [(X + (v - .5) * w, Y + H + top * q / 5), (X + (v - .5) * w, Y + H + top * (q + 1) / 5)], .004, rd, .6) for q in range(5) for v in (np.arange(1, 7) + .5 * (q % 2)) / 7.5]
            line(c, [(X - w / 2 + .02, Y + H + top), (X + w / 2 - .02, Y + H + top)], .014, mix(rl, "#FFF0CC", .55)); line(c, [(X - w / 2 - .018, Y + H - .012), (X + w / 2 + .018, Y + H - .012)], .010, mix(rd, "#2A1418", .45))
        else:
            G = .16 * self.s + .03; e = w / 2 + .02; poly(c, [(X - e, Y + H - .02), (X, Y + H + G), (X, Y + H + G + D), (X - e, Y + H + D - .02)], rd); poly(c, [(X + e, Y + H - .02), (X, Y + H + G), (X, Y + H + G + D), (X + e, Y + H + D - .02)], rl)
            for q in range(1, 5): u = q / 5; line(c, [(X - e * u, Y + H + G * (1 - u)), (X - e * u, Y + H + D + G * (1 - u))], .005, mix(rd, "#2A1418", .3), .7); line(c, [(X + e * u, Y + H + G * (1 - u)), (X + e * u, Y + H + D + G * (1 - u))], .005, rd, .7)
            poly(c, [(X - w / 2, Y + H - .01), (X + w / 2, Y + H - .01), (X, Y + H + G - .02)], mix(wl, wd, .3)); line(c, [(X, Y + H + G), (X, Y + H + G + D)], .012, mix(rl, "#FFF0CC", .5)); disc(c, X, Y + H + G * .32, .018, "#5A3640")
        n = 2 if w > .23 else 1; trim = mix(wl, "#FFF6DC", .6)
        for q in range(n): wx = X + (q - .5) * w * .46 if n == 2 else X - .045; rect(c, wx, Y + H * .60, .052, .072, trim); rect(c, wx, Y + H * .60, .036, .056, "#6A4048" if r.random() < .6 else "#FFD894"); line(c, [(wx, Y + H * .60 - .028), (wx, Y + H * .60 + .028)], .006, trim)
        dh = .11 * self.s; box(c, X if n == 2 else X + .055, Y + dh / 2, .05, dh, .012, ("#7C4A5C", "#5E6B3E", "#8A4632", "#A8763A")[r.integers(4)]); ink(c, "#3A2028", .30); c.set_line_width(.005); c.rectangle(X - w / 2, Y, w, H); c.stroke()
        if r.random() < .5: q = X + r.uniform(-.3, .3) * w; z = Y + H + rh + D * .35; rect(c, q, z + .035, .035, .09, mix(rd, "#5A3428", .3)); rect(c, q, z + .082, .048, .014, mix(rl, "#FFF0CC", .3))
    # ------------------------------------------------------------ table, ground, walls
    def ground(self, c):
        c.save(); c.scale(1, self.k); disc(c, -.05, -.12, R_CITY + .16, "#3A2028", .35); disc(c, 0, 0, R_CITY, "#C99B66"); r = np.random.default_rng(7)
        for lo, hi, col in ((2.92, 3.45, "#D6AC78"), (2.33, 2.87, "#CBA06C"), (1.68, 2.27, "#D9B280"), (.66, 1.62, "#CDA26E")): disc(c, 0, 0, hi, col); disc(c, 0, 0, lo, "#EBCF9E")
        for _ in range(900): a, q = r.random() * 6.3, 3.4 * r.random() ** .5; line(c, [(q * np.cos(a), q * np.sin(a)), (q * np.cos(a) + r.uniform(.03, .2), q * np.sin(a) + r.uniform(-.01, .01))], .006, "#8A5B3A", .25)
        for a in AVENUES: line(c, [(.5 * np.cos(a), .5 * np.sin(a)), (3.5 * np.cos(a), 3.5 * np.sin(a))], .20, "#F0D8AA"); [disc(c, q * np.cos(a) + r.uniform(-.06, .06), q * np.sin(a) + r.uniform(-.06, .06), .018, "#CFAE7C", .8) for q in np.linspace(.6, 3.4, 90)]
        P = [(river_x(y), y) for y in np.linspace(1.72, -1.42, 60)]; line(c, P, .23, "#8A6040"); line(c, P, .17, "#3B82F6"); [line(c, [(x + o, y) for x, y in P[2:-2]], .012, "#A9CBFF", .7) for o in (-.04, .035)]
        for rr, col in ((.60, "#B98A5A"), (.56, "#F2E0B8")): disc(c, 0, 0, rr, col)
        for q, m in ((.50, 26), (.40, 21), (.30, 16), (.20, 10)):
            for i in range(m): a0, a1 = 2 * np.pi * i / m + q, 2 * np.pi * (i + .86) / m + q; c.new_path(); c.arc(0, 0, q, a0, a1); c.arc_negative(0, 0, q - .085, a1, a0); c.close_path(); ink(c, ("#E3C48E", "#EED6A6", "#D9B47C")[(i * 7 + m) % 3]); c.fill()
        c.restore()
    def wall(self, c, front):
        """The low outer wall, its far half before the houses and its near half after them."""
        n = 150
        for i in range(n):
            a0, a1 = 2 * np.pi * i / n, 2 * np.pi * (i + 1) / n; am = (a0 + a1) / 2
            if (np.sin(am) < 0) != front or min(abs((am - z + np.pi) % (2 * np.pi) - np.pi) for z in AVENUES) < .035: continue
            h = .11 + .035 * (i % 2); p, q = (R_CITY * np.cos(a0), R_CITY * np.sin(a0)), (R_CITY * np.cos(a1), R_CITY * np.sin(a1)); lit = .5 + .5 * np.cos(am - .3); poly(c, [self.pt(*p), self.pt(*q), self.pt(*q, h), self.pt(*p, h)], mix("#A5744C", "#E9C48E", lit)); line(c, [self.pt(*p, h), self.pt(*q, h)], .022, mix("#C99B66", "#FBE6BC", lit))
        for a in AVENUES:
            if (np.sin(a) < 0) != front: continue
            for s in (-1, 1): X, Y = self.pt(R_CITY * np.cos(a + s * .045), R_CITY * np.sin(a + s * .045)); rect(c, X, Y + .15 * self.s, .10, .30 * self.s, "#D9AE76"); poly(c, [(X - .07, Y + .30 * self.s), (X + .07, Y + .30 * self.s), (X, Y + .30 * self.s + .13)], "#A85A40")
    def table(self, c):
        w, h = HX, HY * self.k; box(c, 0, -.16, 2 * w + .9, 2 * h + .9, 1.2, "#2A1518", .45); box(c, 0, -.16, 2 * w + .3, 2 * h + .34, 1.0, "#6E4430"); c.save(); rounded(c, 0, 0, 2 * w + .3, 2 * h + .3, 1.0); c.clip(); grain(c, -w - .3, -h - .3, 2 * w + .6, 2 * h + .6, "#B07A4E", 3, 700); c.restore()
    def height(self, x, y): d = np.hypot(x, y) - R_CITY; return .10 + .34 * clip(d) * (.55 + .45 * np.sin(1.3 * x + 2 * np.sin(.9 * y)))
    def wool(self, c, near=None, seed=5):
        """Locks of raw wool, back to front. near=False draws those behind the city, True those before it."""
        r = np.random.default_rng(seed); L = []
        for gy in np.arange(-HY, HY + .1, .27):
            for gx in np.arange(-HX, HX + .1, .27):
                x, y = gx + r.uniform(-.12, .12), gy + r.uniform(-.12, .12); u = r.random(4); d = np.hypot(x, y) - R_CITY
                if d > .12 and (x - ISLE[0]) ** 2 + (y - ISLE[1]) ** 2 > .72 and abs(x / HX) ** 5 + abs(y / HY) ** 5 < 1.08: L.append((y, x, u, d))
        for y, x, u, d in sorted(L, key=lambda t: -t[0]):
            if near is not None and (y < 0) != near: continue
            h = self.height(x, y); X, Y = self.pt(x, y, h); lock(c, X, Y, .23 * (.85 + .4 * u[0]) * (1 if d > .35 else .72), int(u[1] * 1e6), .55 + 1.6 * (h - .27) + .03 * x)
    def paint(self, c, wool=True):
        self.table(c); self.ground(c); wool and self.wool(c, False); self.wall(c, False)
        for x, y, w, d, h, z, s in self.houses: self.shadow(c, x, y, w, d, h)
        things = [(t[1], lambda t=t: self.house(c, *t)) for t in self.houses] + [(y, lambda f=f, x=x, y=y, k=k: f(self, c, x, y, k)) for f, x, y, k in MARKS if self.k < .96 or f is not m_wheel]
        for y, f in sorted(things, key=lambda t: -t[0]): f()
        self.wall(c, True); wool and self.wool(c, True)
        m_isle(self, c, *ISLE, 1); m_bridge(self, c, 0, 0, 1)


def lock(c, X, Y, q, seed, lit=.6):
    """One lock of raw wool: soft lobes first, then thick little curls that overlap and catch the light on their upper right."""
    r = np.random.default_rng(seed); lit = clip(lit); c.save(); c.translate(X, Y)
    g = cairo.RadialGradient(0, -.1 * q, .5 * q, 0, -.1 * q, 1.45 * q); [g.add_color_stop_rgba(t, *rgb("#8A6650"), a) for t, a in ((0, .55), (.5, .30), (1, 0))]; c.set_source(g); c.new_path(); c.arc(0, -.1 * q, 1.45 * q, 0, 7); c.fill()
    tone = lambda k: mix("#C9A884", "#EBD8B6", 2 * k) if k < .5 else mix("#EBD8B6", "#FFFAEB", 2 * k - 1)
    for i in range(9):
        a = i * 2.4; d = q * (.75 if i < 6 else .3); x, y, R = d * np.cos(a), d * np.sin(a) * .8, q * r.uniform(.42, .6); k = clip(.35 + .30 * (x * .5 + y) / q + .45 * (lit - .5)); g = cairo.RadialGradient(x + .3 * R, y + .35 * R, .05 * R, x, y, R); g.add_color_stop_rgb(0, *tone(clip(k + .30))); g.add_color_stop_rgb(1, *tone(clip(k - .10))); c.set_source(g); c.new_path(); c.arc(x, y, R, 0, 7); c.fill()
    P = sorted([(r.random() * 6.28, q * 1.02 * r.random() ** .5, r.uniform(.22, .40), r.uniform(0, 6.28), r.uniform(4.2, 8.), 1 if r.random() < .5 else -1, r.uniform(-.10, .10)) for _ in range(22)], key=lambda t: -t[1] * np.sin(t[0]))
    for a, d, s, t0, turn, sg, e in P:
        x, y = d * np.cos(a), d * np.sin(a); s *= q; k = clip(.42 + .34 * (x * .5 + y * .9) / q + .5 * (lit - .5) + e); th = np.linspace(0, turn, 14); rad = s * (1 - .80 * th / turn); px, py = x + rad * np.cos(t0 + sg * th), y + rad * np.sin(t0 + sg * th) * .88
        for w, col, al, ox, oy in ((.20 * q, "#93705A", .42, -.02 * q, -.045 * q), (.165 * q, tone(k), 1, 0, 0), (.06 * q, tone(clip(k + .28)), .85, .02 * q, .03 * q)):
            c.new_path(); c.move_to(px[0] + ox, py[0] + oy); [c.line_to(px[j] + ox, py[j] + oy) for j in range(1, 14)]; ink(c, col, al); c.set_line_width(w); c.stroke()
    c.restore()


# ---------------------------------------------------------------- things viewers know, each where it belongs
def _base(P, c, x, y, w=.4): X, Y = P.pt(x, y); c.save(); c.translate(X - .06, Y - .01); c.scale(1, .45); disc(c, 0, 0, w * .62, "#3A2028", .30); c.restore(); return X, Y
def m_lamps(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .8 * k), k):
        box(c, 0, .30, .96, .62, .03, "#8A5A3C", 1, "#5E3826", .02)
        for i in range(8):
            for j in range(5): on = U[i * 5 + j, 0]; glow(c, -.40 + .1145 * i, .08 + .105 * j, .10, "#FFD88A", .5 * on); disc(c, -.40 + .1145 * i, .08 + .105 * j, .036, mix("#5A3828", "#FFF0C0", on))
        for s in (-1, 1): rect(c, s * .50, .33, .05, .68, "#6E4430"); disc(c, s * .50, .69, .045, "#D9A066")
def m_doors(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .8 * k), k):
        for s, col in ((-1, "#6F7D46"), (1, "#A84E38")): box(c, s * .20, .26, .33, .52, .03, "#F0DDB6", 1, "#8A5A3C", .015); box(c, s * .20, .235, .25, .44, .02, col); [box(c, s * .20 + u * .058, .14 + .19 * v, .085, .14, .01, mix(col, "#2A1418", .22)) for u in (-1, 1) for v in (0, 1)]; disc(c, s * .20 + .09, .235, .016, "#F0DDB6")
        poly(c, [(-.42, .52), (.42, .52), (.34, .62), (-.34, .62)], "#9E4E34")
def m_owl(P, c, x, y, k): owl(c, *_base(P, c, x, y, .34 * k), k)
def owl(c, x, y, k):
    with at(c, x, y, k):
        rect(c, 0, .17, .20, .34, "#A5744C"); rect(c, 0, .35, .28, .05, "#D9AE76"); [line(c, [(-.10, .07 + .08 * i), (.10, .07 + .08 * i)], .008, "#6E4430", .7) for i in range(4)]
        fillbez(c, [(-.13, .38), (-.20, .60), (-.16, .80), (0, .80), (.16, .80), (.20, .60), (.13, .38)], "#9A6A48"); fillbez(c, [(-.08, .39), (-.10, .55), (-.07, .62), (0, .62), (.07, .62), (.10, .55), (.08, .39)], "#EBCF9E"); [line(c, [(-.05 + .05 * (i % 3) - .02, .44 + .05 * (i // 3)), (-.05 + .05 * (i % 3), .425 + .05 * (i // 3)), (-.03 + .05 * (i % 3), .44 + .05 * (i // 3))], .010, "#9A6A48") for i in range(9)]
        for s in (-1, 1): poly(c, [(s * .15, .74), (s * .16, .88), (s * .05, .79)], "#7E5238"); disc(c, s * .062, .69, .066, "#FFF4D8"); disc(c, s * .055, .69, .032, "#2A1418"); disc(c, s * .045, .70, .010, "#FFFFFF"); fillbez(c, [(s * .13, .42), (s * .24, .52), (s * .20, .66), (s * .14, .68), (s * .14, .6), (s * .10, .5), (s * .13, .42)], "#7E5238")
        poly(c, [(-.022, .66), (.022, .66), (0, .61)], "#D98A44")
def m_suitcase(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .45 * k), k): box(c, 0, .40, .18, .12, .04, None, 1, "#5E3826", .03); box(c, 0, .19, .56, .36, .05, "#A85A40", 1, "#6E3426", .015); [rect(c, s * .17, .19, .05, .36, "#E0B878") for s in (-1, 1)]; [box(c, q, .19 + .07 * i, .09, .07, .01, cl) for i, (q, cl) in enumerate(((-.06, "#F0DDB6"), (.06, "#98A06A")))]
def m_coin(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .3 * k), k): box(c, 0, .05, .34, .10, .02, "#8A5A3C"); c.save(); c.translate(0, .32); c.scale(.72, 1); disc(c, .03, 0, .21, "#7E5238"); disc(c, 0, 0, .21, "#D8B48A"); disc(c, 0, 0, .165, "#C49A6C"); c.restore(); line(c, [(-.05, .27), (0, .39), (.05, .27)], .02, "#F6E4C0")
def m_mill(P, c, x, y, k): mill(c, *_base(P, c, x, y, .6 * k), k)
def mill(c, x, y, k, turn=.35):
    with at(c, x, y, k):
        poly(c, [(-.19, 0), (.19, 0), (.12, .62), (-.12, .62)], "#E2C692"); poly(c, [(.02, 0), (.19, 0), (.12, .62), (.03, .62)], "#F8E8C6"); poly(c, [(-.15, .60), (.15, .60), (.03, .80), (-.05, .80)], "#A85A40"); box(c, 0, .09, .10, .18, .03, "#7C4A5C"); rect(c, .0, .36, .06, .08, "#6A4048")
        for i in range(4):
            with at(c, 0, .62, 1, turn + i * np.pi / 2): line(c, [(0, 0), (0, .52)], .022, "#6E4430"); rect(c, .055, .32, .10, .36, "#FFF6DC", .92); [line(c, [(.005, .16 + .08 * j), (.105, .16 + .08 * j)], .008, "#8A5A3C") for j in range(5)]
        disc(c, 0, .62, .03, "#6E4430")
def donkey(c, x, y, k, color="#A08A7C", t=0.):
    with at(c, x, y, k):
        d = mix(color, "#3A2028", .35); [rect(c, q, .09, .035, .18, d) for q in (-.16, -.09, .10, .17)]
        fillbez(c, [(-.22, .18), (-.26, .34), (-.16, .38), (0, .36), (.14, .37), (.24, .36), (.22, .20), (.12, .14), (-.12, .14), (-.22, .18)], color); line(c, [(-.22, .32), (-.27, .24), (-.265, .16)], .018, d)
        fillbez(c, [(.14, .30), (.17, .46), (.26, .56), (.34, .54), (.44, .46), (.46, .40), (.40, .38), (.34, .42), (.28, .40), (.24, .30), (.14, .30)], color); disc(c, .43, .415, .038, "#EAD9C4"); disc(c, .325, .49, .012, "#2A1418")
        for q, z in ((.26, .1 * np.sin(t)), (.31, -.05)):
            with at(c, q, .54, 1, -.05 + z): fillbez(c, [(-.02, 0), (-.05, .10), (-.03, .18), (0, .20), (.03, .16), (.03, .08), (.02, 0)], color); line(c, [(0, .03), (0, .15)], .016, "#EAC9B4")
        line(c, [(.13, .38), (.19, .50), (.25, .565)], .03, d)
def m_donkey(P, c, x, y, k): donkey(c, *_base(P, c, x, y, .5 * k), k)
def m_tower(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .4 * k), k): rect(c, 0, .42, .24, .84, "#D9AE76"); rect(c, .06, .42, .12, .84, "#EBCB96"); [box(c, 0, .20 + .22 * i, .06, .10, .02, "#6A4048") for i in range(3)]; rect(c, 0, .86, .32, .05, "#9E6A44"); glow(c, 0, .98, .34, "#FFE0A0", .8); box(c, 0, .97, .20, .18, .02, "#FFE9B4", 1, "#7E5238", .018); poly(c, [(-.17, 1.06), (.17, 1.06), (0, 1.26)], "#7C4A5C")
def m_heron(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .7 * k), k):
        rect(c, 0, .17, .74, .34, "#F0DDB6"); [rect(c, -.28 + .14 * i, .16, .045, .30, "#D2B684") for i in range(5)]; poly(c, [(-.42, .34), (.42, .34), (0, .56)], "#98A06A"); poly(c, [(-.28, .37), (.28, .37), (0, .51)], "#C6CB98")
        [line(c, [(q, .54), (q, .74)], .012, "#6E4430") for q in (-.02, .03)]; fillbez(c, [(-.20, .72), (-.10, .86), (.06, .86), (.10, .78), (.06, .72), (-.06, .70), (-.20, .72)], "#D9CFC4"); line(c, [(.06, .82), (.11, .92), (.05, 1.0), (.08, 1.07)], .032, "#D9CFC4"); disc(c, .09, 1.08, .034, "#D9CFC4"); poly(c, [(.11, 1.10), (.11, 1.065), (.25, 1.06)], "#D98A44"); line(c, [(.08, 1.11), (-.04, 1.14)], .014, "#2A1418")
def m_wheel(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .34 * k), k):
        poly(c, [(-.14, 0), (.14, 0), (.03, .30), (-.03, .30)], "#8A5A3C")
        for i in range(12): a = i * np.pi / 6; c.new_path(); c.move_to(0, .34); c.arc(0, .34, .235, a, a + np.pi / 6); c.close_path(); ink(c, ("#C9704A", "#F0DDB6", "#98A06A", "#E0A95C")[i % 4]); c.fill()
        ink(c, "#6E4430"); c.set_line_width(.028); c.new_path(); c.arc(0, .34, .24, 0, 7); c.stroke(); disc(c, 0, .34, .04, "#6E4430"); poly(c, [(-.04, .64), (.04, .64), (0, .55)], "#7C4A5C")
def m_lanterns(P, c, x, y, k):
    with at(c, *P.pt(x, y), k):
        for q in range(5): u = -.52 + .26 * q; line(c, [(u, 0), (u, .34)], .016, "#6E4430"); glow(c, u, .40, .16, "#FFD894", .75); box(c, u, .40, .11, .13, .045, ("#F6C98A", "#E99B76", "#F3E0B4", "#C98AA0", "#C9C98A")[q]); line(c, [(u - .05, .40), (u + .05, .40)], .008, "#8A5A3C", .6)
def m_kites(P, c, x, y, k):
    with at(c, *_base(P, c, x, y, .25 * k), k):
        [line(c, [(q, 0), (q, .5)], .024, "#6E4430") for q in (-.35, .35)]; line(c, [(-.35, .5), (0, .46), (.35, .5)], .010, "#5E3826")
        for q, z, cl in ((-.24, .78, "#C9704A"), (.02, .92, "#E9D2A0"), (.27, .74, "#98A06A")): line(c, [(q * .8, .47), (q, z - .1)], .006, "#5E3826"); poly(c, [(q, z + .13), (q + .09, z), (q, z - .13), (q - .09, z)], cl); line(c, [(q, z + .13), (q, z - .13)], .008, "#6E4430"); line(c, [(q, z - .13), (q + .04, z - .19), (q - .02, z - .25)], .012, cl)
def m_bridge(P, c, x, y, k):
    x0, y0 = R_CITY * np.cos(-.40), R_CITY * np.sin(-.40); x1, y1 = ISLE[0] - .66, ISLE[1] + .22; pts = [(lerp(x0, x1, u), lerp(y0, y1, u), .20 + .26 * np.sin(np.pi * u)) for u in np.linspace(0, 1, 19)]
    for a in pts[1::3]: line(c, [P.pt(a[0], a[1] - .11, 0), P.pt(a[0], a[1] - .11, a[2])], .05, "#7E5238")
    for a, b in zip(pts, pts[1:]): poly(c, [P.pt(a[0], a[1] + .11, a[2]), P.pt(b[0], b[1] + .11, b[2]), P.pt(b[0], b[1] - .11, b[2]), P.pt(a[0], a[1] - .11, a[2])], "#E2BC84"); line(c, [P.pt(b[0], b[1] + .11, b[2]), P.pt(b[0], b[1] - .11, b[2])], .012, "#8A5A3C")
    for s in (1, -1): [line(c, [P.pt(a[0], a[1] + s * .11, a[2]), P.pt(a[0], a[1] + s * .11, a[2] + .13)], .020, "#7E5238") for a in pts[::2]]; line(c, [P.pt(a[0], a[1] + s * .11, a[2] + .13) for a in pts], .022, "#A5744C")
def m_isle(P, c, x, y, k):
    X, Y = P.pt(x, y, .06); c.save(); c.translate(X, Y); c.scale(1, P.k); disc(c, -.03, -.10, .84, "#6E4430"); disc(c, 0, 0, .80, "#E9CC92"); disc(c, .06, .07, .60, "#B9BC7C"); r = np.random.default_rng(4); [disc(c, .74 * np.cos(a) * q, .74 * np.sin(a) * q, .012, "#C9A468") for a, q in zip(r.random(60) * 6.3, r.uniform(.8, 1.02, 60))]; c.restore()
    for q, z in ((.1, .42), (-.25, .34), (.34, .36), (.48, .12)): a, b = P.pt(x + q, y + z, .06); line(c, [(a, b), (a, b + .16)], .03, "#7E5238"); [poly(c, [(a - w, b + .10 + .13 * i), (a + w, b + .10 + .13 * i), (a, b + .32 + .13 * i)], cl) for i, (w, cl) in enumerate(((.17, "#6F7D46"), (.13, "#8A965A"), (.09, "#A5B070")))]
    fox(c, *P.pt(x - .22, y - .22), .8); fox(c, *P.pt(x + .24, y - .36), .72, -1)
def fox(c, x, y, k, face=1, color="#C9703C"):
    with at(c, x, y, k):
        c.scale(face, 1); [rect(c, q, .06, .026, .12, "#5A3428") for q in (-.10, -.05, .07, .12)]; fillbez(c, [(-.14, .11), (-.16, .22), (-.06, .23), (.04, .22), (.14, .24), (.18, .16), (.13, .10), (.0, .08), (-.14, .11)], color); fillbez(c, [(-.12, .18), (-.26, .16), (-.36, .24), (-.40, .34), (-.28, .34), (-.18, .28), (-.12, .18)], color); disc(c, -.37, .315, .030, "#FBEBD0"); fillbez(c, [(.10, .20), (.10, .32), (.16, .36), (.21, .33), (.27, .28), (.31, .24), (.33, .22), (.25, .19), (.18, .16), (.10, .20)], color); [poly(c, [(q, .31), (q + .015, .41), (q + .06, .32)], color) for q in (.12, .18)]; disc(c, .225, .275, .010, "#2A1418"); disc(c, .325, .222, .012, "#2A1418")
ISLE = (5.45, -2.55)
MARKS = [(m_wheel, 0, .12, .95), (m_lamps, -1.30, -.55, .78), (m_suitcase, 1.42, -.42, .55), (m_owl, -1.95, .55, .95), (m_doors, .75, -1.98, .85), (m_coin, -1.0, -2.05, .85), (m_tower, -2.75, -.55, .85), (m_heron, .55, 2.0, .85), (m_mill, -2.35, 1.72, 1.0), (m_donkey, -1.95, 1.50, .72), (m_lanterns, 2.55, -1.6, .80), (m_kites, 2.55, 1.05, .85)]
KEEP = [(-1.30, -.80, .52), (1.42, -.55, .30), (-1.95, .42, .30), (.75, -2.22, .46), (-1.0, -2.28, .30), (-2.75, -.75, .24), (.55, 1.80, .42), (-2.25, 1.45, .52), (2.55, -1.85, .52), (2.55, .85, .40)]
