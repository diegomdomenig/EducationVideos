"""Pieces shared by the scenes of 2.10, on top of 2.1's machine and 2.3's grid.

    Tower   2.1's machine with room for fifteen words, and notes in its galleries: teal key, violet value. head: how high the climbing river has come
    Page    a sheet of 1,000 cells, one per word, with a light that reads and a margin for notes
    Stairs  2.3's staircase, from 1 to 1,000 steps, with a second copy that fits on top
    Wall    every stored number as a lit cell, from one note to a whole model
Every moving picture is one painted image whose numbers are ValueTrackers: m["head"], m.to("head", 9), m.set(head=9).
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
from scipy.ndimage import gaussian_filter


def borrow(folder, file, name, *swaps):
    """Another video's scene code, unchanged on disk, with a few numbers of our own."""
    f = HERE.parents[1] / folder / "scenes" / file; s = f.read_text(); m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m
    for a, b in swaps:
        if a not in s: raise SystemExit(f"{f.name} has changed: {a!r} not found")
        s = s.replace(a, b)
    exec(compile(s, str(f), "exec"), m.__dict__); return m


# fifteen rivers instead of thirteen, and a river can be switched off altogether (level -1)
W = borrow("02-01-the-whole-machine", "machine.py", "machine15", ("N, PITCH, BLOCKS, STEP, HIGH, BASE = 13, .95,", "N, PITCH, BLOCKS, STEP, HIGH, BASE = 15, .86,"), ("LEFT_, RIGHT_ = -6.22, 6.66", "LEFT_, RIGHT_ = -6.34, 6.88"), ("(.12 + .88 * level[cols])", "np.where(level[cols] >= 0, .12 + .88 * level[cols], .12 * (1 + level[cols]))"))
P3 = borrow("02-03-no-peeking", "kit.py", "peek", ("MASK, CURVES = (json.loads((DATA / f).read_text()) for f in (\"mask.json\", \"curves.json\"))", "MASK, CURVES = dict(cheat=dict(grid=[[0.] * 13] * 13)), {}"))
from peek import rowlabels, strip, tile, posts, key, query, block, beam, cues, everything_out, redraw, tag, ease, rgb, mixc, A, ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, WARM, SENT


def stream(*a, **k): r = P3.stream(*a, **k); r.vis = ValueTracker(1.); inner = r.level; r.level = lambda: inner() * r.vis.get_value(); return r
def Grid(**k): g = P3.Grid(**k); g.vis = g.v["level"]; return g


XS, floor, G0, G1, HIGH, LEFT_, RIGHT_ = W.XS, W.floor, W.G0, W.G1, W.HIGH, W.LEFT_, W.RIGHT_
SLATE, EDGE, TEALTEXT = "#5A6273", "#4A5268", "#3CC9BD"
C = {k: rgb(v) for k, v in dict(orange=ORANGE, teal=TEAL, violet=VIOLET, red=WRONG, gold=GOLD, ink=INK, bed="#1A1E29", rim="#343B4E", pale="#C9CEDA", dark="#161822", may="#7F88A0", warm=WARM, tealhi="#4FE0D2").items()}


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 50, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)


def counter(value, x, y, size=60, color=INK, form="{:,.0f}"): return redraw(lambda: label(form.format(np.floor(value() + 1e-6)), x, y, size, color))
def plate(s, x, y, size=30, color=INK, edge="#59617A"):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .14, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color="#0E1017", fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)


# ------------------------------------------------------------------ the machine with notes
class Tower(W.Machine):
    """Beyond the machine's own numbers:
    notes   light of all notes      count   how many words have one         kind    0 blank slips, 1 teal and violet      bad  red from the second block up
    solid   0 soft, 1 bright        shake   the slips flicker               bed     dry river beds
    head    how high river `who` has climbed: orange looks, violet comes back, and it leaves notes behind (0: nobody climbs)
    plates  each block's grid at its right      open    the grid's last column is lit      new     the new row and column are there"""
    def __init__(self, start=0., who=13, **state):
        self.who = who; r = np.random.default_rng(31); self.pull = r.dirichlet(np.ones(13) * .35, 13); self.tw = r.uniform(0, 7, (13, 16)); self.vis = ValueTracker(1.)
        super().__init__(start, **(dict(gold=0., goldarcs=0., notes=0., count=13., kind=1., bad=0., solid=0., shake=0., bed=0., head=0., plates=0., open=0., new=1., low=1., ring=0.) | state))

    def only(self, *ks, off=-1.): return self.set(**{f"r{k}": 1. if k in ks else off for k in range(15)})

    def fresh(self, dt=0.):
        self.now += dt; v = {k: t.get_value() for k, t in self.v.items()}; a = self.paint(v, self.start + self.now)
        if v["notes"] > .003 or v["bed"] > .003 or v["head"] > 0 or v["plates"] > .003: a = self.over(a, v)
        z = self.vis.get_value(); a = a if z > .999 else W.NIGHT + (a - W.NIGHT) * z; out = np.full((*a.shape[:2], 4), 255, np.uint8); out[..., :3] = np.clip(a, 0, 1) * 255 + .5; self.pixel_array = out; return self

    def over(self, a, v):
        P = self.paint; back, c = P.surface(); lamp, l = P.surface(); y1, y0 = v["cam"] + 4 / v["zoom"], v["cam"] - 4 / v["zoom"]; t = self.start + self.now; f = v["fold"]; u = P.u
        if v["bed"] > .003:
            lo, hi = max(v["foot"], y0 - .2), min(47., y1 + .2)
            for k in range(int(round(v["count"]))):
                if v[f"r{k}"] > -.5: continue
                P.box(c, XS[k] - .13, lo, XS[k] + .13, hi); c.set_source_rgba(*C["bed"], .75 * v["bed"]); c.fill()
                for d in (-.13, .13): P.line(c, [(XS[k] + d, lo), (XS[k] + d, hi)], .012, C["rim"], v["bed"], 1.2)
        for n in range(1, 13):
            y = W.BASE + W.STEP * (n - 1) * (1 - f) + (.17 - .0045 * n) * (n - 1) * f
            if y > y1 + .2 or y + HIGH < y0 - .2 or (f > .5 and n > 1): continue
            ph = (v["head"] - (y + G0 + .36)) / W.STEP if v["head"] > 0 else -1; j = self.who; q = float(np.clip(ph / .42, 0, 1)); back_ = float(np.clip((ph - .36) / .5, 0, 1)); mid = y + G0 + .74; xq = XS[j] - .3 - (q * (j + .2)) * W.PITCH
            total = int(np.ceil(v["count"])); ks = [(k, min(1., v["count"] - k)) for k in range(total)]
            if v["head"] > 0 and ph > .80 and j >= total: ks.append((j, float(np.clip((ph - .80) / .15, 0, 1))))
            for k, lv in ks:
                x = XS[k] + .43; lv = lv * v["notes"]
                if v["shake"] > 0: lv *= 1 - v["shake"] * (.35 + .35 * np.sin(t * 13 + self.tw[n][k] * 3)); x += v["shake"] * .02 * np.sin(t * 31 + k)
                if lv < .01: continue
                bad = v["bad"] * (n > 1); flare = float(np.exp(-((xq - x) / .55) ** 2)) * (0 < q < 1) if ph > 0 else 0.; held = float(q > (XS[j] - x) / (j * W.PITCH)) * (1 - back_) * .5 if 0 < ph < 1 else 0.
                hot = min(1., .30 + .45 * v["solid"] + .12 * np.sin(t * 1.3 + self.tw[n][k]) + flare + held); mix = lambda col: (C["pale"] if col is None else col) * (1 - bad) + C["red"] * bad
                te, vi = mix(C["teal"] * (1 - .6 * (flare + held)) + C["tealhi"] * .6 * (flare + held)), mix(C["violet"]); far = float(ease(1.5, 4, v["stretch"])); w1 = .085 + .035 * far; h1 = .22 + .32 * far; w2 = .10 + .02 * far; h2 = .105 + .23 * far; sx = .15
                if v["low"] > 0: base = .55 + .45 * hot
                if v["kind"] < .5:           # a slip of paper with lines on it
                    P.box(c, x - .20, mid - .25, x + .20, mid + .25, .04); c.set_source_rgba(*np.clip(mix(None) * (.55 + .4 * hot), 0, 1), lv); c.fill(); P.box(l, x - .20, mid - .25, x + .20, mid + .25, .04); l.set_source_rgba(*mix(None), lv * hot * .35); l.fill()
                    for q_ in range(4): P.line(c, [(x - .13, mid + .15 - .10 * q_), (x + (.13 if q_ < 3 else .02), mid + .15 - .10 * q_)], .02, C["dark"], lv * .8, 1.)
                    continue
                P.box(c, x - sx - w1, mid - h1, x - sx + w1, mid + h1, .05); c.set_source_rgba(*np.clip(te * base, 0, 1), lv); c.fill(); P.box(c, x + sx - w2, mid - h2, x + sx + w2, mid + h2, .04); c.set_source_rgba(*np.clip(vi * base, 0, 1), lv); c.fill()
                P.box(l, x - sx - w1, mid - h1, x - sx + w1, mid + h1, .05); l.set_source_rgba(*te, lv * hot * .75); l.fill(); P.box(l, x + sx - w2, mid - h2, x + sx + w2, mid + h2, .04); l.set_source_rgba(*vi, lv * hot * .75); l.fill()
            if 0 < ph < 1.25:
                fade = float(np.clip(ph / .05, 0, 1) * (1 - np.clip((ph - .48) / .25, 0, 1))); base_ = y + G0 + .30
                if fade > .01:
                    for dq, al in ((0, 1.), (.03, .45), (.06, .2)):
                        xe = XS[j] - .12 - max(0, q - dq) * (j - .1) * W.PITCH; s_ = np.linspace(0, 1, 40); hh = .25 + .55 * ((XS[j] - xe) / 12) ** .6; pts = list(zip(XS[j] - .12 + (xe - XS[j] + .12) * s_, base_ + hh * np.sin(np.pi * s_ * .5 + 0) ** .8)); P.line(c, pts, .05, C["orange"], fade * al, 2.2); P.line(l, pts, .05, C["orange"], fade * al * .08, 2.2)
                if 0 < back_ < 1:
                    for k in range(13):
                        g = float(self.pull[n][k])
                        if g < .02: continue
                        z = float(np.clip(back_ * 1.35 - .35 * (k / 13), 0, 1)); z = z * z * (3 - 2 * z); xa, xb = XS[k] + .58, XS[j]
                        if z >= 1: continue
                        r = .05 + .16 * g ** .5; r = max(r, 2.2 * u / P.s)
                        for tail in range(4):
                            zz = max(0, z - tail * .03); xx = xa + (xb - xa) * zz; yy = mid + (.62 * np.sin(np.pi * zz) - .3 * zz); rr = r * (1 - .2 * tail) * P.s
                            for cc, o in ((c, .95 - .25 * tail), (l, .5 - .12 * tail)): cc.arc(P.X(xx), P.Y(yy), rr, 0, 7); cc.set_source_rgba(*C["violet"], o); cc.fill()
            if v["plates"] > .003: self.plate(c, l, y + .10, v)
        rgb_, al = P.pixels(back); a = a * (1 - al) + rgb_; rl, _ = P.pixels(lamp); g = P.glow(rl, (3., .9), (11., 1.3)); return a + (rl * .5 + g * .75) * (1 - np.clip(a, 0, 1))

    def plate(self, c, l, y, v, size=2.8, n=14):
        P = self.paint; x = RIGHT_ + .45; s = size / n; lv = v["plates"]; op = v["open"]
        for i in range(n):
            for j in range(n):
                last, dark = j == n - 1 or i == n - 1, j > i; z = lv * (v["new"] if last else 1)
                if z < .01: continue
                col = C["dark"] if dark else C["may"] * .72
                if i == n - 1: col = C["warm"] * .9
                if dark and j == n - 1: col = col * (1 - op) + C["red"] * op
                P.box(c, x + j * s + s * .06, y + size - (i + 1) * s + s * .06, x + (j + 1) * s - s * .06, y + size - i * s - s * .06, s * .18); c.set_source_rgba(*col, z); c.fill()
                if dark and op < .5: P.line(c, [(x + j * s + s * .3, y + size - (i + 1) * s + s * .3), (x + (j + 1) * s - s * .3, y + size - i * s - s * .3)], .012, C["red"], z * (.6 if j == n - 1 else .28), 1.)
        if v["ring"] > .01:
            xa, xb, ya, yb = x + (n - 1) * s - .03, x + size + .03, y - .03, y + size + .03; pts = [(xa, ya), (xb, ya), (xb, yb), (xa, yb), (xa, ya)]; P.line(c, pts, .045, C["gold"], v["ring"] * lv, 2.); P.line(l, pts, .045, C["gold"], v["ring"] * lv * .3, 2.)


FOLD = dict(fold=1., cam=5.62, zoom=.93, camx=.0, foot=1.75, top=8.75, attx=1., mlpx=1., att1=1., mlp1=1.)          # the whole machine in one frame, with room for the strip below and bars above
def feet(m, ws, y=-3.42, size=21, gold=()):
    """Word tiles that stay under their rivers."""
    g = VGroup()
    for k, s in enumerate(ws): t = tile(s, 0, y, GOLD if k in gold else INK, size, .54, .80); t[1].scale(min(1, .68 / t[1].width), about_point=[0, y - size * .0034, 0]); t[0].set_z_index(5); t[1].set_z_index(6); t.k = k; t.add_updater(lambda q: q.move_to([m.at(XS[q.k], 0)[0], y, 0])); g.add(t.update())
    return g


def bars(x, y, ps=(.118, .085, .044, .039, .033), scale=6., w=.15, gap=.055, color=INK):
    """A small set of next-word bars over one river."""
    return posts(ps, [x + (w + gap) * (k - (len(ps) - 1) / 2) for k in range(len(ps))], y, scale, w, color)


# ------------------------------------------------------------------ pictures painted in a box of their own
class Painted(ImageMobject):
    live = False
    def __init__(self, x, y, w, h, **v):
        self.box = (x, y, w, h); self.v = {k: ValueTracker(float(z)) for k, z in v.items()}; self.vis = ValueTracker(1.); self.px = config.pixel_height / 8; self.w_, self.h_ = int(w * self.px), int(h * self.px); self.now, self.last = 0., None
        super().__init__(np.zeros((self.h_, self.w_, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.X, self.Y = (np.arange(self.w_) + .5) / self.px, (np.arange(self.h_) + .5) / self.px; self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))      # X from the left edge, Y down from the top
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, z): return self.v[k].animate.set_value(z)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.now += dt; z = self.vis.get_value(); now = (z, *[t.get_value() for t in self.v.values()])
        if now == self.last and not self.live: return self
        self.last = now; col, a, light = self.draw(); a, light = a * z, light * z; k = 4; H, W_ = self.h_ // k * k, self.w_ // k * k
        small = light[:H, :W_].reshape(H // k, k, W_ // k, k, 3).mean((1, 3)); halo = gaussian_filter(small, (.09 * self.px / k, .09 * self.px / k, 0)); full = np.zeros_like(light); full[:H, :W_] = np.repeat(np.repeat(halo, k, 0), k, 1); full = np.clip(full * .9, 0, 1); ga = full.max(-1); tot = 1 - (1 - a) * (1 - ga)
        out = (a[..., None] * np.clip(col + full * .35, 0, 1) + (1 - a)[..., None] * full) / np.maximum(tot, 1e-5)[..., None]; self.pixel_array = (np.clip(np.dstack([out, tot]), 0, 1) * 255 + .5).astype(np.uint8); return self


class Page(Painted):
    """fill    words written        head    how far the light has read (in cells), with a trail        read   strength of that light        wash   light on all written cells
    notes   words with notes in the margin      keys    words whose keys have been looked at (teal)     sun   gold on the newest cell      level   all of it
    rule    a function that sets these from something else, called before every frame"""
    live = True
    def __init__(self, x, y, w=6.2, h=5.2, cols=40, rows=25, margin=0., rule=None, **v):
        self.cols, self.rows, self.margin, self.rule = cols, rows, margin, rule; self.pad = .2
        super().__init__(x, y, w, h, **(dict(fill=0., head=0., trail=5., read=0., wash=0., notes=0., keys=0., sun=1., level=1., mark=0.) | v))
    def cell(self, i):
        """Where cell i is on screen."""
        x, y, w, h = self.box; cw, ch = (w - 2 * self.pad - self.margin) / self.cols, (h - 2 * self.pad) / self.rows; return A(self.get_center()[0] - w / 2 + self.pad + (i % self.cols + .5) * cw, self.get_center()[1] + h / 2 - self.pad - (i // self.cols + .5) * ch)
    def fresh(self, dt=0.):
        if getattr(self, "rule", None) and "fill" in self.v:
            for k, z in self.rule(self.now + dt).items(): self.v[k].set_value(z)
        return super().fresh(dt)
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; x, y, w, h = self.box; p = self.pad; cw, ch = (w - 2 * p - self.margin) / self.cols, (h - 2 * p) / self.rows; n = self.cols * self.rows; i = np.arange(n); u = 1 / self.px
        done = i < np.floor(v["fill"] + 1e-6); d = v["head"] - i; beam_ = np.where((d > 0) & (i <= np.floor(v["fill"] + 1e-6)), np.exp(-np.maximum(d - 1, 0) / max(v["trail"], .1)), 0) * v["read"]; newest = np.exp(-np.maximum(v["fill"] - 1 - i, 0) / 1.2) * done * v["sun"]; lit = np.clip(beam_ + v["wash"] * done, 0, 1); seen = np.clip(v["keys"] - i, 0, 1) * done; front = np.exp(-((v["keys"] - i) / 2.5) ** 2) * (v["keys"] > .01) * done
        base = np.where(done[:, None], rgb("#6A7388"), rgb("#242937")); col = base + (C["ink"] - base) * lit[:, None]; col = col + (C["teal"] * 1.15 - col) * seen[:, None]; col = col + (C["orange"] - col) * front[:, None]; col = col + (C["gold"] - col) * (newest * (1 - seen))[:, None]
        glow = C["ink"] * (lit * .9)[:, None] + C["gold"] * (newest * .9 * (1 - seen))[:, None] + C["teal"] * (seen * .45)[:, None] + C["orange"] * front[:, None]
        paper = rgb("#171B26"); H, W_ = self.h_, self.w_; out = np.empty((H, W_, 3)); out[:] = paper; light = np.zeros((H, W_, 3)); a = np.ones((H, W_)); r = .10
        ex = np.maximum(np.maximum(r - self.X, self.X - (w - r)), 0); ey = np.maximum(np.maximum(r - self.Y, self.Y - (h - r)), 0); dist = np.hypot(ex[None, :], ey[:, None]); a = np.clip((r - dist) * self.px + .5, 0, 1); rim = np.clip(1.4 - np.abs(r - dist - .012) * self.px, 0, 1) * ((ex[None, :] > 0) | (ey[:, None] > 0)); edge = np.zeros((H, W_)); b = max(1, int(round(.014 * self.px))); edge[:b] = edge[-b:] = 1; edge[:, :b] = edge[:, -b:] = 1; out += (rgb(EDGE) - paper) * edge[..., None]
        fx, fy = (self.X - p) / cw, (self.Y - p) / ch; cx, cy = np.floor(fx).astype(int), np.floor(fy).astype(int); okx, oky = (cx >= 0) & (cx < self.cols), (cy >= 0) & (cy < self.rows); cx, cy = np.clip(cx, 0, self.cols - 1), np.clip(cy, 0, self.rows - 1); inx = np.clip((.42 * cw - np.abs(fx - cx - .5) * cw) / u + .5, 0, 1) * okx; iny = np.clip((.34 * ch - np.abs(fy - cy - .5) * ch) / u + .5, 0, 1) * oky; cov = iny[:, None] * inx[None, :]; idx = cy[:, None] * self.cols + cx[None, :]
        out += (col[idx] - out) * cov[..., None]; light += glow[idx] * cov[..., None]
        if self.margin > 0:
            x0 = w - p - self.margin + .18; mw = self.margin - .18; gx = (self.X - x0) / mw * self.cols; mx = np.floor(gx).astype(int); okm = (mx >= 0) & (mx < self.cols); mx = np.clip(mx, 0, self.cols - 1); has = ((cy[:, None] * self.cols + mx[None, :]) < np.floor(v["notes"] + 1e-6)) & okm[None, :] & oky[:, None]; q = fy - cy; te = has * (np.abs(q - .32) < .15)[:, None]; vi = has * (np.abs(q - .68) < .15)[:, None]
            tw = .82 + .18 * np.sin(self.now * 1.7 + cy * 1.3)[:, None]
            for m, c_ in ((te, C["teal"]), (vi, C["violet"])): out += (c_ - out) * (m * tw)[..., None]; light += c_ * (m * .55 * tw)[..., None]
            ln = np.abs(self.X - (x0 - .09)) < .008; out[:, ln] = rgb(EDGE)
        return out, a * v["level"], light * v["level"]


def rereads(c):
    """After c climbs: words written by the machine that reads everything again, and how far its present trip has got."""
    k = int((np.sqrt(8 * c + 1) - 1) / 2 + 1e-9); return k, c - k * (k + 1) / 2


MOTE = np.random.default_rng(17).random((256, 3)); MOTE[:, 0] += .4


class Stairs(Painted):
    """n   columns, column k is k high       lit   how many columns are lit (a share)      flash   all of it at once      wave   a light that crosses, column by column
    copy  a second one, upside down, comes in and fits        tops   gold on the top of every column      grey   dims the rest      dust  teal grains instead of blocks"""
    def __init__(self, x, y, w=7.2, h=6., **v): super().__init__(x, y, w + 1.2, h + .6, **(dict(n=1., lit=0., flash=0., wave=-1., copy=0., tops=0., grey=0., dust=0., level=1.) | v)); self.live = True
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; _, _, w, h = self.box; w, h = w - 1.2, h - .6; n = max(1, v["n"]); X, Y = self.X - .6, h - (self.Y - .3); f = X / w * n; j = np.floor(f).astype(int); ok = (X >= 0) & (X < w); i = Y / h * (n + 1); r = np.floor(i); up = Y >= 0; tall = np.minimum(j + 1, n)
        inside = ok[None, :] * up[:, None] * np.clip((tall[None, :] - i[:, None]) * h / (n + 1) * self.px + .5, 0, 1); cpx = w / n * self.px; gap = float(ease(5, 16, cpx)); g = 1 - gap * np.maximum(((np.abs(f - j - .5) > .5 - .05 - 1 / cpx) & ok)[None, :], ((np.abs(i - r - .5) > .5 - .05 - 1 / cpx))[:, None])
        on = np.clip(v["lit"] * n - j + 0., 0, 1); wv = np.exp(-((f / n - v["wave"]) / .018) ** 2) * (v["wave"] >= 0); b = np.clip(on + v["flash"] + wv, 0, 1); lo, hi = rgb("#4C546C"), rgb("#CDD4E4")
        if v["dust"] > 0: gr = np.random.default_rng(4).random((self.h_, self.w_)) ** 1.5; col = C["teal"] * (.45 + .85 * gr)[..., None]
        else: col = np.broadcast_to((lo + (hi - lo) * b[:, None])[None], (self.h_, self.w_, 3)).copy()
        if v["dust"] <= 0:            # every climb is a small light on its way up
            q = 74; gx, gy = (X / w * q), (Y / h * q); jx = np.clip(np.floor(gx).astype(int), 0, 255); rows = np.floor(gy[:, None] - self.now * MOTE[jx % 256, 0][None, :] * 5).astype(int); spark = MOTE[(rows * 37 + jx[None, :] * 91) % 256, 1] ** 5; dot = (np.abs(gx - np.floor(gx) - .5) < .30)[None, :]; col = col * (.80 + .20 * MOTE[jx % 256, 2])[None, :, None] + (rgb("#FFFFFF") - col) * (spark * dot * .55 * ease(20, 80, n))[..., None]
        col = col * (1 - .55 * v["grey"]); light = np.zeros_like(col); t = np.clip(1 - np.abs((tall[None, :] - .5 - i[:, None])) * h / (n + 1) * self.px / max(2.6, .5 * h / (n + 1) * self.px), 0, 1) ** .4 * inside if v["tops"] > 0 else 0
        light += (C["ink"] * .55)[None, None] * (inside * (np.clip(v["flash"] + wv, 0, 1))[None, :])[..., None]
        if v["tops"] > 0: col += (C["gold"] - col) * (t * v["tops"])[..., None]; light += C["gold"] * (t * v["tops"])[..., None]
        a = inside * g
        if v["copy"] > .001:
            z = v["copy"]; dx = (1 - z) * 1.1; dy = (1 - z) * .5; f2 = (X - dx) / w * n; j2 = np.floor(f2).astype(int); i2 = (Y - dy) / h * (n + 1); k2 = ((X - dx) >= 0) & ((X - dx) < w); body = k2[None, :] * np.clip((i2[:, None] - (j2 + 1)[None, :]) * h / (n + 1) * self.px + .5, 0, 1) * ((Y - dy) <= h)[:, None]; a2 = body * min(1, z * 3); new = a2 * (1 - a); col += (rgb("#A9977A") - col) * np.clip(new / np.maximum(new + a, 1e-6), 0, 1)[..., None]; a = np.clip(a + new, 0, 1)
        return col, a * v["level"], light * v["level"]


class Wall(Painted):
    """The numbers in the notes as cells: 8 × 8 teal and 8 × 8 violet for each head, heads side by side, blocks on top of each other.
    span   how many cells fit across the frame       heads, blocks   how many are shown (fractions grow in)"""
    def __init__(self, x=0., y=0., w=14.2, h=8., size=8, **v): self.size = size; super().__init__(x, y, w, h, **(dict(span=24., heads=1., blocks=1., cx=0., cy=0., level=1.) | v))
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; z = self.size; PX, PY = 2 * z + 3.2, z + 2.6; s = v["span"] / self.box[2]; heads, blocks_ = v["heads"], v["blocks"]; tw, th = heads * PX - 2.4, blocks_ * PY - 2.6
        X = (self.X - self.box[2] / 2) * s + tw / 2 + v["cx"]; Y = (self.box[3] / 2 - self.Y) * s + th / 2 + v["cy"]; h_, b_ = np.floor(X / PX).astype(int), np.floor(Y / PY).astype(int); lx, ly = X - h_ * PX, Y - b_ * PY; vio = lx >= z + .8; cx = np.where(vio, lx - z - .8, lx); okx = (cx >= 0) & (cx < z) & (X >= 0) & (X < heads * PX); oky = (ly >= 0) & (ly < z) & (Y >= 0) & (Y < blocks_ * PY); ix, iy = np.clip(np.floor(cx), 0, z - 1).astype(int), np.clip(np.floor(ly), 0, z - 1).astype(int); cp = self.px / s
        if cp < 1.6:        # cells smaller than the pixels: the share of each pixel that they cover, so no false stripes appear
            cum = lambda q, P_, on: np.floor(q / P_) * on + np.minimum(q - np.floor(q / P_) * P_, on); part = lambda q, P_, on, end: np.clip((cum(np.clip(q + .5 / cp, 0, end), P_, on) - cum(np.clip(q - .5 / cp, 0, end), P_, on)) * cp, 0, 1)
            te, vi = part(X, PX, z, heads * PX), part(X - z - .8, PX, z, heads * PX - z - .8); row = part(Y, PY, z, blocks_ * PY); a = (te + vi)[None, :] * row[:, None]; col = np.broadcast_to(((C["teal"] * te[:, None] + C["violet"] * vi[:, None]) / np.maximum(te + vi, 1e-6)[:, None])[None], (*a.shape, 3)) * .8; a = np.clip(a, 0, 1) * v["level"]; return col, a, col * (a * .3)[..., None]
        seed = (h_[None, :] * 7919 + b_[:, None] * 104729 + ix[None, :] * 31 + iy[:, None] * 1009 + vio[None, :] * 523) % 65536; val = .32 + .85 * RAND[seed]; g = float(ease(3, 9, cp)); cov = okx[None, :] * oky[:, None] * (1 - g * np.maximum((np.abs(cx - ix - .5) > .42)[None, :], (np.abs(ly - iy - .5) > .42)[:, None])); fine = float(ease(1.2, 3, cp)); val = val * fine + .75 * (1 - fine)
        col = np.where(vio[None, :, None], C["violet"], C["teal"] * 1.12) * val[..., None]; a = cov * v["level"]; return np.clip(col, 0, 1), a, col * (a * .55)[..., None]


RAND = np.random.default_rng(9).random(65536) ** 1.4


class Dust(Painted):
    """A glass that fills with teal grains, poured from above.   full: 0 to 1     pour: strength of the stream"""
    live = True
    def __init__(self, x, y, w=2., h=5.4, tall=4.4, **v): self.tall = tall; r = np.random.default_rng(2); self.g = r.random((900, 3)); super().__init__(x, y, w, h, **(dict(full=0., pour=0., level=1.) | v)); 
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; _, _, w, h = self.box; H, W_ = self.h_, self.w_; r = np.random.default_rng(6).random((H, W_)) ** 1.4; Y = h - self.Y; X = self.X - w / 2; top = v["full"] * self.tall + .10 * v["pour"] * np.exp(-(X / .35) ** 2) * (v["full"] < .995); half = w / 2 - .12
        ins = (np.abs(X) < half)[None, :] * (Y[:, None] < top[None, :]) * 1.; col = C["teal"] * (.42 + .95 * r)[..., None]; a = ins; light = col * (ins * .35)[..., None]
        if v["pour"] > .01:
            sz = max(1, int(.022 * self.px))
            for gx, gp, gs in self.g[: int(900 * v["pour"])]:
                yy = h - ((gp + self.now * (1.1 + .3 * gs)) % 1) ** 1.6 * h; xx = (gx - .5) * .34 * (1 + .4 * (1 - yy / h))
                if yy < v["full"] * self.tall: continue
                i, j = int((h - yy) * self.px), int((xx + w / 2) * self.px)
                if 0 <= i < H - sz and 0 <= j < W_ - sz: col[i:i + sz, j:j + sz] = C["tealhi"]; a[i:i + sz, j:j + sz] = 1; light[i:i + sz, j:j + sz] = C["teal"]
        wall = (np.abs(np.abs(X) - half - .03) < .02)[None, :] * (Y < self.tall + .25)[:, None] + (np.abs(X) < half + .05)[None, :] * (Y < .035)[:, None]; wall = np.clip(wall, 0, 1); col = col + (rgb("#A9B0C4") - col) * wall[..., None]; a = np.maximum(a, wall * .9); return col, a * v["level"], light * v["level"]


def novel(x, y, h=3.2):
    """The Moonstone, bound as in 1.1."""
    s = h / 4.9; w = 3.5 * s
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.1 * s, stroke_width=0, fill_color="#CFC7B4", fill_opacity=1).move_to([x + .14 * s, y - .12 * s, 0]), RoundedRectangle(width=w, height=h, corner_radius=.1 * s, stroke_color="#58506E", stroke_width=2, fill_color=["#1E1A2C", "#38304F"], fill_opacity=1).set_sheen_direction(UR).move_to([x, y, 0]), Line([x - w / 2 + .28 * s, y - h / 2, 0], [x - w / 2 + .28 * s, y + h / 2, 0], color="#15121F", stroke_width=3),
                  RoundedRectangle(width=w - .75 * s, height=h - .5 * s, corner_radius=.08 * s, stroke_color="#A98C4A", stroke_width=1.6).move_to([x + .14 * s, y, 0]), words("The", 26 * s, "#E8CE86", "SEMIBOLD").move_to([x + .14 * s, y + 1.62 * s, 0]), words("Moonstone", 33 * s, "#E8CE86", "SEMIBOLD").move_to([x + .14 * s, y + 1.15 * s, 0]), words("Wilkie Collins", 21 * s, "#C5AE73").move_to([x + .14 * s, y - 1.55 * s, 0]),
                  Polygon(*[A(x + (.14 + a) * s, y + (b - .15) * s) for a, b in ((-.5, .3), (-.25, .52), (.25, .52), (.5, .3), (0, -.6))], stroke_color="#FFF8DE", stroke_width=1, fill_color="#F0D27A", fill_opacity=.95))


class Sc(TimedScene):
    """self.on("a1", "word") waits for a word; self.left(...) is the time until it, for animations that should end there."""
    sid, T = "", {}
    def setup(self): self.w = cues(self.sid, self.T)
    def play(self, *anims, **k):
        """Painted pictures repaint themselves in every frame, which undoes Manim's fades. Here they fade through a number of their own, vis."""
        use, gone = [], []
        for x in anims:
            m = getattr(x, "mobject", None)
            if type(x) in (FadeIn, FadeOut) and isinstance(m, ValueTracker): self.remove(m); continue
            if type(x) in (FadeIn, FadeOut) and hasattr(m, "vis"):
                if type(x) is FadeIn: m.vis.set_value(0.); m.update(); self.add(m); use.append(m.vis.animate.set_value(1.))
                else: use.append(m.vis.animate.set_value(0.)); gone.append(m)
            else: use.append(x)
        if use: super().play(*use, **k)
        self.remove(*gone, *[m.vis for m in gone])
    def at(self, k, word=None, nth=1, d=0.): return self.w(k, word, nth, d)
    def on(self, k, word=None, nth=1, d=-.12): self.until(self.w(k, word, nth, d))
    def left(self, k, word=None, nth=1, d=0., least=.3): return max(least, self.w(k, word, nth, d) - self.renderer.time)
    def clear(self, *keep, t=.4): everything_out(self, *keep, t=t)
    def close(self, end, t=.4): self.until(end - t); self.clear(t=t - .05); print("animations:", self.renderer.num_plays)
