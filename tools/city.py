"""The city: the map of the series, first shown in 1.5 and seen again at the end of every part.

    python city.py                      draws city.png and city_districts.png once (fixed seed), next to this file

In a scene:
    C = City(self)                      a full-screen picture. Add it, then animate it with C.to(name, value)
    C.to("zoom", 1)                     1 shows everything; "cx" and "cy" are the point of the city at mid-screen
    C.state(3, "named")                   the animation that takes part 3 to a state: "fogged", "named" or "cleared". Start states: City(self, {1: "cleared"})
    C.flash(3)                          a short glow
    C.sign(3)                           its label outside the walls, with a line to the district (at zoom 1). At most four at once
Keys are the numbers of the parts of the series. Values can also be numbers from 0 to 2. "level" is the light of everything, "mist" the fog over the land, "roofs" 0 leaves only the walls, "wheel" is the light of the wheel in the middle.
Copy the three files together."""
import pathlib, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom as enlarge
HERE = pathlib.Path(__file__).resolve().parent
UNIT, W, H = 240, 3414, 1920                                   # pixels per scene unit in the saved picture, 14.22 x 8 units
SQUARE = .55; RINGS = ((.70, 1.60), (1.70, 2.25), (2.35, 2.85), (2.95, 3.45)); AVENUES = {8: 30, 11: 150, 12: 270}; WIDE = .20
NAMES = {1: "Predicting|the next word", 2: "The transformer", 3: "Pretraining", 4: "Scale", 5: "Learning|from a score", 6: "Learning|from people", 7: "Learning|to reason", 8: "Looking inside", 9: "From model|to agent",
         10: "The modern|engine", 11: "Measuring", 12: "When it goes wrong", 13: "Beyond text", 14: "The frontier"}
PLACES = {1: (1.15, 62), 2: (1.15, -28), 3: (1.15, 208), 4: (1.15, 118), 5: (1.97, 8), 6: (1.97, 172), 7: (2.6, 48), 9: (3.2, 135), 8: (3.3, 30), 11: (3.3, 150), 12: (3.3, 270), 10: (2.6, 228), 13: (5.0, -26), 14: (5.6, 150)}      # radius and angle where a label's line ends
SPOTS = {1: (4.1, 3.2), 7: (4.1, 2.75), 8: (4.1, 1.65), 5: (4.1, .5), 2: (4.1, -.7), 13: (3.75, -3.5), 14: (-6.7, .85), 11: (-4.1, .15), 4: (-4.1, 2.95), 9: (-4.1, 2.75), 6: (-4.1, .2), 3: (-4.1, -1.1), 10: (-4.1, -1.9), 12: (-3.1, -3.35)}      # where the first line of a label starts (right) or ends (left)


# ---------------------------------------------------------------- drawing the saved picture
def draw():
    import cairo
    rng = np.random.default_rng(15); S = 2
    def sheet():
        s = cairo.ImageSurface(cairo.FORMAT_A8, W * S, H * S); c = cairo.Context(s); c.scale(UNIT * S, -UNIT * S); c.translate(W / UNIT / 2, -H / UNIT / 2); c.set_line_cap(cairo.LINE_CAP_ROUND); return s, c
    def out(s): a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride())[:, :W * S].astype(np.float32); return a.reshape(H, S, W, S).mean((1, 3)) / 255
    P = lambda r, a: (r * np.cos(a), r * np.sin(a))
    def poly(c, pts, v):
        c.set_source_rgba(1, 1, 1, v); c.set_operator(cairo.OPERATOR_SOURCE); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
    roof, rc = sheet(); wall, wc = sheet(); lamp, lc = sheet(); pipe, pc = sheet()
    light = np.array([-.55, .83])
    def house(quad, tone):
        """A pitched roof from above: two slopes, one towards the moon."""
        a, b, c, d = map(np.array, quad); long = np.hypot(*(b - a)) >= np.hypot(*(d - a))
        if not long: a, b, c, d = b, c, d, a
        m, n = (a + d) / 2, (b + c) / 2; k = rng.choice([0, .28], p=[.45, .55]); p, q = m + (n - m) * k, n + (m - n) * k
        cen = (a + b + c + d) / 4
        for f in ((a, b, q, p), (d, c, q, p), (a, d, p), (b, c, q)):
            nrm = sum(f) / len(f) - cen; z = np.hypot(*nrm); v = tone * (.62 + .38 * (nrm @ light) / z if z > 1e-6 else .6); poly(rc, f, float(np.clip(v, .08, 1)))
    def flat(quad, tone):
        q = [np.array(x) for x in quad]; cen = sum(q) / 4; poly(rc, q, tone * .55); poly(rc, [cen + (x - cen) * .78 for x in q], tone * .8)
    def dot(x, y, r, v=1.): lc.set_source_rgba(1, 1, 1, v); lc.set_operator(cairo.OPERATOR_OVER); lc.arc(x, y, r, 0, 7); lc.fill()
    clear = lambda r, a, pad: all(not (np.cos(a - np.radians(d)) > 0 and abs(r * np.sin(a - np.radians(d))) < WIDE / 2 + pad) for d in AVENUES.values())
    def borders(k, r, a, pad): return not ((k < 2) and np.sin(a) > 0 and abs(r * np.cos(a)) < .045 + pad)
    rows = {0: 4, 1: 3, 2: 3, 3: 3}
    for k, (r0, r1) in enumerate(RINGS):
        n = rows[k]; street = .055; a0, b0 = r0 + .07, r1 - .07; h = (b0 - a0 - (n - 1) * street) / n
        for j in range(n):
            lo = a0 + j * (h + street); hi = lo + h; mid = (lo + hi) / 2; t = -np.pi / 2 + (WIDE / 2 + .03) / lo; stop = t + 2 * np.pi - 2 * (WIDE / 2 + .03) / lo
            while t < stop:
                w = rng.uniform(.085, .235) * (1.15 if k == 0 else 1); e = t + w / mid; q = .012 / mid
                ok = all(clear(r, x, .03) and borders(k, r, x, .02) for r in (lo, hi) for x in (t, e, (t + e) / 2)) and e < stop
                if not ok: t += .02 / mid; continue
                if rng.random() > .045:
                    dd = rng.uniform(0, .25) * h; quad = [P(lo, t + q), P(lo, e - q), P(hi - dd * (j % 2), e - q), P(hi - dd * (j % 2), t + q)]; (house if rng.random() < .78 else flat)(quad, rng.uniform(.55, 1))
                    for _ in range(rng.integers(0, 4)): x, y = P(rng.uniform(lo + .02, hi - .02), rng.uniform(t + 2 * q, e - 2 * q)); dot(x, y, .0065, .9)
                t = e + (rng.uniform(.03, .05) / mid if rng.random() < .16 else 0)
        for j in range(n + 1):      # street lamps
            r = a0 - .03 + j * (h + street) if j else a0 - .025
            for a in np.linspace(0, 2 * np.pi, int(2 * np.pi * r / .135), endpoint=False):
                if borders(k, r, a, 0): dot(*P(r, a + rng.normal(0, .004)), .0095, .8)
    # walls, towers, gates
    wc.set_source_rgba(1, 1, 1, 1)
    def arc(r, w, v=1.):
        wc.set_line_width(w); wc.set_source_rgba(1, 1, 1, v); cuts = sorted(np.radians(d) for d in AVENUES.values()); g = np.arcsin((WIDE / 2 + .02) / r)
        for i, c in enumerate(cuts): wc.new_path(); wc.arc(0, 0, r, c + g, cuts[(i + 1) % 3] + (2 * np.pi if i == 2 else 0) - g); wc.stroke()
    for k, (r0, r1) in enumerate(RINGS):
        r = r1 + .05 if k < 3 else r1 + .02; w = .034 if k < 3 else .055; arc(r, w); arc(r, w * .28, .45)
        m = [18, 24, 30, 36][k]
        for i in range(m):
            a = 2 * np.pi * (i + .5) / m
            if clear(r, a, .05): wc.set_source_rgba(1, 1, 1, 1); s = .045 + .006 * k; wc.save(); wc.translate(*P(r, a)); wc.rotate(a); wc.rectangle(-s, -s, 2 * s, 2 * s); wc.fill(); wc.restore()
    arc(SQUARE + .055, .03); wc.set_line_width(.03); wc.set_source_rgba(1, 1, 1, .9)
    wc.move_to(0, RINGS[0][0]); wc.line_to(0, RINGS[1][1]); wc.stroke()
    for d in AVENUES.values():
        a = np.radians(d); u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
        for s in (-1, 1):
            for r in np.arange(SQUARE + .12, 3.5, .115): dot(*(u * r + v * s * (WIDE / 2 - .012)), .0125, 1)
            wc.set_source_rgba(1, 1, 1, 1); p = u * 3.47 + v * s * (WIDE / 2 + .06); wc.arc(*p, .075, 0, 7); wc.fill()
        for r in np.arange(3.62, 9, .24): dot(*(u * r + v * .05 * np.sin(r * 2.1)), .008, .55 * np.exp(-(r - 3.6) / 2.2))
    for a in np.linspace(0, 2 * np.pi, 40, endpoint=False): dot(*P(SQUARE - .03, a), .011, 1)
    # the island and its bridge
    c0 = np.array([5.55, -2.55]); th = np.linspace(0, 2 * np.pi, 200, endpoint=False); shore = .74 + .07 * np.sin(2 * th + 1) + .05 * np.sin(3 * th) + .03 * np.sin(5 * th + 2); isle = np.column_stack([c0[0] + 1.22 * shore * np.cos(th), c0[1] + .92 * shore * np.sin(th)])
    wc.set_line_width(.03); wc.set_source_rgba(1, 1, 1, .9); wc.move_to(*isle[0]); [wc.line_to(*p) for p in isle[1:]]; wc.close_path(); wc.stroke()
    for f, v in ((1.12, .35), (1.24, .16)): wc.set_line_width(.012); wc.set_source_rgba(1, 1, 1, v); q = c0 + (isle - c0) * f; wc.move_to(*q[0]); [wc.line_to(*p) for p in q[1:]]; wc.close_path(); wc.stroke()
    a = .3; R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    for i, j in np.ndindex(13, 13):
        X = c0 + R @ (np.array([i - 6, j - 6]) * [.185, .135]); w, h = rng.uniform(.055, .08), rng.uniform(.04, .053)
        if np.hypot(*(X - c0) / [1.0, .72]) < .70: house([tuple(X + R @ np.array(z)) for z in ((-w, -h), (w, -h), (w, h), (-w, h))][:4], rng.uniform(.6, 1)); dot(*(X + R @ np.array([.0925, .0675])), .009, .9)
    s, e = np.array(P(3.5, np.radians(-22))), c0 + np.array([-.78, .30]); n = (e - s) / np.hypot(*(e - s)); m = np.array([-n[1], n[0]])
    for q in (-.035, .035): wc.set_line_width(.018); wc.set_source_rgba(1, 1, 1, .9); wc.move_to(*(s + m * q)); wc.line_to(*(e + m * q)); wc.stroke()
    for f in np.linspace(0, 1, 9): dot(*(s + (e - s) * f), .010, .9)
    # hills: contour lines, drawn from an invented landscape
    import contourpy
    X, Y = np.meshgrid(np.linspace(-7.2, -2.6, 260), np.linspace(.6, 4.1, 200)); Z = sum(h * np.exp(-((X - x) / a) ** 2 - ((Y - y) / b) ** 2) for x, y, a, b, h in ((-6.5, 3.4, 1.15, .9, 1.), (-5.2, 3.75, .9, .6, .62), (-6.9, 2.2, .7, .7, .55))); Z = Z + .05 * np.sin(3 * X + 2 * Y) + .04 * np.sin(5 * Y - 2 * X)
    cg = contourpy.contour_generator(X, Y, Z)
    for i, lv in enumerate(np.linspace(.2, .98, 9)):
        for l in cg.lines(lv):
            if len(l) > 8: wc.set_line_width(.022 if i % 3 == 0 else .013); wc.set_source_rgba(1, 1, 1, .95 if i % 3 == 0 else .6); wc.move_to(*l[0]); [wc.line_to(*p) for p in l[1:]]; wc.stroke()
    # pipes under the streets
    pc.set_source_rgba(1, 1, 1, 1); pc.set_line_width(.02)
    for r in (.92, 1.38, 1.97, 2.6, 3.2): pc.new_path(); pc.arc(0, 0, r, 0, 7); pc.stroke()
    for i in range(24):
        a = 2 * np.pi * (i + .5) / 24; r = [.92, 1.38, 1.97, 2.6, 3.2]; j = i % 3
        for u in range(j, 4, 2): pc.move_to(*P(r[u], a)); pc.line_to(*P(r[u + 1], a)); pc.stroke(); pc.arc(*P(r[u], a), .042, 0, 7); pc.fill(); pc.arc(*P(r[u + 1], a), .042, 0, 7); pc.fill()
    roof, wall, lamp, pipe = map(out, (roof, wall, lamp, pipe))
    glow = np.clip(lamp * 1.0 + 4.2 * gaussian_filter(lamp, 5) * (1 - .55 * (roof > .05)) + 8 * gaussian_filter(lamp, 16) * (1 - .6 * (roof > .05)), 0, 1)
    pic = np.stack([roof, glow, wall, pipe], -1); pic[pic < .008] = 0; pic = (np.round(pic * 63) * 4.047).astype(np.uint8); Image.fromarray(pic, "RGBA").save(HERE / "city.png", optimize=True)
    # which district each point belongs to
    y, x = np.mgrid[0:H, 0:W]; x = (x + .5 - W / 2) / UNIT; y = (H / 2 - y - .5) / UNIT; r = np.hypot(x, y); d = np.degrees(np.arctan2(y, x)) % 360; k = np.zeros((H, W), np.uint8)
    k[(r > .6) & (r < 1.68)] = 1; one = k == 1; k[one & ((d < 30) | (d > 270))] = 2; k[one & (d > 150) & (d <= 270)] = 3; k[one & (d > 90) & (d <= 150)] = 4
    k[(r >= 1.68) & (r < 2.33)] = 5; k[(k == 5) & (d > 90) & (d < 270)] = 6; k[(r >= 2.33) & (r < 2.93)] = 7; k[(r >= 2.93) & (r < 3.56)] = 9
    for n, a in AVENUES.items(): a = np.radians(a); u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a); k[(u > .6) & (u < 3.6) & (abs(v) < WIDE / 2 + .01)] = n
    k[r <= .6] = 15; k[(np.hypot((x - c0[0]) / 1.3, y - c0[1]) < 1.0) | ((x > 3.2) & (r > 3.56) & (y < -1.2) & (y > -3.7) & (np.hypot(x - c0[0], y - c0[1]) < 2.6) & (abs((x - s[0]) * m[0] + (y - s[1]) * m[1]) < .1))] = 13
    k[(k == 0) & (np.hypot((x + 6.6) / 3.1, (y - 3.5) / 2.5) < 1) & (r > 3.75)] = 14; Image.fromarray(k).save(HERE / "city_districts.png", optimize=True)


# ---------------------------------------------------------------- the picture in a scene
if __name__ == "__main__": draw(); print([(f, (HERE / f).stat().st_size // 1024) for f in ("city.png", "city_districts.png")]); sys.exit()
sys.path[:0] = [str(HERE)]
from style import *
from concurrent.futures import ThreadPoolExecutor
TEAM = ThreadPoolExecutor(3)
STATE = {"fogged": 0., "named": 1., "cleared": 2.}


def cloud(shape, seed, slope=1.7):
    """Smooth noise that repeats at its edges, from 0 to 1."""
    r = np.random.default_rng(seed).normal(0, 1, shape); f = np.hypot(np.fft.fftfreq(shape[0])[:, None] * shape[0], np.fft.rfftfreq(shape[1])[None] * shape[1] * shape[0] / shape[1]); f[0, 0] = 1
    z = np.fft.irfft2(np.fft.rfft2(r) * np.where(f < 1.5, .4, 1) * f ** -slope, shape); z = (z - z.mean()) / z.std(); return (1 / (1 + np.exp(-1.6 * z))).astype(np.float32)


class City(ImageMobject):
    def __init__(self, scene, states=None, **k):
        self.scene = scene; self.H, self.W = config.pixel_height, config.pixel_width; self.px = self.H / config.frame_height
        self.v = {a: ValueTracker(b) for a, b in {**dict(zoom=1., cx=0., cy=0., level=1., mist=1., roofs=1., square=1., wheel=1.), **{n: STATE.get(v, v) for n, v in {**dict.fromkeys(range(1, 15), 0.), **(states or {})}.items()}, **{f"flash{n}": 0. for n in range(1, 15)}, **k}.items()}
        self.map, self.where = Image.open(HERE / "city.png"), Image.open(HERE / "city_districts.png"); self.where.load(); *rgb, pipes = self.map.split(); self.map = Image.merge("RGB", rgb), pipes; self.small = [Image.fromarray(np.tile(cloud((270, 480), s), (2, 2))) for s in (3, 8)]; self.last = None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def state(self, n, state): return self.to(n, STATE.get(state, state))
    def flash(self, n, run_time=1.2): return self.v[f"flash{n}"].animate(rate_func=there_and_back, run_time=run_time).set_value(1.)
    def at(self, x, y): return np.array([(x - self["cx"]) * self["zoom"], (y - self["cy"]) * self["zoom"], 0.])      # where a point of the city is on the screen

    def sign(self, n, text=None, number=True, color=INK):
        x, y = SPOTS[n]; r, a = PLACES[n]; p = np.array([r * np.cos(np.radians(a)), r * np.sin(np.radians(a)), 0]); right = x > 0; t = typed((text or NAMES[n]).split("|"), 0, y, 25, .36, color, "SEMIBOLD"); g = VGroup(t)
        if number: num = label(str(n), 0, y, 25, GOLD); num.shift(LEFT * (.16 + num.get_right()[0])); g.add(num)
        g.shift(RIGHT * ((x - g.get_left()[0]) if right or n == 14 else (x - g.get_right()[0]))); back = BackgroundRectangle(g, color=BG, fill_opacity=.62, buff=.09, corner_radius=.08)
        if n in (13, 14): return VGroup(back, g)
        s = np.array([(g.get_left()[0] - .13) if right else (g.get_right()[0] + .13), g.get_center()[1], 0]); return VGroup(back, Line(s, p, stroke_width=2, color=color, stroke_opacity=.8), Dot(p, .045, color=color), g)

    def cut(self, img, s, how):
        """The part of a picture (UNIT pixels per scene unit, shrunk by s) that is on the screen."""
        k = UNIT / s / self.px / self["zoom"]; cx, cy = img.width / 2 + self["cx"] * UNIT / s, img.height / 2 - self["cy"] * UNIT / s; return img.transform((self.W, self.H), Image.AFFINE, (k, 0, cx - k * self.W / 2, 0, k, cy - k * self.H / 2), how)

    def turning(self, col, now, grey, gold, top=0):
        """The wheel of predict, choose and add, in the square. `col` is the part of the picture that starts at row `top`."""
        v = self["wheel"]; u = self.px * self["zoom"]; X, Y = self.W / 2 - self["cx"] * u, self.H / 2 + self["cy"] * u; R = int(.52 * u) + 2; x0, x1, y0, y1 = max(0, int(X) - R), min(self.W, int(X) + R), max(top, int(Y) - R), min(top + len(col), int(Y) + R)
        if v < .01 or x0 >= x1 or y0 >= y1: return
        dx, dy = (np.arange(x0, x1) + .5 - X)[None] / u, (Y - np.arange(y0, y1) - .5)[:, None] / u; one = 1 / u; r = np.hypot(dx, dy); disc = lambda x, y, s: np.clip((s - np.hypot(dx - x, dy - y)) / one + .5, 0, 1)
        a = np.clip((.017 - abs(r - .33)) / one + .5, 0, 1) * .75
        for k in range(3): t = np.pi / 2 - 2 * np.pi * k / 3; a = np.maximum(a, disc(.33 * np.cos(t), .33 * np.sin(t), .062))
        t = np.pi / 2 - 1.9 * now; d = np.hypot(dx - .33 * np.cos(t), dy - .33 * np.sin(t)); g = np.maximum(np.clip((.05 - d) / one + .5, 0, 1), .75 * np.exp(-(d / .075) ** 2)); s = col[y0 - top:y1 - top, x0:x1]
        s += (a * v)[..., None] * (grey * .9 - s); s += (g * v)[..., None] * (gold * 1.05 - s)

    def draw(self):
        L = self["level"]; now = self.scene.renderer.time; buf = np.empty((self.H, self.W, 4), np.uint8)
        key = tuple(v.get_value() for v in self.v.values()) + (now,)
        if key == self.last: return self
        self.last = key; bg = np.array(ManimColor(BG).to_rgb(), np.float32); buf[..., 3] = 255 if L > .003 else 0
        if L <= .003: self.pixel_array = buf; return self
        view = (self["zoom"], self["cx"], self["cy"])
        if getattr(self, "view", None) != view: self.view = view; self.pic = np.dstack([np.asarray(self.cut(m, 1, Image.BILINEAR)) for m in self.map]); self.k = np.asarray(self.cut(self.where, 1, Image.NEAREST))
        pic, k = self.pic, self.k; st = np.zeros(256, np.float32); fl = np.zeros(256, np.float32)
        for n in range(1, 15): st[n], fl[n] = self[n], self[f"flash{n}"]
        st[15] = 2 * self["square"]; e = lambda a, b, c: np.where(st < 1, a + (b - a) * st, b + (c - b) * (st - 1)).astype(np.float32); R = self["roofs"]
        roof, glow, wall = e(.16, .42, .62) * R, e(.0, .10, .95) * R, e(.34, .95, .62) + .4 * fl; roof[14] = glow[14] = 0; ave = list(AVENUES); glow[ave] = np.maximum(glow[ave], .62 * np.minimum(st[ave], 1) * R); glow = glow + .5 * fl * R
        slate, gold, grey = (np.array(ManimColor(c).to_rgb(), np.float32) for c in ("#76819B", "#FFD978", "#E4E8F2"))
        # fog: thick over fogged districts, thin over named ones. Worked out small, then enlarged
        q = 6; m = self["mist"]; dens = np.where(st < 1, 1 - .62 * st, .38 * (2 - st)).astype(np.float32); dens[0] = .8; dens = dens * m; h, w = self.H // q, self.W // q; d = gaussian_filter(dens[k[q // 2::q, q // 2::q][:h, :w]], .11 * self.px * self["zoom"] / q + .4)
        z = max(self["zoom"], .6); f = 0
        for i, (img, vx, vy, wt) in enumerate(zip(self.small, (5.5, -3.8), (1.3, -1.9), (.62, .38))):
            s = 480 / w / z ** .6 * (1 if i == 0 else 1.7) * .52; ox, oy = (now * vx + 40 * i) % 480, (now * vy + 60) % 270; f = f + wt * np.asarray(img.transform((w, h), Image.AFFINE, (s, 0, ox, 0, s, oy), Image.BILINEAR), np.float32)
        d = np.clip(d * (.30 + 1.05 * f), 0, .93); u = np.linspace(0, w - 1, self.W, dtype=np.float32); u0 = np.minimum(u.astype(int), w - 2); u = u - u0; d, f = (np.asarray(g, np.float32) for g in (d, f)); d, f = (g[:, u0] * (1 - u) + g[:, u0 + 1] * u for g in (d, f)); y = np.linspace(0, h - 1, self.H, dtype=np.float32); r0 = np.minimum(y.astype(int), h - 2); y = (y - r0)[:, None]
        roof, glow, wall = (np.asarray(t, np.float32) / 255 for t in (roof, glow, wall)); pipes = np.float32(.9 * max(0, st[10] - 1) + .6 * fl[10]) / 255; steam, fog = np.array([.62, .78, .80], np.float32), np.array(ManimColor("#4A546C").to_rgb(), np.float32)

        def strip(i):        # a few rows at a time stay in the processor's own memory, which is several times faster than whole frames
            s = slice(i, i + 40); q, kk, yy = pic[s], k[s], y[s]; dd, ff = (g[r0[s]] * (1 - yy) + g[r0[s] + 1] * yy for g in (d, f)); a, b, c = q[..., 0] * roof[kk], q[..., 1] * glow[kk], q[..., 2] * wall[kk]
            col = bg + a[..., None] * slate + b[..., None] * gold + (c * (1 - .5 * a))[..., None] * grey
            if pipes > 0: col = col + (q[..., 3] * pipes)[..., None] * steam
            self.turning(col, now, grey, gold, i); dd = dd[..., None]; col = np.minimum(col, 1) * (1 - dd * .88) + fog * (.45 + .75 * ff)[..., None] * dd; buf[s, :, :3] = np.clip(bg + (col - bg) * L, 0, 1) * 255
        list(TEAM.map(strip, range(0, self.H, 40))); self.pixel_array = buf; return self
