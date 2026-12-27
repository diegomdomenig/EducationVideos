"""Pieces of 8.6. The helpers and the pictures of the other films are in borrowed.py. Everything here is painted with cairo on the full-frame `Painted` picture of 5.4.

    Map         the path from Dallas to Austin: sentence, lamps as glowing capsules, threads of light with sparks. Its docstring lists the dials
    capsule     a lamp, or a group of them, with its name. push: the small sign on it that says how hard it's turned
    chances     the next word: rows of (word, share), as white bars
    frame       dashed: read off the map. solid: tested in the model. Never one without its sign
    sea         the thirty million lamps as one picture
    S           sprites, made in construct(), never while painting
"""
from borrowed import *

PALE = "#AEB9D2"
def credit(s, y=3.47, size=27):
    """A source line large enough to read, at the right edge."""
    t = words(s, size, SOFT).move_to([6.55, y, 0], aligned_edge=RIGHT); return VGroup(RoundedRectangle(width=t.width + .26, height=.52, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
CX = 4.68          # the middle of the column beside a small map. It's 3.9 wide, from 2.73 to 6.63
def column_text(*lines, y=-1.0, size=58, color=GOLD, step=.86): return VGroup(*[big(s, CX, y - step * i, size, color) for i, s in enumerate(lines)])


def words_ready(*names, size=46, color=INK):
    for n in names: S.setdefault((n, size), sprite(n, size, color))
def T_(n, size=46, color=INK):
    """The sprite of a text. It has to be made before painting starts."""
    k = (n, size, color)
    if k not in S: S[k] = sprite(n, size, color)
    return S[k]


# ---------------------------------------------------------------- lamps
_q = np.random.default_rng(30)
def _sea():
    """Thousands of specks, all of them dark lamps, as one premultiplied picture."""
    H, W = 1080, 1920; v = np.zeros((H, W)); n = 150000; v[_q.integers(0, H, n), _q.integers(0, W, n)] = _q.uniform(.25, .9, n); m = 9000; u = np.zeros((H, W)); u[_q.integers(0, H, m), _q.integers(0, W, m)] = _q.uniform(3, 12, m); v = v + gaussian_filter(u, 1.1); v = np.clip(v + 1.4 * gaussian_filter(v, .9), 0, 1); out = np.zeros((H, W, 4), np.uint8); out[..., :3] = v[..., None] * rgb("#A6B4D8") * 255; out[..., 3] = v * 255; return out
SEA = _sea()
def sea(c, a=1., k=1.): paste(c, SEA, 0, 0, 14.222 * k, 8 * k, a)
def panel(c, x, y, w, h, a=1., shift=0, light=.30):
    """One block's dictionary: a panel full of small dark lamps."""
    if a < .01 or w < .2 or h < .1: return
    box(c, x, y, w, h, .16, "#171D2B", a, "#4A5670", .035); H, W = int(h * 135), int(w * 135); H = min(H, 1000); W = min(W, 1900); y0 = (shift * 137) % (1080 - H) if H < 1080 else 0; paste(c, SEA[y0:y0 + H, :W], x, y, w - .06, h - .06, light * a)
def grey_lamp(c, x, y, r, a=1., t=0.):
    """A lamp without a name: what the stand-in misses."""
    if a < .01: return
    glow(c, x, y, 2.6 * r, "#9AA3B5", (.26 + .06 * np.sin(2 * t + 5 * x)) * a); disc(c, x, y, r, "#6E7789", a); disc(c, x - .25 * r, y + .28 * r, .42 * r, "#A5ADBD", .8 * a); ink(c, "#B7BECC", a); c.set_line_width(.10 * r + .012); c.arc(x, y, r, 0, 7); c.stroke()
def capsule(c, name, x, y, on=1., color=WARM, size=46, a=1., k=1., h=.96):
    """on: 0 dark, 1 fully lit."""
    if a < .01: return
    on = clip(on, 0, 1.15); s = T_(name, size); w = (s[1] + .66) * k; H = h * k; e = mix(rgb("#59617A"), rgb(color), min(on, 1))
    if on > .02: glow(c, x, y, .62 * w + .7, color, .46 * on * a); box(c, x, y, w + .22 * k, H + .22 * k, H / 2, color, .16 * on * a)
    box(c, x, y, w, H, H / 2, mix(rgb("#141925"), rgb(color) * .42, min(on, 1)), a, e, .065 * k); f = .34 + .66 * min(on, 1); stamp(c, s, x, y, a * f, k)
def width(name, size=46): return T_(name, size)[1] + .66
def push(c, text, x, y, a=1., k=1.):
    """How hard a lamp is turned: a small dial with its number."""
    if a < .01: return
    s = T_(text, 40, BG); w = (s[1] + .95) * k; h = .66 * k; up = text[0] == "+"; box(c, x, y, w, h, .14, GOLD if up else INK, a); stamp(c, s, x + .30 * k, y, a, k); X = x - w / 2 + .38 * k; d = .19 * k * (1 if up else -1); arrow(c, (X, y - d), (X, y + d), .07 * k, BG, a, .2 * k)


# ---------------------------------------------------------------- read off or tested
FX, FY = 6.93, 3.84
def frame(c, test=0., a=1., sign=True, text=None):
    """test 0: dashed, read off the map. 1: solid, tested in the real model."""
    d, s = (1 - test) * a, test * a
    if d > .01:
        P = [(-FX, -FY), (FX, -FY), (FX, FY), (-FX, FY), (-FX, -FY)]; c.set_dash([.30, .22])
        c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, P, .055, PALE, .95 * d); c.set_dash([]); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if s > .01: stroke(c, [(-FX, -FY), (FX, -FY), (FX, FY), (-FX, FY), (-FX, -FY)], .12, WARM, s)
    if sign:
        for z, t, solid in ((d, text or "read off the map", False), (s, text or "tested in the real model", True)):
            if z < .01: continue
            q = T_(t, 34, BG if solid else INK); w = q[1] + .44; x = -FX + w / 2 + .02
            box(c, x, FY - .36, w, .70, .06, WARM if solid else "#1B2130", z)
            if not solid: c.set_dash([.16, .12]); stroke(c, [(x - w / 2, FY - .71), (x + w / 2, FY - .71), (x + w / 2, FY)], .035, PALE, z); c.set_dash([])
            stamp(c, q, x, FY - .37, z)


# ---------------------------------------------------------------- the next word
def chances(c, rows, g, x=2.73, top=2.15, wide=3.90, a=1., step=2.55, gold=()):
    """rows: (word, percent). g: how far the bars have grown. The number belongs to the finished bar and is only faded in."""
    if g < .01 or a < .01: return
    for i, (w, p) in enumerate(rows):
        y = top - step * i; z = clip(3 * g - .35 * i); o = a * z; s = T_(w, 62, INK); k = min(1., wide / s[1]); stamp(c, s, x + s[1] * k / 2 - .02, y, o, k); L = wide * p / 100 * float(ease(0, 1, g)); yb = y - 1.06
        box(c, x + wide / 2, yb, wide, 1.12, .08, "#1B2130", o, "#39435A", .03); lying(c, x, yb, L, 1.12, INK, o); inside = p >= 60; n = T_(f"{p}%", 78, BG if inside else INK); stamp(c, n, x + L - n[1] / 2 - .14 if inside else min(x + L + .16, x + wide - n[1] - .06) + n[1] / 2, yb, o * sm(.5, 1, g))


# ---------------------------------------------------------------- the path
SAID = ["Fact:", "the", "capital", "of", "the", "state", "containing", "Dallas", "is"]
def seats(said=SAID, size=38, pad=.26, gap=.10, total=13.3):
    """Where the tiles of the sentence stand: (middle, width) of each, and one scale for all."""
    w = [T_(s, size, GREY if s == "Fact:" else INK)[1] + pad for s in said]; k = min(1.12, (total - gap * (len(said) - 1)) / sum(w)); x, out = -(sum(w) * k + gap * (len(said) - 1)) / 2, []
    for q in w: out.append((x + q * k / 2, q * k)); x += q * k + gap
    return out, k
def curve_(p, q, bow=0.):
    """A thread that leaves upwards and arrives from below."""
    u = np.linspace(0, 1, 34)[:, None]; p, q = np.array(p, float), np.array(q, float); h = (q[1] - p[1]) * .55; a, b = p + [bow, h], q - [-bow, h]; return (1 - u) ** 3 * p + 3 * (1 - u) ** 2 * u * a + 3 * (1 - u) * u ** 2 * b + u ** 3 * q
def thread(c, P, g, on, w=.13, color=WARM, a=1., t=0., spark=True):
    """g: how much of it is there. on: how much light runs through it."""
    if g < .01 or a < .01: return
    n = max(2, int(round(len(P) * clip(g)))); Q = P[:n]; stroke(c, Q, w * .5, "#4A5670", .9 * a)
    if on > .02:
        stroke(c, Q, w * 3.2, color, .13 * on * a); stroke(c, Q, w * 1.8, color, .20 * on * a); stroke(c, Q, w, color, .95 * min(1, on) * a)
        if spark and g > .97:
            for j in range(3): u = (t * .55 + j / 3) % 1; glow(c, *P[int(u * (len(P) - 1))], 3.2 * w, "#FFFFFF", .8 * on * a * np.sin(np.pi * u) ** .5)
    if 0 < g < .97: glow(c, *Q[-1], .8, "#FFFFFF", .95 * a); disc(c, *Q[-1], .10, "#FFFFFF", a)
ROWS = dict(low=-2.05, mid=-.05, top=2.0)
class Map(Painted):
    """zoom, ox, oy, vy: size, place and vertical stretch of the whole map. tiles: the sentence. For each lamp cap, sta, dal, say, tex, aus: n_ how visible, s_ how bright. For each thread e_: how far it has grown.
    Threads: cs capital to say a capital, ss state to say a capital, dt Dallas to Texas, ta Texas to say Austin, sa say a capital to say Austin, da the shortcut.
    In the place of Texas and of say Austin other lamps may sit: w_i is 0 when lamp i of `swaps` sits there, 1 waiting on the right, -1 taken out. top_i: which answer lamp is shown.
    d_cap, d_dal, d_tex, d_say: signs with -2x. u_i: signs with the push. kc: size of the lamps. quiet: dims the words that don't matter. run: light climbs from the words and doesn't arrive, 0 to 1. grey: grey lamps. test: the frame. b_name: the bars of that set. halo: light on the shortcut."""
    SETS = {}
    def __init__(self, swaps=("Texas",), tops=("say Austin",), sets=None, plus=("",), extra=None, z=-5, said=SAID, framed=True, sign=None, short=.055, **v):
        self.swaps, self.tops, self.sets, self.plus, self.extra, self.said, self.framed, self.sign, self.short = swaps, tops, sets or {}, plus, extra, said, framed, sign, short; self.seat, self.sk = seats(said); X = {n: self.seat[said.index(n)][0] for n in ("capital", "state", "Dallas") if n in said}
        L = ROWS; self.at = dict(cap=(X["capital"] - .25, L["low"]), sta=(X["state"] + .1, L["low"]), dal=(X["Dallas"] - .1, L["low"]), say=((X["capital"] + X["state"]) / 2 - .35, L["mid"]), tex=(X["Dallas"] - .1, L["mid"]), aus=(1.35, L["top"]))
        for n in said: T_(n, 38, GREY if n == "Fact:" else INK)
        for n in ("capital", "state", "Dallas", "say a capital", *swaps, *tops): T_(n)
        for p in ("−2×", *plus): p and T_(p, 40, BG)
        for rows in self.sets.values():
            for w, p in rows: T_(w, 62); [T_(f"{p}%", 78, q) for q in (INK, BG)]
        T_("next word", 46, SOFT); T_(sign or "read off the map", 34, INK); T_(sign or "tested in the real model", 34, BG)
        d = dict(a=1., zoom=1., ox=0., oy=0., vy=1., kc=1., quiet=0., run=0., tiles=1., panels=1., grey=0., test=0., halo=0., next=0., dim=0.)
        for n in ("cap", "sta", "dal", "say", "tex", "aus"): d |= {f"n_{n}": 0., f"s_{n}": 0., f"d_{n}": 0.}
        for e in ("cs", "ss", "dt", "ta", "sa", "da"): d[f"e_{e}"] = 0.
        for i in range(len(swaps)): d |= {f"w_{i}": 0. if i == 0 else 1., f"u_{i}": 0.}
        for i in range(len(tops)): d[f"top_{i}"] = float(i == 0)
        for q in self.sets: d[f"b_{q}"] = 0.
        super().__init__(Map.paint, z=z, **(d | v))
    ALL = {**{f"n_{n}": 1. for n in ("cap", "sta", "dal", "say", "tex", "aus")}, **{f"s_{n}": 1. for n in ("cap", "sta", "dal", "say", "tex", "aus")}, **{f"e_{e}": 1. for e in ("cs", "ss", "dt", "ta", "sa", "da")}}
    SMALL = dict(zoom=.667, ox=-2.18, oy=-.02, vy=1.50, kc=1.20, quiet=1.)
    WIDE = dict(zoom=1., ox=0., oy=0., vy=1., kc=1., quiet=0.)
    def spot(self, n): x, y = self.at[n]; return np.array([x * self["zoom"] + self["ox"], y * self["vy"] * self["zoom"] + self["oy"]])
    def paint(self, c, v):
        t, a = self.time, v["a"]
        if a < .01: return
        c.save(); c.translate(v["ox"], v["oy"]); c.scale(v["zoom"], v["zoom"]); vy = v["vy"]; A_ = {n: (x, y * vy) for n, (x, y) in self.at.items()}; f = v["panels"]; yt = -3.38 * vy
        if f > .01:
            water(self, c, 0, 13.3, .8 * f * a, -2.9 * vy, 3.0 * vy, .55, .12, 4, .5, 1.3)
            for i, y in enumerate((ROWS["low"], ROWS["mid"], ROWS["top"])): panel(c, 0, y * vy, 13.55, 1.42 * vy ** .8, f * a, i)
        kc, q = v["kc"], v["quiet"]
        for hot in (False, True):
            for (x, w), s in zip(self.seat, self.said):
                if (s in ("capital", "state", "Dallas")) != hot: continue
                g = 1 + .20 * q if hot else 1.; o = v["tiles"] * a * (1. if hot else 1 - .72 * q); box(c, x, yt, w * g, .74 * g, .12, "#1D2330" if s != "Fact:" else "#171B25", o, INK if hot else EDGE, .045); stamp(c, T_(s, 38, GREY if s == "Fact:" else INK), x, yt, o, self.sk * .94 * g)
        up = lambda n: (A_[n][0], A_[n][1] + .50 * kc); lo = lambda n: (A_[n][0], A_[n][1] - .52 * kc); s_ = lambda n: v[f"s_{n}"]
        for n, w in (("cap", "capital"), ("sta", "state"), ("dal", "Dallas")): x = self.seat[self.said.index(w)][0]; thread(c, curve_((x, yt + .38), lo(n)), v[f"n_{n}"], s_(n), .09, WARM, a, t, False)
        g = GOLD if v["w_0"] > -2 else WARM
        thread(c, curve_(up("cap"), (lo("say")[0] - .3, lo("say")[1])), v["e_cs"], s_("cap"), .13, WARM, a, t); thread(c, curve_(up("sta"), (lo("say")[0] + .3, lo("say")[1])), v["e_ss"], s_("sta"), .13, WARM, a, t); thread(c, curve_(up("dal"), lo("tex")), v["e_dt"], s_("dal"), .15, GOLD, a, t)
        p, q = np.array([A_["dal"][0] - .75, A_["dal"][1] + .48 * kc]), np.array([A_["aus"][0] + .05, lo("aus")[1]]); k = curve_(p, q, -.55); thread(c, k, v["e_da"], s_("dal") * (.75 + .5 * v["halo"]), self.short * (1 + 1.2 * v["halo"]), WARM, a, t)
        thread(c, curve_(up("say"), (lo("aus")[0] - .8, lo("aus")[1])), v["e_sa"], s_("say"), .15, WARM, a, t); thread(c, curve_(up("tex"), (lo("aus")[0] + .9, lo("aus")[1])), v["e_ta"], s_("tex"), .15, GOLD, a, t)
        if v["grey"] > .01:
            for j, (x, y) in enumerate(GREYS): grey_lamp(c, x, y * vy, .20 + .05 * (j % 3), clip(v["grey"] * 2.2 - .1 * j) * a, t)
        for n, w in (("cap", "capital"), ("sta", "state"), ("dal", "Dallas"), ("say", "say a capital")):
            capsule(c, w, *A_[n], s_(n), WARM, 46, v[f"n_{n}"] * a, (.75 + .25 * v[f"n_{n}"]) * kc)
        x, y = A_["tex"]
        for (X, Y), a_ in ((A_["tex"], v["n_tex"]), (A_["aus"], v["n_aus"])): box(c, X, Y, 2.5 * kc, .96 * kc, .48 * kc, "#090B11", a_ * a, "#59617A", .05)      # an empty place
        for i, w in enumerate(self.swaps):
            p = v[f"w_{i}"]
            if abs(p) > .98: 
                continue
            kk = min(kc, 5.0 / width(w)); x = min(A_["tex"][0], 6.62 - width(w) * kk / 2); X, Y = (x + 5.2 * p, y + .9 * np.sin(np.pi * p)) if p > 0 else (x - 1.3 * p, y - 2.3 * p); on = s_("tex") if abs(p) < .3 else (1. if p > 0 else .25); capsule(c, w, X, Y, on, GOLD, 46, v["n_tex"] * a * clip((1 - abs(p)) * 4), kk + .18 * np.sin(np.pi * abs(p)))
            if self.plus[min(i, len(self.plus) - 1)]: push(c, self.plus[min(i, len(self.plus) - 1)], X - width(w) * kk / 2 + .10, Y + .78 * kc, v[f"u_{i}"] * a, kc)
        for i, w in enumerate(self.tops): capsule(c, w, *A_["aus"], s_("aus"), GOLD, 46, v["n_aus"] * v[f"top_{i}"] * a, (.75 + .25 * v["n_aus"]) * min(kc, 6.4 / width(w)))
        for n, w in (("cap", "capital"), ("dal", "Dallas"), ("say", "say a capital"), ("tex", "Texas")): push(c, "−2×", A_[n][0] - width(w) * kc / 2 + .02, A_[n][1] + .82 * kc, v[f"d_{n}"] * a, (.7 + .3 * v[f"d_{n}"]) * kc)
        self.failing(c, v, up, lo, a)
        c.restore()
        stamp(c, T_("next word", 46, SOFT), CX, 3.22, v["next"] * a)
        for q, rows in self.sets.items(): chances(c, rows, v[f"b_{q}"], a=a)
        if v["dim"] > .01: rect(c, -7.2, -4.1, 14.4, 8.2, BG, v["dim"])
        if self.extra: self.extra(self, c, v)
        if self.framed: frame(c, v["test"], a, text=self.sign)
    def failing(self, c, v, up, lo, a):
        """A light climbs both routes. On the left it dies at the dark lamp, on the right it dies on the way to the answer."""
        u = v["run"]
        if not 0 < u < 1: return
        L = [curve_(up("cap"), (lo("say")[0] - .3, lo("say")[1])), curve_(up("sta"), (lo("say")[0] + .3, lo("say")[1]))]; R1, R2 = curve_(up("dal"), lo("tex")), curve_(up("tex"), (lo("aus")[0] + .9, lo("aus")[1])); ball = lambda p, z: (glow(c, *p, 1.15, "#FFFFFF", .95 * z * a), disc(c, *p, .15, "#FFFFFF", z * a))
        if u < .42: [ball(P[int(33 * u / .42)], 1.) for P in (*L, R1)]
        else:
            f = (u - .42) / .58; x, y = self.at["say"][0], lo("say")[1]; z = clip(1 - 2.2 * f); ink(c, "#FFFFFF", .9 * z * a); c.set_line_width(.09); c.new_sub_path(); c.arc(x, y, .25 + 1.5 * f, 0, 7); c.stroke(); ball(R2[int(33 * min(.68, .95 * f))], clip(2.2 - 2.4 * f))
GREYS = [(-5.9, 2.3), (-4.6, 1.7), (-2.4, 2.35), (5.9, 1.8), (4.7, 2.4), (-6.1, -.3), (.9, -.45), (2.95, .48), (1.85, -.50), (-6.2, -1.8), (-1.1, -2.3), (2.4, -1.75)]


# ---------------------------------------------------------------- towers
def stand_in(m, c, x, y0, h, w, k=0., n=6, a=1., river=.2, seed=0):
    """A tower whose blocks turn into panels of lamps, from the bottom upwards. k: how many already have."""
    if a < .01: return
    st = h / n; glow(c, x, y0 + h / 2, .62 * h, "#5A6B96", .20 * a)
    for i in range(n):
        y = y0 + st * (i + .5); z = clip(k - i); box(c, x, y, w, st * .80, .10, "#262D3D", a * (1 - z), "#7D88A3", .035); box(c, x, y + st * .27, w * .94, st * .10, .04, "#3A4358", .9 * a * (1 - z))
        if z > .01: panel(c, x, y, w * (1 + .05 * np.sin(np.pi * z)), st * .80, a * z, i + seed, .85); z < .99 and glow(c, x, y, .6 * w, WARM, .7 * np.sin(np.pi * z) * a)
    water(m, c, x, river * w, a, y0 - .25, y0 + h + .25, 1., .10, 3, .8, .6)
def lit_up(c, x, y0, h, w, n=6, a=1., seed=1, count=26, t=0.):
    """A few lit lamps on the panels of a stand-in."""
    r = np.random.default_rng(seed)
    for j in range(count):
        i = r.integers(0, n); X = x + r.uniform(.14, .46) * w * r.choice([-1, 1]); Y = y0 + h / n * (i + .5 + r.uniform(-.28, .28)); z = a * clip(.6 + .4 * np.sin(1.3 * t + 2 * j)); glow(c, X, Y, .30, WARM, .9 * z); disc(c, X, Y, .055, "#FFFFFF", z)
def rain_window(m, c, x, y, w, h, a=1., open_=1.):
    """A window. It's raining outside. The rain is grey, because blue belongs to the river."""
    if a < .01: return
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); g.add_color_stop_rgba(0, *rgb("#3C424E"), a); g.add_color_stop_rgba(1, *rgb("#7C828C"), a); c.set_source(g); c.paint(); r = np.random.default_rng(3)
    for k in range(9): W = w * r.uniform(.08, .15); X = x - w / 2 + w * (k + .5) / 9; H = h * r.uniform(.22, .55); rect(c, X - W / 2, y - h / 2, W, H, "#2B303A", a); [rect(c, X - W * .3 + W * .28 * (j % 3), y - h / 2 + .2 + .26 * (j // 3), W * .13, .10, "#E9D9A0", .55 * a * (r.random() < .4)) for j in range(3 * int(max(0, H - .4) / .26))]
    n = int(26 * w)
    for j in range(n):
        s = .7 + .6 * ((j * .618) % 1); X = x - w / 2 + ((j * .7548 + .02 * s * m.time) % 1) * w * 1.1 - .1; Y = y + h / 2 + .3 - (((j * .5698) + m.time * (.9 + .5 * s)) % 1) * (h + .6); stroke(c, [(X, Y), (X - .05, Y - .34 * s)], .022 * s, "#D6DAE2", .55 * a)
    c.restore(); F = "#C9BFA8"
    for P in ([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2), (x - w / 2, y - h / 2)],): stroke(c, P, .20, F, a)
    stroke(c, [(x, y - h / 2), (x, y + h / 2)], .11, F, a); stroke(c, [(x - w / 2, y + .1 * h), (x + w / 2, y + .1 * h)], .11, F, a); box(c, x, y - h / 2 - .16, w + .7, .24, .05, "#DDD4BE", a)
