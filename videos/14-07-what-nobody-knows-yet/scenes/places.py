"""The five places at the edge of the map, and the rim where the scout sets off. Each is built like the city: slabs of wood, small houses, raw wool for fog. Scenes import everything from here.

    rim (noon)   fork (late afternoon)   camp (lamplight)   shop (evening at the window)   gears (inside the scout)   horizon (dusk)
    dish(...)    two plates seen from above, a pebble and the hand that moves it
    pinmap(...)  the flight over the wooden map to the spot where a pin goes in, with its flag and its two cards
"""
from props import *

SKY = dict(noon=((0, "#C9CFB0"), (.45, "#EFE6C2"), (1, "#FFF6DC")), late=((0, "#C9785C"), (.40, "#F0AF78"), (.62, "#FFDD9E"), (1, "#FFEEC4")), camp=((0, "#3E2744"), (.35, "#7C4058"), (.58, "#D87F5E"), (.72, "#F6BC80"), (1, "#F6BC80")), dusk=((0, "#38264A"), (.32, "#6E3F62"), (.55, "#C2686A"), (.70, "#F3AC7C"), (1, "#F6C79A")), dawn=((0, "#EBA988"), (.45, "#F9CF9C"), (.8, "#FFECC8"), (1, "#FFF4DC")))
def sky(c, kind, h=11., y=0.): fade(c, 0, y, 22, h, [(s, k, 1) for s, k in SKY[kind]])
def stars(c, n=60, y0=1.0, seed=3, a=.8): r = np.random.default_rng(seed); [disc(c, r.uniform(-10, 10), r.uniform(y0, 5), r.uniform(.012, .035), "#FFF0D0", a * r.uniform(.3, 1)) for _ in range(n)]
def tint(c, color, a): a > .004 and rect(c, 0, 0, 24, 14, color, a)
def blob(w, k, seed, n=60):
    r = np.random.default_rng(seed); p = r.uniform(0, 6.28, 4); th = np.linspace(0, 2 * np.pi, n, endpoint=False); q = 1 + .07 * np.sin(2 * th + p[0]) + .05 * np.sin(3 * th + p[1]) + .03 * np.sin(5 * th + p[2]); return w * q * np.cos(th), w * k * q * np.sin(th)
def slabs(c, x, y, w, h, n, seed, low="#8A6A48", high="#EBCB96", sun=1, k=.30, sharp=.75, edge="#FFF0CC", dim=None, da=0.):
    """A hill of stacked wooden boards, like the hills on an architect's model. sun: 1 lights it from the right, -1 from the left."""
    th = h / n; r = np.random.default_rng(seed); tone = lambda q: q if dim is None else mix(q, dim, da)
    c.save(); c.translate(x - .25 * sun, y - .10); c.scale(1.10, 1.); X, Y = blob(w, k, seed); poly(c, list(zip(X, Y)), "#3A2028", .28); c.restore()
    for j in range(n):
        u = j / max(n - 1, 1); X, Y = blob(w * (1 - .86 * u ** sharp), k, seed + j // 2); ox = x + .12 * w * np.sin(seed + 1.3 * j) * u; yy = y + th * j; top = mix(low, high, u); side = mix(top, "#4A2A28", .42)
        for q in range(6): poly(c, list(zip(X + ox, Y + yy + th * q / 6)), tone(mix(side, "#2E1820", .25 * (1 - q / 5))))
        Y2 = Y + yy + th; g = cairo.LinearGradient(ox - w * sun, 0, ox + w * sun, 0); g.add_color_stop_rgb(0, *tone(mix(top, "#5A3432", .30))); g.add_color_stop_rgb(1, *tone(mix(top, edge, .30))); c.set_source(g); c.new_path(); c.move_to(X[0] + ox, Y2[0]); [c.line_to(a + ox, b) for a, b in zip(X[1:], Y2[1:])]; c.close_path(); c.fill_preserve(); c.save(); c.clip()
        for _ in range(int(10 + 9 * w)): a, b, l = ox + r.uniform(-w, w), r.uniform(Y2.min(), Y2.max()), r.uniform(.3, 1.4); line(c, [(a, b), (a + l, b + .02)], .016, tone(mix(top, "#6B432C", .5)), .35)
        c.restore(); f = [i for i in range(60) if Y[i] < .02 * w]; P = sorted((X[i] + ox, Y2[i]) for i in f); line(c, P, .035, tone(mix(top, edge, .75)), .9)
def pine(c, x, y, k=1., a=("#5E6B3E", "#7E8A56", "#A0AA6C"), dim=None, da=0.):
    with at(c, x, y, k): line(c, [(0, 0), (0, .25)], .07, "#6E4430"); [poly(c, [(-w, .16 + .24 * i), (w, .16 + .24 * i), (0, .60 + .24 * i)], q if dim is None else mix(q, dim, da)) or poly(c, [(w * .1, .16 + .24 * i), (w, .16 + .24 * i), (0, .60 + .24 * i)], mix(q, "#FFF0CC", .25) if dim is None else mix(q, dim, da * .8)) for i, (w, q) in enumerate(zip((.36, .28, .19), a))]
def cottage(c, x, y, k, zone, seed): 
    P = plan(.30)
    with at(c, x, y, k): c.save(); c.scale(1, .3); disc(c, -.05, 0, .22, "#3A2028", .3); c.restore(); P.house(c, 0, 0, .27, .20, .27, zone, seed)
def strip(c, pts, w0, w1, color, edge="#8A5A3C", part=2):
    """A path that gets narrower with distance: pts from near to far."""
    n = len(pts); W_ = [lerp(w0, w1, (i / (n - 1)) ** .6) for i in range(n)]; L, R = [], []
    for i, (x, y) in enumerate(pts): L.append((x - W_[i], y)); R.append((x + W_[i], y))
    part != 1 and poly(c, [(a - .06, b - .02) for a, b in L] + [(a + .06, b - .02) for a, b in R[::-1]], edge); part and poly(c, L + R[::-1], color)
def curls(m, c, i, x, y, k, a=1.):
    """One of nine ready-made locks of wool."""
    i %= 9; s = big_(m, f"lock{i}", CURL[i], -1.5, 1.5, -1.5, 1.5, .55); c.save(); c.translate(x, y); c.scale(k, k); show(c, s, a); c.restore()
CURL = [(lambda c, s=s: lock(c, 0, 0, .95, 71 + s, .62)) for s in range(9)]
def fogbank(m, c, x0, x1, y0, y1, k=.8, t=0., a=1., seed=0, top=None):
    """A wall of wool that breathes. top(x) shapes its upper edge."""
    r = np.random.default_rng(seed); rows = max(2, int((y1 - y0) / (.62 * k)))
    for j in range(rows):
        for i, x in enumerate(np.arange(x0, x1, .82 * k)):
            q = r.random(3); hi = y1 if top is None else top(x); y = lerp(hi, y0, j / (rows - 1)); y >= y0 - .3 and curls(m, c, int(9 * q[0]), x + .4 * k * (q[1] - .5) + .07 * np.sin(.7 * t + 6 * q[2]), y + .06 * np.sin(.9 * t + 6 * q[1]), k * (.8 + .35 * q[2]), a)


# ---------------------------------------------------------------- noon: the last gate of the city
def _rim(c):
    sky(c, "noon"); glow(c, 2, 4.6, 6, "#FFFFFF", .9)
    for i, (x, y, w, h) in enumerate(((-3.5, .55, 3.4, 1.3), (3.5, .5, 4.2, 1.6), (9, .5, 3.5, 2.0))): slabs(c, x, y, w, h, 6, 20 + i, "#B7B08A", "#EFE3BE", dim="#F3EBCB", da=.45)
    fade(c, 0, -2.4, 24, 6.2, [(0, "#EBCB92", 1), (.35, "#D9AE74", 1), (1, "#B98654", 1)]); r = np.random.default_rng(5)
    for _ in range(500): x, y = r.uniform(-11, 11), -4.8 + 5.3 * r.random() ** .7; line(c, [(x, y), (x + r.uniform(.2, 1.4) * (.6 - .15 * y), y + .02)], .02, "#8A5A3C" if r.random() < .6 else "#FFE9BC", .28)
    strip(c, [(lerp(-6.5, 9, u), lerp(-2.45, -1.75, u) + .18 * np.sin(5 * u)) for u in np.linspace(0, 1, 2)], .1, .1, "#F3DDAE") if 0 else [line(c, [(x, -2.55 + .10 * np.sin(.8 * x)) for x in np.linspace(-11, 11, 80)], w, q, a) for w, q, a in ((1.35, "#8A5A3C", .5), (1.25, "#F0D8A8", 1), (.9, "#F6E4BE", 1))]
    for _ in range(90): x = r.uniform(-11, 11); disc(c, x, -2.55 + .1 * np.sin(.8 * x) + r.uniform(-.5, .5), r.uniform(.03, .08), ("#D9B884", "#CFA874", "#FFF3D8")[r.integers(3)])
    # the city's last houses, its wall and its gate
    for i, (x, y, k) in enumerate(((-10.2, .1, 6.2), (-8.7, .35, 6.6), (-7.2, .15, 5.8), (-9.4, -.45, 6.4), (-7.9, -.35, 6.0), (-6.4, -.25, 5.6), (-10.4, -1.1, 6.6), (-8.8, -1.0, 6.2))): cottage(c, x, y, k, (0, 3, 2, 8, 4, 6, 1, 5)[i], 31 + 7 * i)
    for i in range(14): x = -11 + .42 * i; box(c, x, -1.35 + .06 * (i % 2), .40, 1.0, .05, mix("#C99B66", "#EBCB96", .5 + .5 * np.sin(i)), 1, "#7E5238", .02)
    for x in (-5.35, -3.35): rect(c, x, -.75, .62, 2.6, "#D9AE76"); rect(c, x + .16, -.75, .26, 2.6, "#EBCB96"); [line(c, [(x - .3, y), (x + .3, y)], .02, "#9E6A44", .7) for y in np.arange(-1.9, .5, .3)]; poly(c, [(x - .46, .52), (x + .46, .52), (x, 1.35)], "#A85A40"); poly(c, [(x, .52), (x + .46, .52), (x, 1.35)], "#C9704A"); 
    line(c, [(-5.1, .30), (-3.6, .30)], .20, "#8A5638"); line(c, [(-5.1, .36), (-3.6, .36)], .05, "#E0B27C")
    for x, y, k in ((-2.2, -1.0, 1.2), (-1.5, -.75, .9), (4.6, -.9, 1.1)): pine(c, x, y, k)
def rim(m, c, t, x=0., z=1., fog=1., kind="noon"):
    """Noon at the rim. x moves the camera along the path, and the wool stands at its right-hand end."""
    lay(m, c, still(m, "rimsky", lambda q: (sky(q, "noon"),)[0], 1.2)); c.save(); c.scale(z, z); c.translate(-x, 0); show(c, big_(m, "rim", _rim, -11, 11, -4.8, 5, 1.6)); fogbank(m, c, 5.2, 13.5, -1.6, 2.4, 1.35, t, fog, 2, top=lambda q: 1.6 + 1.0 * np.sin(1.1 * q) + .5 * clip(q - 7) - 2.2 * clip(6.6 - q)); c.restore()
def rimfront(m, c, t, x=0., z=1., fog=1.): c.save(); c.scale(z, z); c.translate(-x, 0); fogbank(m, c, 6.4, 14, -4.4, -1.6, 1.5, t, fog, 4, top=lambda q: -1.2 + .5 * np.sin(1.3 * q) - 2.4 * clip(7.6 - q)); c.restore()


# ---------------------------------------------------------------- late afternoon: a fork between two valleys
WAY = dict(l=[(lerp(0, -3.15, u) - .9 * np.sin(np.pi * u) * u, lerp(-1.9, .62, u ** .72)) for u in np.linspace(0, 1, 40)], r=[(lerp(0, 3.05, u) + .9 * np.sin(np.pi * u) * u, lerp(-1.9, .62, u ** .72)) for u in np.linspace(0, 1, 40)])
def _fork(c):
    sky(c, "late"); glow(c, 3.1, 1.5, 6.5, "#FFF3C4", 1); disc(c, 3.1, 1.75, .52, "#FFFBE6")
    for i, (x, y, w, h) in enumerate(((-3.2, .5, 2.6, 1.5), (3.6, .45, 2.4, .85), (-8.6, .6, 3, 2.4), (8.8, .6, 3, 2.2))): slabs(c, x, y, w, h, 6, 40 + i, "#C08A62", "#F0C48C", dim="#FBD9A0", da=.50)
    fade(c, 0, -2.3, 24, 6.0, [(0, "#F2C98C", 1), (.30, "#D9A468", 1), (1, "#8E5A3E", 1)]); r = np.random.default_rng(15)
    for _ in range(420): x, y = r.uniform(-11, 11), -4.8 + 5.2 * r.random() ** .7; line(c, [(x, y), (x + r.uniform(.2, 1.2) * (.6 - .15 * y), y + .02)], .02, "#7A4A34" if r.random() < .6 else "#FFE0A4", .28)
    slabs(c, 0, .28, 1.75, 2.35, 9, 63, "#8C8450", "#F3C888")
    for part in (0, 1): [strip(c, p, a, b, "#FBE3B0", "#A8704A", part) for p, a, b in ((WAY["l"], .60, .07), (WAY["r"], .60, .07), ([(0, lerp(-5, -1.85, u)) for u in np.linspace(0, 1, 20)], 1.5, .60))]
    for _ in range(80): u = r.random(); s = WAY["lr"[r.integers(2)]][int(39 * u)]; disc(c, s[0] + r.uniform(-.4, .4) * (1 - u), s[1], .05 * (1.1 - u), "#D9B07A")
    slabs(c, -7.5, -.75, 4.0, 3.5, 10, 51, "#7E7A4C", "#F0C084"); slabs(c, 7.7, -.8, 3.9, 3.2, 10, 57, "#8A7A4C", "#EDB87C", sun=-1)
    for x, y, k in ((-4.4, -.95, 1.0), (-5.3, -1.45, 1.35), (-6.0, .1, .9), (-6.6, .95, .8), (4.7, -.95, .95), (5.4, -1.5, 1.4), (6.5, .25, .9), (7.0, 1.0, .75), (-.75, .55, .55), (.55, .95, .5), (.95, .30, .6), (.1, .05, .6)): pine(c, x, y, k, ("#6A6A3C", "#8E8850", "#C2A864"))
    for i, (x, y, k) in enumerate(((-3.9, .12, 1.6), (4.0, .10, 1.5), (-5.3, -2.0, 0))): k and cottage(c, x, y, k, (0, 2)[i % 2], 90 + i)
    for s in (-1, 1): [lock(c, s * 3.1 + r.uniform(-1.1, 1.1), .72 + r.uniform(-.12, .28), .20, int(r.integers(1 << 28)), .75) for _ in range(16)]
def signpost(c, x, y, k):
    with at(c, x, y, k): line(c, [(-.8, -.02), (0, 0)], .12, "#3A2028", .25); line(c, [(0, 0), (0, 1.75)], .15, "#7E5238"); line(c, [(.03, 0), (.03, 1.75)], .04, "#D9A874"); [poly(c, [(s * .05, y0 - .19), (s * 1.05, y0 - .19), (s * 1.32, y0), (s * 1.05, y0 + .19), (s * .05, y0 + .19)], q) or line(c, [(s * .25, y0), (s * .85, y0)], .05, "#8A5A3C", .6) for s, y0, q in ((-1, 1.42, "#F0D8A8"), (1, 1.02, "#E3C08A"))]; disc(c, 0, 1.80, .11, "#A85A40")
def fork(m, c, t):
    lay(m, c, still(m, "fork", _fork, 1.35)); glow(c, 3.1, 1.6, 2.8 + .1 * np.sin(t), "#FFF0BC", .55)
    for i in range(9): s = -1 if i % 2 else 1; curls(m, c, i, s * (3.0 + .8 * U[i, 0]) + .25 * np.sin(.4 * t + i), .82 + .16 * U[i, 1], .24 + .14 * U[i, 2], .85)


# ---------------------------------------------------------------- lamplight: the camp
def _camp(c):
    sky(c, "camp"); stars(c, 90, 1.4, 6); glow(c, -4.5, .3, 6, "#FFC98A", .8)
    for i, (x, y, w, h) in enumerate(((-7.5, -.2, 3.8, 1.6), (0, -.3, 4.4, 1.3), (7.6, -.3, 4.0, 2.6))): slabs(c, x, y, w, h, 7, 70 + i, "#5E3C48", "#A8685C", dim="#8A4A58", da=.30, edge="#F6BC80", sun=-1)
    for i in range(22): x = -7.4 + .30 * i + .1 * np.sin(5 * i); h = .22 + .26 * U[i, 0]; rect(c, x, .05 + h / 2, .24, h, "#4A2E40"); poly(c, [(x - .16, .05 + h), (x + .16, .05 + h), (x, .30 + h)], "#5E3848"); rect(c, x, .05 + h * .5, .06, .09, "#FFD894")
    fade(c, 0, -2.6, 24, 5.4, [(0, "#8E5850", 1), (.35, "#6E4444", 1), (1, "#452A36", 1)]); r = np.random.default_rng(25)
    for _ in range(460): x, y = r.uniform(-11, 11), -4.9 + 4.9 * r.random() ** .7; line(c, [(x, y), (x + r.uniform(.2, 1.2) * (.6 - .15 * y), y + .02)], .02, "#2E1A26" if r.random() < .6 else "#D99A74", .30)
    line(c, [(x, -2.75 + .16 * np.sin(.9 * x)) for x in np.linspace(-11, 11, 80)], .95, "#A5705A", .75)
    for x, y, k in ((-6.4, -.55, 1.3), (-5.6, -.8, 1.0), (6.6, -.6, 1.7), (7.3, -1.0, 1.3), (1.1, -.35, .9)): pine(c, x, y, k, ("#4A3A3C", "#5E4A44", "#7E6250"))
def tent(c, x, y, k, t, lit=1.):
    with at(c, x, y, k):
        c.save(); c.scale(1, .2); disc(c, 0, 0, 2.3, "#2A1420", .45); c.restore(); poly(c, [(-1.9, 0), (-.2, 2.35), (1.25, 2.55), (2.35, .25)], "#C08A62"); poly(c, [(.95, .02), (-.2, 2.35), (1.25, 2.55), (2.35, .25)], "#8E5E4C"); poly(c, [(-1.9, 0), (-.2, 2.35), (.95, .02)], "#EBCB9A"); [line(c, [(lerp(-1.9, .95, u), .0 + .02 * u), (-.2, 2.35)], .025, "#C99B66", .8) for u in (.15, .85)]
        poly(c, [(-1.0, .01), (-.2, 1.95), (.35, .02)], "#5A2E34"); g = cairo.RadialGradient(-.35, .5, .05, -.35, .5, 1.3); g.add_color_stop_rgba(0, *rgb("#FFE3A0"), .95 * lit); g.add_color_stop_rgba(1, *rgb("#D9783C"), .15 * lit); c.set_source(g); c.move_to(-1.0, .01); c.line_to(-.2, 1.95); c.line_to(.35, .02); c.close_path(); c.fill()
        poly(c, [(-1.0, .01), (-.2, 1.95), (-1.25, .3)], "#FFF0CC", .85); poly(c, [(.35, .02), (-.2, 1.95), (.62, .35)], "#D9AE82"); line(c, [(-.2, 2.35), (-.2, 2.65)], .06, "#7E5238"); w = .08 * np.sin(2 * t); poly(c, [(-.2, 2.65), (.35, 2.55 + w), (-.2, 2.42)], "#C9704A"); [line(c, [(a, b), (d, e)], .02, "#E3C08A", .7) for a, b, d, e in ((-1.0, 1.2, -2.5, -.15), (2.0, 1.2, 3.0, .1))]
def lantern(c, x, y, k, t, a=1.):
    f = 1 + .05 * np.sin(7 * t) + .03 * np.sin(11 * t); glow(c, x, y + 1.9 * k, 4.6 * k * f, "#FFC060", .75 * a)
    with at(c, x, y, k): line(c, [(0, 0), (0, 2.75), (-.55, 2.75)], .10, "#6E4430"); line(c, [(-.55, 2.75), (-.55, 2.42)], .03, "#3A2420"); box(c, -.55, 2.0, .56, .72, .1, "#FFE9A8", 1, "#5E3826", .06); glow(c, -.55, 1.95, .7, "#FFFFFF", .9 * a); fillbez(c, [(-.55, 1.74), (-.72, 1.90), (-.60, 2.05), (-.55, 2.22 * f), (-.48, 2.05), (-.38, 1.90), (-.55, 1.74)], "#F2913C"); poly(c, [(-.88, 2.34), (-.22, 2.34), (-.40, 2.52), (-.70, 2.52)], "#5E3826"); box(c, -.55, 1.62, .62, .10, .03, "#5E3826")
def camp(m, c, t, x=3.6): lay(m, c, still(m, "camp", _camp, 1.3)); tent(c, x, -1.75, 1.05, t); [curls(m, c, i, -9.5 + 1.0 * i + .2 * np.sin(.4 * t + i), -.55 + .22 * np.sin(1.7 * i), .55, .30) for i in range(20)]; lantern(c, x - 3.1, -2.2, 1.0, t)


# ---------------------------------------------------------------- evening at the workshop window
def _shop(c):
    r = np.random.default_rng(33); fade(c, 0, 0, 22, 11, [(0, "#4E5644", 1), (.5, "#76805E", 1), (1, "#5E5A44", 1)]); [line(c, [(x, -2), (x, 5.5)], .04, "#3E4236", .7) for x in np.arange(-10.8, 11, .9)]; [line(c, [(x + .05, -2), (x + .05, 5.5)], .015, "#A9AE86", .6) for x in np.arange(-10.8, 11, .9)]
    # the window
    c.save(); c.rectangle(-3.6, -.9, 7.2, 4.6); c.clip(); sky(c, "dusk", 6.4, 1.2); glow(c, -1.6, -.1, 3.6, "#FFE0A0", .9); slabs(c, -3.0, -.7, 2.6, 1.3, 6, 81, "#6E4456", "#B8705E", sun=-1); slabs(c, 2.8, -.8, 3.0, 1.7, 7, 84, "#5E3A50", "#A8645C", sun=-1)
    for i in range(12): x = -3.3 + .6 * i; k = 1.25 + .5 * U[i, 1]; cottage(c, x, -.85 - .1 * (i % 2), k, i % 11, 200 + i)
    c.restore(); [line(c, [(x, -.9), (x, 3.7)], w, "#7A4C34") for x, w in ((-3.6, .30), (3.6, .30), (-1.2, .14), (1.2, .14))]; [line(c, [(-3.75, y), (3.75, y)], w, "#7A4C34") for y, w in ((3.7, .30), (-.95, .36), (1.55, .14))]; [line(c, [(-3.75, y), (3.75, y)], .05, "#D9A066", .9) for y in (3.82, -.80)]
    # tools on the left, shirts and tins on the right
    box(c, -5.65, 1.9, 2.7, 3.0, .08, "#A5744C", 1, "#5E3826", .05); [disc(c, -6.8 + .29 * i, .6 + .33 * j, .025, "#6E4430") for i in range(9) for j in range(9)]
    for x, l, q in ((-6.5, 1.3, 0), (-5.95, 1.0, 1), (-5.35, 1.2, 2), (-4.8, .9, 0)): line(c, [(x, 2.9), (x, 2.9 - l)], .13, ("#C9704A", "#E0A95C", "#98A06A")[q]); (box(c, x, 2.9 - l, .52, .24, .05, "#5E4A50") if q == 0 else poly(c, [(x - .09, 2.9 - l), (x + .09, 2.9 - l), (x, 2.3 - l)], "#D9CFC4") if q == 1 else (ink(c, "#5E4A50"), c.set_line_width(.10), c.new_path(), c.arc(x, 2.78 - l, .17, 0, 7), c.stroke()))
    for y in (2.35, .75): rect(c, 5.65, y, 2.9, .13, "#7A4C34"); rect(c, 5.65, y + .07, 2.9, .03, "#D9A066")
    for i in range(3): [box(c, 4.75 + .92 * i, 2.52 + .17 * j, .78, .15, .05, ("#C9704A", "#98A06A", "#E0A95C", "#A06A78", "#E9D2A0")[(i + 2 * j) % 5]) for j in range(3 + i % 2)]
    for i in range(5): box(c, 4.6 + .52 * i, 1.10, .40, .56 + .12 * (i % 2), .05, ("#D9AE76", "#A06A78", "#98A06A", "#C98A6A", "#EBCF9E")[i], 1, "#5E3826", .02); rect(c, 4.6 + .52 * i, 1.12, .40, .18, "#FFF6DF")
    # the bench
    rect(c, 0, -3.6, 24, 3.6, "#D3A56C"); c.save(); c.rectangle(-12, -5.6, 24, 3.75); c.clip(); grain(c, -11, -5.6, 22, 3.75, "#D8AC74", 41, 420, a=.11); c.restore(); fade(c, 0, -1.95, 24, .5, [(0, "#5E3826", .55), (1, "#5E3826", 0)]); line(c, [(-11, -1.80), (11, -1.80)], .06, "#F6DCA8")
def shop(m, c, t, a=1.): lay(m, c, still(m, "shop", _shop, 1.3)); lamp(c, 4.1, 3.0, t, a); glow(c, 4.1, .4, 6.5, "#FFC873", .22 * a)
def _bench(c): grain(c, -11, -6, 22, 12, "#D8AC74", 41, 900, a=.12); [line(c, [(-11, y), (11, y + .04)], .04, "#8A5A3C", .5) for y in (-2.4, .2, 2.8)]
def _mat(c):
    grain(c, -11, -6, 22, 12, "#C99B66", 45, 500); box(c, 0, .05, 14.0, 7.75, .25, "#3A2028", .30); box(c, 0, .12, 13.9, 7.65, .25, "#6F7A56", 1, "#55603F", .06); [line(c, [(x, -3.7), (x, 3.9)], .012 if i % 4 else .025, "#C6CB98", .35) for i, x in enumerate(np.arange(-6.5, 6.6, .5))]; [line(c, [(-6.95, y), (6.95, y)], .012 if i % 4 else .025, "#C6CB98", .35) for i, y in enumerate(np.arange(-3.4, 3.8, .5))]
def _linen(c):
    rect(c, 0, 0, 24, 13, "#F1E2C2"); r = np.random.default_rng(9); [line(c, [(x, -6), (x, 6)], .022, "#C9AE84", r.uniform(.10, .32)) for x in np.arange(-11, 11, .085)]; [line(c, [(-11, y), (11, y)], .022, "#FFFaf0" if i % 2 else "#BFA278", r.uniform(.12, .35)) for i, y in enumerate(np.arange(-6, 6, .085))]; [glow(c, r.uniform(-9, 9), r.uniform(-5, 5), r.uniform(1.5, 4), "#D9B98A" if r.random() < .6 else "#FFFFFF", .22) for _ in range(16)]
def _blanket(c):
    rect(c, 0, 0, 24, 13, "#8A4A52"); [rect(c, x, 0, w, 13, q, .38) for x in np.arange(-10.5, 11, 3) for w, q, in ((1.3, "#5E3248"), (.22, "#F0C48C"))]; [rect(c, 0, y, 24, w, q, .38) for y in np.arange(-6, 6.1, 3) for w, q in ((1.3, "#5E3248"), (.22, "#F0C48C"))]; [line(c, [(x, -6), (x, 6)], .02, "#3A2028", .16) for x in np.arange(-11, 11, .11)]; [line(c, [(-11, y), (11, y)], .02, "#FFD9B0", .10) for y in np.arange(-6, 6, .11)]


# ---------------------------------------------------------------- inside the scout
def bigcog(c, x, y, r, n, turn, col, hole="#2E1820", lit=0.):
    """A wheel as large as a room: teeth, rim, spokes, and light along its edge."""
    for o, q in ((-.06 * r, mix(col, "#2A1218", .6)), (0, rgb(col))): cog(c, x + .5 * o, y + o, r, n, turn, q)
    disc(c, x, y, r * .74, mix(col, "#2A1218", .45)); disc(c, x, y, r * .70, hole); [line(c, [(x + r * .1 * np.cos(a), y + r * .1 * np.sin(a)), (x + r * .76 * np.cos(a), y + r * .76 * np.sin(a))], r * .13, col) for a in turn + np.arange(5) * 2 * np.pi / 5]; disc(c, x, y, r * .22, col); disc(c, x, y, r * .10, "#4A2A2E"); ink(c, "#FFE9B4", .55 + .3 * lit); c.set_line_width(.022 * r + .015); c.new_path(); c.arc(x, y, r * .755, .1, 1.9); c.stroke()
def _case(c):
    fade(c, 0, 0, 24, 13, [(0, "#3A1E26", 1), (.5, "#6E3E30", 1), (1, "#40222A", 1)]); glow(c, 0, .2, 8.5, "#E08A3E", .75); r = np.random.default_rng(61)
    for x in np.arange(-10, 10.1, 2.5): rect(c, x, 0, .5, 13, "#8A6438", .55); rect(c, x + .12, 0, .08, 13, "#E8CB8C", .35); [disc(c, x, y, .07, "#E8CB8C", .6) for y in np.arange(-5, 5.1, 1.25)]
def gears(m, c, t, a=1.):
    """Inside the scout: wheels as tall as houses, with lamplight between them, and the round pane at the back."""
    lay(m, c, still(m, "case", _case, 1.35)); bigcog(c, -5.4, 2.0, 2.5, 18, .16 * t, "#8E6438"); bigcog(c, 5.9, 2.4, 2.2, 16, -.18 * t, "#7E5838"); bigcog(c, 2.6, -3.9, 2.4, 18, .15 * t + .1, "#8A6038")
    f = 1 + .02 * np.sin(2.3 * t); glow(c, 0, .6, 5.6 * f, "#FFC864", .95 * a); disc(c, 0, .6, 1.72, "#7E5A2E"); disc(c, 0, .6, 1.55, "#EACB90"); disc(c, 0, .6, 1.42, "#FFF1C4"); glow(c, 0, .6, 1.4, "#FFFFFF", .8)
    for i in range(10): q = .628 * i + .08 * t; g = cairo.LinearGradient(0, .6, 8.5 * np.cos(q), .6 + 8.5 * np.sin(q)); g.add_color_stop_rgba(.17, *rgb("#FFE3A0"), .22 * a); g.add_color_stop_rgba(1, *rgb("#FFB45A"), 0); c.set_source(g); c.move_to(1.45 * np.cos(q), .6 + 1.45 * np.sin(q)); c.line_to(9 * np.cos(q - .10), .6 + 9 * np.sin(q - .10)); c.line_to(9 * np.cos(q + .10), .6 + 9 * np.sin(q + .10)); c.close_path(); c.fill()
    bigcog(c, -6.6, -2.7, 2.6, 16, -.20 * t, "#C4904A", lit=1); bigcog(c, -2.75, -3.6, 1.55, 11, .33 * t + .2, "#D9A85C", lit=1); bigcog(c, 6.7, -2.0, 2.3, 15, .24 * t, "#C08A4C", lit=1)
    for i in range(46): X = -7 + 14 * ((U[i, 0] + .010 * t * (.5 + U[i, 1])) % 1); Y = -4 + 8 * ((U[i, 2] + .016 * t) % 1); disc(c, X, Y, .018 + .03 * U[i, 3], "#FFE9B0", .7 * (.5 + .5 * np.sin(1.4 * t + 7 * U[i, 4])))


# ---------------------------------------------------------------- dusk: a row of scouts on the horizon
def ridge(x): return -1.15 + .42 * np.sin(.42 * x + .4) + .12 * np.sin(1.3 * x)
def _horizon(c):
    sky(c, "dusk"); stars(c, 150, 1.2, 9); glow(c, 1.0, -.4, 7.5, "#FFD59A", 1); disc(c, 1.0, -.55, .9, "#FFF0C8", .95)
    for i, (x, y, w, h) in enumerate(((-7.5, -1.6, 4.2, 2.0), (7.8, -1.7, 4.4, 2.5), (-1.0, -1.8, 3.4, 1.0))): slabs(c, x, y, w, h, 7, 110 + i, "#7E4A66", "#D08070", dim="#D98A78", da=.35, sun=-1 if x > 0 else 1, edge="#FFD9A8")
    for x in np.linspace(-11, 11, 46): lock(c, x, -1.75 + .16 * np.sin(2.3 * x), .52, int(3000 + 97 * x), .45)
    fade(c, 0, -1.7, 24, 1.8, [(0, "#8A4A62", 0), (1, "#8A4A62", .55)])
    X = np.linspace(-11, 11, 160)
    for j in range(8): q = j / 7; P = [(x, ridge(x) - .46 * j + .05 * np.sin(2 * x + 2 * j)) for x in X]; poly(c, P + [(11, -7), (-11, -7)], mix("#6E4048", "#3A2230", q)); line(c, P, .055, mix("#F6B886", "#8A5058", q ** .6), .9)
def horizon(m, c, t): lay(m, c, still(m, "horizon", _horizon, 1.3)); [curls(m, c, i, -10 + ((1.1 * i + .10 * t) % 20), -1.35 + .22 * np.sin(1.9 * i), .5, .35) for i in range(18)]


# ---------------------------------------------------------------- the pebble game, seen from above
def topplate(c, x, y, r=2.15, rim="#8A5A6A", a=1.):
    disc(c, x - .14, y - .20, r * 1.02, "#2A1420", .35 * a); [disc(c, x, y, r * q, col, a) for q, col in ((1, "#E3CBA0"), (.985, "#FFF6E0"), (.93, rim), (.885, "#FFF6E0"), (.70, "#E0CDAA"), (.685, "#F8EBD0"))]
    for i in range(18): q = i * np.pi / 9; disc(c, x + r * .79 * np.cos(q), y + r * .79 * np.sin(q), r * .035, ("#98A06A", "#C9704A", "#E0A95C")[i % 3], a)
    ink(c, "#FFFFFF", .7 * a); c.set_line_width(.05 * r); c.new_path(); c.arc(x, y, r * .60, .5, 1.6); c.stroke()
GROUND = dict(bench=_bench, blanket=_blanket, linen=_linen, oak=lambda c: (grain(c, -11, -6, 22, 12, "#9E6A46", 47, 900, a=.14), [line(c, [(x, -6), (x + .05, 6)], .045, "#4E2E24", .6) for x in np.arange(-9.6, 10, 2.4)]))
def dish(m, c, t, ground, wl, wr, px=0., py=0., lift=0., grab=0., tone="#FFFDF6", sleeve="#7E8A56", skin="#C98F6C", al=1., ar=1., rock=0., rim="#8A5A6A"):
    """Two plates from above. px, py: the pebble. lift: it's in the air. grab: 1 while the hand holds it."""
    lay(m, c, still(m, "g_" + ground, GROUND[ground], 1.2)); [topplate(c, s * 3.55, .35, rim=rim) for s in (-1, 1)]
    k = 1.75 + .35 * lift; c.save(); c.translate(px - .16 - .30 * lift, py - .22 - .45 * lift); c.scale(1, .72); disc(c, 0, 0, .72 * k, "#2A1420", .30); c.restore(); pebble(c, px, py, k, t, rock, tone); grab > .01 and hand(c, px + .30 + 1.0 * (1 - grab), py - .25 - 5.2 * (1 - grab), 1.35, -.55, sleeve, skin, False)
    brass(c, wl, -3.55, -2.75, al, min(1.05, 5.4 / wl.w)); brass(c, wr, 3.55, -2.75, ar, min(1.05, 5.4 / wr.w))


# ---------------------------------------------------------------- the flight to the pin
SPOTS = [(-4.5, 1.25), (-3.5, -3.15), (2.35, -3.75), (5.35, 1.05), (.25, 4.10)]
def mini(m, q, P, i, t, a=1.):
    """The place itself, as a small carved thing beside its pin."""
    if a < .02: return
    x, y = P.pt(SPOTS[i][0] - 1.12, SPOTS[i][1], .30); c = q; c.save(); c.translate(x, y); c.scale(1, .5); disc(c, -.04, -.08, .74, "#6E4430"); disc(c, 0, 0, .70, "#E3C08A"); disc(c, .03, .05, .58, "#CDA874"); c.restore()
    with at(c, x, y, a):
        if i == 0: [line(c, [(0, -.24), (0, -.02), (s * .34, .22)], .10, "#FBE3B0") for s in (-1, 1)]; [poly(c, [(X - .20, Y), (X + .20, Y), (X, Y + .36)], q_) for X, Y, q_ in ((-.02, .10, "#98A06A"), (-.46, .02, "#7E8A56"), (.46, .02, "#A5B070"))]; signpost(c, .10, -.20, .30)
        if i == 1: tent(c, -.05, -.10, .26, t); lantern(c, .52, -.18, .24, t)
        if i == 2: box(c, -.05, .02, 1.0, .10, .03, "#D8AC74", 1, "#7A4C34", .02); [line(c, [(X, -.18), (X, 0)], .05, "#7A4C34") for X in (-.42, .34)]; b = .06 * np.sin(1.4 * t); line(c, [(-.36, .06), (-.22, .56), (.06, .36 + b), (.06, .22 + b)], .085, "#5E4A50"); line(c, [(-.36, .06), (-.22, .56), (.06, .36 + b)], .055, "#F0E3CC"); disc(c, -.22, .56, .06, "#8A5A6A"); poly(c, [(.12, .08), (.40, .08), (.38, .22), (.14, .22)], "#C9704A")
        if i == 3: glow(c, 0, .30, .6, "#FFC864", .8); disc(c, 0, .30, .34, "#7E5A2E"); disc(c, 0, .30, .28, "#5A2E2E"); c.save(); c.new_path(); c.arc(0, .30, .28, 0, 7); c.clip(); cog(c, -.08, .24, .19, 8, .5 * t, "#F0C878"); cog(c, .17, .42, .13, 7, -.75 * t, "#D9905C"); c.restore(); line(c, [(0, -.05), (0, -.14)], .16, "#8A6438")
        if i == 4: [scout(c, -.42 + .28 * j, -.12 + .03 * j, .13 + .045 * j, t + j, (.6, .3), roll=False) for j in range(4)]
def smallpin(c, x, y, t, i=0, a=1.): line(c, [(x, y), (x - .6, y - .2)], .04, "#4A2434", .28 * a); line(c, [(x, y), (x, y + 1.0)], .045, "#8A6438", a); s = .03 * np.sin(1.8 * t + i); poly(c, [(x, y + .92), (x + .6, y + .90 + s), (x + .6, y + .56 + s), (x, y + .54)], "#FFF6DF", a); [line(c, [(x + .1, y + .81 - .11 * j + s * .5), (x + .48, y + .81 - .11 * j + s)], .025, "#8A6A58", .8 * a) for j in range(3)]; pinhead(c, x, y + 1.05, .12, a, .6)
def card(c, x, ws, a, t, y=-2.12, room=6.6, k=None):
    """A white card that stands beside the pin."""
    if a < .01: return
    w = max(q.w for q in ws) + .9; k = k or min(1.28, room / w); h = .70 * len(ws) + .55; a_ = 1 - (1 - a) ** 3
    with at(c, x, y - 1.2 * (1 - a_), k, .006 * np.sin(1.1 * t + x)): poly(c, [(-w / 2 - .30, -h / 2 - .02), (w / 2 - .5, -h / 2 - .02), (w / 2 + .05, h / 2 - .3), (-w / 2 - .1, h / 2 - .3)], "#2A1420", .30 * a_); box(c, 0, 0, w, h, .07, "#FFF8E6", a_, "#D9BE94", .03); [q.draw(c, 0, ((len(ws) - 1) / 2 - i) * .70, 1, a_) for i, q in enumerate(ws)]; [box(c, s * w * .34, -h / 2, .55, .20, .05, "#8A5638", a_) for s in (-1, 1)]
def pinmap(m, c, v, i, ws, c1=None, c2=None, light=("#FFB870", .10, .0), w=6.2, qm=None):
    """v: near 0..1 the flight, fall and h the hand with the pin, f how many lines of the flag, hot, n1, n2 the cards."""
    t = m.time; P = plan(); u = v["near"]; z = 1.02 * (2.45 / 1.02) ** u; px, py = P.pt(*SPOTS[i], .30); e = (z - 1.02) / 1.43 * 2.45 / z; X, Y = lerp(0, px + .75 / 2.45, e), lerp(.28, py + .32 / 2.45, e)
    def extra(q, P_):
        mill(q, *P_.pt(-2.35, 1.72), 1.0, .35 + .5 * t); [mini(m, q, P_, j, t) for j in (4, 0, 3, 1, 2) if j <= i]; [smallpin(q, *P_.pt(*SPOTS[j], .30), t, j) for j in range(i)]
    table_(m, c, X, Y, z, extra=extra, dark=light[2], t=t); tint(c, light[0], light[1]); sx, sy = (px - X) * z, (py - Y) * z; k = 1.22 * z / 2.45
    v["fall"] < .99 and pin(c, sx, sy, k, t, ws, show_=v["f"], fall=v["fall"], hot=v["hot"], long=3.05, w=w, gap=.66); qm is not None and v["qq"] > .01 and qm.draw(c, sx + .5 * w * k, sy + 2.05 * k, .75 * k + .04 * np.sin(2 * t), v["qq"], "#B98A5A")
    v["h"] > .01 and hand(c, sx + 3.2 * (1 - v["h"]), sy + 3.1 * k + 2.2 * k * v["fall"] + 3.4 * (1 - v["h"]), 1.15 * k, turn=2.3)
    kk = min(1.28, (6.6 if c2 else 8.6) / (max(q.w for q in (c1 or []) + (c2 or []) or [ws[0]]) + .9)); c1 and card(c, -3.5 if c2 else 0, c1, v["n1"], t, k=kk); c2 and card(c, 3.5, c2, v["n2"], t, k=kk)
FLY = dict(near=0., fall=1., h=1., f=0., hot=0., n1=0., n2=0., qq=0.)


# ---------------------------------------------------------------- someone from Kong, at home, drawing his own map
WHO["kong"] = dict(skin="#6E4632", hair="#D9D0C4", shirt="#F3E4C4", style="cap", glasses=None)
def _kong(c):
    sky(c, "dawn"); glow(c, 4.5, 2.6, 6, "#FFF8DC", 1); fade(c, 0, -2.6, 24, 5.6, [(0, "#E9BE84", 1), (1, "#C08A58", 1)])
    for i in range(11): hut(c, -9.5 + 1.9 * i, -.05 + .10 * (i % 3), 3.2 + .5 * (i % 2), i)
    mosque(c, -4.4, -.5, 3.7); [hut(c, x, y, k, i) for i, (x, y, k) in enumerate(((2.9, -.6, 5.2), (5.0, -.9, 6.0), (7.2, -.6, 5.4), (-7.6, -1.0, 6.0), (-1.9, -.9, 4.6)))]
    for x, cl in ((3.6, "#8A5A6A"), (5.6, "#98A06A"), (-6.4, "#C06A48")): [line(c, [(x + s * .7, -2.0), (x + s * .7, -.95)], .07, "#6E4430") for s in (-1, 1)]; poly(c, [(x - 1.0, -1.05), (x + 1.0, -1.05), (x + .8, -.62), (x - .8, -.62)], cl); rect(c, x, -1.75, 1.5, .14, "#A5744C"); [disc(c, x - .55 + .22 * j, -1.60, .11, ("#E0A95C", "#C9704A", "#98A06A")[j % 3]) for j in range(6)]
KM = dict(k=None)
def kongmap(c, d, t, wk, wn, wc):
    """His own map, drawn while we watch: the river in the north, the roads, the town in the middle, the coast. No mountains."""
    rect(c, .06, -.08, 9.4, 4.3, "#3A2028", .35); rect(c, 0, 0, 9.4, 4.3, "#FBF0D4"); [line(c, [(x, -2.15), (x, 2.15)], .02, "#E3CDA0", .5) for x in np.arange(-4.4, 4.6, .4)]; q = lambda a, b: clip((d - a) / (b - a))
    line(c, [(lerp(-4.5, 4.5, u), 1.45 + .22 * np.sin(4 * u)) for u in np.linspace(0, max(q(.0, .25), .001), 60)], .11, "#7A4A34"); line(c, [(lerp(-4.5, 4.5, u), -1.62 + .14 * np.sin(6 * u)) for u in np.linspace(0, max(q(.70, .95), .001), 60)], .07, "#7A4A34")
    for i, (ax, ay) in enumerate(((-3.9, .15), (-3.2, -1.3), (.4, 1.45), (3.9, .7), (3.0, -1.4))): u = q(.38 + .06 * i, .52 + .06 * i); u > .01 and line(c, [(ax * v * 1.0, ay * v + .16 * np.sin(3 * v)) for v in np.linspace(.12, max(u, .13), 24)], .06, "#A8603C")
    a = q(.22, .40); a > .01 and (mosque(c, 0, -.35, 1.05 * a), [hut(c, x, y, 1.0 * a, i) for i, (x, y) in enumerate(((-1.0, -.25), (-.75, .15), (.8, .12), (1.05, -.3)))]); [(c.save(), c.translate(x, y), c.scale(1, 1.6), w_.draw(c, 0, 0, k, b_), c.restore()) for w_, x, y, k, b_ in ((wk, 0, -.88, .66, a), (wn, -2.9, .80, .62, q(.1, .3)))]
def kongman(m, c, t, d, wk, wn, wc, a=1.):
    """A scholar of Kong, as large as the frame allows, looking up now and then while his reed pen moves."""
    lay(m, c, still(m, "kongtown", _kong, 1.3)); pt = [(-3.8, .1), (3.2, .3), (-.6, -.6), (.8, .1), (-2.6, .5), (2.8, -.3), (1.6, -1.3), (3.8, -1.4)]; i = min(int(d * 7), 6); f = d * 7 - i; X, Y = lerp(pt[i][0], pt[i + 1][0], f), lerp(pt[i][1], pt[i + 1][1], f); hx, hy = .60 * X * .82, -3.2 + .62 * Y
    up = clip(np.sin(.9 * t) * 3 - 1.2); person(c, 0, .55, 2.05, "kong", t, ((-1.35, -1.55), (clip(hx / 2.05 + .1, -1.1, 1.5), (hy - .15) / 2.05 - .10)), .9, look=.7 * hx / 3 * (1 - up), nod=2.2 * (1 - up))
    c.save(); c.translate(0, -2.62); c.transform(cairo.Matrix(1.06, 0, 0, .64, 0, 0)); kongmap(c, d, t, wk, wn, wc); c.restore(); X2, Y2 = .62 * X * 1.02, -2.62 + .64 * .8 * Y; ex, ey = max(2.3, X2 + 1.0), Y2 + .95; line(c, [(1.95, -.35), (ex, ey), (X2 + .72, Y2 + .52)], .74, "#E3D2AE"); line(c, [(X2 + .95, Y2 + .60), (X2 + .80, Y2 + .55)], .80, "#C9B48C")
    line(c, [(X2, Y2), (X2 + .55, Y2 + .95)], .085, "#8A5638"); line(c, [(X2, Y2), (X2 + .08, Y2 + .14)], .06, "#2A1A1E"); disc(c, X2 + .48, Y2 + .42, .30, "#6E4632"); [line(c, [(X2 + .55 - .06 * j, Y2 + .56 - .14 * j), (X2 + .20 + .02 * j, Y2 + .46 - .12 * j)], .15, mix("#6E4632", "#A87050", .14 + .08 * j)) for j in range(3)]

def push(self, P, fly=1.3, end=.6):
    """The camera flies to the spot, the hand pushes the pin in, the flag gets its words."""
    self.play(P.to("near", 1), run_time=fly); self.play(P.to("fall", 0, rate_func=rush_into), run_time=.35); self.play(P.to("h", 0), P.to("hot", 1), P.to("f", 2, rate_func=linear), run_time=.6); self.play(P.to("hot", .25), run_time=end)
