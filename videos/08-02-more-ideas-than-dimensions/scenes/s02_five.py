"""8.2, scene 2: a river with two numbers, five ideas, and where to put them. The names are ours."""
from kit import *

T = dict(a1=0.4, b1=22.0, c1=32.5, d1=40.7, e1=46.5)
END = 58.9
MUSIC = [(0, .5), (21, .5), (32, .4), (40, .4), (43.5, .2), (46.5, .6), (58, .5)]
CX, CY, RR = 1.95, 0., 2.92; PX = -4.45; S = {}


def narrow(m, c, v):
    """GPT-2's river shrinks to one with two numbers, beside its two readings."""
    k = v["k"]; water(m, c, float(mix(0, -4.55, k)), float(mix(15, 3.9, k)), bright=.75, seed=7, scale=float(mix(1, 1.3, k))); rain(m, c, S["w"], .9 * (1 - k) ** 2)
    for i in range(2):
        z = clip(2 * k - 1); y = 1.2 - 3.15 * i; box(c, 2.7, y, 7.6, 2.8, .22, "#13203C", z, WAVE, .06); q = two(m.time)[i]; stroke(c, [(-.4, y - .95), (5.8, y - .95)], .06, "#3A4C78", z); x = 2.7 + 3.1 * q; stroke(c, [(2.7, y - .95), (x, y - .95)], .17, WAVE, z); disc(c, x, y - .95, .18, "#DCE9FF", z)
def two(t): return .62 * np.sin(.9 * t + .4), .62 * np.sin(.7 * t + 2.1)
def turned_away(m, c, v):
    """Places that are tried for a third arrow, each of them shown in red for a moment."""
    z = v["try"]
    if 0 < z < 3:
        i = int(z); f = z - i; g = np.radians((45, 200, 305)[i] + 38 * np.sin(5 * f)); a = np.sin(np.pi * f) ** .6; O = np.array([v["x"], v["y"]]); arrow(c, O, O + v["R"] * np.array([np.cos(g), np.sin(g)]), .1, mix(rgb(INK), rgb(WRONG), sm(.25, .6, f)), .9 * a, .4, 1.)


class Five(VoiceScene):
    T, sid = T, "s02_five"
    def construct(self):
        S["w"] = [sprite(w, 44) for w in WORDS]; N = Painted(narrow, k=0.); self.go(FadeIn(N), t=.3); self.on("a1", "make", d=-.1); self.play(N.to("k", 1.), run_time=1.2); val = lambda i: f"{'−' if two(N.time)[i] < 0 else ''}{abs(two(N.time)[i]):.2f}"
        every = [f"{q}0.{k:02d}" for q in ("", "−") for k in range(63)]; L = [live(lambda i=i: val(i), 2.7, 1.2 - 3.15 * i - .32, 140, INK, all=every) for i in (0, 1)]; self.on("a1", "numbers", d=-.6); hd = big("two numbers", 2.7, 3.25, 60, FOAM); self.play(*[FadeIn(q) for q in L], FadeIn(hd), run_time=.35)
        # ---- the sheet
        self.on("a1", "fits", d=-.1); H = Wheel(x=0., y=0., R=2.7, wide=1., over=turned_away, b=1., bx=.4, by=.35, **{f"o{i}": 0. for i in range(5)}, **{"try": 0.}); [q.clear_updaters() for q in L]; self.swap([N, hd, *L], [H], t=.45); self.play(H.to("bx", -.5), H.to("by", .6), run_time=.55); self.play(H.to("bx", .2), H.to("by", -.3), run_time=.4)
        self.on("a1", "here", 0, d=-.1); self.play(H.to("wide", 0.), H.to("x", CX), H.to("R", RR), H.to("b", 0.), run_time=.7); P = {}
        for i, w in enumerate(NAMES): self.on("a1", w.lower(), d=-.15); P[i] = plate(w, PX, 2.9 - 1.45 * i, 60, GOLD if i == 1 else INK, GOLD if i == 1 else None); self.go(FadeIn(P[i], shift=RIGHT * .4), t=.3)
        self.on("a1", "each", d=-.1); H.set(**{f"a{i}": q for i, q in enumerate((100, 20, 320, 235, 165))}, **{f"l{i}": .02 for i in range(5)}); self.play(*H.lay(L=[.9] * 5, on=[1] * 5), run_time=.7)
        # ---- a text, and the reader
        self.on("a1", "whenever", d=-.1); bar = VGroup(RoundedRectangle(width=7.8, height=.95, corner_radius=.15, stroke_width=0, fill_color=PANEL, fill_opacity=.95).move_to([CX, 3.35, 0]), *[g for g in (label("… a weekend in", CX - .85, 3.18, 44, SOFT, "BOLD"), label("Paris", CX + 2.44, 3.18, 44, INK, "BOLD"))]).set_z_index(25); self.play(H.to("y", -.62), H.to("R", 2.5), FadeIn(bar), run_time=.4)
        self.on("a1", "added", d=-.3); d = .9 * np.array([np.cos(np.radians(100)), np.sin(np.radians(100))]); H.set(b=1., bx=0., by=0.); self.play(H.to("bx", d[0]), H.to("by", d[1]), H.to("lit0", 1.), P[0][0].animate.set_stroke(INK, 5), run_time=.7); self.on("a1", "reader", d=-.2); self.play(*H.lay(on=[0] * 5), H.to("lit0", 0.), FadeOut(bar), *[P[i].animate.set_opacity(.35) for i in P], run_time=.5); q = big("?", CX + 1.75, -1.4, 210, GOLD); self.on("a1", "ended", d=-.2); self.go(FadeIn(q, scale=.6)); self.on("a1", "say", d=-.1); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.until(self.T["b1"] - .15)
        # ---- two at a right angle
        self.play(FadeOut(q), H.to("bx", 0.), H.to("by", 0.), H.to("y", CY), H.to("R", RR), run_time=.4); H.set(b=0., a0=90., a1=0., l0=.02, l1=.02); [P[i].set_opacity(1) for i in ()]; self.on("b1", "paris", d=-.3); self.play(H.to("o0", 1.), H.to("l0", 1.), P[0].animate.set_opacity(1), run_time=.5); self.on("b1", "ferret", d=-.3); self.play(H.to("o1", 1.), H.to("l1", 1.), P[1].animate.set_opacity(1), run_time=.5); sq = Square(.36, stroke_color=SOFT, stroke_width=4).move_to([CX + .18, CY + .18, 0]).set_z_index(3)
        self.play(Create(sq), run_time=.4); H.set(b=1., sh=1.); val = lambda i: f"{(H['by'], H['bx'])[i]:.0f}"; self.on("b1", "neither", d=-.1); self.play(H.to("by", 1.), H.to("lit0", 1.), run_time=.5); R0 = [big("1", -2.35, 2.9, 80), big("0", -2.35, 1.45, 80, "#7C8496")]; self.go(*[FadeIn(q) for q in R0], t=.25); self.on("b1", "other", d=-.1)
        self.play(H.to("by", 0.), H.to("lit0", 0.), *[FadeOut(q) for q in R0], run_time=.35); self.play(H.to("bx", 1.), H.to("lit1", 1.), run_time=.45); R1 = [big("0", -2.35, 2.9, 80, "#7C8496"), big("1", -2.35, 1.45, 80, GOLD)]; self.go(*[FadeIn(q) for q in R1], t=.2); self.on("b1", "both", d=-.35); self.play(FadeOut(R1[0]), H.to("by", 1.), H.to("lit0", 1.), run_time=.45); R1[0] = big("1", -2.35, 2.9, 80); self.go(FadeIn(R1[0]), t=.2)
        # ---- full
        self.until(self.T["c1"] - .1); self.play(H.to("b", 0.), H.to("sh", 0.), H.to("lit0", 0.), H.to("lit1", 0.), *[FadeOut(q) for q in R1], run_time=.35); self.on("c1", "third", d=-.7); self.play(H.to("try", 2.999, rate_func=linear), run_time=self.left("c1", "far", d=-.3)); H.set(**{"try": 0.})
        for i in (2, 3, 4): self.on("c1", NAMES[i], d=-.1); X = Line([PX - 1.45, P[i][0].get_y(), 0], [PX + 1.45, P[i][0].get_y(), 0], stroke_color=WRONG, stroke_width=8).set_z_index(26); P[i].add(X); self.play(Create(X), run_time=.25)
        self.until(self.T["d1"] - .1)
        # ---- all five?
        self.play(FadeOut(sq), *H.lay(L=[.02] * 5), *[P[i][-1].animate.set_stroke(opacity=0) for i in (2, 3, 4)], run_time=.4); H.set(**{f"o{i}": 0. for i in range(5)}); [P[i].remove(P[i][-1]) for i in (2, 3, 4)]; self.play(*[P[i].animate.set_opacity(1) for i in P], run_time=.3); q = big("?", CX, -1.0, 330, GOLD); self.on("d1", "where", d=-.2); self.go(FadeIn(q, scale=.6), t=.5); self.play(q.animate(rate_func=there_and_back).scale(1.08), run_time=1.4); self.until(self.T["e1"] - .1); self.go(FadeOut(q), t=.25)
        # ---- the wheel
        H.set(**{f"a{i}": 90. - 8 * i for i in range(5)}, **{f"l{i}": .02 for i in range(5)}); self.on("e1", "spread", d=-.1); self.play(*H.lay(L=[1] * 5, on=[1] * 5), H.to("R", 2.35), H.to("y", -.15), run_time=.6); self.play(*H.lay(angles=[90. - 72 * i for i in range(5)]), H.to("ring", 1.), run_time=1.1, rate_func=rate_functions.ease_out_back)
        W = [H.called(i, 46) for i in range(5)]; self.play(*[FadeOut(P[i]) for i in P], *[FadeIn(w) for w in W], H.to("x", 0.), H.to("R", 2.7), H.to("wide", 1.), run_time=.6); self.on("e1", "72", d=-.2); g = big("72°", 1.0, 1.42, 56, GOLD); self.play(H.to("arc", 1.), FadeIn(g), run_time=.9)
        self.on("e1", "every", d=-.2); H.set(b=1., sh=1.); self.play(FadeOut(g), H.to("arc", 0.), H.to("by", 1.), H.to("lit0", 1.), run_time=.6); self.play(H.to("bx", float(SPOKES[1][0])), H.to("by", float(SPOKES[1][1])), H.to("lit0", 0.), H.to("lit1", 1.), run_time=1.1); self.play(H.to("bx", float(SPOKES[2][0])), H.to("by", float(SPOKES[2][1])), H.to("lit1", 0.), H.to("lit2", 1.), run_time=1.1); self.finish(END)
