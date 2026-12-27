"""10.2, scene 4: the wall, full and two thirds empty."""
from kit import *

T = dict(a1=0.5, b1=16.8, b2=28.8, c1=34.4, d1=39.9, e1=46.3, f1=62.4)
END = 78.5
MUSIC = [(0, .5), (9, .65), (16, .4), (29, .55), (34, .25), (36.8, 0), (39.4, 0), (40, .65), (46, .4), (61, .45), (70, .6), (77, .4)]
SHELF = (4.05, 0., 5.6, 7.0)
L0 = [8, 7, 10, 9]


def luggage(m, c, v):
    """A crowd with their notes, and the memory of the chip: the model fills most of it. zoom: into the room that's left."""
    t = m.time; z = 1 + 1.147 * v["zoom"]; c.save(); c.scale(z, z); c.translate(-3.55 * ease(0, 1, v["zoom"]), 2.02 * ease(0, 1, v["zoom"]))
    box(c, 3.55, 0, 6.3, 7.3, "#171B26", 1., .18, "#A7AFC2", .06)
    for q in range(12): box(c, .95 + (q % 6) * 1.04, 2.68 - (q // 6) * 1.80, .92, 1.66, "#A9B1C4", 1., .08); [line(c, [(.95 + (q % 6) * 1.04 - .32, 2.68 - (q // 6) * 1.80 - .6 + u * .3), (.95 + (q % 6) * 1.04 + .32, 2.68 - (q // 6) * 1.80 - .6 + u * .3)], .05, "#12141C", .35) for u in range(5)]
    P = Place(3.55, -2.02, .475, .40); slots(c, P, 1.); c.restore(); f = 1 - v["zoom"] * 3
    if f > 0:
        for i in range(48):
            r, q = i // 8, i % 8; X = -6.55 + q * .83 + .44 * (r % 2) + .09 * np.sin(.7 * t + i); Y = 2.35 - r * 1.22; g = clip(v["come"] * 2.2 - .02 * i - .1 * r); X -= 9 * (1 - ease(0, 1, g)) * (1 if r % 2 else 1)
            if X > 0: continue
            person(c, X, Y, .52, hue(i % 20), f, t + i, .7); n = v["bag"] * (2 + i * 7 % 4)
            for u in range(int(np.ceil(n))): note(c, X + .36, Y + .10 + u * .17, .36, .19, hue(i % 20), f * clip(n - u))


def one(m, c, v):
    """The wall, and notes falling in: some read, some written."""
    slots(c, FULL, 1.); t = v["n"]
    for i in range(17):
        g = clip(t - i); col = hue(2)
        if g <= 0: continue
        x, y = FULL.at(i); note(c, x, y + (1 - g * g) * 7 * (1 if i < 10 else 1), FULL.w, FULL.h, col, 1., 0.)


def reserve(m, c, v):
    """Chats arrive as outlines of 24 cells. n: how many have landed. knock: the fifth bounces off. bare: outlines gone, empty cells hatched."""
    P = FULL; slots(c, P, 1.)
    for i in range(4):
        g = clip(v["n"] - i); 
        if g <= 0: continue
        y0 = P.y + (3 - 2 * i) * P.h; Y = y0 + (1 - g * g) * 9 if g < 1 else y0; k = hue(i); G_ = v["big"] if i == 0 else 1.; W = (8.05 + (1 - G_) * v["ask"] * (2. + 1.9 * np.sin(2.6 * m.time)) + 3.95 * G_) * P.w - .05; H = (1 + G_) * P.h - .05
        box(c, P.x - 6 * P.w + .025 + W / 2, Y + P.h - .025 - H / 2, W, H, k * .30, .85 * (1 - v["bare"]), .12, k, .075 * (1 + .22 * np.sin(2.4 * m.time - i)), 1 - v["bare"])
        for q in range(L0[i]): x, y = P.at(24 * i + q); note(c, x, y + Y - y0, P.w, P.h, k)
    if v["bare"] > 0: empties(c, P, "stops", .9, v["bare"])
    if v["knock"] > 0:
        u = v["knock"]; Y = 5.4 - 1.5 * np.sin(PI * clip(u * 1.0)) ; k = hue(4); box(c, 0, Y, 12 * P.w - .05, 2 * P.h - .05, k * .30, .97, .12, k, .075); [note(c, P.at(q)[0], Y + .43, P.w, P.h, k) for q in range(9)]


SHOW = [("held", 20.4), ("wait", 13.3), ("never", 57.3), ("gap", 8.9)]; ORA = [("held", 38.2), ("wait", 25.2), ("gap", 36.6)]; VL = [("held", 96.3), ("gap", 3.7)]
def seg(c, kind, x0, x1, y, h, a=1., pulse=0.):
    X, w = (x0 + x1) / 2, x1 - x0
    if w < .01: return
    if kind == "held":
        box(c, X, y, w, h, "#7FE0D2", a, .05)
        for q in np.arange(x0 + .16, x1 - .05, .30): box(c, q, y, .07, h * .62, "#0F6F67", .8 * a, .02); box(c, q + .11, y, .07, h * .62, "#8459CF", .8 * a, .02)
    elif kind == "wait": box(c, X, y, w, h, "#5B6480", a, .05, "#A7AFC2", .03); [dot(c, q, y, .05, SOFT, a) for q in np.arange(x0 + .2, x1 - .1, .28)]
    elif kind == "never": hatch(c, X, y, w, h, a * (1 + .3 * pulse), gap=.30, lw=.06, r=.05, back=.24)
    else: box(c, X, y, w, h, "#0C0E14", a, .05, WRONG, .035, .75 * a); hatch(c, X, y, w, h, .45 * a * (1 + pulse), gap=.62, lw=.03, r=.05, back=.05)
def bar(c, parts, y, h, upto=100., a=1., pulse=None, p=0.):
    x, W = -6.7, 13.4; s = 0.
    for k, n in parts:
        e = min(s + n, upto)
        if e > s: seg(c, k, x + s / 100 * W + .015, x + e / 100 * W - .015, y, h, a, p if pulse == k else 0.)
        s += n
G = np.random.default_rng(12); _w = G.dirichlet(np.ones(9) * 5) * 63.4; _g = G.dirichlet(np.ones(9) * 1.6) * 36.6; _f = np.clip(G.normal(.6, .16, 9), .25, .95); _f = _f * 38.2 / (_f * _w).sum()
def bars(m, c, v):
    """Shares of the memory for notes, as wide as the frame. pieces: 1 shows the second bar as nine chats with gaps between them, 0 sorts it by kind."""
    p = .5 + .5 * np.sin(5 * m.time); mark = {0: None, 1: "held", 2: "wait", 3: "never"}[int(round(v["mark"]))]; bar(c, SHOW, .25 + 1.10 * v["up"], 2.9 - 1.15 * v["up"], v["one"], 1., mark, p); u = v["two"]
    if u > 0:
        y = -1.55; q = v["pieces"]; s = 0.; H, Wt, Gp = 0., 38.2, 63.4; k = .134; X = lambda z: -6.7 + z * k
        for i in range(9):
            h_, w_, g_ = _f[i] * _w[i], (1 - _f[i]) * _w[i], _g[i]; a = clip(u * 1.7 - i / 13)
            for kind, z, home, n in (("held", s, H, h_), ("wait", s + h_, Wt, w_), ("gap", s + h_ + w_, Gp, g_)): z = home + (z - home) * q; seg(c, kind, X(z) + .012, X(z + n) - .012, y, 1.75, a, p * (v["mark2"] == {"gap": 1, "wait": 2}.get(kind, 9)))
            s += h_ + w_ + g_; H += h_; Wt += w_; Gp += g_


class Wall(S):
    T, sid = T, "s04_wall"
    def construct(self):
        P = Painted(luggage, come=0., bag=0., zoom=0.); self.add(P); self.play(P.to("a", 1.), P.to("come", .5, rate_func=linear), run_time=.25); self.play(P.to("come", 1.6, rate_func=linear), run_time=2.0); self.on("a1", "everybody", d=-.1); self.play(P.to("bag", 1.), run_time=1.2); self.on("a1", "model", d=-1.0); l = card("the model", 3.55, 1.68, 40, INK, SOFT); self.play(FadeIn(l), run_time=.3); self.on("a1", "this", d=-.1); self.play(FadeOut(l), run_time=.2); self.play(P.to("zoom", 1.), run_time=1.3)
        O = Painted(one, n=0.); self.add(O); self.play(O.to("a", 1.), run_time=.25); self.remove(P); self.on("a1", "each", d=-.1); self.play(O.to("n", 9., rate_func=linear), run_time=self.left("a1", "written", d=-.3)); self.play(O.to("n", 17., rate_func=linear), run_time=1.1)
        # ---- a place for the longest
        self.until(T["b1"] - .1); R = Painted(reserve, n=.5, knock=0., bare=0., big=0., ask=0.); self.swap([O], [R], t=.4); il = tag(); q = big("how long?", 0, -2.6, 64); self.play(R.to("n", 1., rate_func=linear), run_time=.5); self.on("b1", "nobody", d=-.1); self.play(FadeIn(q), R.to("ask", 1.), run_time=.5); self.on("b1", "1", 2, d=-.2); self.play(FadeOut(q), run_time=.3);         self.on("b1", "aside", d=-.2); self.play(R.to("big", 1.), run_time=1.1); self.on("b2", "24", d=-.1); n = big("24 cells", 0, 2.13, 46, INK).move_to([0, 2.13, 0]); self.play(FadeIn(n), run_time=.35); self.on("b2", "4", d=-.25); self.play(FadeOut(n), run_time=.2); self.play(R.to("n", 4., rate_func=linear), run_time=1.7); self.play(R.to("knock", 1., rate_func=linear), run_time=1.3); R.set(knock=0.)
        self.on("c1", d=0); self.wait(.1); self.until(T["d1"] - .05); self.play(R.to("bare", 1.), run_time=.4); self.on("d1", "34", d=0); 
        n = big("34 of 96", 0, -1.29, 58).move_to([0, -1.29, 0]); n = VGroup(RoundedRectangle(width=n.width + .7, height=n.height + .30, corner_radius=.2, stroke_width=3, stroke_color=INK, fill_color=BG, fill_opacity=.94).move_to(n), n).set_z_index(24); self.play(FadeIn(n, scale=1.1), run_time=.35)
        # ---- the paper
        self.until(T["e1"] - .4); B = Painted(bars, up=0., one=8., two=0., pieces=1., mark=0., mark2=0.); self.swap([R, n], [B], t=.5); s = src("Kwon et al. 2023, Figure 2, with their own rebuild of Orca"); h1 = left("the longest space for everybody", -6.7, 2.25, 38); self.play(FadeIn(s), FadeIn(h1), run_time=.3); self.play(B.to("one", 100., rate_func=smooth), run_time=self.left("e1", "only", d=-.2))
        lab = lambda t, z, y, size=44, col=INK: big(t, -6.7 + 13.4 * z / 100, y, size, col)
        self.play(B.to("mark", 1.), run_time=.1); a1 = lab("20.4%", 10.2, -2.0, 60); a2 = lab("hold notes", 10.6, -2.68, 38, SOFT); self.play(FadeIn(a1), FadeIn(a2), run_time=.35); self.on("e1", "a", 2, d=-.1); B.set(mark=2.); a3 = lab("13.3%", 29.5, -2.0, 46); a4 = lab("still to come", 32.0, -2.68, 34, SOFT); self.play(FadeIn(a3), FadeIn(a4), run_time=.35); self.on("e1", "well", d=-.1); B.set(mark=3.); a5 = lab("57.3%", 62.4, -2.0, 60, WRONG); a6 = lab("never used", 62.4, -2.68, 40, SOFT); a7 = lab("8.9%", 94.6, -2.0, 42); a8 = lab("gaps", 94.6, -2.68, 38, SOFT); self.play(FadeIn(a5), FadeIn(a6), run_time=.35); self.play(FadeIn(a7), FadeIn(a8), run_time=.35)
        self.until(T["f1"] - .3); B.set(mark=0.); self.play(*[FadeOut(o) for o in (a1, a2, a3, a4, a5, a6, a7, a8)], run_time=.3); self.play(B.to("up", 1.), h1.animate.shift(UP * .33), run_time=.8); h2 = left("knows every length in advance", -6.7, -.45, 38); il = tag("the pieces: illustration", 6.7, -.32, RIGHT); self.on("f1", "suppose", d=-.1); self.play(FadeIn(h2), FadeIn(il), run_time=.3); self.play(B.to("two", 1., rate_func=linear), run_time=2.6); self.on("f1", "it", d=-.1); self.play(B.to("pieces", 0.), FadeOut(il), run_time=1.0)
        b1 = lab("38.2%", 18.0, -3.05, 50, GOLD); self.on("f1", "38", d=-.1); self.play(FadeIn(b1, scale=1.1), run_time=.35); self.on("f1", "pieces", d=-.1); B.set(mark2=1.); b2 = lab("36.6% gaps", 85.0, -3.05, 44); self.play(FadeIn(b2), run_time=.35); self.on("f1", "place", d=-.1); B.set(mark2=2.); b3 = lab("25.2% to come", 51.0, -3.05, 44); self.play(FadeIn(b3), run_time=.35); self.close(END)
