"""What moves on the mapmaker's table and what lies round it: the loft, the walnut tree, the scout, pins, pebbles and people. Scenes import everything from here."""
from world import *
from world import _base


# ---------------------------------------------------------------- pictures that are painted once
def big_(m, name, fn, x0, x1, y0, y1, res, _kept={}):
    key = (name, m.W, res)
    if key not in _kept:
        d = m.px * res; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((x1 - x0) * d), int((y1 - y0) * d)); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.scale(d, -d); c.translate(-x0, -y1); fn(c); s.flush(); _kept[key] = s
    return _kept[key], x0, y1, m.px * res
def show(c, kept, a=1.): s, x0, y1, d = kept; c.save(); c.translate(x0, y1); c.scale(1 / d, -1 / d); c.set_source_surface(s, 0, 0); c.paint_with_alpha(clip(a)); c.restore()
def _floor(c): grain(c, -8.5, -5, 17, 10, "#6B4232", 31, 500, a=.10); [line(c, [(q + .3 * q, -5), (q, 5)], .05, "#3E2420", .7) for q in np.arange(-8, 8.5, 1.15)]
PLANS = {}
def plan(tilt=.56): return PLANS.setdefault(tilt, Plan(tilt))
def table_(m, c, x=0., y=0., z=1., tilt=.56, top=4, extra=None, wool=True, dark=0., sun=0., t=0.):
    """The table seen by a camera at (x, y) with zoom z. extra(c, P) draws in table units on top. dark: before dawn. sun: how far the tree's shadow and the light have come."""
    P = plan(tilt); L = 1 if z <= 1.35 else 2 if z <= 2.7 or top < 4 else 4; lay(m, c, still(m, "floor", _floor))
    c.save(); c.scale(z, z); c.translate(-x, -y); show(c, big_(m, f"table{tilt}{wool}", lambda q: P.paint(q, wool), -7.3, 7.3, -3.6 if tilt < .7 else -5.4, 3.7 if tilt < .7 else 5.4, L)); sun > .01 and (glow(c, .3, .3, 5.2, "#FFE3A8", .30 * sun), shade_tree(m, c, t, sun)); extra and extra(c, P); c.restore()
    if dark > .01: night(c, dark)
def night(c, a, x=0., y=.6, r=8.2):
    """Lamplight: warm in the middle, plum at the edges."""
    g = cairo.RadialGradient(x, y, .8, x, y, r); [g.add_color_stop_rgba(s, *rgb(k), q * a) for s, k, q in ((0, "#FFC873", .16), (.35, "#C97A4A", .10), (.7, "#4A2434", .52), (1, "#2C1524", .80))]; c.set_source(g); c.rectangle(-9, -6, 18, 12); c.fill()
def sunbeams(c, t, a=1., x=6.5):
    if a < .01: return
    for i, (o, w) in enumerate(((0, 1.5), (2.4, 1.1), (4.4, 1.7), (7.2, 1.2))):
        for q in range(7):
            e = 1 - q / 7; g = cairo.LinearGradient(x, 4.2, x - 8, -3.6); g.add_color_stop_rgba(0, *rgb("#FFE9B8"), .055 * a * (.8 + .2 * np.sin(.5 * t + i))); g.add_color_stop_rgba(1, *rgb("#FFD894"), 0); c.set_source(g); X = x - o + 1.5 + .3 * w; Z = x - o - 6.2 + .6 * w; c.move_to(X - .4 * w * e, 4.4); c.line_to(X + .4 * w * e, 4.4); c.line_to(Z + 1.1 * w * e, -4.4); c.line_to(Z - 1.1 * w * e, -4.4); c.close_path(); c.fill()
    for i in range(40): X = -7 + 14 * ((U[i, 0] + .006 * t * (1 + U[i, 1])) % 1); Y = -3.8 + 7.6 * ((U[i, 2] + .010 * t) % 1); disc(c, X, Y, .012 + .02 * U[i, 3], "#FFF2D0", .5 * a * (.5 + .5 * np.sin(1.2 * t + 7 * U[i, 4])))


# ---------------------------------------------------------------- the walnut tree
def _grow():
    """Branches as (points, width, bough), and the places where papers hang."""
    r = np.random.default_rng(14); B, tips = [], []; COUNT = json.loads((DATA / "paper_tree.json").read_text())["boughs"]
    def go(x, y, a, l, w, bough, depth):
        n = 7; pts = [(x, y)]; b = r.uniform(-.10, .10)
        for i in range(n): a += b + r.uniform(-.09, .09); a += .05 * (np.pi / 2 - a) * (depth > 1); x += l / n * np.cos(a); y += l / n * np.sin(a); pts.append((x, y))
        B.append((pts, w, bough, depth)); tips.extend((p[0], p[1], bough, depth) for p in pts[2:]) if depth >= 3 else None
        if depth >= 5: return
        for s in ((-1, 1) if depth else ()) + ((0,) if r.random() < .75 else ()): go(x, y, a + s * r.uniform(.30, .68), l * r.uniform(.66, .84), w * .60, bough, depth + 1)
        if depth >= 1: q = pts[4]; go(*q, a + (1 if r.random() < .5 else -1) * r.uniform(.5, 1.0), l * r.uniform(.5, .7), w * .42, bough, depth + 2)
    for i in range(14): u = (i + .5) / 14; a = np.radians(lerp(178, 2, u)); m = np.sin(np.pi * u); h = -2.75 + 2.3 * m ** 1.6 + .22 * (i % 2); go(.05 * np.cos(a), h, lerp(a, np.pi / 2, .10), 2.25 - .75 * m, .40 - .12 * m, i + 1, 1)
    out = []
    for i in range(14):
        spots = [t for t in tips if t[2] == i + 1]; r.shuffle(spots); n = list(COUNT.values())[i]; out += [(spots[j % len(spots)][0] + r.uniform(-.05, .05), spots[j % len(spots)][1], i + 1, r.random()) for j in range(n)]
    return B, out
_T = []
def grown():
    if not _T: _T.append(_grow())
    return _T[0]
def bark(c, shadow=None):
    B, _ = grown()
    for pts, w, b, d in sorted(B, key=lambda t: -t[3]):
        P = np.array(pts, float); n = len(P)
        for q, (dx, col, f) in enumerate(((0, shadow or "#4E3830", 1), (.10, "#6E5244", .62), (.24, "#C79A78", .16))):
            if shadow and q: break
            if w < .05 and q == 1: continue
            for i in range(n - 1): ww = w * (1 - .42 * i / (n - 1)) * .62; line(c, [P[i] + (dx * ww, .3 * dx * ww), P[i + 1] + (dx * ww, .3 * dx * ww)], max(ww * f, .010), col, 1 if q < 2 else .8)
    T = lambda k, o=0.: [(o - k * .95, -4.8), (o - k * .55, -4.2), (o - k * .44, -3.6), (o - k * .40, -3.0), (o - k * .34, -2.2), (o - k * .24, -1.4), (o - k * .10, -.5), (o, -.2), (o + k * .10, -.5), (o + k * .24, -1.4), (o + k * .34, -2.2), (o + k * .40, -3.0), (o + k * .44, -3.6), (o + k * .55, -4.2), (o + k * .95, -4.8), (o, -4.8), (o, -4.8), (o - k * .95, -4.8)]
    fillbez(c, [T(1)[0]] + T(1)[1:16], shadow or "#4E3830")
    if shadow is None:
        fillbez(c, T(.62, .10)[:16], "#6E5244"); r = np.random.default_rng(3)
        for _ in range(90): x, y = r.uniform(-.34, .34), r.uniform(-4.4, -1.9); line(c, [(x, y), (x * .93 + r.uniform(-.03, .03), y + r.uniform(.15, .5))], .022, "#3A2824" if r.random() < .7 else "#8E6E5A", .6)
def paperleaf(c, x, y, k, turn, tone, lines_=True, gap=.16):
    with at(c, x, y, k, turn): line(c, [(0, 0), (0, -gap)], .010, "#8A6A50"); poly(c, [(-.075, -gap), (.075, -gap), (.085, -gap - .03), (.085, -gap - .23), (-.085, -gap - .23), (-.085, -gap - .03)], mix("#FFF6DF", "#D9A878", tone)); lines_ and [line(c, [(-.055, -gap - .07 - .04 * i), (.055 - .03 * (i == 3), -gap - .07 - .04 * i)], .010, "#8A6A58", .75) for i in range(4)]
def _sky(c, d=1.):
    fade(c, 0, 0, 17, 10, [(0, "#E9A783", 1), (.45, "#F8CD98", 1), (.78, "#FFEBC4", 1), (1, "#FFF3D8", 1)]); glow(c, 3.6, -.9, 5.5, "#FFFBE8", 1); disc(c, 3.6, -1.0, .42, "#FFFDF2")
    for y, cl, s, h in ((-2.2, "#EFC7A4", .7, .35), (-2.75, "#E3B596", 1.1, .3), (-3.35, "#F6E3CB", .5, .25)): c.new_path(); c.move_to(-9, -6); [c.line_to(x, y + h * np.sin(s * x + 3 * s) + .4 * h * np.sin(2.7 * s * x)) for x in np.linspace(-9, 9, 120)]; c.line_to(9, -6); c.close_path(); ink(c, cl); c.fill()
    r = np.random.default_rng(8)
    for x in np.linspace(-7, 7, 15): y = -3.0 + r.uniform(-.15, .2); X = x + r.uniform(-.4, .4); poly(c, [(X - .30, y), (X + .30, y), (X + .30, y + .26), (X - .30, y + .26)], "#C98A6C"); poly(c, [(X - .37, y + .24), (X + .37, y + .24), (X, y + .56)], "#FFF8EA")
def tree(m, c, t, x=0., y=0., z=1., signs=None, clear=0.):
    """The walnut in the first sun, one paper for every arXiv paper in our scripts."""
    lay(m, c, still(m, "sky", _sky)); c.save(); c.scale(z, z); c.translate(-x, -y); show(c, big_(m, "bark", bark, -7.6, 7.6, -4.7, 4.6, 1 if z < 1.3 else 2 if z < 2.4 else 4))
    for i, (X, Y, b, u) in enumerate(grown()[1]): paperleaf(c, X, Y, .95 + .5 * u, .22 * np.sin(1.1 * t + 9 * u + X) + .10 * np.sin(.45 * t + .5 * X), .75 * u ** 2, z > .8 or i % 2 == 0)
    signs and signs(c); c.restore()
def shade_tree(m, c, t, a):
    """The tree's shadow, lying across the table."""
    def fn(q):
        bark(q, "#4A2434"); [disc(q, X, Y - .25, .13 + .06 * u, "#4A2434", 1) for X, Y, b, u in grown()[1]]
    s = big_(m, "treeshadow", fn, -7.6, 7.6, -4.7, 4.6, .5); c.save(); c.translate(.3 + 1.6 * (1 - a) + .05 * np.sin(.7 * t), .15 + .5 * (1 - a)); c.transform(cairo.Matrix(1.12, .03, .30 + .02 * np.sin(.9 * t), -.70, 0, 0)); show(c, s, .23 * clip(2 * a)); c.restore()


# ---------------------------------------------------------------- the loft
def _loft(c):
    fade(c, 0, 0, 17, 10, [(0, "#6B4232", 1), (.55, "#9A6644", 1), (1, "#7E5038", 1)]); r = np.random.default_rng(21)
    for i in range(23): x = -8.2 + .75 * i; k = r.uniform(-.12, .12); rect(c, x, 0, .72, 10, mix("#9A6644", "#FFD9A0" if k > 0 else "#4A2A24", abs(k))); [line(c, [(x + r.uniform(-.3, .3), y), (x + r.uniform(-.3, .3), y + r.uniform(.4, 1.6))], .02, "#5E3826", .25) for y in r.uniform(-4, 4, 7)]
    for s in (-1, 1): poly(c, [(s * 8.2, 1.2), (s * 8.2, 5), (s * 3.2, 5)], "#5E3A2C"); line(c, [(s * 8.4, 1.0), (s * 2.7, 5)], .34, "#7A4C34"); line(c, [(s * 8.4, 1.12), (s * 2.7, 5.12)], .07, "#C08A5C")
    rect(c, 0, 3.55, 17, .42, "#6E4430"); rect(c, 0, 3.74, 17, .06, "#C08A5C")
    # stove, shelf with rolled maps, plan chest
    box(c, -5.6, -1.1, 1.9, 4.2, .12, "#8E9A72", 1, "#5E6B4A", .05)
    for i in range(4):
        for j in range(8): box(c, -6.27 + .45 * i, -2.85 + .5 * j, .40, .45, .04, mix("#A9B388", "#F3E6C4", U[4 * j + i, 0] * .6)); disc(c, -6.27 + .45 * i, -2.85 + .5 * j, .07, "#8A5A6A", .5)
    box(c, -5.6, 1.12, 2.2, .26, .06, "#5E6B4A"); box(c, -5.6, -1.75, .95, .85, .1, "#3A2420"); glow(c, -5.6, -1.85, .9, "#FF9A4A", .9); rect(c, -5.6, 2.4, .5, 2.4, "#5E4A40")
    for y in (1.9, .55): rect(c, 5.7, y, 2.6, .12, "#6E4430"); [(disc(c, 4.7 + .30 * i, y + .22, .13, ("#F3E3C0", "#E3C79A", "#EBD2AA")[i % 3]), disc(c, 4.7 + .30 * i, y + .22, .06, "#B98A5A")) for i in range(7)]; [(disc(c, 4.85 + .30 * i, y + .46, .13, ("#E3C79A", "#F3E3C0")[i % 2]), disc(c, 4.85 + .30 * i, y + .46, .06, "#B98A5A")) for i in range(6)]
    box(c, 5.75, -1.7, 2.7, 3.0, .08, "#8A5638", 1, "#5E3826", .05); [(box(c, 5.75, -.55 - .46 * j, 2.45, .38, .04, "#A56C48"), rect(c, 5.75, -.55 - .46 * j, .45, .06, "#E0B878")) for j in range(6)]
def loft(m, c, t, dawn=0., tz=1.):
    """The room with its open loft door. dawn: 0 by lamplight, 1 in the sun."""
    lay(m, c, still(m, "loft", _loft)); c.save(); c.rectangle(-3.1, -2.6, 6.2, 5.9); c.clip(); c.save(); c.translate(0, .55); c.scale(.62, .62); tree(m, c, t); c.restore(); rect(c, 0, .4, 6.4, 6.2, "#4A2A3E", .62 * (1 - dawn)); c.restore()
    for x, y, w, h in ((-3.2, .35, .30, 6.1), (3.2, .35, .30, 6.1), (0, 3.35, 6.7, .30), (0, -2.65, 6.9, .28)): rect(c, x, y, w, h, "#7A4C34"); rect(c, x + .4 * w * (w < 1), y + .4 * h * (h < 1), w if w > 1 else .06, h if h > 1 else .06, "#D9A066", .8)
def lamp(c, x, y, t, a=1.): line(c, [(x, y + .5), (x, 5)], .03, "#3A2420"); glow(c, x, y - .2, 3.6, "#FFC873", .55 * a); poly(c, [(x - .62, y), (x + .62, y), (x + .25, y + .5), (x - .25, y + .5)], "#5E6B3E"); line(c, [(x - .62, y), (x + .62, y)], .05, "#A5B070"); disc(c, x, y - .06, .17 + .004 * np.sin(9 * t), "#FFF3CC", .35 + .65 * a)


# ---------------------------------------------------------------- pins, flags, pebbles
def pinhead(c, x, y, r, a=1., hot=0.): glow(c, x, y, r * (3.4 + 1.5 * hot), GOLD, (.40 + .4 * hot) * a); disc(c, x, y, r, "#D9A93A", a); disc(c, x + .05 * r, y + .07 * r, r * .86, GOLD, a); disc(c, x + .32 * r, y + .36 * r, r * .24, "#FFFFFF", .9 * a)
def pin(c, x, y, k=1., t=0., ws=None, show_=99., fall=0., hot=0., long=3.0, w=None, gap=.62, side=1, tone="#FFF6DF"):
    """A hatpin whose point is at (x, y). fall lifts it before it's pushed in. The flag hangs below the head."""
    with at(c, x, y + 2.2 * fall, k):
        line(c, [(-.5, .10), (0, 0)], .10, "#3A2028", .25 * (1 - fall)); line(c, [(0, 0), (0, long)], .055, "#8A6438"); line(c, [(.012, 0), (.012, long)], .02, "#F0D6A0")
        if ws:
            z = 1.; W = w or max(q.w for q in ws) + .6; H = gap * len(ws) + .30; y1 = long - .16; b = .05 * np.sin(1.7 * t + x); pts = [(0, y1), (side * W * .33, y1 + b), (side * W * .66, y1 - b), (side * W, y1 + .4 * b), (side * W, y1 + .4 * b), (side * W, y1 - H + .4 * b), (side * W, y1 - H + .4 * b), (side * W * .66, y1 - H - b), (side * W * .33, y1 - H + b), (0, y1 - H)]
            c.save(); c.translate(-.05, -.07); fillbez(c, pts, "#3A2028", .28); c.restore(); fillbez(c, pts, tone); [q.draw(c, side * W / 2, y1 - .15 - gap * (i + .5) + b * .4, min(1, (W - .4) / q.w), clip(show_ - i)) for i, q in enumerate(ws)]
        pinhead(c, 0, long + .10, .17, 1, hot)
def pebble(c, x, y, k=1., t=0., rock=0., color="#FFFDF6", a=1.):
    c.save(); c.translate(x - .10 * k, y - .30 * k); c.scale(1, .32); disc(c, 0, 0, .72 * k, "#3A2028", .30 * a); c.restore()
    with at(c, x, y, k, rock * np.sin(2.2 * t)):
        s = [(-.62, -.05), (-.62, .30), (-.25, .42), (.08, .40), (.44, .38), (.66, .16), (.60, -.10), (.54, -.36), (.18, -.40), (-.10, -.38), (-.42, -.36), (-.62, -.24), (-.62, -.05)]; fillbez(c, s, mix(color, "#A08470", .34), a); c.save(); bez(c, s); c.clip(); g = cairo.RadialGradient(.18, .22, .05, .05, .05, .72); g.add_color_stop_rgba(0, *rgb(color), a); g.add_color_stop_rgba(.55, *rgb(color), .95 * a); g.add_color_stop_rgba(1, *mix(color, "#A08470", .5), .0); c.set_source(g); c.paint(); c.restore(); fillbez(c, [(.02, .24), (.14, .32), (.32, .28), (.38, .18), (.26, .22), (.12, .24), (.02, .24)], "#FFFFFF", .9 * a)
def saucer(c, x, y, k=1., rim="#8A5A6A", a=1.):
    c.save(); c.translate(x, y); c.scale(k, k * .42)
    for ox, oy, r, col, al in ((-.10, -.28, 1.42, "#3A2028", .32), (0, -.12, 1.36, "#B99878", 1), (0, 0, 1.36, "#FFF6E0", 1), (0, 0, 1.24, rim, 1), (0, 0, 1.15, "#FBEFD6", 1), (0, -.02, .80, "#E3CFAE", 1), (0, -.07, .76, "#F6E8CA", 1)): disc(c, ox, oy, r, col, al * a)
    c.restore()
def _desk(c):
    grain(c, -8.5, -5, 17, 10, "#B07C50", 12, 900); [line(c, [(-9, y), (9, y + .05)], .035, "#5E3826", .55) for y in (-3.1, -1.05, 1.1, 3.0)]
def _woolbank(c, y0=.9, seed=2):
    r = np.random.default_rng(seed); [lock(c, x + r.uniform(-.15, .15), y + .30 * np.sin(1.1 * x + 1) + .16 * np.sin(2.7 * x), .46, int(r.integers(1 << 28)), .35 + .20 * (y - y0) + .06 * np.sin(1.4 * x)) for y in np.arange(y0 + 3.6, y0 - .1, -.42) for x in np.arange(-8, 8.2, .52)]
def desk(m, c, bank=True, dark=0., dx=0.):
    """The bare edge of the table with the wool behind it: the ground for saucers and close things."""
    c.save(); c.translate(dx, 0); lay(m, c, still(m, "desk", _desk)); bank and lay(m, c, still(m, "bank", _woolbank)); c.restore(); bank and fade(c, 0, .55, 17, .9, [(0, "#4A2A24", 0), (.6, "#4A2A24", .30), (1, "#4A2A24", 0)]); dark > .01 and night(c, dark)
def brass(c, w, x, y, a=1., k=1.):
    if a > .01: W, H = w.w * k + .7, w.cap * k + .62; box(c, x - .05, y - .07, W, H, .12, "#3A2028", .35 * a); box(c, x, y, W, H, .12, "#E3C08A", a, "#A87C48", .05); [disc(c, x + s * (W / 2 - .15), y, .045, "#8A6438", a) for s in (-1, 1)]; w.draw(c, x, y, k, a, "#4A2A24")
def note(c, x, y, ws, k=1., turn=0., t=0., show_=99., gap=.66, tone="#FFF3D6", pad=.55, a=1., tack=True):
    """A slip of paper with a few words on it."""
    if a < .01: return
    W, H = max(q.w for q in ws) + 2 * pad, gap * len(ws) + 1.2 * pad
    with at(c, x, y, k, turn + .008 * np.sin(1.1 * t + x)): box(c, -.07, -.10, W, H, .05, "#3A2028", .30 * a); box(c, 0, 0, W, H, .05, tone, a); [q.draw(c, 0, ((len(ws) - 1) / 2 - i) * gap, 1, a * clip(show_ - i)) for i, q in enumerate(ws)]; tack and disc(c, 0, H / 2 - .10, .09, "#8A5A6A", a)


# ---------------------------------------------------------------- the scout
def cog(c, x, y, r, n, turn, col): c.new_path(); [c.line_to(x + (r if (i % 4) < 2 else r * .80) * np.cos(turn + i * PI / 2 / n), y + (r if (i % 4) < 2 else r * .80) * np.sin(turn + i * PI / 2 / n)) for i in range(4 * n)]; c.close_path(); ink(c, col); c.fill(); disc(c, x, y, r * .28, "#5E3826")
def scout(c, x, y, k=1., t=0., look=(0., 0.), step=0., lid=0., window=0., longer=0., roll=True, face=1, tilt=0., strip=0., glad=0.):
    """A surveyor's instrument on three legs with one glass eye. (x, y) is the ground under it. window: the round pane in its body is seen, with wheels turning behind it."""
    c.save(); c.translate(x, y); c.scale(1, .25); disc(c, -.18 * k, 0, 1.0 * k, "#3A2028", .30); c.restore()
    hop = .05 * abs(np.sin(3.2 * t)) * step + .05 * glad * abs(np.sin(5 * t))
    with at(c, x, y, k):
        c.scale(face, 1); top = 1.55 + .45 * longer + hop
        for i, (fx, z) in enumerate(((.05, -.12), (-.72, 0), (.70, 0))):
            s = step * np.sin(3.2 * t + 2.1 * i); X, Y = fx + .22 * s, .10 + max(0, .20 * step * np.cos(3.2 * t + 2.1 * i)) + (.18 if i == 0 else 0); a = (.18 * (fx > .1) - .18 * (fx < 0), top); line(c, [a, (X, Y)], .15, "#A5683E" if i == 0 else "#C98A58"); i and line(c, [(a[0] + .03, a[1]), (X + .03, Y)], .04, "#F0C48E"); q = .52; line(c, [(lerp(a[0], X, q), lerp(a[1], Y, q)), (lerp(a[0], X, q + .10), lerp(a[1], Y, q + .10))], .19, "#C49A54"); line(c, [(lerp(a[0], X, .93), lerp(a[1], Y, .93)), (X, Y)], .17, "#C49A54")
        with at(c, 0, top, 1, tilt + .02 * np.sin(1.3 * t)):
            box(c, 0, .02, .74, .20, .06, "#8A6438"); box(c, 0, .02, .74, .07, .03, "#E8CB8C")
            if roll: line(c, [(-.62, .50), (-.62, 1.30)], .26, "#E3C79A"); line(c, [(-.57, .52), (-.57, 1.28)], .08, "#FBEFD2"); disc(c, -.62, 1.36, .13, "#B98A5A"); line(c, [(-.76, .72), (-.48, .72)], .05, "#8A5A6A"); line(c, [(-.76, 1.08), (-.48, 1.08)], .05, "#8A5A6A")
            box(c, 0, .82, 1.10, 1.46, .26, "#A87C44"); box(c, .05, .86, .94, 1.32, .22, "#D6AE68"); box(c, .16, .92, .50, 1.14, .18, "#EACB90", .55); [disc(c, sx * .42, .82 + sy * .60, .045, "#7E5A2E") for sx in (-1, 1) for sy in (-1, 1)]
            if strip > .01: box(c, .02, .30, .62, .10, .03, "#4A2E22"); poly(c, [(-.22, .30), (.26, .30), (.34, .30 - 1.5 * strip), (-.14, .30 - 1.5 * strip)], "#FFF6DF"); [line(c, [(-.12 + .04 * i / 5, .30 - .22 * (i + 1)), (.20 + .04 * i / 5, .30 - .22 * (i + 1))], .03, "#8A6A58", .8) for i in range(int(6.5 * strip))]
            E = (0, 1.06)
            if window > .01:
                disc(c, 0, .36, .30, "#7E5A2E", window); disc(c, 0, .36, .24, "#4A2A2E", window)
                if window > .5: c.save(); c.new_path(); c.arc(0, .36, .24, 0, 7); c.clip(); cog(c, -.07, .30, .15, 7, .9 * t, "#E3C08A"); cog(c, .13, .46, .11, 6, -1.2 * t, "#C98A6A"); c.restore(); line(c, [(-.12, .46), (-.02, .53)], .03, "#FFFFFF", .7)
            disc(c, *E, .43, "#7E5A2E"); disc(c, *E, .38, "#F0D8A4"); disc(c, *E, .33, "#FFF9EA"); lx, ly = .13 * np.clip(look[0], -1, 1), .13 * np.clip(look[1], -1, 1); disc(c, E[0] + lx, E[1] + ly, .20, "#7C8A56"); disc(c, E[0] + lx * 1.15, E[1] + ly * 1.15, .125, "#2A1A1E"); disc(c, E[0] + lx + .07, E[1] + ly + .08, .055, "#FFFFFF"); disc(c, E[0] + lx - .06, E[1] + ly - .07, .025, "#FFFFFF", .8)
            shut = 1. if (t * .27 + x * .13) % 1 < .03 else lid
            if shut > .02: c.save(); c.new_path(); c.arc(*E, .34, 0, 7); c.clip(); rect(c, E[0], E[1] + .68 - .68 * shut + .02, .8, .70, "#C49A54"); c.restore()
            box(c, 0, 1.62, .50, .12, .05, "#8A6438"); rect(c, 0, 1.72, .10, .16, "#C49A54"); w_ = .12 * np.sin(2.1 * t); line(c, [(0, 1.80), (.10 * w_, 2.04)], .035, "#8A6438"); fillbez(c, [(.1 * w_, 2.04), (.12, 2.12), (.26, 2.10), (.40, 2.02 + w_), (.28, 1.98), (.12, 1.96), (.1 * w_, 2.04)], "#8A5A6A")


# ---------------------------------------------------------------- people and the cat
def cat_asleep(c, x, y, k, t):
    with at(c, x, y, k):
        b = 1 + .025 * np.sin(1.3 * t); c.save(); c.scale(1, b); fillbez(c, [(-.95, 0), (-1.0, .55), (-.45, .72), (0, .70), (.55, .68), (.98, .42), (.92, 0), (.5, -.08), (-.5, -.08), (-.95, 0)], "#B9835A"); [line(c, [(q, .69 - .10 * abs(q)), (q - .05, .42), (q + .02, .22)], .07, "#7E5238", .8) for q in (-.45, -.18, .10, .38)]; c.restore()
        fillbez(c, [(.9, .15), (1.15, -.10), (.6, -.22), (0, -.16), (-.3, -.12), (-.45, -.05), (-.35, .06), (0, .02), (.5, .0), (.9, .15)], "#A5704A"); disc(c, -.72, .24, .34, "#C28E62"); [poly(c, [(-.72 + s * .32, .36), (-.72 + s * .26, .66), (-.72 + s * .06, .54)], "#B9835A") for s in (-1, 1)]; fillbez(c, [(-.92, .14), (-.85, .02), (-.60, .02), (-.52, .14), (-.60, .22), (-.84, .22), (-.92, .14)], "#F3E0C4")
        for s in (-1, 1): ink(c, "#3A2420"); c.set_line_width(.03); c.new_path(); c.arc(-.72 + s * .14, .28, .07, PI, 2 * PI); c.stroke()
        poly(c, [(-.76, .19), (-.68, .19), (-.72, .14)], "#A85A50"); [line(c, [(-.72 + s * .10, .12 + .03 * j), (-.72 + s * .42, .10 + .07 * j)], .012, "#FFF6E0", .8) for s in (-1, 1) for j in range(2)]; [line(c, [(-.72 + q, .53), (-.72 + q, .42)], .035, "#7E5238") for q in (-.08, 0, .08)]
def cat_leap(c, x, y, k, turn, tuck=0.):
    with at(c, x, y, k, turn):
        q = 1 - .45 * tuck; col, d = "#B9835A", "#7E5238"
        for (ax, ay), (bx, by), (ex, ey) in (((.75, .0), (1.2 * q, -.2), (1.55 * q, .05)), ((.65, -.1), (1.05 * q, -.45), (1.4 * q, -.35)), ((-.8, -.05), (-1.2 * q, -.45), (-1.7 * q, -.40)), ((-.7, -.1), (-1.0 * q, -.6), (-1.45 * q, -.7))): line(c, [(ax, ay), (bx, by), (ex, ey)], .20, d if ay < -.05 else col)
        c.new_path(); c.move_to(-.9, .1); c.curve_to(-1.5, .3, -1.7, .7, -2.1, .55); ink(c, col); c.set_line_width(.15); c.stroke(); fillbez(c, [(-1.0, .05), (-.9, .38), (-.3, .42), (.2, .36), (.7, .40), (.95, .25), (.95, -.02), (.7, -.25), (-.6, -.32), (-1.0, .05)], col); [line(c, [(q_, .36), (q_ - .04, .05)], .07, d, .8) for q_ in (-.6, -.3, 0, .3)]
        disc(c, 1.12, .32, .31, "#C28E62"); [poly(c, [(1.12 + s * .26 - .02, .46), (1.12 + s * .20, .78), (1.12 + s * .02, .60)], col) for s in (-1, 1)]; [disc(c, 1.16 + s * .11, .36, .045, "#2A1A1E") for s in (-1, 1)]; disc(c, 1.24, .22, .09, "#F3E0C4"); poly(c, [(1.24, .27), (1.32, .27), (1.28, .22)], "#A85A50")
WHO = dict(old=dict(skin="#EDBE98", hair="#F6EFE2", shirt="#8A5A6A", style="old", glasses="half"), girl=dict(skin="#8E5A40", hair="#2E1E20", shirt="#C08A3E", style="curls", glasses=None), man1=dict(skin="#D9A27C", hair="#5E4030", shirt="#7E8A56", style="mop", glasses=None), man2=dict(skin="#A8704E", hair="#2E1E20", shirt="#C06A48", style="mop", glasses="full"))
def person(c, x, y, k, who, t, hands=((-.75, -1.55), (.75, -1.55)), smile=1., look=0., nod=0., inky=False):
    """Seen from the front down to the hips. (x, y) is the base of the neck."""
    w = WHO[who]; skin, hair = w["skin"], w["hair"]
    with at(c, x, y + .025 * np.sin(1.6 * t + x), k):
        shirt = rgb(w["shirt"]); shade = mix(shirt, "#3A2028", .28); fillbez(c, [(-.28, .10), (-.8, .02), (-1.0, -.25), (-1.0, -.8), (-1.0, -1.4), (-.95, -2.2), (-.92, -2.9), (-.4, -3.0), (.4, -3.0), (.92, -2.9), (.95, -2.2), (1.0, -1.4), (1.0, -.8), (1.0, -.25), (.8, .02), (.28, .10), (.1, 0), (-.1, 0), (-.28, .10)], shirt)
        [line(c, [(-.8 + .16 * i, -.25 - .06 * (i % 2)), (-.8 + .16 * i, -2.8)], .02, shade, .35) for i in range(11)]; poly(c, [(-.30, .12), (.30, .12), (0, -.95)], "#F8EDD6"); line(c, [(-.32, .12), (0, -.98), (.32, .12)], .10, shade); line(c, [(0, -.98), (0, -2.8)], .05, shade); [disc(c, .11, -1.25 - .42 * i, .055, "#E3C08A") for i in range(4)]
        for s, (hx, hy) in zip((-1, 1), hands): sx, sy = s * .86, -.28; ex, ey = (sx + hx) / 2 + s * .24, (sy + hy) / 2 - .10; line(c, [(sx, sy), (ex, ey)], .42, mix(shirt, "#3A2028", .10)); line(c, [(ex, ey), (hx, hy)], .36, mix(shirt, "#3A2028", .10)); disc(c, hx, hy, .19, skin); inky and disc(c, hx - s * .06, hy - .10, .055, "#3A2A44", .85)
        rect(c, 0, .14, .34, .42, mix(skin, "#8A4A34", .28)); hy = .80 - .05 * nod; hx = .05 * look; st = w["style"]
        if st == "old": [disc(c, hx + s * .47, hy + q, .19, hair) for s in (-1, 1) for q in (.12, -.02, .25)]
        if st == "curls": [disc(c, hx + .50 * np.cos(u), hy + .14 + .50 * np.sin(u), .24, hair) for u in np.linspace(-.25, PI + .25, 9)]
        if st == "mop": c.save(); c.translate(hx, hy + .10); c.scale(1.06, 1.08); disc(c, 0, 0, .54, hair); c.restore()
        for s in (-1, 1): disc(c, hx + s * .47, hy - .02, .12, mix(skin, "#C06A4A", .25))
        c.save(); c.translate(hx, hy); c.scale(1, 1.16); disc(c, 0, 0, .47, skin); c.restore()
        if st == "cap":
            fillbez(c, [(hx - .47, hy + .22), (hx - .47, hy + .60), (hx - .30, hy + .84), (hx, hy + .84), (hx + .30, hy + .84), (hx + .47, hy + .60), (hx + .47, hy + .22), (hx + .2, hy + .32), (hx - .2, hy + .32), (hx - .47, hy + .22)], "#B8553C"); [line(c, [(hx - .46 + .115 * i, hy + .33 + .03 * np.sin(np.pi * i / 8)), (hx - .40 + .115 * i, hy + .45 + .03 * np.sin(np.pi * i / 8)), (hx - .345 + .115 * i, hy + .33 + .03 * np.sin(np.pi * (i + 1) / 8))], .025, "#F6DCA8") for i in range(8)]
            fillbez(c, [(hx - .40, hy - .20), (hx - .36, hy - .52), (hx - .15, hy - .66), (hx, hy - .66), (hx + .15, hy - .66), (hx + .36, hy - .52), (hx + .40, hy - .20), (hx + .24, hy - .30), (hx + .14, hy - .20), (hx, hy - .20), (hx - .14, hy - .20), (hx - .24, hy - .30), (hx - .40, hy - .20)], hair)
        elif st != "old": fillbez(c, [(hx - .50, hy + .10), (hx - .52, hy + .62), (hx - .15, hy + .72), (hx + .05, hy + .68), (hx + .42, hy + .66), (hx + .54, hy + .42), (hx + .49, hy + .10), (hx + .36, hy + .34), (hx + .20, hy + .36), (hx + .05, hy + .24), (hx - .16, hy + .36), (hx - .36, hy + .34), (hx - .50, hy + .10)], hair)
        else: [line(c, [(hx - .2, hy + .30 + .08 * i), (hx + .2, hy + .30 + .08 * i)], .02, mix(skin, "#8A4A34", .35), .7) for i in range(2)]
        bl = 0. if (t * .31 + x * .7) % 1 < .035 else 1.
        for s in (-1, 1):
            ex = hx + s * .185 + .04 * look; box(c, ex, hy + .03 - .03 * nod, .085, .12 * bl + .02, .04, "#2B1A20"); line(c, [(ex - .11, hy + .21), (ex + .11, hy + .22)], .07 if st == "old" else .04, hair if st == "old" else mix(hair, "#2B1A20", .3)); disc(c, hx + s * .28, hy - .15, .09, "#E8745A", .28)
            if w["glasses"] == "full": c.new_path(); ink(c, "#4A2E22"); c.set_line_width(.04); c.arc(ex, hy + .03, .165, 0, 7); c.stroke()
            if w["glasses"] == "half": c.new_path(); c.arc(ex, hy - .02, .15, PI, 2 * PI); c.close_path(); ink(c, "#FFFFFF", .35); c.fill_preserve(); ink(c, "#A87C44"); c.set_line_width(.035); c.stroke()
        w["glasses"] and line(c, [(hx - .05, hy - .01), (hx + .07, hy - .01)], .03, "#A87C44")
        fillbez(c, [(hx + .02, hy + .02), (hx + .12, hy - .10), (hx + .08, hy - .16), (hx, hy - .15), (hx - .05, hy - .14), (hx - .04, hy - .08), (hx + .02, hy + .02)], mix(skin, "#C06A4A", .28))
        if st == "old": [fillbez(c, [(hx, hy - .17), (hx + s * .12, hy - .16), (hx + s * .28, hy - .24), (hx + s * .34, hy - .34), (hx + s * .2, hy - .32), (hx + s * .08, hy - .32), (hx, hy - .25)], hair) for s in (-1, 1)]
        ink(c, "#7A2E2A"); c.set_line_width(.045); q = -.30 if st not in ("old", "cap") else -.36; c.new_path(); c.move_to(hx - .13, hy + q + .03 * smile); c.curve_to(hx - .06, hy + q - .06 * smile, hx + .06, hy + q - .06 * smile, hx + .13, hy + q + .03 * smile); c.stroke()
def hand(c, x, y, k=1., turn=0., sleeve="#8A5A6A", skin="#EDBE98", inky=True):
    """The mapmaker's hand, reaching in from below or the side and holding something at (x, y)."""
    with at(c, x, y, k, turn): line(c, [(.55, -.75), (2.6, -3.6)], .95, sleeve); line(c, [(.42, -.60), (.72, -1.0)], 1.02, mix(sleeve, "#3A2028", .2)); fillbez(c, [(.05, .05), (.45, .15), (.85, -.10), (.95, -.55), (.80, -.95), (.35, -.90), (.15, -.65), (0, -.40), (-.10, -.10), (.05, .05)], skin); [line(c, [(.60 - .10 * i, -.38 - .12 * i), (.10 - .02 * i, -.02 - .17 * i)], .19, mix(skin, "#C07A58", .12 + .05 * i)) for i in range(3, -1, -1)]; line(c, [(.35, -.10), (-.02, .06)], .20, skin); inky and [disc(c, .02 + .02 * i, .02 - .16 * i, .06, "#3A2A44", .7) for i in range(2)]


# ---------------------------------------------------------------- the old map of West Africa
RANGE = [(-9.2 + .62 * i, .12 * np.sin(.9 * i) + .10 * U[i, 0] - .25, .62 + .34 * U[i, 1]) for i in range(31)]
def niger(u): return -8.5 + 15.5 * u, 1.35 + 1.0 * np.sin(np.pi * u * .9) + .12 * np.sin(17 * u)
def coast(x): return -2.55 + .28 * np.sin(.75 * x) + .10 * np.sin(2.3 * x + 1)
def _parchment(c):
    rect(c, 0, 0, 24, 12, "#EBD3A2"); r = np.random.default_rng(17)
    for _ in range(420): x, y = r.uniform(-11, 11), r.uniform(-5, 5); glow(c, x, y, r.uniform(.2, 1.3), "#B98A54" if r.random() < .6 else "#FFF0CC", .10)
    for x in np.arange(-10, 10.1, 2.5): line(c, [(x, -5), (x * .97, 5)], .012, "#A5744C", .35)
    for y in (-3, -.9, 1.2, 3.3): line(c, [(-11, y), (11, y + .08)], .012, "#A5744C", .35)
    X = np.linspace(-11, 11, 260); sea = [(x, coast(x)) for x in X]; poly(c, sea + [(11, -6), (-11, -6)], "#D9BC8A"); line(c, sea, .05, "#6E4430"); [line(c, [(x, y - .10 * j) for x, y in sea], .014, "#8A5A3C", .7 - .12 * j) for j in range(1, 6)]
    for q in np.linspace(-10.5, 10.5, 70): line(c, [(q, coast(q)), (q + .05, coast(q) + .10)], .012, "#6E4430", .6)
def rose(c, x, y, k):
    with at(c, x, y, k):
        for i in range(8): a = i * PI / 4; l = 1 if i % 2 == 0 else .55; poly(c, [(0, 0), (.16 * np.cos(a + .8), .16 * np.sin(a + .8)), (l * np.cos(a), l * np.sin(a))], "#6E4430"); poly(c, [(0, 0), (.16 * np.cos(a - .8), .16 * np.sin(a - .8)), (l * np.cos(a), l * np.sin(a))], "#F6E4C0")
        ink(c, "#6E4430"); c.set_line_width(.03); c.new_path(); c.arc(0, 0, .72, 0, 7); c.stroke()
def peak(c, x, y, h, a=1., lift=0.):
    """A little engraved mountain. lift blows it off the paper."""
    a *= 1 - lift
    if a < .01: return
    with at(c, x + .7 * lift, y + 1.5 * lift, 1 + .3 * lift, .3 * lift):
        w = .62 * h; poly(c, [(-w, 0), (-.25 * w, .62 * h), (0, h), (.22 * w, .70 * h), (w, 0)], "#D9B67E", a); poly(c, [(0, h), (.22 * w, .70 * h), (w, 0), (.12 * w, 0), (-.05 * w, .5 * h)], "#A5744C", a); poly(c, [(-.25 * w, .62 * h), (0, h), (.22 * w, .70 * h), (.08 * w, .66 * h), (0, .74 * h), (-.12 * w, .60 * h)], "#FFF8E6", a)
        [line(c, [(.10 * w + .13 * w * i, .60 * h - .10 * h * i), (.12 * w + .15 * w * i, .06 * h)], .014, "#5E3826", a) for i in range(6)]; line(c, [(-w, 0), (-.25 * w, .62 * h), (0, h), (.22 * w, .70 * h), (w, 0)], .032, "#5E3826", a)
def mosque(c, x, y, k):
    with at(c, x, y, k):
        for q, w, h in ((-.42, .20, .62), (0, .26, .92), (.42, .20, .62)): fillbez(c, [(q - w / 2, 0), (q - w / 2, h * .5), (q - w * .28, h * .85), (q, h), (q + w * .28, h * .85), (q + w / 2, h * .5), (q + w / 2, 0), (q, 0), (q, 0), (q - w / 2, 0)], "#C98A58"); [line(c, [(q + s * w * .30, h * z), (q + s * w * .72, h * z)], .016, "#5E3826") for s in (-1, 1) for z in (.35, .55, .72)]; disc(c, q, h + .03, .03, "#FBEFD2")
        rect(c, 0, .17, 1.05, .34, "#B8784C"); [rect(c, -.45 + .15 * i, .36, .07, .07, "#B8784C") for i in range(7)]; box(c, 0, .11, .12, .22, .05, "#5E3826"); [box(c, q, .15, .06, .12, .03, "#7E4A30") for q in (-.32, -.18, .18, .32)]
def hut(c, x, y, k, i=0):
    with at(c, x, y, k): rect(c, 0, .11, .30, .22, ("#D9A066", "#C98A58", "#E0B070")[i % 3]); poly(c, [(-.17, .22), (.17, .22), (.15, .27), (-.15, .27)], "#8A5638"); rect(c, .04, .07, .07, .14, "#5E3826"); rect(c, .10, .11, .10, .22, "#8A5638", .25)
HUTS = [(q, z, i) for i, (q, z) in enumerate(((-1.25, .15), (-.95, .38), (-1.45, -.25), (-1.0, -.10), (-.75, -.45), (-.30, -.52), (.18, -.50), (.62, -.40), (1.02, -.12), (1.42, -.22), (1.15, .22), (.85, .45), (-.55, .52), (.35, .62), (1.55, .10), (-1.7, .05)))]
def town(c, x, y, k, t, a=1., road=1.):
    """Kong, a town of merchants, with its roads."""
    if a < .01: return
    c.push_group()
    with at(c, x, y, k):
        for ang in (.25, 1.15, 2.0, 2.95, 3.9, 5.1): P = [((.5 + 3.6 * road * u) * np.cos(ang + .25 * u), .62 * (.5 + 3.6 * road * u) * np.sin(ang + .25 * u) + .05) for u in np.linspace(0, 1, 20)]; line(c, P, .13, "#F8E6BE"); line(c, P, .02, "#A5744C", .5)
        c.save(); c.scale(1, .5); disc(c, 0, 0, 1.95, "#E3C288"); c.restore()
        for q, z, i in sorted(HUTS, key=lambda h: -h[1]): z > .1 and hut(c, q, z, 1.05, i)
        mosque(c, 0, .02, .95)
        for q, z, i in sorted(HUTS, key=lambda h: -h[1]): z <= .1 and hut(c, q, z, 1.05, i)
        for i, (q, cl) in enumerate(((-.5, "#8A5A6A"), (.42, "#7E8A56"), (.05, "#C06A48"))): line(c, [(q, -.24), (q + .22, -.24)], .03, "#6E4430"); poly(c, [(q - .04, -.10), (q + .26, -.10), (q + .22, -.03), (q, -.03)], cl); [disc(c, q + .03 + .055 * j, -.22, .025, ("#E0A95C", "#C9704A", "#98A06A")[j % 3]) for j in range(4)]
        for i in range(4 if road > .5 else 0): u = (.18 * i + .035 * t) % 1; ang = (.25, 2.95, 3.9, 5.1)[i]; X, Y = (.8 + 3.0 * u) * np.cos(ang + .22 * u), .62 * (.8 + 3.0 * u) * np.sin(ang + .22 * u) + .05; donkey(c, X, Y, .52 if np.cos(ang) > 0 else .52, t=t); line(c, [(X - .16, Y + .02), (X - .16, Y + .20)], .07, ("#8A5A6A", "#F8EDD6", "#7E8A56", "#C06A48")[i]); disc(c, X - .16, Y + .25, .035, "#5E3826")
    c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def oldmap(m, c, t, grow=1., lift=0., names=None, river=1., wake=None):
    """The map. grow draws the ridge from west to east, lift takes it off, wake(x) says how far each peak has gone."""
    show(c, big_(m, "parchment", _parchment, -11, 11, -5, 5, 1.5)); P = [niger(u) for u in np.linspace(0, max(river, .02), 90)]; line(c, P, .15, "#8A5A3C"); line(c, P, .09, "#E3C79A"); rose(c, 5.9, 3.1, .5)
    for i, (x, y, h) in enumerate(RANGE): g = clip(grow * 32 - i); l = clip(lift * 1.6 - .6 * U[i, 2]) if wake is None else wake(x); peak(c, x, y - .5 * h * 0, h * 1.12 * (.6 + .4 * g), g, l); 0 < l < 1 and [disc(c, x + .5 * U[i, j] - .2 + l, y + .3 + 1.6 * l * U[i, j + 1], .05 * (1 - l), "#C9A26E", .8) for j in range(5)]
