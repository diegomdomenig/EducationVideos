"""9.4, scene 6: somewhere safe."""
from kit import *
from kit import _rnd

T = dict(a1=0.5, b1=8.3, c1=19.7, d1=31.5, e1=42.8, f1=56.7)
END = 63.2
MUSIC = [(0, .4), (8, .5), (13, .65), (19, .45), (31, .55), (42, .4), (50, .5), (57, .45), (62, .4)]


def empty_search(m, c, v):
    """A search field over the dark pages. typed: how many letters of m.q stand in it. m.edge: where each letter ends."""
    a = v["a"]; pages(m, c, v | dict(n=200., gold=0.)); box(c, 0, 0, 12.0, 1.9, .5, "#F5F5F5", a, SOFT, .06); x, y = -4.95, .08; ink(c, "#23242B", a); c.set_line_width(.12); c.new_path(); c.arc(x, y, .36, 0, 7); c.stroke(); stroke(c, [(x + .27, y - .27), (x + .62, y - .62)], .16, "#23242B", a)
    k = int(v["typed"]); k > 0 and m.q.draw(c, -3.9, 0, 1., a, "#23242B", only=range(k), left=True)
    rect(c, -3.78 + (m.edge[k - 1] if k else 0), 0, .08, 1.0, "#23242B", a * (np.sin(m.time * 6) > -.2))


class Memory(Painted):
    """A drawer of notes above, a new strip below. go 0..1: the hand carries a note from the drawer to the front of the strip. n: words that follow it. old: last week's strip, which goes dark."""
    def __init__(self, **v): self.note = Tile("learning Spanish", "r", 46); self.rest = tuple(Tile(w, k, 46) for w, k in (("Hi again!", "u"), ("¡Hola!", "m"))); super().__init__(Memory.paint, -5, **(dict(go=0., n=0., old=1.) | v))
    def paint(self, c, v):
        a = v["a"]; x, y = -2.9, 1.55; box(c, x + .1, y - .1, 7.4, 3.9, .15, "#000000", .35 * a); box(c, x, y, 7.4, 3.9, .15, "#5A4632", a, "#8C6C4A", .05); rect(c, x, y + .25, 6.7, 2.9, "#231A12", a)
        for i in range(6): X = x - 2.6 + 1.04 * i; paper(c, X, y + .95 - .10 * (i % 2), .95, 1.7, .05 * (_rnd[i, 0] - .5), a); [rect(c, X, y + 1.4 - .22 * k, .60, .06, "#8B7A55", a) for k in range(4)]
        g = v["go"]; Y = -2.0; rect(c, 0, Y, 14.6, 2.05, DARK, a); [stroke(c, [(-7.3, Y + s * 1.025), (7.3, Y + s * 1.025)], .03, EDGE, a) for s in (-1, 1)]; xs = -6.5 + self.note.w / 2
        if v["old"] > .01:
            for i in range(9): box(c, -5.9 + 1.5 * i, Y, 1.36, 1.35, .14, PANEL, v["old"] * a, EDGE, .04); [rect(c, -5.9 + 1.5 * i, Y + .28 - .28 * k, .9, .10, SOFT, .7 * v["old"] * a) for k in range(3)]
        p = ease(.12, .72, g); at = np.array([x + .6, y + .55]) + (np.array([xs, Y]) - np.array([x + .6, y + .55])) * p + np.array([0, .9 * np.sin(np.pi * p)])
        if g > .02: paint_tile(c, self.note, *at, 1., a, 1., .6 * (g > .7))
        X = xs + self.note.w / 2 + GAP
        for i, t in enumerate(self.rest): q = ease(0, 1, v["n"] - i); paint_tile(c, t, X + t.w / 2, Y - .4 * (1 - q), 1., a * q); X += t.w + GAP
        drawer = y - .95; box(c, x, drawer, 7.4, 1.95, .12, "#7A5F43", a, "#A5835C", .05); box(c, x, drawer, 1.9, .30, .12, "#D9C49C", a); self.tag.draw(c, x, drawer + .58, 1., a)
        if 0 < g < 1: w = ease(0, .14, g) * (1 - ease(.76, 1, g)); base = np.array([13.6, 3.0]); tip = at + np.array([1.2, .1]); hand(c, self.px, base + (tip - base) * w, base, "press", a, k=1.4)


class Helper(Painted):
    """The main strip above, a helper's own strip below. run: how many band pages the helper has read. back 0..1: one page goes up to the main strip. open 0..1: the helper's strip."""
    def __init__(self, **v): digits(); self.w = [Word(f"Band {i + 1}", 60, INKB) for i in range(8)]; self.w17 = Word("Band 17", 60, INKB); super().__init__(Helper.paint, -5, **(dict(run=0., back=0., open=0.) | v))
    def paint(self, c, v):
        a, u, o = v["a"], v["run"], v["open"]
        for Y, H, k in ((2.05, 2.7, 1.), (-1.85, 3.3, o)): rect(c, 0, Y, 14.6, H, DARK, a * k); [stroke(c, [(-7.3, Y + s * H / 2), (7.3, Y + s * H / 2)], .03, EDGE, a * k) for s in (-1, 1)]
        for i in range(5): leaf(c, -5.9 + 1.95 * i, 1.95, 1.65, 2.2, a, 7, i, gold=0.)
        if o > .01:
            i = int(u)
            for j in range(max(0, i - 5), i + 1):
                if j >= 40: continue
                x = 1.55 - 2.55 * (u - j); s = ease(0, .5, u - j) if j == i else 1.; pick = v["back"] > 0 and j == 38
                leaf(c, x, -1.9 - .5 * (1 - s), 2.35, 2.85, a * o * s * (1 - .55 * ease(0, .3, v["back"])), 6, j, title=self.w[j % 8] if j != 39 else self.w17)
            ring(c, 5.35, -1.85, 1.15, u * .5 + .1 * self.time, a * o, self.time)
        if v["back"] > .01: p = ease(0, 1, v["back"]); X, Y = -1.0 + 4.95 * p, -1.9 + 3.85 * p + .3 * np.sin(np.pi * p); k = 1.05 - .20 * p; glow(c, X, Y, 2.4, "#FFFFFF", .7 * a); leaf(c, X, Y, 2.35 * k, 2.85 * k * .93, a, 6, 3, title=self.w17)


class Shopping(Painted):
    """The baker's cakes in the dark, and the hand with a slip in front of them."""
    def __init__(self, **v): self.b = Board(); self.b.clear_updaters(); self.s1, self.s2 = Word("dessert", 84, "#33240F"), Word("for 12", 84, "#33240F"); super().__init__(Shopping.paint, -5, **(dict(come=0.) | v))
    def paint(self, c, v):
        a = v["a"]; self.b.paint(c, dict(a=a * .55, at=0., lit=0., only=0.)); p = ease(0, 1, v["come"]); at = np.array([1.9, -.9]) + np.array([9., -5.]) * (1 - p) + np.array([0, .06 * np.sin(1.5 * self.time)]); X, Y = at + np.array([-1.7, .8]); glow(c, X, Y, 4.6, "#000000", .7 * a * p); paper(c, X, Y, 6.2, 3.9, -.05, a); c.save(); c.translate(X, Y); c.rotate(-.05); self.s1.draw(c, 0, .75, 1., a); self.s2.draw(c, 0, -.65, 1., a); c.restore(); hand(c, self.px, at + np.array([1.0, -.7]), (13.5, -7.5), "press", a, k=1.7)


class Safe(S):
    T, sid = T, "s06_safe"
    def construct(self):
        E = Painted(empty_search, a=0., typed=0., dim=.7, beam=-1.); E.q = Word("parking rules", 80, INKB); E.edge = [E.q.w / 2 + max(p[:, 0].max() for p in q) for q in E.q.parts]; il0 = tag("illustration: this run is written by hand"); self.add(E); self.play(E.to("a", 1), FadeIn(il0), run_time=.3); self.play(E.to("typed", 12., rate_func=linear), run_time=1.1); E.set(beam=0.); self.play(E.to("beam", .58, rate_func=smooth), run_time=self.left("a1", "it", d=.2))
        self.on("a1", "but", d=-.1); E.set(beam=-1.); self.play(E.to("typed", 0., rate_func=linear), run_time=.5); self.on("a1", "nobody", d=-.2); e = big("nobody had a question", 0, -2.35, 66); e = VGroup(BackgroundRectangle(e, color=BG, fill_opacity=.9, buff=.25), e).set_z_index(22); self.play(FadeIn(e), run_time=.4)
        # ---- the hook
        P = Press(room=3.9, foot=-2.95, a=0., dim=.45); G = Letter(["Mia can’t have nuts"], mark=0, gold=1., a=0., w=8.6, size=62, pitch=1.25, y=2.35, layer=6); hk = Line([0, 4.2, 0], [0, 3.35, 0], stroke_width=8, color=SOFT).set_z_index(3); self.until(self.T["b1"] - .3); self.swap([E, e, il0], [P, G], t=.5); il = tag("illustration: this run is written by hand"); self.play(FadeIn(hk), run_time=.2); s = src("Wang et al. 2026, Table 4"); self.on("b1", "rules", d=-.2); self.play(P.to("down", 1., rate_func=rush_into), FadeIn(s), run_time=1.6); self.on("b1", "added", d=-.5); self.play(P.to("up", 1.), run_time=.7)
        self.play(FadeOut(hk), G.to("py", -1.85), run_time=.7); self.on("b1", "more", d=-.2); n = big("over 9 in 10 kept", 0, 1.1, 88); self.play(FadeIn(n, scale=1.1), run_time=.4)
        # ---- notes in a drawer
        M = Memory(a=0.); M.tag = Word("notes", 44, "#F5E6C4"); self.until(self.T["c1"] - .3); self.swap([P, G, n, s], [M], t=.5); self.play(FadeIn(il), run_time=.2); self.on("c1", "model", d=-.1); self.play(M.to("old", 0.), run_time=.6); tm = big("same model", 4.1, 3.3, 50); self.play(FadeIn(tm), run_time=.35); self.on("c1", "program", d=-.2); self.play(M.to("go", 1., rate_func=linear), run_time=1.9); mm = big("“memory”", 4.1, 1.7, 66); self.play(FadeIn(mm, run_time=.3), M.to("n", 2., rate_func=linear, run_time=1.1))
        # ---- a helper
        H = Helper(a=0.); self.until(self.T["d1"] - .3); self.swap([M, tm, mm], [H], t=.5); self.on("d1", "another", d=-.2); self.play(H.to("open", 1.), run_time=.4); self.on("d1", "who", d=-.2); self.play(H.to("run", 40., rate_func=smooth), run_time=self.left("d1", "brings", d=.1)); self.play(H.to("back", 1., rate_func=linear), run_time=1.0); s2 = src("Anthropic, September 2025: advice from experience"); self.on("d1", "anthropic", d=-.2); self.play(FadeIn(s2), run_time=.3); w = card("advice, not a measurement", 0, .24, 38, INK, INK); self.on("d1", "recommends", d=-.2); self.play(FadeIn(w), run_time=.35)
        # ---- teams
        s3 = src("Kim et al., version of April 2026"); self.on("e1", "study", d=-.4); self.out(H, il, s2, w, t=.25); U = 6.3 / 80.8; Y1, Y2 = 1.05, -1.75; z0 = Line([0, 2.45, 0], [0, -3.2, 0], stroke_width=7, color=SOFT).set_z_index(6); one = big("one agent", 0, 3.05, 46, SOFT); lo, hi = big("worse", -5.3, 3.05, 46, SOFT), big("better", 5.3, 3.05, 46, SOFT); f1, f2 = ValueTracker(0), ValueTracker(0)
        def rng_(t, near, far, y):
            def make():
                k = t.get_value(); q = VGroup()
                for v, op in ((far, .45), (near, 1.)): q.add(Rectangle(width=max(.012, abs(v) * U * k), height=2.2, stroke_width=0, fill_color="#F5F5F5", fill_opacity=op).move_to([0, y, 0], aligned_edge=LEFT if v > 0 else RIGHT))
                return q
            return always_redraw(make)
        A, B = rng_(f1, 57, 80.8, Y1), rng_(f2, -39, -70, Y2); la, lb = big("financial reports", -3.35, Y1 + .5, 44), big("planning in Minecraft", 3.42, Y2 + .5, 44); pa, pb = big("+57% to +81%", -3.35, Y1 - .45, 58), big("−39% to −70%", 3.42, Y2 - .45, 58); self.play(FadeIn(z0), FadeIn(one), FadeIn(lo), FadeIn(hi), FadeIn(s3), run_time=.35); self.on("e1", "teams", d=-.1); self.add(A); self.play(f1.animate.set_value(1), FadeIn(la), FadeIn(lb), run_time=1.4); self.play(FadeIn(pa), run_time=.3); self.on("e1", "on", 2, d=-.1); self.add(B); self.play(f2.animate.set_value(1), run_time=1.2); self.play(FadeIn(pb), run_time=.3)
        # ---- at the baker's
        K = Shopping(a=0.); self.until(self.T["f1"] - .3); self.swap([z0, one, lo, hi, s3, A, B, la, lb, pa, pb], [K], t=.5); self.play(K.to("come", 1.), FadeIn(il), run_time=1.0); self.close(END)
