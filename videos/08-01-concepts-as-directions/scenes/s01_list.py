"""8.1, scene 1: eight moves, a board, and a model that has only read lists. Li et al. 2022."""
from kit import *

T = dict(a1=0.4, b1=9.8, c1=17.8, d1=37.6)
END = 46.8
MUSIC = [(0, .5), (9, .4), (17, .5), (36, .6), (44, .7)]


S = {}        # pictures of text, made in construct()
def table(m, c, v): board(c, BX, BY, BS, v["g"], 1., t=m.time, legal={q: clip(v["r"] * 5 - i) for i, q in enumerate(BEFORE)})
RAIN = np.random.default_rng(3); LANES = 11; SHIFT = RAIN.uniform(0, 30, LANES); PACE = RAIN.uniform(1.5, 3.2, LANES) * np.where(np.arange(LANES) % 2, 1, -1); PICK = RAIN.integers(0, 60, (LANES, 64))
def rain(m, c, v):
    for k in range(LANES):
        y = 3.55 - 7.1 * k / (LANES - 1); near = .55 + .45 * abs(np.sin(2.1 * k)); u = (SHIFT[k] + PACE[k] * m.time) % (64 * 1.12)
        for j in range(64):
            x = (j * 1.12 + u) % (64 * 1.12) - 8
            if x < 8: stamp(c, S["names"][PICK[k, j]], x, y, v["rain"] * near * .62 * clip((abs(x) - 1.5) / 1.2))
    tower(m, c, 0, -3.3, 6.6, 3.3, a=1., lit=1.)
def ten(m, c, v):
    """Ten thousand choices, one of them red."""
    c.set_source_surface(S["dots"][0], 0, 0); c.save(); c.translate(-7.0, 3.55); c.scale(14 / S["dots"][0].get_width(), -7.1 / S["dots"][0].get_height()); c.set_source_surface(S["dots"][0], 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    x, y = S["dots"][1]; p = .5 + .5 * np.sin(4 * m.time); glow(c, x, y, .5 + 1.2 * v["red"], WRONG, .9 * v["red"]); disc(c, x, y, .045 + .10 * v["red"], WRONG, v["red"]); ink(c, WRONG, v["red"]); c.set_line_width(.05); c.new_sub_path(); c.arc(x, y, .55 + .07 * p, 0, 7); c.stroke()
def field():
    z = 270; W, H = 14 * z // 2, int(7.1 * z / 2); f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(f); c.scale(z / 2, z / 2)
    for i in range(125):
        for j in range(80): b = .55 + .35 * ((i * 37 + j * 91) % 17) / 17; c.set_source_rgba(b, b, b * 1.05, 1); c.arc(.056 + i * .112, .044 + j * .0888, .026, 0, 7); c.fill()
    f.flush(); i, j = 88, 26; return f, (-7 + .056 + i * .112, 3.55 - .044 - j * .0888)
def inside(m, c, v):
    z = v["zz"]; tower(m, c, 0, -3.3 - 3.2 * z, 6.6 + 6.4 * z, 3.3 + 9.5 * z, river=.34 + .22 * z); g = v["b"]
    if g > .01: board(c, 0, .55, 5.6, 0., g * (.55 + .30 * np.sin(1.8 * m.time)), inner=True, drop={}, grid=1.)


class List(VoiceScene):
    T, sid = T, "s01_list"
    def construct(self):
        X = [(x, y) for y in (2.45, 0, -2.45) for x in (-.55, 2.45, 5.45)]; ts = VGroup(*[tile(s, x, y, 2.75, 2.2, 88) for s, (x, y) in zip(MOVES8, X)]); last = tile("", *X[8], 2.75, 2.2, 52, GOLD); q = big("?", *X[8], 130, GOLD); K = Painted(lambda m, c, v: (glow(c, -4.5, -.7, 3.4 * v["k"], "#5A6B96", .6 * v["k"]), coin(c, -4.5, -.7, 1.6 * v["k"] + .001, 0, v["k"])), k=0.)
        ab = VGroup(big("a board", -4.5, .55, 72), big("game", -4.5, -.55, 72)); self.go(FadeIn(ab), t=.3)
        for k in range(8): self.until(.42 + .47 * k); self.play(FadeIn(ts[k], shift=DOWN * .9), run_time=.36)
        self.on("a1", "fellow", d=-.1); name = big("Othello", -4.5, 2.45, 84); self.go(FadeOut(ab), t=.25); self.go(FadeIn(name)); self.on("a1", "black", d=-.1); nx = big("black is next", -4.5, -3.0, 50, INK); self.add(K); self.play(K.to("k", 1.), FadeIn(last), FadeIn(nx), run_time=.5); self.on("a1", "where", d=-.1); self.go(FadeIn(q, scale=.5))
        for _ in range(2): self.play(q.animate(rate_func=there_and_back).scale(1.3), run_time=.7)
        self.on("b1", "know", d=-.1); self.play(LaggedStart(*[t.animate(rate_func=there_and_back).scale(1.06) for t in ts], lag_ratio=.25), run_time=2.2)
        # ---- a board
        self.on("b1", "probably", d=-.4)
        B = Painted(table, g=0., r=0.); co = coords(BX, BY, BS, size=28); G = moves(); self.play(*[FadeOut(z) for z in (name, nx, last, q, K)], *[Transform(a, b) for a, b in zip(ts, G)], run_time=.6); self.go(FadeIn(B), FadeIn(co), t=.35)
        for k in range(8): self.play(B.to("g", k + 1., rate_func=linear), *lit(ts[k]), *(lit(ts[k - 1], INK) if k else []), run_time=.36)
        self.play(B.to("r", 1., rate_func=linear), *lit(ts[7], INK), run_time=.4); self.until(self.T["c1"] - .1)
        # ---- the model
        S["names"] = [sprite(f"{a}{b}", 34, SOFT) for a in "ABCDEFGH" for b in range(1, 9) if f"{a}{b}" not in ("D4", "E4", "D5", "E5")]; R = Painted(rain, rain=1.); so = source("Li et al. 2022"); self.swap([B, co, *ts], [R, so], t=.5); self.on("c1", "small", d=-.1); a = plate("small transformer", 0, 2.95, 50); self.go(FadeIn(a))
        self.on("c1", "20", d=-.1); n = plate("20,000,000 lists", 0, -2.95, 58, GOLD, GOLD); self.go(FadeIn(n, scale=.8)); self.on("c1", "never", d=-.2); no = VGroup(plate("no board", -4.7, 0, 58), plate("no rules", 4.7, 0, 58)); self.go(FadeIn(no[0])); self.on("c1", "told", d=-.1); self.go(FadeIn(no[1]))
        self.on("c1", "asked", d=-.3); S["dots"] = field(); D = Painted(ten, red=0.); self.swap([R, a, n, *no], [D], t=.5); self.on("c1", "broke", d=-.1); self.play(D.to("red", 1.), run_time=.6); e = plate("breaks the rules: 1 in 10,000", 0, -2.2, 62, INK, WRONG); self.go(FadeIn(e)); self.until(self.T["d1"] - .1)
        # ---- is there a board in it?
        I = Painted(inside, zz=0., b=0.); self.swap([D, e, so], [I], t=.5); self.play(I.to("zz", 1.), I.to("b", 1.), run_time=self.left("d1", "or", d=-.1)); self.on("d1", "to", d=-.2); t1 = big("Concepts as Directions", 0, -3.05, 88); pl = RoundedRectangle(width=t1.width + .8, height=1.35, corner_radius=.2, stroke_width=0, fill_color=PANEL, fill_opacity=.9).move_to([0, -3.05, 0]).set_z_index(20)
        self.go(FadeIn(pl), FadeIn(t1), t=.6); self.finish(END)
