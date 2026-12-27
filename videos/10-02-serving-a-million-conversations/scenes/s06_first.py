"""10.2, scene 6: the same first page, kept nine times and then once."""
from kit import *

T = dict(a1=0.5, b1=18.4, c1=25.6, d1=31.5, e1=39.4, f1=46.7)
END = 59.6
MUSIC = [(0, .45), (12, .3), (15, .05), (18, .2), (19, .6), (31, .4), (39, .65), (47, .45), (58, .4)]
ON9 = [int(k) for k in LOG["pages"]["log"][0]["on"]]; ON14 = [int(k) for k in LOG["shared"]["log"][0]["on"]]
TW, RH = 1.24, .80


def chats(m, c, v):
    """Nine chats as strips of tiles: four words of instructions, then the question. same: the instructions light up. stack: the nine first pages slide onto each other."""
    for i, ch in enumerate(ON9):
        y = 3.25 - i * RH; k = hue(ch); a = clip(v["come"] * 2 - i / 9); st = ease(0, 1, v["stack"] * 1.5 - .5 * i / 9)
        for q in range(4 + QUESTION[ch]):
            x = -6.05 + q * TW + (.35 if q > 3 else 0); L = v["same"] * (q < 4); yy = y + (0 - y) * st if q < 4 else y; fade = 1 - .85 * v["stack"] if q > 3 else 1.; X = x + (1 - ease(0, 1, a)) * 8; box(c, X, yy, TW * .93, RH * .86, k * (.45 + .55 * L) if q < 4 else k * .82, a * fade, .1, INK if q < 4 else None, .05 * L + .001, L * a)
            if q > 3: line(c, [(X - .36, yy), (X + .36 - .3 * U[(ch * 9 + q) % 400, 0], yy)], .11, DARK, .45 * a * fade)


def night(m, c, v):
    """Who may look at whom: rows look at columns. The first four rows are the instructions. rows: how many are there. q: dark part is stressed."""
    n, s = 10, .73; X0, Y1 = -6.8, 3.65; t = m.time
    for r in range(n):
        a = clip(v["rows"] - r)
        if a <= 0: continue
        for q in range(n):
            x, y = X0 + (q + .5) * s, Y1 - (r + .5) * s
            if q <= r: on = r < 4; w = .5 + .5 * np.sin(2.2 * t + r * 1.3 + q); box(c, x, y, s * .9, s * .9, (rgb("#F3EFE2") if on else hue(1)) * (.62 + .30 * w), a, .07)
            else: box(c, x, y, s * .9, s * .9, "#0A0C12", a, .07, "#2C3344", .02)
    g = v["frame"]; box(c, X0 + 2 * s, Y1 - 2 * s, 4 * s + .08, 4 * s + .08, None, g, .08, GOLD, .08)
    for i, ch in enumerate(ON9):
        u = clip(v["pile"] * 1.6 - .6 * i / 9); y = 3.15 - i * .78; e = ease(0, 1, u); x = 3.72; Y = y * (1 - e)
        for q in range(4): z = mix(hue(ch), rgb("#F3EFE2"), e); note(c, x + (q - 1.5) * (1.44 + .04 * e), Y, 1.40 + .08 * e, .76 + 1.0 * e, z, clip(v["pages"] * 2 - i / 9))
    if v["pile"] > .98: box(c, 3.72, 0, 6.0, 2.05, None, 1., .15, GOLD, .08); glow(c, 3.65, 0, 3.6, GOLD, .16 + .05 * np.sin(4 * t))


def shared(m, c, v):
    """The wall with one page for the instructions. The chats on board hold threads to it. n: how many. Names in ON14's order."""
    P = Place(1.62, 0, .84, .86); slots(c, P, 1., 1.); now = v["now"]; notes(c, P, "shared", now); hx, hy = P.page(0); hx -= 2 * P.w
    if v["n"] > 0:
        box(c, *P.page(0), 4 * P.w, P.h, None, 1., .1, GOLD, .09); glow(c, *P.page(0), 2.2, GOLD, .22)
        for i, ch in enumerate(ON14):
            a = clip(v["n"] - i)
            if a <= 0: continue
            x, y = -6.35 + (i % 2) * 1.02, 3.02 - (i // 2) * 1.0; line(c, [(x + .3 + (hx - x - .3) * s, y + (hy - y) * (s * s * (3 - 2 * s))) for s in np.linspace(0, a, 24)], .05, GOLD, .55 * a); person(c, x, y - .42, .62, hue(ch), a, m.time + i, .7)


def named(m, c, v):
    """Two chats with the same instructions. In the lower one, a name comes first. name: 0 to 1. turn: how many notes behind it have changed."""
    for r in range(2):
        y0 = 1.75 - 3.55 * r; sh = 1.5 * v["name"] * r
        if r and v["name"] > 0: X = -5.85; g = ease(0, 1, v["name"]); box(c, X, y0 + 4 * (1 - g), 1.42, 1.15, WRONG, g, .14); note(c, X, y0 - 1.25, 1.42, .95, rgb(WRONG) * .9, g * (v["turn"] > .1))
        for q in range(8 - r):
            x = -5.85 + sh + q * 1.62 + .15 * (q > 3); 
            if x > 7.3: continue
            ch = clip(v["turn"] - 1 - q) * r; k = mix(rgb("#F3EFE2"), hue([4, 0][r]), 0 if q < 4 else 1); k2 = mix(k, rgb(WRONG) * .62 + .12, ch); box(c, x, y0, 1.48, 1.15, k * .82, 1., .14); note(c, x, y0 - 1.25 + .16 * np.sin(PI * ch), 1.48, .95, k2)
            if q > 3: line(c, [(x - .42, y0), (x + .40, y0)], .13, DARK, .45)
    if v["link"] > 0:
        for q in range(4):
            a = v["link"] * (1 - clip(v["turn"] - q)); x = -5.85 + q * 1.62; line(c, [(x, .02), (x + 1.5 * v["name"], -1.15)], .07, GOLD, a)


def pack(m, c, v):
    w, h = 13.2 / 19, .36; strip(c, "pages", -6.6, 2.45, w, h, 99., "shared", v["m"], t=m.time); X = -6.6 + 15 * w; line(c, [(X, 2.6), (X, -2.75)], .05, INK, ease(.9, 1, v["m"]))
def reading(m, c, v):
    """Words to read: 147, of which 80 are copies of the instructions; all but four of those go."""
    for i in range(147):
        x, y = -6.44 + (i % 21) * .644, 2.30 - (i // 21) * .84; f_ = ease(0, 1, v["fill"]); sz = 1. if i >= 71 else 1 + .72 * f_; x, y = (x, y) if i >= 71 else mix((x, y), (-6.05 + (i % 12) * 1.10, 2.12 - (i // 12) * .99), f_); cp = i >= 67; g = clip(v["go"] * 2.2 - 1.2 * (i - 71) / 76) if i >= 71 else 0.
        box(c, x, y - 2.5 * g * g, .56 * sz, .68 * (1 + .36 * (sz - 1) / .72), (rgb("#F3EFE2") * .9 if cp else hue((i // 4) % 8)), 1 - g, .08); line(c, [(x - .16 * sz, y - 2.5 * g * g), (x + .16 * sz, y - 2.5 * g * g)], .07 * sz, DARK, .5 * (1 - g))
        if g > 0: box(c, x, y, .56, .62, None, .6 * g * (1 - f_), .08, "#3A4154", .03)


LONG = [c_ for p in (1, 5, 6, 10, 14, 15, 19, 22) for c_ in range(4 * p, 4 * p + 4)]
def comeback(m, c, v):
    """A long chat leaves, its pages wait dimmed, and a new question brings them back. ask: the new question comes in; lit: all old pages at once."""
    P = Place(1.42, 0, .86, .86); slots(c, P, 1., 1., .5 * v["lit"] * (1 - v["lit"]) * 4); k = hue(2); other = [q for q in range(96) if q not in LONG]
    for q in other:
        if U[q % 400, 0] < .72 and (q // 4) % 5 != 3: x, y = P.at(q); note(c, x, y, P.w, P.h, hue(3 + (q // 4 * 5) % 5), .30)
    for q in LONG: x, y = P.at(q); L = v["lit"]; note(c, x, y, P.w, P.h, k, .22 + .78 * max(1 - v["gone"], L), .8 * L * (1 - v["rest"])); glow(c, x, y, .8, k, .22 * L * (1 - v["rest"]))
    x = -5.55 - 4 * v["gone"] * (1 - v["ask"]); window(c, x, .3, 2.5, 5.2, k, 1., m.time, 9, 4)
    if v["ask"] > 0: box(c, -5.55, -3.2, 2.5, .8, k, v["ask"], .15); line(c, [(-6.4, -3.2), (-4.9, -3.2)], .12, DARK, .6 * v["ask"])
def already(m, c, v):
    """A thousand tiles of text; 563 of them had been read before."""
    for i in range(int(1000 * v["come"])):
        x, y = -6.66 + (i % 50) * .272, 2.40 - (i // 50) * .272; old = i < 563; g = clip(v["seen"] * 1100 / 200 - i / 200) if old else 0.; c.rectangle(x - .115, y - .115, .23, .23); ink(c, mix(rgb("#D9DCE4"), rgb("#4A4530"), g) if old else rgb("#D9DCE4"), 1.); c.fill()


class First(S):
    T, sid = T, "s06_first"
    def construct(self):
        A = Painted(chats, come=0., same=0., stack=0.); self.add(A); self.play(A.to("a", 1.), A.to("come", .8, rate_func=linear), run_time=.25); self.play(A.to("come", 2., rate_func=linear), run_time=1.6); il = tag(); self.play(FadeIn(il), run_time=.2); self.on("a1", "company", d=-.2)
        W = VGroup(*[label(w, -6.05 + q * TW, 3.25 - i * RH - .08, 25, "#12141C").set_z_index(5) for i in range(9) for q, w in enumerate(("Be", "kind", "and", "brief"))]); self.play(LaggedStart(*[FadeIn(VGroup(*W[4 * i:4 * i + 4])) for i in range(9)], lag_ratio=.12), run_time=1.4); self.on("a1", "but", d=-.1); self.play(A.to("same", 1.), run_time=.5); self.on("a1", "really", d=-.6); self.play(A.to("same", .35), run_time=.4); self.play(A.to("same", 1.), run_time=.5)
        # ---- they are
        self.until(T["b1"] - .75); N = Painted(night, rows=0., frame=0., pages=0., pile=0.); self.swap([A, W, il], [N], t=.5); self.play(N.to("rows", 4., rate_func=linear), N.to("pages", 2., rate_func=linear), run_time=.8); self.on("b1", "never", d=-.3); self.play(N.to("rows", 10., rate_func=linear), run_time=1.6); self.on("b1", "notes", d=-.1); self.play(N.to("frame", 1.), run_time=.4); self.on("b1", "finished", d=-.1); self.play(N.to("pile", 1., rate_func=linear), run_time=2.0)
        # ---- one page
        self.until(T["c1"] - .3); P = Painted(shared, now=.95, n=0.); self.swap([N], [P], t=.5); self.on("c1", "single", d=-.2); self.play(P.to("n", 9., rate_func=linear), run_time=1.6); self.play(P.to("n", 14., rate_func=linear), run_time=1.2)
        # ---- a name in front
        self.until(T["d1"] - .3); R = Painted(named, name=0., turn=0., link=1.); self.swap([P], [R], t=.5); xs = [-5.85 + q * 1.62 for q in range(4)]; w1 = VGroup(*[label(w, x, 1.64, 32, "#12141C").set_z_index(5) for w, x in zip(("Be", "kind", "and", "brief"), xs)]); w2 = VGroup(*[label(w, x, -1.91, 32, "#12141C").set_z_index(5) for w, x in zip(("Be", "kind", "and", "brief"), xs)]); h = big("prefix caching", 0, 3.2, 44); self.play(FadeIn(w1), FadeIn(w2), FadeIn(h), run_time=.3)
        self.on("d1", "put", d=-.1); self.play(R.to("name", 1.), w2.animate.shift(RIGHT * 1.5), run_time=.8); an = label("Ana:", -5.85, -1.91, 34, "#12141C").set_z_index(6); self.play(FadeIn(an), run_time=.2); self.on("d1", "every", d=-.1); self.play(R.to("turn", 9., rate_func=linear), run_time=2.4)
        # ---- 19 becomes 15, 147 becomes 71
        self.until(T["e1"] - .35); K = Painted(pack, m=0.); self.swap([R, w1, w2, an, h], [K], t=.5); il = tag(); n = big("19 trips", 4.5, 2.98, 76); self.play(FadeIn(n), FadeIn(il), run_time=.2); self.play(K.to("m", 1., rate_func=linear), run_time=self.left("e1", "15", d=-.1)); self.play(FadeOut(n), run_time=.1); n = big("15 trips", 4.5, 2.98, 76); self.play(FadeIn(n, scale=1.1), run_time=.3); self.on("e1", "chip", d=-.35)
        D = Painted(reading, go=0., fill=0.); self.swap([K, n], [D], t=.4); n = big("147 words to read", 0, 3.0, 64); self.play(FadeIn(n), run_time=.2); self.play(D.to("go", 1., rate_func=linear), run_time=.8); self.play(FadeOut(n), run_time=.12); n2 = big("71 words to read", 0, 3.0, 64); self.play(FadeIn(n2), D.to("fill", 1.), run_time=.45)
        # ---- back to a long chat
        self.until(T["f1"] + .15); C = Painted(comeback, gone=0., ask=0., lit=0., rest=0.); self.swap([D, n2, il], [C], t=.45); self.play(C.to("gone", 1.), run_time=.55); self.on("f1", "come", d=-.2); self.play(C.to("ask", 1.), run_time=.6); self.on("f1", "1", d=-.1); self.play(C.to("lit", 1.), run_time=.4); self.play(C.to("rest", 1.), run_time=1.2); self.on("f1", "on", d=-.3)
        Y = Painted(already, seen=0., come=.45); self.swap([C], [Y], t=.45); s = src("Said by DeepSeek, 27 to 28 February 2025"); self.play(FadeIn(s), Y.to("come", 1., rate_func=linear), run_time=2.4); self.on("f1", "more", 2, d=-.2); self.play(Y.to("seen", 1., rate_func=linear), run_time=2.6); n = big("56.3% had been read before", 0, 2.95, 64, GOLD); self.play(FadeIn(n), run_time=.35); self.close(END)
