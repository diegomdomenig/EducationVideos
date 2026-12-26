"""The transformer as one tall building with rivers running up through it. Shared by all of Part 2.

USING IT IN ANOTHER VIDEO
    sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")); from machine import *
    m = Machine(cam=floor(1) + 1.5, foot=-9, top=99, att1=1); self.add(m)      # block 1 fills the frame, its gallery lit
    self.play(m.to("a12", 1), m.to("zoom", 2), m.to("camx", 4.5))              # arcs into "was", and closer
    m.at(XS[12], floor(1) + G0 + .36)                                          # where a point of the building is on screen, for your own arrows
Looks chosen by hand: ARCS[1][12] = [(2, .42), (8, .22), (11, .36)] as (from, weight). Scenes that follow each other pass start= so that the water runs on.
The folder of this video must be sent along when rendering elsewhere. Only add to this file: other videos depend on what is here.

IN DETAIL

World units: words run left to right (13 rivers, 0.95 apart), depth runs upwards, block n starts at floor(n). A Machine is one picture, painted afresh for
every frame with cairo and numpy, so the camera costs nothing and lines never get thinner than they should when it pulls back.

    m = Machine(cam=5.0, start=0.0); self.add(m)          # start: seconds of the video before this scene, so that the water never jumps at a cut
    self.play(m.to("att1", 1), m.to("cam", 8.6))          # every number in m.v is a ValueTracker
    t = m.pin(label("attention", 0, 0), 0, floor(1) + .8) # a Manim object that travels with the building

What can be opened, lit or dimmed (all 0 to 1 unless noted):
  cam, camx, zoom    where we look (world units) and how large; far view: zoom .149, merge 1
  water, r0 ... r12  all rivers, and each one        gold, bright   the gold edge and the extra light of the last river
  shell              all blocks                      att<n>, mlp<n>, bead<n>   light in the storeys and on the reading lines of block n (n = 1, 2; "x" for all others)
  a0 ... a12         arcs into each river in block 1 b0 ... b12     the same in block 2       others   arcs in blocks 3 to 12, for "was" and two more
  goldarcs           arcs into "was" turn gold       foot, top      where the rivers begin and end (world y)
  upto               how many blocks exist yet (a fraction lets the next one settle from above)
  extra              a fourteenth river for a new word (0 to 1)          stretch   widens the building only (about 2 in the far view)
  pulse, pulsey      a band of light in all rivers at height pulsey
  fold               blocks 2 to 12 slide behind 1   crowd          from 13 rivers (0) to 1,000 (1)      merge   the rivers join into one broad ribbon
"""
import numpy as np
import cairo
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from scipy.ndimage import gaussian_filter

WORDS = "She poured water from the bottle into the cup until the cup was".split()
N, PITCH, BLOCKS, STEP, HIGH, BASE = 13, .95, 12, 3.6, 3.0, 3.4
XS = PITCH * (np.arange(N) - (N - 1) / 2); LEFT_, RIGHT_ = -6.22, 6.66
floor = lambda n: BASE + STEP * (n - 1)
ROOF = floor(BLOCKS) + HIGH
G0, G1, M0, M1 = .10, 1.62, 1.74, 2.90          # gallery and workshops, above the floor of a block
hexa = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)])
NIGHT, WATER, DEEP, FOAM, SUN, SLATE, SNOW = map(hexa, ("#12141C", "#3B82F6", "#173A86", "#B9D7FF", "#FFE680", "#5A6273", "#F5F5F5"))
soft = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))


def _noise():
    r = np.random.default_rng(21); g = lambda sy, sx: (lambda q: q / q.std())(gaussian_filter(r.normal(size=(1024, 64)), (sy, sx), mode="wrap"))
    n = .8 * g(70, 5.0) + .6 * g(34, 2.6) + .30 * g(16, 1.5); return np.clip(.52 + .17 * n, 0, 1).astype(np.float32)


TEX = _noise(); SHIFT = np.random.default_rng(5).integers(0, 1024, 2000)


def arcs(n):
    """Invented looks in block n: for each river, up to three (from, weight). No look ever comes from the right."""
    r = np.random.default_rng(100 + n); out = []
    for j in range(N):
        k = min(j, 3 if j > 2 else j); src = r.choice(j, k, replace=False) if j else []; w = r.dirichlet(np.ones(k) * 1.6) if k else []
        out.append(sorted(zip(map(int, src), map(float, w))))
    if n == 1: out[12] = [(2, .42), (8, .22), (11, .36)]
    if n == 2: out[12] = [(5, .18), (8, .27), (11, .55)]
    return out


ARCS = {n: arcs(n) for n in range(1, BLOCKS + 1)}
PAIR = {n: [12, *np.random.default_rng(300 + n).choice(np.arange(4, 12), 2, replace=False)] for n in range(1, BLOCKS + 1)}


def defaults():
    v = dict(cam=6.0, camx=0., zoom=1., water=1., gold=1., bright=0., shell=1., attx=.0, mlpx=.0, beadx=0., others=0., goldarcs=1., foot=2.4, top=47., fold=0., crowd=0., merge=0., number=1., upto=12., extra=0., stretch=1., pulse=0., pulsey=0.)
    v |= {f"{k}{n}": 0. for k in ("att", "mlp", "bead") for n in (1, 2)}; v |= {f"r{k}": 1. for k in range(N)}; v |= {f"{c}{k}": 0. for c in "ab" for k in range(N)}; return v


# ------------------------------------------------------------------ the painter: numbers in, picture out
TEAM = ThreadPoolExecutor(3)
class Paint:
    def __init__(self, W, H): self.W, self.H = W, H; self.u = H / 1080

    def surface(self):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s, c

    def pixels(self, s):
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32) / 255; return a[..., 2::-1], a[..., 3:]

    @staticmethod
    def raw(s, W, H): s.flush(); return np.ndarray((H, W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))

    def glow(self, img, *what):
        """A soft halo, worked out at a quarter of the size."""
        q = 4; h, w = self.H // q * q, self.W // q * q; small = img[:h, :w].reshape(h // q, q, w // q, q, 3).mean((1, 3)); g = sum(k * gaussian_filter(small, (r * self.u, r * self.u, 0)) for r, k in what)
        return np.asarray(Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).resize((self.W, self.H), Image.BILINEAR), np.float32) / 255

    def __call__(self, v, time=0.):
        self.v, self.t = v, time; W, H = self.W, self.H; self.s = s = H / 8 * v["zoom"]
        self.sx = s * v["stretch"]; self.X = lambda x: W / 2 + (x - v["camx"]) * self.sx; self.Y = lambda y: H / 2 - (y - v["cam"]) * s; self.px = lambda w, least=1.: max(w * s, least * self.u)      # a width in world units, never thinner than `least` pixels at 1080p
        y1, y0 = v["cam"] + 4 / v["zoom"], v["cam"] - 4 / v["zoom"]; f = v["fold"]; near = float(soft(.22, .55, v["zoom"])); busy = 1 - float(soft(.0, .25, v["crowd"]))
        where = {n: BASE + STEP * (n - 1) * (1 - f) + (.17 - .0045 * n) * (n - 1) * f for n in range(1, BLOCKS + 1)}; seen = [n for n in range(BLOCKS, 0, -1) if where[n] < y1 + .2 and where[n] + HIGH > y0 - .2 and v["shell"] > .003]
        k = v["upto"]; seen = [n for n in seen if n < k + 1 - 1e-6]; part = {n: float(soft(0, 1, min(1., k + 1 - n))) for n in seen}
        for n in seen: where[n] += 1.6 * (1 - part[n])
        whole = v["shell"]; back, cb = self.surface(); front, cf = self.surface(); light, cl = self.surface()
        for n in seen:
            v["shell"] = whole * part[n]; self.rooms(cb, n, where[n], near)
            if near < .99: self.floors(cf, n, where[n], (1 - near) * v["shell"])
            if n == 1 or f < .5: self.works(cf, cl, n, where[n], near * busy * (1 - f if n > 1 else 1))
        v["shell"] = whole; night = NIGHT.astype(np.float32); out = np.empty((H, W, 3), np.float32); q = 4; h, w = H // q, W // q; small = np.empty((h, w, 3), np.float32); one = np.float32(1 / 255)
        B, F, L = (self.raw(z, W, H) for z in (back, front, light)); rows = [slice(i, min(i + 40, H)) for i in range(0, H, 40)]        # a few rows at a time stay in the processor's own memory, which is several times faster than whole frames

        def under(r): b = B[r] * one; out[r] = night * (1 - b[..., 3:]) + b[..., 2::-1]
        list(TEAM.map(under, rows)); self.water(out, cl); L = self.raw(light, W, H)

        def shrink(r):
            a, b = r.start // q, min(r.stop // q, h)
            if b > a: small[a:b] = L[a * q:b * q, :w * q, 2::-1].reshape(b - a, q, w, q, 3).mean((1, 3), dtype=np.float32) * one
        list(TEAM.map(shrink, rows)); g = sum(m * gaussian_filter(small, (d * self.u, d * self.u, 0)) for d, m in ((2.0, 1.1), (7., 1.5))); g = np.asarray(Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))

        def over(r): f = F[r] * one; o = out[r] * (1 - f[..., 3:]) + f[..., 2::-1]; o = o + L[r][..., 2::-1] * (np.float32(.92) * one) * (1 - o); out[r] = np.clip(o + g[r] * (np.float32(.6) * one) * (1 - o), 0, 1)
        list(TEAM.map(over, rows)); return out

    # ---- helpers
    def box(self, c, x0, y0, x1, y1, r=.0):
        a, b, w, h = self.X(x0), self.Y(y1), (x1 - x0) * self.sx, (y1 - y0) * self.s; r = min(r * self.s, w / 2, h / 2); c.new_sub_path()
        if r <= 0: c.rectangle(a, b, w, h); return
        for cx, cy, t in ((a + w - r, b + r, -.5), (a + w - r, b + h - r, 0), (a + r, b + h - r, .5), (a + r, b + r, 1)): c.arc(cx, cy, r, t * np.pi, (t + .5) * np.pi)
        c.close_path()

    def line(self, c, pts, w, col, a=1., least=1.):
        c.set_source_rgba(*col, a); c.set_line_width(self.px(w, least)); c.move_to(self.X(pts[0][0]), self.Y(pts[0][1])); [c.line_to(self.X(x), self.Y(y)) for x, y in pts[1:]]; c.stroke()

    def shade(self, y0, y1, *stops):
        g = cairo.LinearGradient(0, self.Y(y0), 0, self.Y(y1)); [g.add_color_stop_rgba(p, *col, a) for p, col, a in stops]; return g

    def on(self, k): return self.v[f"r{k}"] if k < N else self.v["extra"]
    def lamp(self, n, k): return float(self.v[f"{k}{n}"] if n < 3 else self.v[k + "x"])
    def rivers(self): return (np.r_[XS, XS[-1] + PITCH] if self.v["extra"] > .003 else XS) * (1 - .42 * self.v["merge"]) if self.v["crowd"] < .003 else np.linspace(XS[0], XS[-1], int(round(N ** (1 - self.v["crowd"]) * 1000 ** self.v["crowd"])))

    # ---- the building, behind the water
    def rooms(self, c, n, y, near):
        v = self.v; S = v["shell"]; att, mlp = self.lamp(n, "att"), self.lamp(n, "mlp"); inset = .075 * (n - 1) * v["fold"]; L, R = LEFT_ + inset, RIGHT_ - inset + PITCH * v["extra"]; mix = lambda a, b, t: a + (b - a) * t; dark, wall = hexa("#171A24"), hexa("#232838")
        self.box(c, L, y, R, y + HIGH, .13); c.set_source_rgba(*dark, S); c.fill(); warm = hexa("#8C90A6")
        # the gallery: one long room with a floor, a ceiling and a back wall of arched niches
        a, b, x0, x1 = y + G0, y + G1, L + .10, R - .10; dx, lo, hi = .42, .30, .20; q = lambda *p: (c.move_to(self.X(p[0][0]), self.Y(p[0][1])), [c.line_to(self.X(x), self.Y(z)) for x, z in p[1:]], c.close_path())
        lit = lambda base, k: mix(base, warm, k * att)
        q((x0, a), (x1, a), (x1 - dx, a + lo), (x0 + dx, a + lo)); c.set_source(self.shade(a, a + lo, (0, lit(hexa("#2B3142"), .50), S), (1, lit(hexa("#1C202C"), .22), S))); c.fill()
        q((x0, b), (x1, b), (x1 - dx, b - hi), (x0 + dx, b - hi)); c.set_source(self.shade(b, b - hi, (0, lit(hexa("#1A1D28"), .10), S), (1, lit(hexa("#20242F"), .30), S))); c.fill()
        for p, d in ((x0, dx), (x1, -dx)): q((p, a), (p, b), (p + d, b - hi), (p + d, a + lo)); c.set_source_rgba(*lit(hexa("#191C27"), .14), S); c.fill()
        self.box(c, x0 + dx, a + lo, x1 - dx, b - hi); c.set_source(self.shade(a + lo, b - hi, (0, lit(hexa("#1E2230"), .16), S), (1, lit(hexa("#1E2230"), .34), S))); c.fill()
        if near > .01:
            for k in range(N - 1 if v["crowd"] < .1 and v["merge"] < .3 else 0):        # niches between the rivers, and a lamp glow above each
                x = XS[k] + PITCH / 2; w, base, top = .27, a + lo, b - hi - .13; r = w; X, Y = self.X, self.Y; c.new_path(); c.move_to(X(x - w), Y(base)); c.line_to(X(x - w), Y(top - r)); c.arc(X(x), Y(top - r), r * self.s, np.pi, 2 * np.pi); c.line_to(X(x + w), Y(base)); c.close_path()
                c.set_source(self.shade(base, top, (0, lit(hexa("#161924"), .05), S * near), (1, lit(hexa("#141720"), .13), S * near))); c.fill_preserve(); c.set_source_rgba(*lit(hexa("#2E3446"), .38), S * near); c.set_line_width(self.px(.012)); c.stroke()
            for k, x in enumerate(self.rivers() if v["crowd"] < .1 else ()):         # the water shines on the floor
                w = self.on(k) * v["water"] * near * S * (.16 + .26 * att); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *WATER, w); g.add_color_stop_rgba(1, *WATER, 0); c.save(); c.translate(self.X(x), self.Y(a + .10)); c.scale(.50 * self.s, .13 * self.s); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
        # the slab, and the open floor of the workshops
        self.box(c, L, y + G1, R, y + M0); c.set_source(self.shade(y + G1, y + M0, (0, hexa("#232836"), S), (1, hexa("#3A4154"), S))); c.fill()
        self.box(c, L + .10, y + M0, R - .10, y + M1); c.set_source(self.shade(y + M0, y + M1, (0, mix(hexa("#1C202B"), warm, .10 * mlp), S), (1, mix(hexa("#161922"), warm, .04 * mlp), S))); c.fill()
        self.box(c, L, y, R, y + HIGH, .13); c.set_source_rgba(*mix(hexa("#4A5268"), hexa("#A9B0C4"), .55 * max(att, mlp)), S); c.set_line_width(self.px(.018, 1.8)); c.stroke()
        if near < .99:                                    # from far away: two flat storeys, one pale, one slate
            self.box(c, L + .1, y + G0, R - .1, y + G1); c.set_source_rgba(*hexa("#2C3242"), S * (1 - near)); c.fill(); self.box(c, L + .1, y + M0, R - .1, y + M1); c.set_source_rgba(*SLATE, S * (1 - near)); c.fill()

    # ---- workshops, reading lines and arcs, in front of the water
    def works(self, c, cl, n, y, near):
        if near < .01: return
        v = self.v; S = S0 = v["shell"] * near; mlp, bead, att = self.lamp(n, "mlp"), self.lamp(n, "bead"), self.lamp(n, "att"); grey = hexa("#8D95A9"); mix = lambda a, b, t: a + (b - a) * t
        for k, x in enumerate(self.rivers()):
            S = S0 * (1 if k < N else v["extra"]); live = S * (.35 + .65 * self.on(k)); e = x + .13; bx, by, w, h = x + .475, y + M0 + .30, .245, .60; mid = by + h / 2
            # the MLP room stands beside its river: it reads low, works, and pours back high
            self.line(c, [(e, y + M0 + .12), (bx, y + M0 + .12), (bx, by)], .016, grey, live * (.45 + .55 * max(mlp, bead)), 1.2)
            self.box(c, bx - w, by, bx + w, by + h, .06); face = mix(SLATE * .62, SLATE * 1.12, mlp); c.set_source(self.shade(by, by + h, (0, face * .72, S), (1, face, S))); c.fill_preserve(); c.set_source_rgba(*mix(SLATE, SNOW, .35 + .45 * mlp), S * (.55 + .45 * mlp)); c.set_line_width(self.px(.016, 1.3)); c.stroke()
            self.line(c, [(bx - w + .05, by + h - .025), (bx + w - .05, by + h - .025)], .012, SNOW, S * .30)
            self.line(c, [(bx - .14, mid - .10), (bx - .01, mid - .10), (bx + .14, mid + .13)], .034, SNOW, S * (.45 + .55 * mlp), 1.8)
            if mlp > .02:
                pulse = .75 + .25 * np.sin(self.t * 2.1 + k * 1.7); self.line(cl, [(bx - .14, mid - .10), (bx - .01, mid - .10), (bx + .14, mid + .13)], .03, SNOW, .5 * S * mlp * pulse, 1.4)
            top = y + M1 - .13; p = [(bx, by + h), (bx, top), (e - .02, top)]; self.line(c, p, .05, WATER, live * (.25 + .75 * mlp), 1.6)
            if mlp > .02: self.drops(cl, p, k * .37 + n, S * mlp)
            self.plus(c, x, top, S * (.25 + .75 * mlp))
            for level, yy in ((bead, y + M0 + .12), (bead, y + G0 + .16)):         # beads: the copy is brought to size before it is used
                if yy < y + 1: self.line(c, [(e, yy), (e + .30, yy)], .016, grey, live * (.40 + .6 * max(bead, att)), 1.2)
                r = self.px(.045, 2.); bxx = self.X(e + .17); c.arc(bxx, self.Y(yy), r, 0, 7); c.set_source_rgba(*mix(grey, SNOW, level), live * (.5 + .5 * level)); c.fill()
                if level > .02: cl.arc(bxx, self.Y(yy), r * 1.15, 0, 7); cl.set_source_rgba(*SNOW, .9 * level * S); cl.fill()
        self.looks(c, cl, n, y, S0)

    def floors(self, c, n, y, a):
        """Seen from far away, the floors cross in front of the broad ribbon."""
        for z, w, o in ((y, .10, .95), (y + (G1 + M0) / 2, .07, .6), (y + HIGH, .10, .95)): self.line(c, [(LEFT_ + .05, z), (RIGHT_ - .05, z)], w, hexa("#A9B0C4"), a * o, 1.6)

    def plus(self, c, x, y, a, r=.075):
        c.arc(self.X(x), self.Y(y), self.px(r, 3), 0, 7); c.set_source_rgba(*DEEP, a); c.fill_preserve(); c.set_source_rgba(*FOAM, a); c.set_line_width(self.px(.014, 1.1)); c.stroke(); q = r * .55; self.line(c, [(x - q, y), (x + q, y)], .018, FOAM, a, 1.2); self.line(c, [(x, y - q), (x, y + q)], .018, FOAM, a, 1.2)

    def drops(self, cl, p, phase, a, speed=.55):
        """Small lights that travel along a path."""
        d = np.r_[0, np.cumsum([np.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(p, p[1:])])]
        for j in range(2):
            u = (self.t * speed + phase + j / 2) % 1; x, y = (np.interp(u * d[-1], d, [q[i] for q in p]) for i in (0, 1)); cl.arc(self.X(x), self.Y(y), self.px(.026, 1.5), 0, 7); cl.set_source_rgba(*FOAM, a * np.sin(np.pi * u)); cl.fill()

    @staticmethod
    def arc(i, j, y):
        """From river i to a later river j: higher the further it reaches."""
        a, b, h = XS[i], XS[j], .20 + .82 * ((j - i) / 11) ** .62; t = np.linspace(0, 1, 40); base = y + G0 + .36; return a + (b - a) * (t - .10 * np.sin(2 * np.pi * t) / np.pi), base + h * np.sin(np.pi * t) ** .75

    def looks(self, c, cl, n, y, S):
        v = self.v; level = {j: v[f"{'ab'[n - 1]}{j}"] if n < 3 else v["others"] * (j in PAIR[n]) for j in range(N)}; sun = v["goldarcs"]
        for j in sorted(range(N), key=lambda j: j == 12):
            g = level[j]
            if g < .01: continue
            col = SNOW + (SUN - SNOW) * (sun if j == 12 else 0); got = float(soft(.75, 1, g))
            for i, w in ARCS[n][j]:
                x, z = self.arc(i, j, y); m = max(2, int(round(len(x) * float(soft(0, 1, g))))); pts = list(zip(x[:m], z[:m])); a = S * (.30 + .70 * min(1, w * 1.7)) * min(1, g * 3); wide = .014 + .070 * w
                self.line(c, pts, wide, col, a * .62, 1.4); self.line(cl, pts, wide, col, a * .16, 1.4)
                if got > 0:                          # a soft pulse on its way from the earlier word to the one that looks
                    u = (self.t * .46 + i * .29 + j * .13) % 1.25; head = u * (len(x) - 1); idx = np.arange(len(x)); span = 7.
                    cl.set_line_cap(cairo.LINE_CAP_BUTT)
                    for q in range(max(0, int(head - span)), min(len(x) - 1, int(head) + 2)):
                        b = float(np.exp(-((q + .5 - head + span / 3) / (span / 2.6)) ** 2))
                        if b > .03: self.line(cl, [(x[q], z[q]), (x[q + 1], z[q + 1])], wide * (1 + .9 * b), SNOW * .45 + col * .55, a * got * b, 2.)
                    cl.set_line_cap(cairo.LINE_CAP_ROUND)
            if got > 0 and ARCS[n][j]: self.plus(c, XS[j], y + G0 + .36, S * got)

    # ---- the rivers
    def water(self, out, cl):
        v, W, H = self.v, self.W, self.H; lv = v["water"]
        if lv < .003: return
        s = self.s; xs = self.rivers(); n = len(xs); few = n <= N + 1; gap = (xs[-1] - xs[0]) / (n - 1); half = .13 if few else .13 * (gap / PITCH) ** .9; half = half * (1 - .45 * float(soft(.05, .4, v["crowd"]))); half = half + (gap / 2 * 1.02 - half) * v["merge"]; xw = (np.arange(W) + .5 - W / 2) / self.sx + v["camx"]; k = np.clip(np.rint((xw - xs[0]) / gap), 0, n - 1).astype(int); d = xw - xs[k]
        level = np.array([self.on(j) for j in range(n)])[k] if few else np.where(k == n - 1, 1., .8); last = k == n - 1; 
        if not few: d = np.where(xw > xs[-1] - .10, xw - xs[-1] + .035, d); last = xw > xs[-1] - .10; k = np.where(last, n - 1, k)
        wide = np.where(last & (not few), .065, half); edge = np.clip((wide - np.abs(d)) * self.sx / self.u / 1.3 + .5, 0, 1); cols = np.flatnonzero(edge > 0)
        if len(cols) == 0: return
        yw = v["cam"] - (np.arange(H) + .5 - H / 2) / s; ends = np.clip((yw - v["foot"]) / .5, 0, 1) * np.clip((v["top"] - yw) / .5, 0, 1); rows = np.flatnonzero(ends > 0)
        if len(rows) == 0: return
        kc, u = k[cols], np.clip(d[cols] / wide[cols], -1, 1); big = 1 + 4.5 * v["merge"]; fy = (yw[rows][:, None] / big - self.t * (.62 - .3 * v["merge"])) * 92 + SHIFT[kc][None, :] * (1 - v["merge"]); cx = (np.where(v["merge"] > .5, (xw[cols] + 9) * 15, (u + 1) * 26 + kc * 7)).astype(int) % 64
        i0 = np.floor(fy).astype(int); fr = (fy - i0).astype(np.float32); tex = TEX[i0 % 1024, cx[None, :]] * (1 - fr) + TEX[(i0 + 1) % 1024, cx[None, :]] * fr
        rim = (1 - np.abs(u) ** 2.6) * (1 - v["merge"]) + v["merge"]; shine = (.42 + .58 * rim)[None, :]; up = np.where(last[cols], max(v["bright"], 0. if few else 1.), 0)[None, :] + v["pulse"] * 1.6 * np.exp(-((yw[rows][:, None] - v["pulsey"]) / (.8 + .10 * 8 / v["zoom"])) ** 2)
        tone = np.clip(tex * shine * (1.10 + .28 * up) + .10 * up, 0, 1.25)[..., None]; col = DEEP * .9 + (WATER * 1.08 - DEEP * .9) * np.clip(tone * 1.55, 0, 1) + (FOAM - WATER) * np.clip(tone - .60, 0, 1) * (1.5 + .1 * up[..., None])
        a = (edge[cols][None, :] * ends[rows][:, None] * lv * (1 - .15 * float(soft(.05, .5, v["crowd"]))) * (.12 + .88 * level[cols])[None, :])[..., None]; r = slice(rows[0], rows[-1] + 1); out[np.ix_(rows, cols)] = out[np.ix_(rows, cols)] * (1 - a) + np.clip(col, 0, 1) * a
        halo = np.exp(-np.maximum(np.abs(d) - half, 0) / (.085 if few else .02)) * (np.abs(d) > half) * np.maximum(level, 0) * lv * (1 + 1.3 * v["bright"] * last) * .26 * (1 - v["merge"]); out[r] += (halo[None, :] * ends[r, None])[..., None] * WATER * (1 - out[r])
        if v["gold"] > .01:                               # the last river's bank
            y0, y1 = max(v["foot"] + .3, v["cam"] - 5 / v["zoom"]), min(v["top"] - .3, v["cam"] + 5 / v["zoom"])
            bank = (half if few else .03) + .012
            if y1 > y0: self.line(cl, [(xs[-1] + bank, y0), (xs[-1] + bank, y1)], .022, SUN, .85 * v["gold"] * lv, 2.4)


# ------------------------------------------------------------------ the Manim object
try:
    from manim import ImageMobject, ValueTracker, config, RESAMPLING_ALGORITHMS
except ImportError: ImageMobject = object

if ImageMobject is not object:
    class Machine(ImageMobject):
        def __init__(self, start=0., **state):
            self.v = {k: ValueTracker(float(x)) for k, x in (defaults() | state).items()}; self.start, self.now, self.last = start, 0., None; self.paint = Paint(config.pixel_width, config.pixel_height)
            super().__init__(np.zeros((config.pixel_height, config.pixel_width, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = config.frame_height; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))

        def __getitem__(self, k): return self.v[k].get_value()
        def to(self, k, x): return self.v[k].animate.set_value(x)
        def all(self, letter, x, but=()): return [self.to(f"{letter}{k}", x) for k in range(N) if k not in but]
        def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.fresh(); return self
        def at(self, x, y): z = self["zoom"]; return np.array([(x - self["camx"]) * z * self["stretch"], (y - self["cam"]) * z, 0.])

        def pin(self, m, x, y):
            """Let a Manim object travel with the building. It keeps its size, and its offset from (x, y) at this moment counts from the frame's centre."""
            off = m.get_center().copy(); m.add_updater(lambda q: q.move_to(self.at(x, y) + off)); return m.update()

        def fresh(self, dt=0.):
            self.now += dt; a = self.paint({k: t.get_value() for k, t in self.v.items()}, self.start + self.now); out = np.empty((*a.shape[:2], 4), np.uint8); out[..., 3] = 255
            def strip(i): out[i:i + 40, :, :3] = a[i:i + 40] * 255 + .5
            list(TEAM.map(strip, range(0, len(a), 40))); self.pixel_array = out; return self


# ------------------------------------------------------------------ frames where one scene hands over to the next
SEAMS = {
    "columns": dict(cam=-5.1, water=1., gold=0., shell=0., foot=-5.6, top=-5.6),              # 2 -> 3, the lit columns stand where the rivers will start
    "rivers": dict(cam=-1.2, shell=0., foot=-9., top=99.),                                    # 3 -> 4
    "block": dict(cam=4.9, foot=-9., top=99., upto=1., att1=1., mlp1=1., bead1=.35, a12=1.),  # 4 -> 5
    "above": dict(cam=ROOF + 4.4, foot=-9., top=99., bright=1., att1=1., att2=1., mlp1=1., mlp2=1., attx=1., mlpx=1., others=1., a12=1., b12=1.),       # 5 -> 6
}
def seam(name, start=0., **k): return Machine(start=start, **(SEAMS[name] | k))
