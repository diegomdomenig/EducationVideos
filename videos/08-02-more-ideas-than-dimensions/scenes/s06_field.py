"""8.2, scene 6: what fills a river up. 50,257 coin-tossed arrows, a few of them added together, and what the reader finds: experiments/room.py and room_pictures.py. The draws shown are real ones, the counts spoken are averages over 200. The million is calculated."""
from kit import *

T = dict(a1=0.4, b1=10.5, c1=20.1, d1=26.8, e1=34.0)
END = 47.0
MUSIC = [(0, .5), (10, .5), (20, .7), (26, .4), (31, .15), (34, .7), (46, .6)]
Z = np.load(DATA / "room_pictures.npz"); READ = Z["draws"].astype(np.float32) / 100; ON = np.unpackbits(Z["on"], axis=1)[:, :50257].astype(bool); STEPS = Z["steps"]; S = {}
NX, NY = 299, 169; DXY = 14.222 / NX; ix, iy = np.arange(50257) % NX, np.arange(50257) // NX; PX, PY = (ix + .5) * DXY - 7.111, 4 - (iy + .5) * DXY - .0
def freely(d):
    """Which idea sits where in the field is up to us: moved along until the labels hide none of the lit ones and none of the ghosts."""
    k = np.flatnonzero(ON[d] | (READ[d] > .5)); best = (99, 0)
    for s in range(0, 50257, 101):
        x, y = PX[(k + s) % 50257], PY[(k + s) % 50257]; hid = (abs(x) > 6.7) | (abs(y) > 3.6) | ((y < -1.7) & (abs(x) < 6.5)) | ((y > 2.5) & (abs(x) < 2.6)); best = min(best, (int(hid.sum()) + 20 * int(hid[~ON[d][k]].sum()), s))
    READ[d] = np.roll(READ[d], best[1]); ON[d] = np.roll(ON[d], best[1]); return best
FREE = [freely(d) for d in (0, 1, 2, 3, 4)]
CAST = [0, 1, 2, 3, 4, 8, 9]      # five; ten, four times, and the fourth has a ghost; twenty; fifty


def canvas(W, H, bright):
    """The field as a picture, W by H pixels. bright: one number for each of its points."""
    y, x = np.mgrid[:H, :W]; s = W / NX; i, j = (x / s).astype(int), (y / s).astype(int); u = x / s - i, y / s - j; k = np.minimum(j * NX + i, 10 ** 9); ok = (k < 50257); m = np.clip(1.5 - 3.2 * np.hypot(u[0] - .5 + .5 / s, u[1] - .5 + .5 / s), 0, 1) * ok; L = np.where(ok, bright[np.minimum(k, 50256)], 0) * m; return L
def picture(m, key, bright):
    if (key, m.W) not in S: L = canvas(m.W, m.H, bright); im = np.empty((m.H, m.W, 4), np.uint8); im[..., :3] = L[..., None] * rgb("#AEBBDA") * 255; im[..., 3] = L * 255; S[(key, m.W)] = im
    return S[(key, m.W)]
DUST = .20 + 3.4 * np.random.default_rng(8).random(50257) ** 9      # far away: only so that a million can be seen as points
FIVE_AT = np.array([(-4.8, 1.9), (-1.5, -1.6), (.9, 2.4), (3.4, -.5), (5.7, 1.6)])
def field(m, c, v):
    """d: which draw. on: the ideas that were mentioned, white. red: ghosts. scan: the reader's bar of light. out: 1 when a million are in view. back: the points themselves."""
    d = CAST[int(round(v["d"]))]; r = READ[d]; q = picture(m, d, .24 + .75 * np.clip(r, 0, .5)); o = v["out"]; s = float(mix(1, .2243, o)); w = 14.222 * s; k = int(np.ceil(7.2 / w - .5)) + 1 if o > 0 else 0
    if o > .001: q = (q * (1 - o) + picture(m, "dust", DUST) * o).astype(np.uint8)
    if o < .001: paste(c, q, 0, 0, 14.222, 8, v["back"])
    else:
        b = np.ascontiguousarray(q[..., [2, 1, 0, 3]]); f = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, m.W, m.H); c.save(); c.scale(w / m.W, -w / m.W); c.translate(-m.W / 2, -m.H / 2); c.set_source_surface(f, 0, 0); p = c.get_source(); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BEST); c.paint_with_alpha(v["back"] * float(mix(1, 1.0, o))); c.restore()
    if v["scan"] > 0 and v["scan"] < 1: x = -7.6 + 15.2 * v["scan"]; g = cairo.LinearGradient(x - 1.2, 0, x + .1, 0); g.add_color_stop_rgba(0, *rgb("#9BE0E8"), 0); g.add_color_stop_rgba(1, *rgb("#9BE0E8"), .40); c.set_source(g); c.rectangle(x - 1.2, -4, 1.3, 8); c.fill(); stroke(c, [(x + .1, -4), (x + .1, 4)], .05, "#D6F6FA")
    ghosts = np.flatnonzero((r > .5) & ~ON[d]); n = len(ghosts); z = v["red"]
    if z > .01:
        R0 = float(np.interp(n, [1, 60, 1400], [1.0, .50, .20])); R1 = float(np.interp(n, [1, 60, 1400], [.17, .10, .055]))
        for i in ghosts: glow(c, PX[i], PY[i], R0, WRONG, .75 * z)
        for i in ghosts: disc(c, PX[i], PY[i], R1, "#FF6472", z)
    if v["on"] > .01 and o < .5:
        for i in np.flatnonzero(ON[d]): glow(c, PX[i] * s, PY[i] * s, .85, WARM, .8 * v["on"] * (1 - 2 * o)); disc(c, PX[i] * s, PY[i] * s, .13, "#FFFFFF", v["on"] * (1 - 2 * o))
    if v["five"] > .01:
        for x, y in FIVE_AT: glow(c, x, y, 1.25, WARM, .9 * v["five"]); disc(c, x, y, .15, "#FFFFFF", v["five"])
BX = np.linspace(-6.55, 6.55, 26); BB, BU = -1.75, 3.0
def many(m, c, v):
    """Twenty-six of the fifty thousand readings, while ideas are added to the river one by one. k: how many are in it."""
    k = v["k"]; i = int(min(k, 19)); h = STEPS[:, i] + (STEPS[:, i + 1] - STEPS[:, i]) * sm(0, 1, k - i); stroke(c, [(-7.2, BB + .5 * BU), (7.2, BB + .5 * BU)], .05, "#9BE0E8", .85); inside = [5, 13, 20][:int(round(min(k, 3)))]; pillars(c, BX, h, BB, BU, .34, 1., 0., [WARM if j in inside else "#AEB7CA" for j in range(26)], 0., (-7.2, 7.2))
    for j in inside: glow(c, BX[j], BB + h[j] * BU, 1.1, GOLD, .6)
    if v["pulse"] > .01: p = v["pulse"]; ink(c, WARM, .8 * (1 - p)); c.set_line_width(.06); c.new_sub_path(); c.arc(BX[5], BB, 13 * p, 0, np.pi); c.stroke()
    if v["none"] > .01: x = BX[17]; dashed(c, (x, BB), (x, BB + BU), .07, "#8A93A8", v["none"]); lamp(c, x, BB + BU + .1, .34, 0., v["none"])
R = np.random.default_rng(6); BANK = np.c_[R.uniform(-7.1, 7.1, 9000), R.uniform(-4, 4, 9000)]; BANK = BANK[abs(BANK[:, 0]) > 2.5]
def fills(m, c, v):
    """The river, five ideas in it, and all the others on its banks. others: how many of those."""
    n = int(len(BANK) * v["others"]); tw = .35 + .35 * np.sin(1.3 * m.time + np.arange(n)); 
    for q in range(4):
        P = BANK[:n][q::4]; ink(c, "#AEBBDA", .30 + .22 * np.sin(1.1 * m.time + 1.6 * q)); [(c.move_to(x, y), c.line_to(x, y)) for x, y in P]; c.set_line_width(.045); c.stroke()
    water(m, c, 0, 4.6, bright=.8, seed=9)
    for j, (x, g) in enumerate(((-1.2, 1.1), (.2, 1.9), (1.25, 1.4), (-.5, 2.2), (.9, .8))): y = -4.6 + (1.9 * j + .9 * m.time + .3) % 9.4; u = .75 * np.array([np.cos(g), np.sin(g)]); arrow(c, (x, y) - u, (x, y) + u, .13, GOLD if j == 1 else INK, 1., .45, 1.2)
def know(m, c, v): rain(m, c, S["w"], v["a"])


class Field(VoiceScene):
    T, sid = T, "s06_field"
    def construct(self):
        M = Painted(many, k=0., pulse=0., none=0.); h = label("half", 6.55, BB + .5 * BU + .16, 36, "#9BE0E8", "BOLD"); tg = tag(OUR); self.go(FadeIn(M), FadeIn(h), FadeIn(tg), t=.35); self.play(M.to("k", 3.), run_time=self.left("a1", "small", d=-.1)); a = plate("small shadows add up", 0, 3.35, 48); self.play(FadeIn(a), M.to("k", 20., rate_func=linear), run_time=1.4); self.on("a1", "every", d=-.3); self.play(FadeOut(a), M.to("k", 0.), run_time=.45)
        self.play(M.to("k", 1.), run_time=.6); b = plate("in the river", BX[5], 3.35, 46, GOLD, GOLD); self.go(FadeIn(b), t=.3); self.on("a1", "leaves", d=-.1); self.play(M.to("pulse", 1.), run_time=1.6); self.on("a1", "isnt", d=-.3); q = plate("not there: no shadow", BX[17], 3.35, 46, "#AAB3C6"); self.play(M.to("none", 1.), FadeIn(q), run_time=.5); self.until(self.T["b1"] - .15)
        # ---- five
        F = Painted(field, d=0., on=0., red=0., scan=0., out=0., five=0., back=1.); F.live = False; self.swap([M, h, b, q], [F], t=.45); n0 = plate("50,257 ideas", 0, 3.35, 50, SOFT); self.go(FadeIn(n0), t=.25); self.on("b1", "added", d=-.6); self.play(F.to("on", 1.), run_time=.6); self.on("b1", "reader", d=-.1); self.play(F.to("scan", 1., rate_func=linear), run_time=2.8); self.on("b1", "found", d=-.3); W = lambda s, col=INK: plate(s, 0, -2.75, 58, col, col); w = W("5 at once: 0 ghosts"); self.go(FadeIn(w)); self.until(self.T["c1"] - .15)
        # ---- ten, twenty, fifty
        self.go(FadeOut(w), F.to("on", 0.), t=.2); F.set(d=1.); w = W("10 at once: a ghost now and then"); self.play(F.to("on", 1.), FadeIn(w), run_time=.25)
        for k in (2, 3): F.set(d=float(k), on=1., red=1.); self.wait(.28)
        F.set(d=4., on=1., red=0.); self.play(F.to("red", 1.), run_time=.2); self.on("c1", "20", d=-.15)
        self.go(FadeOut(w), F.to("on", 0.), F.to("red", 0.), t=.15); F.set(d=5.); w = W("20 at once: about 50 ghosts", WRONG); self.play(F.to("on", 1.), F.to("red", 1.), FadeIn(w), run_time=.4); self.on("c1", "50", 1, d=-.15); self.go(FadeOut(w), F.to("on", 0.), F.to("red", 0.), t=.15); F.set(d=6.); w = W("50 at once: over 1,000 ghosts", WRONG); self.play(F.to("on", 1.), F.to("red", 1.), FadeIn(w), run_time=.5); self.until(self.T["d1"] - .1)
        # ---- a million
        self.go(FadeOut(w), FadeOut(n0), FadeOut(tg), F.to("on", 0.), F.to("red", 0.), t=.2); F.set(d=0.); n1 = plate("1,000,000 ideas", 0, 3.35, 58, SOFT); self.play(F.to("out", 1.), FadeIn(n1, rate_func=rush_from), run_time=1.6); tg = tag("a million: calculated with the same rule"); self.go(FadeIn(tg), t=.25); self.on("d1", "five", d=-.2); self.play(F.to("five", 1.), run_time=.4); q = big("ghosts?", 0, -.45, 150, GOLD); self.go(FadeIn(q, scale=.7)); self.play(q.animate(rate_func=there_and_back).scale(1.08), run_time=1.6); self.until(self.T["e1"] - .1)
        self.go(FadeOut(q), t=.2); w = plate("5 at once: next to none", 0, -3.0, 64, GOLD, GOLD); self.play(FadeIn(w), F.to("five", .55), run_time=.35); self.play(F.to("five", 1.), run_time=.35); self.on("e1", "river", d=-.4)
        G = Painted(fills, others=.03); self.swap([F, w, n1, tg], [G], t=.45); p = plate("in there at once", 0, 3.3, 50, FOAM, WAVE); self.on("e1", "once", d=-.4); self.go(FadeIn(p), t=.3); self.on("e1", "hardly", d=-.2); self.play(G.to("others", 1.), run_time=1.6); self.on("e1", "that", 1, d=-.3)
        S["w"] = [sprite(x, 44, "#9AA5BD") for x in WORDS]; K = Painted(know, a=.85); s = VGroup(RoundedRectangle(width=12.4, height=1.7, corner_radius=.25, stroke_color=GOLD, stroke_width=3, fill_color=PANEL, fill_opacity=.97).move_to([0, 0, 0]), label("The cat chased the ferret.", 0, -.20, 62, INK, "BOLD")).set_z_index(24); self.swap([G, p], [K, s], t=.45); self.on("e1", "nothing", d=-.3); self.play(K.to("a", .30), run_time=1.2); self.finish(END)
