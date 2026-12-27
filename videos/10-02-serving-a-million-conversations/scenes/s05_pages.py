"""10.2, scene 5: pages. The raining wall is the shot to remember."""
from kit import *
from s04_wall import bar, SHOW, ORA, VL, L0

T = dict(a1=0.5, b1=15.6, c1=20.1, d1=32.0, e1=38.6, f1=59.0, g1=70.5)
END = 82.9
MUSIC = [(0, .4), (14, .5), (20, .6), (31, .35), (36.5, .1), (38.7, .3), (50.5, .6), (52, 1.), (59.5, .9), (61, .5), (72, .5), (78, .7), (84, .4)]


def atlas(m, c, v):
    """Left the fast store, right the drum. cut: into pages. go: pages travel. whole: one frame round both."""
    t = m.time; X, Y, w = -4.55, .55, 1.28; box(c, X, Y, 4.3, 5.4, "#171B26", 1., .2, "#FFE9B8", .07); glow(c, X, Y, 4.0, "#FFE9B8", .20)
    r = np.random.default_rng(2); q = v["cut"]; kinds = r.integers(0, 6, 12); turn = t * .9; cx, cy, R, H = 3.35, .35, 2.75, 2.35
    for i in range(12):
        x, y = X + (i % 3 - 1) * w, Y + (1.5 - i // 3) * w; box(c, x, y, w * (1 - .10 * q), w * (1 - .10 * q), hue(int(kinds[i])) * (.85 if i % 5 else .55), 1., .08 * q)
        for u in range(4): line(c, [(x - .4, y + .33 - u * .22), (x + .4, y + .33 - u * .22)], .05, DARK, .35)
    box(c, cx, cy, 2 * R, 2 * H, "#3A3F4E", 1., .05)
    for row in range(4):
        for i in range(16):
            an = (i / 16) * TAU + turn + row * .1; z = np.cos(an)
            if z <= .05: continue
            x = cx + R * np.sin(an); ww = R * TAU / 16 * z; k = hue(int((i * 5 + row * 3) % 8)); box(c, x, cy + (1.5 - row) * H / 2, max(.02, ww * (1 - .10 * q)), H / 2 * (1 - .10 * q), k * (.25 + .50 * z), 1., .06 * q)
    c.save(); c.translate(cx, cy + H); c.scale(1, .20); dot(c, 0, 0, R, "#6B7488"); dot(c, 0, 0, R * .35, "#2A3040"); c.restore(); c.save(); c.translate(cx, cy - H); c.scale(1, .20); ink(c, "#2A3040"); c.arc(0, 0, R, PI, TAU); c.fill(); c.restore()
    if v["go"] > 0:
        for j in range(5):
            u = (t * .55 + j / 5) % 1; back = j % 2; e = ease(0, 1, u); s = 1 - e if back else e; i = (int(t * .55 + j / 5) * 5 + j * 3) % 12; x0, y0 = X + (i % 3 - 1) * w, Y + (1.5 - i // 3) * w; x1, y1 = cx - .8 + .35 * j, cy + (1.5 - (i + j) % 4) * H / 2
            x, y = x0 + (x1 - x0) * s, y0 + (y1 - y0) * s + 1.1 * np.sin(PI * s); a = v["go"] * min(1, 6 * u, 6 * (1 - u)); glow(c, x, y, 1.1, INK, .25 * a); box(c, x, y, 1.15, 1.15, hue(int(kinds[i])), a, .1, INK, .05); [line(c, [(x - .36, y + .30 - q_ * .2), (x + .36, y + .30 - q_ * .2)], .05, DARK, .4 * a) for q_ in range(4)]
    if v["whole"] > 0: box(c, 0, .45, 13.9, 6.3, None, v["whole"], .3, INK, .08)
    if v["list"] > 0:
        for i in range(12):
            a = clip(v["list"] * 1.8 - i / 15); x = -5.9 + i * 1.07; on = .5 + .5 * np.sin(3 * t + i * 2) > .75; box(c, x, -3.3, .95, .62, "#F3E7CB" if not on else "#FFFFFF", a, .06); box(c, x - .24, -3.3, .30, .36, hue(int(kinds[i])), a, .05); line(c, [(x + .02, -3.3), (x + .28, -3.3)], .05, DARK, a); line(c, [(x + .18, -3.22), (x + .30, -3.3), (x + .18, -3.38)], .05, DARK, a)


def cutting(m, c, v):
    """The four outlines burst, and lines cut the wall into pages."""
    P = FULL; slots(c, P, 1., v["cut"])
    for i in range(4):
        k = hue(i); b = v["burst"]; y0 = P.y + (3 - 2 * i) * P.h; box(c, P.x, y0, 12 * P.w - .05 + b * 1.6, 2 * P.h - .05 + b * .8, k * .30, .85 * (1 - b), .12, k, .075, 1 - b)
        for q in range(L0[i]): x, y = P.at(24 * i + q); note(c, x, y, P.w, P.h, k)


def rain(m, c, v):
    """The wall with pages. now: trips so far. one: only that chat keeps its light. rest: the unused rest of a page is hatched. half: the wall makes room for a list at the left. ask: the query travels; back: the values return."""
    h = v["half"]; P = Place(1.42 * h, 0, 1.02 - .20 * h, .86); now = v["now"]; b = beat(now) * v["beat"]; 
    if b > .02: glow(c, P.x, 0, 8.6, INK, .30 * b)
    slots(c, P, 1., 1., .55 * b); ch = int(round(v["one"])); pg = pages_of("pages", ch, int(now)) if v["dim"] > 0 or v["mark"] > 0 or h > 0 else []; hx, hy = -6.05, -2.75
    def lit(cell, who, i): return 0. if who != ch or v["ask"] <= 0 else clip(v["ask"] * 6 - 2 - .5 * pg.index(cell // 4) - .2 * (cell % 4)) * (1 - v["back"] * .6) if cell // 4 in pg else 0.
    notes(c, P, "pages", now, 1., (ch,), .86 * v["dim"], lit)
    if v["rest"] > 0:
        full = {q[0] for q in CELLS["pages"] if q[2] <= int(now) < q[3]}; took = {q // 4 for q in full}
        for q in range(96):
            if q not in full and q // 4 in took: x, y = P.at(q); hatch(c, x, y, P.w * .88, P.h * .88, v["rest"], gap=.2, lw=.04)
    if v["mark"] > 0:
        for p in pg: x, y = P.page(p); box(c, x, y, 4 * P.w * .985, P.h * .98, None, v["mark"], .1, INK, .075)
    if h > .5:
        L = v["list"]
        for i, p in enumerate(pg):
            a = clip(L * (len(pg) + 1) - i); y = 2.75 - i * 1.02; x, yy = P.page(p); X = x - 2 * P.w; line(c, [(-4.66 + (X + 4.66) * s, y + (yy - y) * (s * s * (3 - 2 * s))) for s in np.linspace(0, a, 24)], .06, SOFT, .85 * a * (1 - .75 * min(1, v["ask"] * 3))); box(c, -5.72, y, 2.12, .86, hue(ch), a, .1)
        A = v["ask"]
        if A > 0:
            s1 = clip(A * 3); glow(c, hx, hy, 1.0, ORANGE_, .5 * s1); box(c, hx, hy, 1.3, .86, hue(ch) * .6 + .4, s1, .12, ORANGE_, .07)
            for i, p in enumerate(pg):
                x, y = P.page(p); X = x - 2 * P.w; g = clip(A * 6 - 1.2 - .5 * i) 
                line(c, [(hx + .7 + (X - hx - .7) * s, hy + (y - hy) * (s * s * (3 - 2 * s))) for s in np.linspace(0, g, 24)], .10, ORANGE_, .9 * (1 - .7 * v["back"]))
                if v["back"] > 0:
                    for q in range(4):
                        u = clip(v["back"] * 2.2 - .22 * i - .10 * q)
                        if 0 < u < 1: s = 1 - u; xx, y2 = X + .3 + q * P.w, y; box(c, hx + .4 + (xx - hx - .4) * s, hy + (y2 - hy) * (s * s * (3 - 2 * s)), .30, .30, VIOLET, 1., .05); glow(c, hx + .4 + (xx - hx - .4) * s, hy + (y2 - hy) * (s * s * (3 - 2 * s)), .5, VIOLET, .4)
            f = clip(v["back"] * 1.3 - .3); box(c, hx, hy, .85 * f + .001, .46, VIOLET, f, .06)


def two(m, c, v):
    """The first trip twice: four chats, and nine."""
    A, B = Place(-3.48, .2, .54, .70), Place(3.48, .2, .54, .70); n = v["n"]
    slots(c, A); slots(c, B, 1., 1.)
    for i in range(4): k = hue(i); box(c, A.x, A.y + (3 - 2 * i) * A.h, 12 * A.w - .04, 2 * A.h - .04, k * .30, .85, .08, k, .05)
    notes(c, A, "stops", min(n, .99)); notes(c, B, "pages", min(n, .99))


def pack(m, c, v):
    w, h = 13.2 / (29 - 10 * v["zoom"]), .60; strip(c, "stops", -6.6, 2.45, w, h, 99., "pages", v["m"], t=m.time); X = -6.6 + 19 * w; line(c, [(X, 2.6), (X, -3.05)], .05, INK, ease(.9, 1, v["m"]))


def three(m, c, v):
    """The bars of the paper once more, with the third."""
    bar(c, SHOW, 2.25, 1.15, 100. * v["one"]); bar(c, ORA, .05, 1.15, 100. * v["one"]); bar(c, VL, -2.15, 1.15, 100. * v["new"])


class Pages(S):
    T, sid = T, "s05_pages"
    def construct(self):
        A = Painted(atlas, cut=0., go=0., whole=0., list=0.); self.add(A); s = src("Atlas computer, Manchester. Drawing, not to scale"); self.play(A.to("a", 1.), FadeIn(s), run_time=.25); a1, a2 = big("small and fast", -4.55, -2.95, 34), big("large and slow", 3.35, -2.95, 34); self.on("a1", "small", d=-.1); self.play(FadeIn(a1), run_time=.3); self.on("a1", "large", d=-.1); self.play(FadeIn(a2), run_time=.3); self.on("a1", "look", d=-.1); self.play(FadeOut(a1), FadeOut(a2), A.to("whole", 1.), run_time=.6); self.on("a1", "cut", d=-.1); self.play(A.to("cut", 1.), run_time=.6); self.on("a1", "put", d=-.1); self.play(A.to("go", 1.), run_time=.5); self.on("a1", "kept", d=-.1); self.play(A.to("list", 1.), FadeOut(s), run_time=1.)
        # ---- our wall
        self.until(T["b1"] - .3); C = Painted(cutting, cut=0., burst=0.); self.swap([A], [C], t=.5); self.on("b1", "cut", d=-.1); self.play(C.to("cut", 1., rate_func=linear), run_time=1.4); self.on("b1", "stop", d=-.1); self.play(C.to("burst", 1.), run_time=.6)
        base = dict(now=0., one=2., dim=0., rest=0., mark=0., half=0., list=0., ask=0., back=0., beat=0.); R = Painted(rain, **base); self.until(T["c1"] - .45); self.swap([C], [R], t=.4); il = tag(); self.play(R.to("now", .95, rate_func=linear), run_time=1.0); self.play(R.to("mark", 1.), run_time=.3); self.play(R.to("now", 3.95, rate_func=linear), run_time=self.left("c1", "so", d=0)); self.play(R.to("mark", 0.), R.to("rest", 1.), run_time=.5); self.on("c1", "and", d=-.3); self.play(R.to("rest", 0.), run_time=.3); self.play(R.to("now", 7.6, rate_func=linear), run_time=self.left("d1", d=-.3))
        # ---- scattered
        self.play(R.to("dim", 1.), R.to("half", 1.), run_time=.9); self.play(R.to("list", 1., rate_func=linear), run_time=1.7); pg = pages_of("pages", 2, 7); N = VGroup(*[label(f"page {p + 1}", -5.72, 2.75 - i * 1.02 - .14, 37, "#12141C").set_z_index(20) for i, p in enumerate(pg)]); self.play(FadeIn(N), run_time=.3)
        # ---- one question to all pages
        self.on("e1", "new", d=-.3); self.play(R.to("ask", 1., rate_func=linear), run_time=self.left("e1", "adds", d=-.2)); self.play(R.to("back", 1., rate_func=linear), run_time=2.4)
        # ---- the rain
        t0 = T["e1"] + 11.84 + .1; self.until(t0 - .1); W = Painted(rain, **(base | dict(beat=1.))); self.swap([R, N], [W], t=.5); end = self.t("f1", d=-.45); self.play(W.to("now", 11.9, rate_func=linear), run_time=end - self.renderer.time)
        # ---- four, nine
        D = Painted(two, n=.0); self.swap([W], [D], t=.45); self.play(D.to("n", .99, rate_func=linear), run_time=1.2); n1, n2 = big("4 on the first trip", -3.55, -3.35, 38), big("9 on the first trip", 3.55, -3.35, 38); self.play(FadeIn(n1), FadeIn(n2), run_time=.3); self.on("f1", "and", d=-.1)
        K = Painted(pack, m=0., zoom=0.); self.swap([D, n1, n2], [K], t=.45); n = big("29 trips", 4.5, 2.98, 76); self.play(FadeIn(n), run_time=.2); self.play(K.to("m", 1., rate_func=linear), FadeOut(n), run_time=1.6); n = big("19 trips instead of 29", 1.75, 2.98, 72); self.play(FadeIn(n), FadeIn(il), K.to("zoom", 1.), run_time=.9)
        # ---- the paper
        self.until(T["g1"] - .4); Q = Painted(three, one=1., new=0.); self.swap([K, n, il], [Q], t=.5); s = src("Kwon et al. 2023, Figure 2 and Section 6.2, own rebuild of Orca"); h = [left(t, -6.7, y, 34) for t, y in (("the longest space for everybody: 20.4%", 3.05), ("knows every length: 38.2%", .85), ("pages", -1.35))]; self.play(*[FadeIn(o) for o in h], FadeIn(s), run_time=.3); self.play(Q.to("new", 1., rate_func=smooth), run_time=self.left("g1", "96", d=.2)); h2 = left("pages: 96.3%", -6.7, -1.35, 34, GOLD); self.play(FadeOut(h[2]), run_time=.1); self.play(FadeIn(h2), run_time=.25)
        self.on("g1", "theirs", d=-.1); x = big("1.7 to 8 × as many requests", 3.0, -3.28, 40); self.play(FadeOut(s), run_time=.2); self.play(FadeIn(x), run_time=.35); self.close(END)
