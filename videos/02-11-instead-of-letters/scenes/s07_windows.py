"""2.11, scene 7: counting needs a walk."""
from kit import *

T = dict(a1=0.6, b1=4.7, b2=13.5, c1=17.6, c2=21.2, d1=26.3, e1=34.1)
END = 43.1
MUSIC = [(0, .5), (5, .6), (17, .4), (27, .6), (36, .6)]
WARM = "#F6C95A"


class House(VGroup):
    """A house cut open: five rooms and ten windows."""
    ROOMS = [(-2.35, -1.95, 3.9, 2.35, 2), (2.0, -1.95, 4.5, 2.35, 3), (-2.75, .5, 3.1, 2.25, 1), (.35, .5, 2.8, 2.25, 2), (3.05, .5, 2.4, 2.25, 1), (0., 2.42, 3.2, 1.35, 1)]
    def __init__(self, x=0.):
        super().__init__(); roof = Polygon(A(-4.9, 1.72), A(0, 3.85), A(4.9, 1.72), color=SOFT, stroke_width=5, fill_color="#171B26", fill_opacity=1); body = Rectangle(width=8.9, height=5.0, stroke_color=SOFT, stroke_width=5, fill_color="#171B26", fill_opacity=1).move_to([0, -.72, 0]); self.room, self.win = VGroup(), []
        for a, b, w, h, n in self.ROOMS:
            self.room.add(Rectangle(width=w, height=h, stroke_color=EDGE, stroke_width=2.5, fill_color="#1D2230", fill_opacity=1).move_to([a, b, 0])); ww = min(.72, (w - .4) / n * .62); hh = .95 if h > 2 else .62; g = []
            for k in range(n): c = A(a + (k - (n - 1) / 2) * w / (n + .25), b + (.25 if h > 2 else .02)); g.append(VGroup(Rectangle(width=ww, height=hh, stroke_color=SOFT, stroke_width=3, fill_color="#0D1522", fill_opacity=1), Line(LEFT * ww / 2, RIGHT * ww / 2, color=SOFT, stroke_width=2), Line(UP * hh / 2, DOWN * hh / 2, color=SOFT, stroke_width=2)).move_to(c))
            self.win.append(VGroup(*g))
        self.room.set_z_index(1); [v.set_z_index(3) for v in self.win]; [l.set_z_index(4) for v in self.win for x in v for l in x[1:]]; self.add(roof, body, self.room, *self.win, Line(A(-7.1, -3.22), A(7.1, -3.22), color=EDGE, stroke_width=4).shift(LEFT * x)); self.shift(RIGHT * x)
    def lit(self, k): return self.room[k].animate.set_fill("#5B4A20")
    def dark(self): return [r.animate.set_fill("#1D2230") for r in self.room]
    def shine(self, k, i): return self.win[k][i][0].animate.set_fill(GOLD).set_stroke(GOLD, 4)


def walker(p): return VGroup(*[Circle(r, stroke_width=0, fill_color=c, fill_opacity=o) for r, c, o in ((.62, WARM, .10), (.40, WARM, .20), (.24, WARM, .45), (.14, "#FFF6DA", 1))]).move_to(p).set_z_index(9)
def tallies(n, x, y, s=1.):
    g = VGroup()
    for k in range(n): five, i = divmod(k, 5); u = x + five * 1.55 * s; g.add(Line(A(u + i * .27 * s, y - .5 * s), A(u + i * .27 * s, y + .5 * s), color=GOLD, stroke_width=8) if i < 4 else Line(A(u - .2 * s, y - .32 * s), A(u + 1.02 * s, y + .32 * s), color=GOLD, stroke_width=8))
    return g


class Windows(VoiceScene):
    T, sid = T, "s07_windows"
    ORDER = [0, 1, 4, 3, 2, 5]
    def stroll(self, H, seconds, then):
        w = walker([-6.0, -2.7, 0] if H.x0 == 0 else [H.x0 - 5.0, -2.7, 0]); self.play(FadeIn(w), run_time=.15); per = (seconds - .15) / 6; n = 0; old = None
        for k in self.ORDER:
            c = H.room[k].get_center() + DOWN * (.72 if k < 5 else .45); a = [H.lit(k)] + ([old] if old is not None else []); self.play(w.animate(rate_func=smooth).move_to(c), *a, run_time=per * .5); old = H.room[k].animate.set_fill("#33301F"); cnt = len(H.win[k]); an = then(n, n + cnt); n += cnt; self.play(*[H.shine(k, i) for i in range(cnt)], *an, run_time=per * .5)
        return w
    def construct(self):
        # ---- yes, but how many
        w = label("strawberry", 0, 0, 190, INK, "BOLD"); w.scale(12.2 / w.width).move_to([0, 1.75, 0]); L, Q = tile("an r in it?", -3.45, -1.0, EDGE, 48, 1.25, 6.3, text=INK), tile("how many?", 3.45, -1.0, EDGE, 48, 1.25, 6.3, text=INK); self.play(FadeIn(w), FadeIn(L), run_time=.4); self.on("a1", "r", d=-.3); y = label("yes", -3.45, -3.0, 110, GOLD, "BOLD"); self.play(L[0].animate.set_stroke(GOLD, 5), FadeIn(y, scale=1.2), run_time=.35); self.on("a1", "how", d=-.3); q = label("?", 3.45, -3.0, 120, SOFT, "BOLD"); self.play(FadeIn(Q), FadeIn(q), run_time=.35)
        # ---- your own house, at night
        self.until(T["b1"] - .3); self.clear_but(t=.3); H = House(-1.9); H.x0 = -1.9; self.play(FadeIn(H), run_time=.4); self.on("b1", "windows", d=-.1); big = label("?", 5.1, -.5, 230, GOLD, "BOLD"); self.play(LaggedStart(*[x[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for v in H.win for x in v], lag_ratio=.06), FadeIn(big), run_time=1.3); self.on("b1", "room", d=-.7); self.play(LaggedStart(*[H.room[k].animate(rate_func=there_and_back).set_fill("#3C3622") for k in self.ORDER], lag_ratio=.12), run_time=1.1)
        self.on("b1", "walk", d=-.35); self.remove(big); num = label("0", 5.1, -.4, 200, GOLD, "BOLD"); self.add(num); hold = [num]
        def upd(a, b): new = label(str(b), 5.1, -.4, 200, GOLD, "BOLD"); old = hold[0]; hold[0] = new; return [FadeOut(old, run_time=.1), FadeIn(new, run_time=.15)]
        wk = self.stroll(H, T["b2"] - .2 - self.renderer.time, upd)
        # ---- no time for that
        self.on("b2", d=0.); self.play(*[r.animate.set_fill("#1D2230") for r in H.room], *[x[0].animate.set_fill("#0D1522").set_stroke(SOFT, 3) for v in H.win for x in v], FadeOut(hold[0]), wk.animate.move_to([-6.75, -2.7, 0]), run_time=.45); self.on("b2", "spot", d=-.5); b1 = tile("How many?", 5.1, 1.7, INK, 40, 1.0, 3.3, fill="#2B3246"); b2 = tile("8?", 5.1, -.2, WRONG, 100, 1.9, 2.6, fill="#2A1D24", text=INK); self.play(FadeIn(b1), run_time=.2); self.play(FadeIn(b2, scale=1.3), run_time=.3); self.on("b2", "walk", d=-.4); self.play(wk.animate(rate_func=wiggle).shift(RIGHT * .35), run_time=.8)
        # ---- hand it the letters
        self.until(T["c1"] - .2); self.clear_but(t=.3); one = tile("strawberry", -1.6, 1.75, INK, 92, 1.9, 7.6, fill="#4A4322"); ls = VGroup(*[tile(c, -6.15 + 1.01 * k, -1.65, GOLD if c == "r" else INK, 62, 1.7, .92) for k, c in enumerate("strawberry")]); self.play(FadeIn(one), run_time=.3); self.on("c1", "letters", d=-.4); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 1.2) for t in ls], lag_ratio=.18), run_time=1.6)
        an = lambda s, y, c=INK: label(s, 5.4, y - .45, 130, c, "BOLD"); ar = VGroup(*[Arrow(A(a, y), A(4.75, y), color=SOFT, stroke_width=6, buff=0, max_tip_length_to_length_ratio=.2) for a, y in ((2.6, 1.75), (3.6, -1.65))]); self.on("c2", "models", d=-.7); a1, a2 = an("2", 1.75), an("2", -1.65); self.play(Create(ar[0]), Create(ar[1]), run_time=.35); src = source("Xu & Ma 2024"); self.add(tag(), src)
        self.play(FadeIn(a1), FadeIn(a2), run_time=.25); self.on("c2", "noticeable", d=-.2); eq = VGroup(*[Line(A(5.0, y), A(5.8, y), color=GOLD, stroke_width=12) for y in (-.02, .28)]); self.play(Create(eq), run_time=.4)
        # ---- every light on, and still no number
        self.until(T["d1"] - .3); self.clear_but(t=.3); H = House(-1.9); H.x0 = -1.9; self.play(FadeIn(H), run_time=.4); self.on("d1", "lighting", d=-.1); self.play(*[H.lit(k) for k in range(6)], run_time=.6); self.on("d1", "count", d=-.4); q = label("?", 5.1, -.5, 230, SOFT, "BOLD"); self.play(FadeIn(q), run_time=.3); self.on("d1", "still", d=-.7); self.play(FadeOut(q), *H.dark(), run_time=.3); ty = tallies(10, 3.75, 0, 1.); self.add(tag())
        self.stroll(H, T["e1"] - .25 - self.renderer.time, lambda a, b: [Create(t) for t in ty[a:b]]); ten = label("10", 5.1, -2.2, 90, GOLD, "BOLD")
        # ---- the walk, written down
        self.until(T["e1"] - .1); self.clear_but(t=.3); wd = "strawberry"; X = [-6.05 + 1.345 * k for k in range(10)]; yb = -1.95; got = 0; last = None; q0 = tile("How many r's are in strawberry?", 0, 3.2, INK, 42, .95, None, fill="#2B3246"); self.play(FadeIn(q0), run_time=.3); base = Line(A(-7, -3.25), A(7, -3.25), color=EDGE, stroke_width=4); self.add(base); start = max(self.renderer.time, self.t("e1", "reason", d=-.5)); self.until(start); per = (self.t("e1", "back", d=.1) - self.renderer.time) / 10
        for k, c in enumerate(wd):
            r = c == "r"; got += r; t = tile(c, X[k], yb, GOLD if r else INK, 72, 1.75, 1.22, fill="#4A4322" if r else NODE); n = label(str(got), X[k], -3.8, 44, GOLD if r else SOFT, "BOLD"); a = [FadeIn(t, shift=DOWN * .5), FadeIn(n)]
            if k: src_ = X[k - 1] if not r or last is None else X[last]; a.append(Create(ArcBetweenPoints(A(X[k], yb + .95), A(src_, yb + .95), angle=1.9 if r and last is not None and k - last > 1 else 2.2, color=GOLD if r else SOFT, stroke_width=6 if r else 3)))
            if r: last = k
            self.play(*a, run_time=per)
        fin = label("3", 5.4, -.1, 170, GOLD, "BOLD"); self.play(FadeIn(fin, scale=1.4), run_time=.35); self.until(END - .4); self.clear_but(t=.35); print("animations:", self.renderer.num_plays)
