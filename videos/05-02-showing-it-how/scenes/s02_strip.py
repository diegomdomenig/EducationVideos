"""5.2, scene 2: one example as a strip. Only the surprise under the answer counts."""
from kit import *

T = dict(a1=0.6, b1=12.2, b2=21.7, c1=29.2, c2=38.4, d1=45.1)
END = 56.7
MUSIC = [(0, .45), (10, .5), (20, .4), (28, .6), (40, .55), (50, .65)]
W = ["person", "Where", "to?", "Pocket", "The", "harbour.", "end"]; PK = 3; ROLE = [0] * PK + [1] + [2] * 3; FS = 38; LAST = len(W) - 1
N = [0, 4, 3, 0, 3, 4, 2]; TY, BY = 1.15, 1.80
_t = [label(w, 0, 0, FS) for w in W]; _w = np.array([t.width + .42 for t in _t]); _gap = (13.5 - _w.sum()) / (len(W) - 1); CX = -6.75 + np.cumsum(_w) - _w / 2 + _gap * np.arange(len(W))
SEEN = [1, 2, 4, 5, 6]


def paint(m, c, v):
    a = v["a"]; t = m.time
    if a < .01: return
    g = v["big"]; ty, tw = -1.80 + 1.75 * g, 1.95 + 1.35 * g; tower(c, 0, ty, tw, 1., t, a)
    if g > .01:       # while it is introduced, a light climbs through its floors
        s = (t * .55) % 1; rect(c, -tw / 2, ty - tw * .98 + tw * 1.84 * s, tw, .12, GOLD, .75 * a * g * np.sin(np.pi * s)); glow(c, 0, ty - tw * .98 + tw * 1.84 * s, tw * .7, GOLD, .30 * a * g * np.sin(np.pi * s))
    for i in SEEN:
        f = float(np.clip(v["guess"] - i, 0, 1)); q = ROLE[i] == 0; n = N[i] * f * (1 - v["cut"] if q else 1); hot = 0. if q and v["cut"] > .5 else 1.
        bricks(c, CX[i], BY, n, min(_w[i] * .8, 1.6), .33, a * (1 if not q else 1 - .5 * v["cut"]))
        b = v["blame"] * f * (1 - v["cut"] if q else 1.)
        if b > .01: curve(c, (CX[i], TY - .55), (.2 * (i - PK), .24), .0, .035, INK, .75 * a, b)
        if q and v["look"] > .01:
            for j in (4, 5, 6): curve(c, (CX[j], TY - .55), (CX[i], TY - .55), -1.1 - .12 * (j - i), .045, GOLD, .55 * a, v["look"])
    if 0 < v["guess"] < LAST + .9: i = int(np.clip(v["guess"], 0, LAST)); glow(c, CX[i], TY, .9, INK, .35 * a)
    if v["ring"] > .01: x = CX[LAST]; ink(c, GOLD, v["ring"] * a); c.set_line_width(.06); c.rectangle(x - _w[LAST] / 2 - .09, TY - .60, _w[LAST] + .18, 1.20); c.stroke()


_r = np.random.default_rng(6); ROWS = [(_r.uniform(.3, .62, 9), _r.uniform(.3, .62, 14), _r.integers(1, 5, 14)) for _ in range(60)]
def many(m, c, v):
    a = v["a"]
    for r in range(12):
        for k in range(2):
            i = r * 2 + k; f = np.clip(v["in"] * 30 - i, 0, 1) * a
            if f <= 0: continue
            q, s, n = ROWS[i]; x = -6.7 + 6.85 * k; y = 3.35 - .60 * r; e = x + 6.45
            for w in q[:4]: rect(c, x, y, w - .06, .24, "#4A5165", f); x += w
            x += .08; j = 0; on = np.clip(v["wave"] * 14 - r, 0, 1)
            while x + s[j] < e: rect(c, x, y, s[j] - .06, .24, rgb(SOFT) * (1 - on) + rgb(GOLD) * on, f); rect(c, x + .02, y + .27, s[j] - .10, .055 * n[j] * on, GOLD, f * .75); x += s[j]; j += 1


class Strip(VoiceScene):
    T, sid = T, "s02_strip"
    def construct(self):
        P = Painted(paint, a=0., guess=0., cut=0., blame=0., look=0., ring=0., big=1.); self.add(P); il = tag(); nm = label("Pocket", 3.9, .2, 84, INK, "BOLD"); im = label("imagined, from Part 3", 4.45, -.6, 34, SOFT); self.play(P.to("a", 1.), FadeIn(il), FadeIn(nm), run_time=.5); self.on("a1", "imagined", d=-.2); self.play(FadeIn(im), run_time=.35); self.on("a1", "3", d=-.1); self.play(P.to("big", 0.), FadeOut(im), nm.animate.scale(.6).move_to([2.25, -2.6, 0]), run_time=.8)
        def tl(i, w):
            c = (SOFT, INK, INK)[ROLE[i]]; k = i in (0, PK, LAST); b = RoundedRectangle(width=_w[i], height=1.0, corner_radius=.13, stroke_color=c, stroke_width=2.6, fill_color="#353C4E" if k else NODE, fill_opacity=1).move_to([CX[i], TY, 0]); t = label(w, CX[i], TY - .14, FS, c if not k else GOLD if i == LAST else INK); return VGroup(b, t)
        S = VGroup(*[tl(i, w) for i, w in enumerate(W)]); self.on("a1", "heres", d=-.2); self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * .3) for q in S], lag_ratio=.12), run_time=self.left("a1", "marker", d=-.5, least=1.5)); self.on("a1", "marker", d=-.1); self.play(*[S[i].animate(rate_func=there_and_back).scale(1.12) for i in (0, PK, LAST)], run_time=.9)
        self.on("b1", "guesses", d=-.2); self.play(P.to("guess", LAST + 1.), run_time=self.left("b1", "blame", d=-.2), rate_func=linear); g = label("surprise", -5.9, 3.32, 34, GOLD); self.play(FadeIn(g), run_time=.3); self.on("b1", "goes", d=-.5); self.play(P.to("blame", 1.), run_time=1.3); 
        # ---- the wrong half
        self.on("b2", "part", d=-.1); mid = (CX[PK - 1] + _w[PK - 1] / 2 + CX[PK] - _w[PK] / 2) / 2; h1 = Rectangle(width=mid + 7.0, height=3.35, stroke_color=SOFT, stroke_width=5, fill_color=SOFT, fill_opacity=.10).move_to([(mid - 7.0) / 2, 2.2, 0]); p1 = plate("practising how to ask", -4.2, -.9, 36); self.play(FadeOut(g), FadeIn(h1), FadeIn(p1), run_time=.4); self.on("b2", "learn", d=-.2); h2 = Rectangle(width=6.95 - mid, height=3.35, stroke_color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=.10).move_to([(mid + 6.95) / 2, 2.2, 0]); p2 = plate("practising how to answer", 4.1, -.9, 32, GOLD, GOLD); self.play(FadeOut(h1), FadeIn(h2), p1.animate.set_opacity(.35), FadeIn(p2), run_time=.45)
        # ---- the key picture
        self.on("c1", "stop", d=-.2); self.play(FadeOut(h2), FadeOut(p1), FadeOut(p2), P.to("cut", 1.), *[S[i].animate.set_opacity(.42) for i in range(PK)], run_time=1.6)
        k = plate("counts", 4.0, -.9, 40, GOLD, GOLD); u = plate("doesn't count", -4.2, -.9, 40, SOFT); self.on("c1", "keep", d=-.1); self.play(FadeIn(u), FadeIn(k), run_time=.4); self.on("c1", "marker", d=-.2); self.play(P.to("ring", 1.), run_time=.4); self.on("c1", "stop", 1, d=-.4); st = plate("stop here", 5.95, 3.45, 28, GOLD, GOLD); self.play(FadeIn(st, shift=DOWN * .2), run_time=.35)
        self.until(self.T["c2"]); self.play(FadeOut(st), FadeOut(u), FadeOut(k), P.to("blame", 0.), run_time=.4); self.on("c2", "answer", d=-.4); self.play(P.to("look", 1.), *[S[i].animate.set_opacity(.9) for i in range(1, PK)], run_time=1.2); self.on("c2", "red", d=-.2); r1 = plate("read", -3.0, 2.4, 50); self.play(FadeIn(r1), run_time=.25); self.on("c2", "graded", d=-.4); r2 = plate("graded", -.05, 2.4, 44, GOLD, GOLD); self.play(FadeIn(r2), run_time=.3)
        # ---- the whole method
        self.until(self.T["d1"] - .1); M = Painted(many, z=-4, a=1., wave=0., **{"in": 0.}); self.add(M); self.play(*[FadeOut(q) for q in (S, r1, r2, nm)], P.to("a", 0.), run_time=.4); self.remove(P); self.play(M.to("in", 1.), run_time=1.6, rate_func=linear); self.on("d1", "only", d=-.2); self.play(M.to("wave", 1.), run_time=2.2, rate_func=linear)
        self.on("d1", "supervised", d=-.3); b = plate("supervised fine-tuning", 0, .1, 68, GOLD, GOLD); self.play(FadeIn(b, scale=.9), M.to("a", .45), run_time=.45); self.on("d1", "somebody", d=-.2); e = label("every answer was written by somebody", 0, -1.55, 36).set_z_index(21); bk = Rectangle(width=e.width + .7, height=.8, stroke_width=0, fill_color=BG, fill_opacity=.9).move_to(e).set_z_index(20); self.play(FadeIn(bk), FadeIn(e), M.to("wave", .3), run_time=.5); self.play(M.to("wave", 1.), run_time=max(.5, END - self.renderer.time - .6), rate_func=linear); self.finish(END)
