"""The other pictures of 11.7: whose hours, the twelve lanterns, the five, the workshop, the office, the programmers, the checks and the door."""
from kit import *


class Trio(Canvas):
    """Three tasks from near by, over the road."""
    base = dict(u0=0., u1=0., u2=0., timed=0.)
    def draw(self, g, v, t):
        with lens(g, 0, -1.9, 1.0, 0, -1.7): sky(g, t); land(g, t)
        for k, (x, n) in enumerate(((-4.55, "word"), (0., "lock"), (4.55, "file"))): f = sm(0, 1, v[f"u{k}"]); lantern(g, x, lerp(-3.4, 1.25, f), 3.1, .0, t, k, min(1, 2 * f), 0, ICON[n])
        if v["timed"] > .01: [(person(g, x - 1.6, -2.8, 1.25, t, k, v["timed"], 0, .2), tray(g, x + 1.6, -2.15, .52, (t * .13 * (3 - k)) % 1, C["honey"], v["timed"])) for k, x in enumerate((-4.55, 0., 4.55))]


class Hours(Canvas):
    """Left a person, right a model, each with a clock face. p, q: how much of the three hours has gone by. A drawing."""
    base = dict(p=0., q=0., proj=0., done=0.)
    def draw(self, g, v, t):
        planks(g, t, 1.05, 4, 1.1); wood(g, -7.4, -4.3, 7.4, -1.9, 4, C["wood"] * 1.1, 1, False, 6)
        person(g, -4.9, -3.0, 3.4, t, 1, 1., 0, .12); g.poly([(-6.6, -2.75), (-1.6, -2.75), (-1.35, -3.35), (-6.85, -3.35)], C["dwood"] * 1.2); page(g, -4.9, -2.55, 1.5, .9, 0, 5, 3, 1.); lamp(g, -2.75, -2.75, 1.0, 1.); tray(g, -1.95, 1.6, 1.75, v["p"], C["rust"])
        for k in range(3): folder(g, -6.35 + .10 * k, -2.25 + .16 * k, .95, .5, FOLD[k], v["proj"], .03 * (k - 1))
        orb(g, 4.95, -1.65, 1.15, t, 1., .5 + .5 * v["done"]); tray(g, 1.95, 1.6, 1.75, v["q"], C["amber"]); page(g, 3.0, -2.65, 1.35, .95, .05, 5, 9, v["done"]); g.line([(0, -4.2), (0, 4.2)], C["bark"], .06, .7)


class Twelve(Canvas):
    """The twelve tasks between an hour and a half and three hours. sort: from one row round the post into three groups. ask: one of them comes forward, dark."""
    base = dict(sort=0., on=0., ask=0.)
    KIND = [0, 2, 0, 0, 1, 1, 1, 2, 1, 2, 1, 1]          # in the order of their times: every try, no try, or sometimes (data/lanterns.json)
    def draw(self, g, v, t):
        with lens(g, 0, -.1, 1.22, 0, -.9): sky(g, t); land(g, t)
        e = v["sort"]; seen = [0, 0, 0]
        for k in range(12):
            q = self.KIND[k]; j = seen[q]; seen[q] += 1; row = (-5.75 + 2.3 * (k % 6), 2.05 if k < 6 else -.55); tx, ty = ((-6.05 + 1.35 * j, .72), (-1.45 + 1.45 * (j % 3), 1.75 - 2.2 * (j // 3)), (3.35 + 1.35 * j, .72))[q]; f = sm(.04 * k, .04 * k + .5, e); x, y = lerp(row[0], tx, f), lerp(row[1], ty, f) + .8 * math.sin(math.pi * f) * (1 if k % 2 else -1) * .5
            lit = v["on"] * (1. if q == 0 else 0. if q == 1 else (.5 + .5 * math.sin(t * 3.2 + 2.1 * j) > .45) * 1.); lit = lit * (1 - v["ask"]); lantern(g, x, y, lerp(1.95, 1.62, f), lit, t, k)

ROADX = lambda h: -5.6 + 11.2 * (math.log2(h) - 3) / (math.log2(110) - 3)          # hours on the strip of road below the five
FX = (-5.3, -2.65, 0., 2.65, 5.3)
class Five(Cam):
    """The five lanterns that reach a week of work, as large as the frame allows, and the road from 8 to 110 hours with the post. take: which lantern a hand lifts off (0 script, 1 cards). hours: where the post stands."""
    base = CAM | dict(ghost=0., l0=0., l1=0., hours=40.3, post=1., up=1., lit=1., gold0=0., dials=0., ask=0., judge=0.)
    def px(self): return ROADX(self["hours"])
    def paint(self, g, v, t):
        with lens(g, 0, -1.9, 1.0, 0, -1.55): sky(g, t, .25)
        g.poly([(-8, -1.98), (8, -1.98), (8, -5), (-8, -5)], C["hill"] * 1.05); g.poly([(-8, -2.05), (8, -2.05), (8, -3.02), (-8, -3.02)], C["road"], 1, .06); g.shade([(-8, -2.05), (8, -2.05), (8, -3.02), (-8, -3.02)], 0, -2.05, 0, -3.0, C["road2"], 0., .7); [g.disc(-7.3 + k * .25, -3.06, .055 + .02 * math.sin(5 * k), C["cream"] * .62) for k in range(60)]
        for h in (8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104): x = ROADX(h); g.line([(x, -2.9), (x, -2.62 if h % 40 else -2.3)], C["dwood"], .035 if h % 40 else .07, .9)
        week(g, ROADX(40), -2.42, .16, t)
        for k, name in enumerate(("script", "cards", "robot", "copy", "blank")):
            lift = v["l0"] if k == 0 else v["l1"] if k == 1 else 0.; y = .72 - .12 * (k % 2) + 6.5 * lift - 7 * (1 - sm(k * .12, k * .12 + .5, v["up"])); lantern(g, FX[k], y, 2.1, v["lit"] if k == 0 else 0., t, k, 1., 0, ICON[name])
            if lift > .001: hx, hy = FX[k], y + 1.45; g.line([(hx + .1, hy), (hx + .9, hy + 3.5)], C["leaf"], .95, 1); g.line([(hx + .05, hy + .1), (hx + .16, hy + .55)], C["cream"], .82); g.disc(hx, hy, .36, C["skin"], 1, .05); [g.line([(hx - .22 + .15 * q, hy), (hx - .2 + .14 * q, hy - .30)], C["skin"] * (.92 + .03 * q), .13) for q in range(4)]
        for h, a in ((24.3, .55 * v["ghost"]), (v["hours"], v["post"])):
            if a > .01: x = ROADX(h); g.rect(x - .09, -2.75, x + .09, -1.45, C["wood"] * 1.15, a, 0, .03, C["dwood"], .02, a); g.disc(x, -1.22, .25, C["dwood"], a, 0, .12); g.disc(x, -1.22, .25, C["brass"], a, .5, .075)


NAMES5 = (("training", "script"), ("card", "game"), ("block", "world"), ("copied", "program"), ("invent", "a test"))
def name5(m, k, fill=PAPERC):
    """The name of a lantern, which stays above it and grows when the camera comes near."""
    return ride(card(NAMES5[k], 0, 0, 36, fill=fill, pad=.3), lambda: m.P(FX[k], 2.92), lambda: m["z"] ** .8)


_p = np.random.default_rng(6); PK = _p.integers(0, 6, 240); PR = _p.random(240); PO = _p.permutation(240)
def parcel(g, kind, x, y, s, on_, a, r):
    """One finished project on the shelf: a box, a roll of plans, a ring, a record, a game, an album."""
    c = mixc(FOLD[int(r * 5) % 5] * .62, FOLD[int(r * 5) % 5] * 1.12, on_); lamp_ = .55 * on_; k = kind
    if k == 0: g.rect(x - .40 * s, y, x + .40 * s, y + .58 * s, c, a, lamp_, .03); g.line([(x, y), (x, y + .58 * s)], C["cream"], .06 * s, a); g.line([(x - .40 * s, y + .32 * s), (x + .40 * s, y + .32 * s)], C["cream"], .06 * s, a)
    elif k == 1: g.rect(x - .42 * s, y, x + .42 * s, y + .60 * s, mixc(C["paper"] * .6, C["paper"], on_), a, lamp_, .02); [g.line(q, C["ink2"], .035 * s, .8 * a) for q in ([(x - .32 * s, y + .1 * s), (x + .32 * s, y + .1 * s), (x + .32 * s, y + .5 * s), (x - .32 * s, y + .5 * s), (x - .32 * s, y + .1 * s)], [(x, y + .5 * s), (x, y + .28 * s), (x + .18 * s, y + .28 * s)])]
    elif k == 2: g.rect(x - .32 * s, y, x + .32 * s, y + .26 * s, c, a, lamp_, .03); g.disc(x, y + .46 * s, .19 * s, C["brass"] * (.6 + .5 * on_), a, lamp_, .06 * s); g.poly([(x, y + .60 * s), (x + .1 * s, y + .70 * s), (x, y + .82 * s), (x - .1 * s, y + .70 * s)], C["cream"], a)
    elif k == 3: g.disc(x, y + .36 * s, .36 * s, C["bark"] * 1.2, a, 0); g.disc(x, y + .36 * s, .25 * s, C["wood"], .8 * a, 0, .02 * s); g.disc(x, y + .36 * s, .13 * s, c, a, lamp_); g.disc(x, y + .36 * s, .03 * s, C["cream"], a)
    elif k == 4: g.rect(x - .42 * s, y + .05 * s, x + .42 * s, y + .60 * s, c, a, lamp_, .16 * s); g.line([(x - .30 * s, y + .33 * s), (x - .08 * s, y + .33 * s)], C["bark"], .07 * s, a); g.line([(x - .19 * s, y + .22 * s), (x - .19 * s, y + .44 * s)], C["bark"], .07 * s, a); [g.disc(x + u * s, y + w * s, .055 * s, C["cream"], a) for u, w in ((.14, .26), (.28, .40))]
    else: g.rect(x - .40 * s, y, x + .40 * s, y + .62 * s, C["bark"], a, 0, .02); g.rect(x - .34 * s, y + .06 * s, x + .34 * s, y + .56 * s, mixc(C["plum"], C["honey"], .3 + .7 * on_), a, lamp_, .02); g.poly([(x - .10 * s, y + .18 * s), (x - .10 * s, y + .44 * s), (x + .14 * s, y + .31 * s)], C["cream"], a)


class Bench(Cam):
    """Three finished projects in close-up on a workbench: a floor plan, a game that runs, a ring on its cushion. Our drawings of three kinds of work from the index."""
    base = CAM | dict(up=1.)
    def paint(self, g, v, t):
        g.poly([(-9, -6), (9, -6), (9, 6), (-9, 6)], C["dwood"] * .75); wood(g, -8, -1.9, 8, 5, 14, C["dwood"] * .95, 1, True, 8); wood(g, -8, -5, 8, -1.9, 4, C["wood"] * 1.05, 1, False, 6)
        for q in range(8): g.poly([(7.8 * (1 - .11 * q) * np.cos(u), 4.8 * (1 - .11 * q) * np.sin(u)) for u in np.linspace(0, 6.28, 30)], C["honey"], .04)
        # the floor plan
        x, y = -4.65, .15; I = C["ink2"]; page(g, x, y, 4.1, 4.5, .02, 0, 0, 1., C["paper"], .15); L = lambda pts, w=.09, c=I: g.line([(x + a, y + b) for a, b in pts], c, w)
        L([(-1.6, -1.5), (1.6, -1.5), (1.6, 1.6), (-1.6, 1.6), (-1.6, -1.5)], .13); L([(-1.6, .2), (-.75, .2)]); L([(-.15, .2), (.35, .2), (.35, 1.6)]); L([(.35, -1.5), (.35, -.75)]); L([(.35, -.2), (.35, .2)]); L([(.35, .2), (.95, .2)])
        for cx_, cy_, a0 in ((-.75, .2, 0.), (.35, -.75, 1.57), (.95, .2, 0.)): L([(cx_ + .56 * math.cos(a0 + q), cy_ + .56 * math.sin(a0 + q)) for q in np.linspace(0, 1.4, 12)], .03, C["rust"])
        for a, b, w, h, c in ((-1.35, .75, .95, .65, "rose"), (-1.1, -1.2, .9, .5, "moss"), (.75, -1.2, .6, .9, "honey"), (.75, 1.0, .65, .4, "sea")): g.rect(x + a, y + b, x + a + w, y + b + h, C[c], .75, 0, .08, I, .025, .8)
        L([(-1.6, -1.8), (1.6, -1.8)], .025, C["rust"]); [L([(q, -1.9), (q, -1.7)], .025, C["rust"]) for q in (-1.6, .35, 1.6)]
        # the game
        x, y = 0., .15; g.rect(x - 2.2, y - 1.75, x + 2.2, y + 1.75, C["bark"], 1, 0, .18); X0, X1, Y0, Y1 = x - 2.02, x + 2.02, y - 1.55, y + 1.55; g.rect(X0, Y0, X1, Y1, C["plum"] * 1.1, 1, .35, .05); g.shade([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], 0, Y0, 0, Y1, C["peach"], .75, 0.)
        for k in range(5): a = X0 + .4 + .8 * k; g.poly([(max(X0, a - .7), Y0), (a, Y0 + .9 + .35 * math.sin(2.3 * k)), (min(X1, a + .7), Y0)], C["plum"] * .8, .8)
        for a, b, w in ((-1.95, -1.5, 1.5), (-.15, -1.0, 1.0), (1.05, -.35, .95)): g.rect(x + a, y + b, x + a + w, y + b + .26, C["leaf"], 1, .1, .05); g.rect(x + a, y + b - .14, x + a + w, y + b + .04, C["wood"], 1, 0, .04)
        u = (t * .42) % 1; hx, hy = np.interp(u, [0, .25, .5, .75, 1], [-1.5, -.7, .3, .9, 1.5]), np.interp(u, [0, .25, .5, .75, 1], [-1.24, -1.24, -.74, -.74, -.09]) + .55 * max(0, math.sin(4 * math.pi * u)) * (1 if .2 < u < 1 else 0); g.rect(x + hx - .17, y + hy, x + hx + .17, y + hy + .42, C["rust"], 1, .3, .09); g.disc(x + hx + .06, y + hy + .29, .05, C["cream"])
        for k, (a, b) in enumerate(((-.35, .15), (.35, .35), (1.05, .75), (1.55, .95))): w = abs(math.cos(2.4 * t + k)); g.poly([(x + a + .16 * max(.15, w) * math.cos(q), y + b + .16 * math.sin(q)) for q in np.linspace(0, 6.28, 20)], C["amber"], 1, .7)
        # the ring
        x, y = 4.65, -.2; g.poly([(x - 1.7, y - 1.75), (x + 1.7, y - 1.75), (x + 1.35, y - .75), (x - 1.35, y - .75)], C["rose"] * .8, 1, .05); g.poly([(x + 1.35 * math.cos(q), y - .78 + .28 * math.sin(q)) for q in np.linspace(0, 6.28, 40)], C["rose"], 1, .1); O = lambda rr: [(x + rr * math.cos(q), y + .15 + rr * math.sin(q)) for q in np.linspace(0, 6.283, 60)]; g.line(O(1.0), C["brass"] * .7, .25); g.line(O(1.02), C["brass"], .17, 1, .5); g.line(O(1.05)[8:22], C["hot"], .05, .9, .5)
        top = y + 1.2; gem = [(x - .55, top + .35), (x - .33, top + .62), (x + .33, top + .62), (x + .55, top + .35), (x, top - .22)]; g.poly(gem, C["cream"], 1, .8); [g.poly([gem[a], gem[b], (x + .1 * math.sin(1.3 * t + a), top + .33)], c, .5 + .3 * math.sin(2 * t + a)) for a, b, c in ((0, 1, C["peach"]), (2, 3, C["straw"]), (3, 4, C["rose"]), (4, 0, C["foam"]))]; f = max(0, math.sin(1.7 * t)) ** 4; [g.line([(x + .4 - .5 * a * f, top + .6 - .5 * b * f), (x + .4 + .5 * a * f, top + .6 + .5 * b * f)], C["hot"], .05, f, 1.) for a, b in ((1, 0), (0, 1))]


class Workshop(Canvas):
    """240 projects on the shelves of a warm workshop. on: how many the judges accept."""
    base = dict(on=0., cx=0., cy=0., cz=1., gone=0.)
    def draw(self, g, v, t):
        with lens(g, v["cx"], v["cy"], v["cz"]):
            g.poly([(-9, -6), (9, -6), (9, 6), (-9, 6)], C["dwood"] * .75); wood(g, -7.5, -4.2, 7.5, 4.2, 22, C["dwood"] * .95, 1, True, 8)
            for q in range(8): g.poly([(7.8 * (1 - .11 * q) * np.cos(u), 4.8 * (1 - .11 * q) * np.sin(u)) for u in np.linspace(0, 6.28, 30)], C["honey"], .045)
            for r_ in range(10): y = 3.02 - .735 * r_; g.rect(-7.3, y - .09, 7.3, y, C["wood"] * 1.3, 1, .02, .01); g.line([(-7.3, y - .10), (7.3, y - .10)], C["bark"], .03, .6)
            for k in range(240):
                r_, c = divmod(k, 24); x = -6.75 + .587 * c; y = 3.02 - .735 * r_
                if abs(x - v["cx"]) * v["cz"] > 7.6 or abs(y + .3 - v["cy"]) * v["cz"] > 4.6: continue
                f = float(np.clip(v["on"] - PO[k], 0, 1)); parcel(g, int(PK[k]), x, y, .60, f * (.95 + .05 * math.sin(3 * t + k)), 1., PR[k])
                if f > .1: g.dots(np.array([x]), np.array([y + .25]), C["bulb"], .15 * f, 9, 1.4)


class Office(Canvas):
    """Two rooms by lamplight, ten desks and eight. a: desks whose lamp burns by itself; h: desks where a person stepped in; the rest stay dark. Google's Figure 3.16 as "4 in 10" and "1 in 8", not real desks."""
    base = dict(a0=0., h0=0., a1=0., h1=0., r1=1.)
    SETS = ((-6.85, 5, (2, 9, 0, 6, 4, 7, 1, 8, 3, 5)), (.25, 4, (5, 2, 7, 0, 4, 1, 6, 3)))
    def draw(self, g, v, t):
        planks(g, t, .95, 3, .9)
        for s, (x0, n, order_) in enumerate(self.SETS):
            vis = 1. if s == 0 else v["r1"]; g.rect(x0, -3.4, x0 + 6.6, 2.5, C["bark"], .55 * vis, 0, .1, C["wood"] * 1.2, .05, vis); w = 6.5 / n
            for k in range(len(order_)):
                r_, c = divmod(k, n); x, y = x0 + .05 + w * (c + .5), .25 - 2.85 * r_; o = order_.index(k); f = float(np.clip(v[f"a{s}"] - o, 0, 1)); h = float(np.clip(v[f"h{s}"] - (o - v[f"a{s}"]), 0, 1)) if o >= v[f"a{s}"] - .01 else 0.; lit = max(f, .35 * h); m = w * .43
                if h > .02: person(g, x - .5 * m, y - .28, 1.75, t, k + 3 * s, h * vis, 0, .15)
                g.rect(x - m, y - .62, x + m, y - .08, mixc(C["wood"] * .75, C["wood"] * 1.6, lit), vis, .12 * f, .05, C["dwood"], .03, vis); g.rect(x - .8 * m, y - .16, x + .02 * m, y - .06, C["cream"] * (.5 + .5 * lit), vis, 0, .02)
                X = x + .5 * m; g.line([(X, y - .08), (X, y + .55)], C["brass"] * .8, .05, vis); g.rect(X - .17, y - .10, X + .17, y - .02, C["brass"] * .7, vis, 0, .03)
                if lit > .02: g.poly([(X - .12, y + .55), (X + .12, y + .55), (X + .5, y - .1), (X - .5, y - .1)], C["bulb"], .45 * lit * vis, .8 * lit); g.disc(X, y + .52, .12, C["hot"], lit * vis, 1.2 * lit)
                if f > .02: [g.disc(X, y + .4, q, C["bulb"], .07 * f * vis, .1) for q in (.45, .75, 1.05)]
                g.poly([(X - .30, y + .50), (X + .30, y + .50), (X + .17, y + .86), (X - .17, y + .86)], mixc(C["shell"] * .8, C["rust"] * 1.1, lit), vis, .15 * f)


class Circle_(Canvas):
    """Sixteen desks round a coin that decides. slips: how many of the 246 tasks have been drawn. face: 0 to 1, the coin's turn."""
    base = dict(slips=0., spin=1., come=1.)
    def draw(self, g, v, t):
        planks(g, t, 1., 7, 1.3)
        for k in range(246):
            f = float(np.clip((v["slips"] - k) / 6, 0, 1))
            if f <= 0: continue
            u = 2 * math.pi * ((k % 16) + .5) / 16; q = k // 16; r1 = 3.05 - .0 * q; x1, y1 = (4.15 + .10 * (q % 4)) * math.cos(u), (2.12 + .06 * (q % 4)) * math.sin(u); x, y = lerp(0, x1, f), lerp(0, y1, f); on_ = (k * 7919 % 13) < 7; page(g, x + .05 * ((q * 3) % 5 - 2), y + .04 * q % .3, .34, .24, .2 * math.sin(k), 0, 0, 1., C["amber"] if on_ else C["cream"])
        for k in range(16):
            u = 2 * math.pi * (k + .5) / 16; x, y = 5.95 * math.cos(u), 3.02 * math.sin(u); person(g, x, y - .42 + .06, 1.18, t, k, v["come"]); g.rect(x - .55, y - .58, x + .55, y - .22, C["wood"] * 1.45, v["come"], .02, .05, C["dwood"], .025, 1); g.rect(x - .22, y - .30, x + .22, y - .04, C["bark"], 1, 0, .03); g.rect(x - .18, y - .27, x + .18, y - .07, C["straw"], .9, .25, .02)
        a = t * 3.4 * v["spin"]; w = abs(math.cos(a)) if v["spin"] > .02 else 1.; heads = math.cos(a) > 0; pts = lambda r: [(max(.05, w) * r * np.cos(u), r * np.sin(u)) for u in np.linspace(0, 6.28, 50)]; g.poly([(x + .1, y - .12) for x, y in pts(1.38)], C["bark"], .5); g.poly(pts(1.38), C["brass"], 1, .25); g.poly(pts(1.18), C["amber"] if heads else C["cream"], 1, .2)


class Candles(Canvas):
    """Two candles of the same job, without and with AI. b: burnt share of the time it took without. The one with AI burns 19 percent longer."""
    base = dict(burn=0., extra=0., felt=0.)
    def draw(self, g, v, t):
        planks(g, t, .8, 5, 1.5)
        for x, full, left in ((-3.3, C["cream"], 1.19 - 1.0), (3.3, C["honey"], 0.)):
            h = 5.0 * (1.19 - min(v["burn"], 1.) - (v["extra"] * .19 if x > 0 else 0.)) / 1.19; out = x < 0 and v["burn"] >= 1; h = max(h, .16); y0 = -2.65; g.poly([(x + 1.95 * np.cos(u), y0 - .05 + .30 * np.sin(u)) for u in np.linspace(0, 6.28, 40)], C["brass"] * .85, 1, .1); g.rect(x - 1.05, y0, x + 1.05, y0 + h, full, 1, .22, .12); g.shade([(x - 1.05, y0), (x + 1.05, y0), (x + 1.05, y0 + h), (x - 1.05, y0 + h)], x - 1.05, 0, x + 1.05, 0, C["wood"], 0., .35)
            for q, (dx, d) in enumerate(((-.75, .5), (-.3, .3), (.62, .8))): g.line([(x + dx, y0 + h - .02), (x + dx, y0 + max(.05, h - d))], full * 1.05, .16, .9)
            ty = y0 + h; g.line([(x, ty), (x + .02, ty + .22)], C["bark"], .05)
            if not out and not (x > 0 and v["extra"] >= 1): fl = .06 * math.sin(t * 7 + x); g.poly([(x + (.22 * math.sin(u) * (1 + .3 * math.cos(u))) + fl * (1 - math.cos(u)) * .4, ty + .55 - .42 * math.cos(u) + .1 * (1 - math.cos(u))) for u in np.linspace(0, 6.28, 40)], C["amber"], 1, 1.4); g.disc(x, ty + .36, .12, C["hot"], 1, 1.); [g.disc(x, ty + .5, r, C["bulb"], .05, .1) for r in (.8, 1.3, 1.9)]
            else: [g.disc(x + .10 * math.sin(3 * t + q), ty + .35 + .24 * q, .06 + .03 * q, C["cream"], .30 - .05 * q) for q in range(5)]


_e = np.random.default_rng(12); AWAY = _e.permutation(57)
class Chairs(Cam):
    """The second study: 57 desks. away: how many stay empty (a drawing, the number isn't known). hide: the tasks that are kept under the table."""
    base = CAM | dict(away=0., hide=0.)
    def paint(self, g, v, t):
        planks(g, t, 1., 9, 1.3)
        for k in range(57):
            r_, c = divmod(k, 12); n = 12 if r_ < 4 else 9; x, y = (c - (n - 1) / 2) * 1.14, 2.55 - 1.36 * r_; gone_ = float(np.clip(v["away"] - AWAY[k], 0, 1)); side = 1 if k % 2 else -1
            if gone_ > .05: g.rect(x - .23, y + .06, x + .23, y + .66, C["bark"], gone_, 0, .08); [g.line([(x - .20, y + q), (x + .20, y + q)], C["rust"] * 1.1, .07, gone_) for q in (.22, .40, .58)]; [g.line([(x + q, y + .06), (x + q, y + .70)], C["rust"], .06, gone_) for q in (-.21, .21)]
            person(g, x + side * .9 * gone_, y - .05, 1.02, t, k, 1 - gone_ ** 2, gone_ if gone_ < 1 else 0.)
            g.rect(x - .46, y - .28, x + .46, y + .10, mixc(C["wood"] * 1.45, C["dwood"] * .85, gone_), 1, .02 * (1 - gone_), .05, C["dwood"], .025, 1)
            if gone_ < .5: page(g, x - .20, y - .06, .26, .20, .1, 0, 0, 1., C["cream"])
            h = float(np.clip(v["hide"] * 1.6 - ((k * .618) % 1) * .6, 0, 1)) if (k * .381) % 1 < .45 else 0.
            if gone_ < .5: page(g, x + .20, lerp(y - .06, y - .43, h), .30, .23, -.1, 0, 0, 1., C["amber"], .5)


class Dials(Canvas):
    """The two dark lanterns whose tasks METR also gave to specialists, each with a score that an agent can watch. need: the mark of the week. score: how far the best model and the best hired person got (a drawing)."""
    base = dict(score=0., people=0., need=0., flow=0.)
    def draw(self, g, v, t):
        with lens(g, 0, -1.9, 1.0, 0, -2.6): sky(g, t, .3)
        planks_y = -2.55; wood(g, -7.4, -4.3, 7.4, planks_y, 3, C["wood"] * 1.1, 1, False, 6)
        for q, (x, name) in enumerate(((-4.55, "copy"), (2.65, "robot"))):
            lantern(g, x - .35, 1.15, 3.1, 0., t, q, 1., 0, ICON[name]); X0 = x + 1.7; g.rect(X0 - .34, -2.2, X0 + .34, 3.1, C["bark"], 1, 0, .15, C["brass"], .06, 1); s = v["score"] * (.70 + .10 * q); live = s + .02 * math.sin(5 * t + q) * v["flow"]; g.rect(X0 - .22, -2.1, X0 + .22, -2.1 + 5.0 * max(.01, live), C["amber"], 1, .8, .1)
            for k in range(11): g.line([(X0 - .34, -2.1 + .5 * k), (X0 - .16, -2.1 + .5 * k)], C["cream"], .03, .8)
            for k in range(3): f = v["people"] * (.28 + .13 * k + .05 * q); y = -2.1 + 5.0 * f; g.poly([(X0 + .36, y), (X0 + .62, y + .13), (X0 + .62, y - .13)], SHIRTS[k + 2 * q], min(1, 3 * v["people"]))
            if v["need"] > .01: y = -2.1 + 5.0 * .92; g.line([(X0 - .6 * v["need"], y), (X0 + .75 * v["need"], y)], C["gold"], .10, 1, .8)


class Judge(Canvas):
    """A blank test sheet in lamplight. drafts: how many ideas have been laid down. stamp: the stamp comes down on the newest. stars: a second model marks them. near: December's draft."""
    base = dict(drafts=0., stamp=0., stars=0., near=0., orb2=0.)
    def draw(self, g, v, t):
        planks(g, t, .95, 10, 1.7); lamp(g, -6.2, .2, 1.75, 1.); orb(g, 5.55, 2.35, 1.15, t, 1., .6)
        page(g, 0, -.35, 6.4, 5.6, .0, 0, 0, 1., C["paper"], .2)
        for k in range(4):
            f = sm(0, 1, v["drafts"] - k)
            if f > .01: x, y = lerp(8.5, -.0 + .12 * (k % 3 - 1), f), lerp(2.0, -.35 + .06 * (k % 2), f); page(g, x, y, 6.1, 5.3, .5 * (1 - f) + .02 * (k - 1.5), 8, 20 + k, 1., C["paper"] * (.97 + .02 * (k % 2)), .15)
        if v["near"] > .01: f = v["near"]; page(g, lerp(8.5, 0, f), lerp(2, -.35, f), 6.1, 5.3, .5 * (1 - f), 8, 41, 1., C["cream"], .3)
        if v["orb2"] > .01: orb(g, lerp(9, 5.5, v["orb2"]), -1.1, 1.25, t, 1., 1., 5)
        for k in range(5):
            f = float(np.clip(v["stars"] - k, 0, 1))
            if f > .01: x, y, r = -2.2 + 1.1 * k, -.2, .50 * (1.5 - .5 * f); g.poly([(x + (r if q % 2 == 0 else .42 * r) * math.sin(q * math.pi / 5), y + (r if q % 2 == 0 else .42 * r) * math.cos(q * math.pi / 5)) for q in range(10)], C["gold"], f, .6)
        if v["stamp"] > -.5 and v["stamp"] != 0:
            s = v["stamp"]; y = lerp(2.1, -.35, s); x = 1.0; g.rect(x - 1.0, y, x + 1.0, y + .30, C["dwood"], 1, 0, .06); g.rect(x - .20, y + .28, x + .20, y + 1.05, C["wood"] * 1.25, 1, 0, .06); g.disc(x, y + 1.15, .34, C["wood"] * 1.3); g.line([(x + .55, y + 1.4), (x + 4.8, y + 4.4)], C["leaf"], 1.3); g.line([(x + .95, y + 1.7), (x + 1.3, y + 1.95)], C["cream"], 1.22); g.disc(x + .40, y + 1.2, .55, C["skin"], 1, .05); [g.line([(x + .38, y + (.88 + .28 * q)), (x - .32, y + (.80 + .28 * q))], C["skin"] * (.94 + .03 * q), .25) for q in range(3)]


class Door(Cam):
    """A closed door in lamplight, and one glass ball that would like to go through. x, y, r: the ball. knock: the door shakes. turn: the handle. light: the gap under the door."""
    base = CAM | dict(light=0., x=-9., y=-1.95, r=1.05, squash=0., knock=0., turn=0., bolt=0.)
    def paint(self, g, v, t):
        g.poly([(-8, -5), (8, -5), (8, 5), (-8, 5)], rgb("#4A3529")); wood(g, -7.4, -4.3, 7.4, -2.6, 3, C["wood"], 1, False, 6)
        for k in range(12): g.line([(-7.2 + 1.3 * k, -2.6), (-7.2 + 1.3 * k, 4.2)], C["bark"], .02, .35)
        d = .06 * v["knock"] * math.sin(38 * t); g.rect(-2.55, -2.6, 2.55, 3.85, C["dwood"] * 1.25, 1, 0, .05); g.rect(-2.05, -2.6, 2.05, 3.5, C["bulb"], .9, .22 * v["light"], .02); wood(g, -2.02 + d, -2.52, 2.02 + d, 3.47, 5, C["rust"] * .95, 1, True, 4)
        for y0, y1 in ((-2.0, -.2), (.7, 3.0)): g.rect(-1.5 + d, y0, 1.1 + d, y1, C["rust"] * .72, .7, 0, .08, C["bark"], .04, .8)
        hx, hy = 1.62 + d, .22; g.rect(hx - .17, hy - .62, hx + .17, hy + .30, C["brass"] * .75, 1, .1, .08); a = .55 * v["turn"]; g.line([(hx, hy), (hx - .85 * math.cos(a), hy - .85 * math.sin(a))], C["bark"], .24); g.line([(hx, hy), (hx - .85 * math.cos(a), hy - .85 * math.sin(a))], C["brass"], .16, 1, .5); g.disc(hx, hy, .14, C["hot"], .9, .3); g.disc(hx, hy - .40, .07, C["bark"])
        g.poly([(-2.0, -2.62), (2.0, -2.62), (3.0, -3.5), (-3.0, -3.5)], C["bulb"], .22 + .40 * v["light"], .35)
        for s in (-1, 1): lamp(g, s * 5.2 - .3, -2.75, 1.6, 1.)
        x, y, r = v["x"], v["y"], v["r"]; g.poly([(x + r * 1.0 * np.cos(u), -3.02 + .16 * np.sin(u)) for u in np.linspace(0, 6.28, 30)], C["bark"], .5 * max(.25, 1 - .35 * (y - r + 3.0)))
        orb(g, x, y - .08 * v["squash"], r * (1 - .05 * v["squash"]), t, 1., .8, -x / r)
