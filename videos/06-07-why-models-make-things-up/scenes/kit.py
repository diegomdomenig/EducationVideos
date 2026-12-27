"""Pieces shared by the scenes of 6.7. Bars, coins and labels come from 6.2 (L), the model's tower and the people from 6.1 (K1).

    Urn        the hero: a glass urn with a hundred marbles. fog, shake, sort, light; the marbles are sprites on one picture
    marble     one marble of the 34 colours. 0 to 5 are the common ones, plain; 6 to 33 the rare ones, each with a swirl of its own
    Year       365 days as a wide ring, with beads and red marks
    tile       a date or "I don't know" on a tile, solid or dashed
    cards      a hundred cards in three states: right, wrong, declined
"""
import importlib.util, json, pathlib, sys
ROOT_ = pathlib.Path(__file__).resolve().parents[3]
FROM = dict(L="06-02-the-leash", K1="06-01-which-answer-is-better", tree="05-04-sample-check-keep")          # the names are spelled out so that cloud.py sends those folders too


def borrow(name, folder, file="kit"):
    """Another video's kit under a name of its own. Its data stay at home, and we don't need them: a missing file reads as {}."""
    was = pathlib.Path.read_text; pathlib.Path.read_text = lambda self, *a, **k: was(self, *a, **k) if self.exists() else "{}"
    try: spec = importlib.util.spec_from_file_location(name, ROOT_ / "videos" / folder / "scenes" / f"{file}.py"); m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m)
    finally: pathlib.Path.read_text = was
    return m


K1 = borrow("kit_wire", FROM["K1"]); L = borrow("kit_leash", FROM["L"])
from kit_leash import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text()); L.HEARD = HEARD
ONCE = json.loads((DATA / "seen_once.json").read_text()); PACK = json.loads((DATA / "packing.json").read_text())
VoiceScene = L.VoiceScene; tower, person = K1.tower, K1.person; sm = K1.sm
SHOWN = ONCE["urn"]["shown"]; DRAWS = SHOWN["draws"]; COUNT = {int(k): n for k, n in SHOWN["counts"].items()}; LONE = [k for k, n in COUNT.items() if n == 1]
KINDS = [c for c in range(6) for _ in range(12)] + list(range(6, 34)); NEW = [i for i, k in enumerate(KINDS) if k not in COUNT]
assert len(DRAWS) == 40 and len(LONE) == 8 and len(COUNT) == 15 and len(NEW) == 19 == SHOWN["unseen_balls"]
PINK = "#FF9AA3"; clip = lambda x, a=0., b=1.: float(np.clip(x, a, b)); hexed = lambda k: "#%02x%02x%02x" % tuple(int(255 * clip(q)) for q in k)


# ---------------------------------------------------------------- marbles. No red, gold or blue among them, because those mean something here
PLAIN = ["#2FB8A6", "#A983F0", "#6FBF62", "#E58AB8", "#C7CFDD", "#B8754A"]
TWO = [("#1F7F78", "#D9FFF4"), ("#6C48B5", "#F0DBFF"), ("#3C7F3C", "#E4F7B2"), ("#A34B83", "#FFE1F1"), ("#5F6B80", "#FFFFFF"), ("#7C4A2C", "#FFD9B0"), ("#3F3F56", "#9FF0DC")]
S_ = 220          # pixels of a sprite
def _sprite(kind):
    """Body and gloss of one marble. The body may turn, the light on it doesn't."""
    out = []
    for part in (0, 1):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, S_, S_); c = cairo.Context(s); c.translate(S_ / 2, S_ / 2); c.scale(S_ / 2.08, -S_ / 2.08); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if part == 0:
            c.arc(0, 0, 1, 0, 7); c.clip()
            if kind < 6: k = rgb(PLAIN[kind]); rect(c, -1, -1, 2, 2, k)
            else:
                b, w = (rgb(q) for q in TWO[(kind - 6) % 7]); rect(c, -1, -1, 2, 2, b); how = (kind - 6) // 7; u = np.linspace(0, 1, 40)
                if how == 0: [stroke(c, [((.12 + .9 * q) * np.cos(4.4 * q + z), (.12 + .9 * q) * np.sin(4.4 * q + z)) for q in u], .30, w) for z in (0, 2.09, 4.19)]          # a whirl
                elif how == 1: [stroke(c, [(2.2 * q - 1.1, y + .20 * np.sin(5.5 * q + 1)) for q in u], .20, w) for y in (-.62, 0, .62)]          # waves
                elif how == 2: c.save(); c.scale(1, .42); disc(c, 0, 0, .86, w); c.restore(); c.save(); c.scale(.32, .40); disc(c, 0, 0, 1, b); c.restore()          # a cat's eye
                else: [disc(c, .62 * np.cos(z), .62 * np.sin(z), .21, w) for z in np.arange(6) * np.pi / 3]; disc(c, 0, 0, .21, w)          # dots
        else:
            g = cairo.RadialGradient(.22, -.32, .10, 0, 0, 1); g.add_color_stop_rgba(0, 1, 1, 1, .34); g.add_color_stop_rgba(.45, 1, 1, 1, 0); g.add_color_stop_rgba(.62, 0, 0, .04, .04); g.add_color_stop_rgba(1, 0, 0, .04, .62); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill()
            c.save(); c.translate(-.36, .44); c.rotate(.65); c.scale(1, .52); disc(c, 0, 0, .30, "#FFFFFF", .92); c.restore(); disc(c, -.62, .06, .06, "#FFFFFF", .8); ink(c, "#FFFFFF", .42); c.set_line_width(.055); c.arc(0, 0, .84, -1.25, -.40); c.stroke()
        s.flush(); out.append(s)
    return out
_made = {}
def marble(c, kind, x, y, r, a=1., turn=0., rim=0., dim=0., halo=.0):
    if a < .01 or r < .01: return
    if kind not in _made: _made[kind] = _sprite(kind)
    if halo > .01: glow(c, x, y, 2.1 * r, "#FFFBEA", .55 * halo * a)
    if rim > .01: glow(c, x, y, 1.75 * r, GOLD, .60 * rim * a)
    for part, s in enumerate(_made[kind]):
        c.save(); c.translate(x, y); part == 0 and c.rotate(turn); c.scale(2.08 * r / S_, -2.08 * r / S_); c.set_source_surface(s, -S_ / 2, -S_ / 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(a); c.restore()
    if dim > .01: disc(c, x, y, 1.02 * r, BG, .78 * dim * a)
    if rim > .01: ink(c, GOLD, rim * a); c.set_line_width(.17 * r); c.new_sub_path(); c.arc(x, y, 1.12 * r, 0, 7); c.stroke()


# ---------------------------------------------------------------- the urn
YS = np.array([-3.35, -3.1, -2.6, -1.9, -1.0, 0., .8, 1.5, 2.1, 2.6]); WS = np.array([1.35, 1.75, 2.45, 3.0, 3.3, 3.25, 2.9, 2.3, 1.65, 1.3])
from scipy.interpolate import PchipInterpolator
_yy = np.linspace(YS[0], YS[-1], 70); _ww = PchipInterpolator(YS, WS)(_yy); SLOT = np.array(PACK["at"]); RM = PACK["r"]
_rs = np.random.default_rng(11); START = _rs.permutation(100); LATER = _rs.permutation(100); PH = _rs.uniform(0, 6.28, (100, 3))          # which slot each marble lies in, before and after a shake
_top = list(np.argsort(-SLOT[:, 1])); SORTED = np.zeros(100, int); _rest = [i for i in range(100) if i not in NEW]
for i, s in zip([*NEW, *_rest], _top): SORTED[i] = s


class Urn(Painted):
    """x, y, s: place and size. fog 1: you can't make out the marbles. shake 0..n (each whole number is one shake). sort: the new colours come to the top. know: 1 dims the colours on the list. lit: light inside.
    out: a marble rises from the mouth (0 to 1), of the kind self.hand; q: it's a grey one that can't be made out."""
    def __init__(self, z=-5, extra=None, **v): self.hand, self.extra = 5, extra; super().__init__(Urn.paint, z=z, **(dict(a=1., x=0., y=0., s=1., fog=1., shake=0., sort=0., know=0., lit=.4, out=0., big=1., q=0., cx=0., cy=0.) | v))
    def places(self):
        n = self["shake"]; i = int(n); f = n - i; P = SLOT[START] if i % 2 == 0 else SLOT[LATER]; Q = SLOT[LATER] if i % 2 == 0 else SLOT[START]; e = f * f * (3 - 2 * f); X = P + (Q - P) * e
        if f > 0: k = np.sin(np.pi * f); X = X * [1, 1 - .10 * k] + .16 * k * np.column_stack([np.sin(26 * f + PH[:, 0]), np.sin(23 * f + PH[:, 1])]) + [0, .30 * k]
        g = self["sort"]
        if g > 0: h = np.clip(1.6 * g - .6 * PH[:, 2] / 6.28, 0, 1)[:, None]; h = h * h * (3 - 2 * h); X = X + (SLOT[SORTED] - X) * h
        w = np.interp(X[:, 1], _yy, _ww) - RM; X[:, 0] = np.clip(X[:, 0], -w, w); return X
    def mouth(self): return self["x"], self["y"] + self["s"] * 2.75
    def outline(self, c, d=0.):
        c.move_to(_ww[0] + d, _yy[0] - d); [c.line_to(w + d, y) for w, y in zip(_ww, _yy)]; [c.line_to(-w - d, y) for w, y in zip(_ww[::-1], _yy[::-1])]; c.line_to(-_ww[0] - d, _yy[0] - d); c.close_path()
    def paint(self, c, v):
        a = v["a"]
        if a < .01: return
        t = self.time; c.save(); c.translate(v["x"], v["y"]); c.scale(v["s"], v["s"]); sway = .012 * np.sin(38 * v["shake"]) * np.sin(np.pi * (v["shake"] % 1)); c.rotate(sway * 3); warm = "#DDE6F7"
        glow(c, 0, -.6, 6.6, "#7E8FB8", .30 * a); glow(c, 0, -.8, 4.4, "#FFF2D6", (.10 + .30 * v["lit"]) * a); c.save(); c.translate(0, -3.62); c.scale(1, .13); glow(c, 0, 0, 5.2, "#A9B8DB", .50 * a); disc(c, 0, 0, 2.3, "#05070C", .7 * a); c.restore()
        self.outline(c); g = cairo.LinearGradient(-3.3, 0, 3.3, 0); [g.add_color_stop_rgba(p, *(rgb("#1A2233") * q), .94 * a) for p, q in ((0, 1.9), (.18, 1.0), (.5, 1.25), (.82, .85), (1, 1.7))]; c.set_source(g); c.fill()
        X = self.places(); turn = .15 * np.sin(.7 * t + PH[:, 0]) + 5 * v["shake"] * np.where(PH[:, 1] > 3, 1, -1); order = np.argsort(PH[:, 2]); f = v["fog"]
        if f < .99:
            for i in order: new = KINDS[i] not in COUNT; marble(c, KINDS[i], *X[i], RM, a * (1 - f), PH[i, 2] + turn[i], 0, v["know"] * (not new), v["know"] * new * (.75 + .25 * np.sin(3 * t + PH[i, 0])))
        if f > .01:          # behind clouded glass: the same marbles, painted tiny and enlarged, so that only soft patches are left
            q = 9; w, h = int(7.2 * q), int(7.6 * q); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); d = cairo.Context(s); d.translate(w / 2, h * .52); d.scale(q, -q); [disc(d, *X[i], RM * 1.08, rgb(PLAIN[KINDS[i]] if KINDS[i] < 6 else TWO[(KINDS[i] - 6) % 7][0]) * .55 + .30, .9) for i in order]; s.flush()
            b = np.ndarray((h, w, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); b[:] = np.clip(gaussian_filter(b.astype(np.float32), (1.5, 1.5, 0)), 0, 255).astype(np.uint8); s.mark_dirty()
            c.save(); self.outline(c, -.04); c.clip(); c.scale(1 / q, -1 / q); c.set_source_surface(s, -w / 2, -h * .52); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(.95 * f * a); c.restore()
            self.outline(c, -.03); g = cairo.LinearGradient(-3, 3, 3, -3); [g.add_color_stop_rgba(p, .84, .89, 1, o * f * a) for p, o in ((0, .30), (.35, .12), (.6, .20), (1, .10))]; c.set_source(g); c.fill()
        # glass: rims, a window of light on the left, a thin line on the right, the lip and the foot
        for w, o in ((.42, .05), (.24, .09), (.10, .55), (.045, .95)): self.outline(c, .06); ink(c, warm, o * a); c.set_line_width(w); c.stroke()
        L_ = lambda k, y0, y1: [(k * w, y) for w, y in zip(_ww, _yy) if y0 < y < y1]; [stroke(c, L_(-.86, -2.2, 1.25), w, "#FFFFFF", o * a) for w, o in ((.36, .09), (.20, .16), (.07, .42))]; stroke(c, L_(.93, -2.5, .9), .05, "#FFFFFF", .35 * a); stroke(c, L_(-.60, 1.45, 2.3), .10, "#FFFFFF", .30 * a)
        for y, w, h in ((2.72, 1.62, .15), (-3.52, 1.78, .15)): c.save(); c.translate(0, y); c.scale(1, h); ink(c, "#59667F", a); c.arc(0, 0, w, 0, 7); c.fill_preserve(); c.restore(); ink(c, warm, .95 * a); c.set_line_width(.055); c.stroke()
        if v["out"] > .01 and v["big"] < .99: pass
        c.restore()
        if v["out"] > .01:
            e = sm(v["out"]); x0, y0 = self.mouth(); r0 = RM * v["s"]; r = r0 + (v["big"] - r0) * e; x = x0 + (v["cx"] - x0) * e; y = y0 - .5 * v["s"] + (v["cy"] - y0 + .5 * v["s"]) * e; al = a * min(1, 3 * v["out"])
            if v["q"] > .5: glow(c, x, y, 2.4 * r, "#FFFBEA", .55 * al); disc(c, x, y, r, "#8B95AA", al); c.save(); c.translate(x, y); c.scale(r, r); g = cairo.RadialGradient(.2, -.3, .1, 0, 0, 1); g.add_color_stop_rgba(0, 1, 1, 1, .45); g.add_color_stop_rgba(.6, .5, .55, .66, .1); g.add_color_stop_rgba(1, 0, 0, 0, .5); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
            else: marble(c, self.hand, x, y, r, al, 1.2 * e, 0, 0, .7 * e)
        if self.extra: self.extra(self, c, v)


# ---------------------------------------------------------------- the year
RX, RY = 6.15, 3.05
import datetime
def day(dd, mm): return (datetime.date(2025, mm, dd) - datetime.date(2025, 1, 1)).days / 365
def on_year(f, k=1., x=0., y=0., s=1.): z = 2 * np.pi * f; return x + s * k * RX * np.sin(z), y + s * k * RY * np.cos(z)
BAD = [day(3, 7), day(15, 6), day(1, 1)]; AUTUMN = (day(22, 9), day(21, 12))
_b = np.random.default_rng(3); BEADS = (np.arange(100) + .5) / 100; CLOUD = np.column_stack([np.sqrt(np.arange(100) / 100) * 3.6 * np.cos(np.arange(100) * 2.39996), np.sqrt(np.arange(100) / 100) * 1.55 * np.sin(np.arange(100) * 2.39996)])


class Year(Painted):
    """grow 0..1 draws the ring. beads: a hundred beads, in a cloud. fall: they spread evenly. bdim: beads step back. aut: the autumn glows. m0..m2: the red marks. x, y, s."""
    def __init__(self, z=-5, extra=None, **v): self.extra = extra; super().__init__(Year.paint, z=z, **(dict(a=1., grow=1., fall=0., beads=0., aut=0., m0=0., m1=0., m2=0., x=0., y=0., s=1., dim=0.) | v))
    def at(self, f, k=1.): return on_year(f, k, self["x"], self["y"], self["s"])
    def paint(self, c, v):
        a = v["a"]; o = a * (1 - .65 * v["dim"]); t = self.time
        if a < .01: return
        n = int(365 * v["grow"]); Z = np.linspace(0, v["grow"], 200)
        if n > 2:
            for w, q in ((.9, .05), (.5, .07)): stroke(c, [self.at(f) for f in Z], w * v["s"], "#8FA0C8", q * o)
            for d in range(n):
                f = d / 365; first = any(abs(f - day(1, m)) < 1e-6 for m in range(1, 13)); k = .90 if first else .955; hot = max(0., 1 - abs(((f - .10 * t) % 1) - .5) * 24); stroke(c, [self.at(f, k), self.at(f, 1.045 if first else 1.03)], (.055 if first else .034) * v["s"], INK if first or hot > 0 else SOFT, (.95 if first else .5 + .5 * hot) * o)
        if v["aut"] > .01: P = [self.at(f) for f in np.linspace(*AUTUMN, 60)]; [stroke(c, P, w * v["s"], INK, q * v["aut"] * a) for w, q in ((1.3, .07), (.85, .12), (.45, .25))]
        if v["beads"] > .01:
            for i, f in enumerate(BEADS):
                e = sm(clip(1.7 * v["fall"] - .7 * ((i * 37) % 100) / 100)); x1, y1 = self.at(f, .845); x, y = CLOUD[i] * (1 - e) + np.array([x1, y1]) * e; b = a * (1 - .72 * v["dim"]) * v["beads"]; glow(c, x, y, .34 * v["s"], INK, .40 * b); disc(c, x, y, .105 * v["s"], INK, b)
        for i, f in enumerate(BAD):
            m = v[f"m{i}"] * a
            if m > .01: x, y = self.at(f); glow(c, x, y, .95 * v["s"], WRONG, .55 * m); stroke(c, [self.at(f, .84), self.at(f, 1.10)], .15 * v["s"], WRONG, m)
        if self.extra: self.extra(self, c, v)


def mini(c, x, y, r, a=1., spike=None, col=INK, flat=0., t=0.):
    """A small year. spike: the one day the beads are on; flat: beads all round it instead."""
    if a < .01: return
    ink(c, SOFT, .75 * a); c.set_line_width(.07 * r + .008); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
    if flat > .01: [disc(c, x + .74 * r * np.sin(z), y + .74 * r * np.cos(z), .075 * r, INK, flat * a) for z in np.arange(14) * 2 * np.pi / 14]
    if spike is not None: z = 2 * np.pi * spike; p, q = (x + .30 * r * np.sin(z), y + .30 * r * np.cos(z)), (x + .98 * r * np.sin(z), y + .98 * r * np.cos(z)); glow(c, *q, .6 * r, col, .6 * a); stroke(c, [p, q], .16 * r, col, a); disc(c, *q, .15 * r, col, a)


# ---------------------------------------------------------------- tiles and cards
def tile(s, x, y, size=64, color=INK, dash=False, w=None, h=None, fill="#262C3B"):
    """A date or an answer. It can be moved as one thing; .r is its frame, .t its text."""
    t = label(s, 0, -.0052 * size, size, color, "BOLD"); w = w or t.width + .013 * size; h = h or .0225 * size; t.width > w - .5 and t.scale((w - .5) / t.width); r = RoundedRectangle(width=w, height=h, corner_radius=.17 * h, stroke_color=color, stroke_width=4.5, fill_color=fill, fill_opacity=1)
    if dash: r.set_stroke(opacity=0); d = DashedVMobject(RoundedRectangle(width=w, height=h, corner_radius=.17 * h, color=color, stroke_width=5), num_dashes=34); g = VGroup(r, d, t)
    else: g = VGroup(r, t)
    g.r, g.t = r, t; return g.move_to([x, y, 0]).set_z_index(8)
def big(s, x, y, size=100, color=INK, z=7): return label(s, x, y - .0052 * size, size, color, "BOLD").set_z_index(z)
def redden(g): return [g.r.animate.set_stroke(WRONG).set_fill("#3A1C27"), g.t.animate.set_fill(PINK)]


SEAT = np.random.default_rng(14).permutation(100)
def cards(c, x, y, w, h, right, wrong=0., rest=0., a=1., back=0., t=0.):
    """A hundred cards. The first `right` in a mixed order are white, the next `wrong` red with a cross, the next `rest` grey with a dash. All others lie face down."""
    if a < .01: return
    cw, ch = w / 10, h / 10
    for k in range(100):
        q = int(SEAT[k]); X, Y = x - w / 2 + cw * (q % 10 + .5), y + h / 2 - ch * (q // 10 + .5); al = a
        if k < right: f, col = clip(right - k), INK
        elif k < round(right) + wrong: f, col = clip(round(right) + wrong - k), WRONG
        elif k < round(right) + round(wrong) + rest: f, col = clip(round(right) + round(wrong) + rest - k), "#6B7488"
        else: f, col = 0., "#222838"
        box(c, X, Y, cw * .86 * max(.12, abs(2 * f - 1) if 0 < f < 1 else 1), ch * .84, .05 * cw, col if f > .5 or f == 0 else "#222838", al)
        if f > .9 and col == WRONG: r = .17 * min(cw, ch); [stroke(c, [(X - r, Y - s * r), (X + r, Y + s * r)], .13 * r + .02, "#4A0D18", al) for s in (1, -1)]
        if f > .9 and col == "#6B7488": stroke(c, [(X - .14 * cw, Y), (X + .14 * cw, Y)], .045, "#C7CFDD", al)


def crown(c, x, y, s=1., a=1.):
    if a < .01: return
    glow(c, x, y + .3 * s, 1.3 * s, GOLD, .5 * a); ink(c, GOLD, a); c.move_to(x - .6 * s, y); [c.line_to(x + p * s, y + q * s) for p, q in ((-.72, .72), (-.32, .36), (0, .92), (.32, .36), (.72, .72), (.6, 0))]; c.close_path(); c.fill(); [disc(c, x + p * s, y + q * s, .09 * s, GOLD, a) for p, q in ((-.72, .78), (0, .98), (.72, .78))]
