"""7.7, scene 8: what the coin has shown, what is still open, and the program that nobody ran."""
from kit import *

T = dict(a1=0.5, a2=4.3, b1=10.3, b2=18.2, c1=24.3, c2=29.3, d1=37.4, e1=48.0, e2=52.9, e3=58.9, f1=63.6)
END = 72.6
MUSIC = [(0, .6), (12, .4), (28, .3), (44, .4), (60, .1), (66, .5)]
PX = (-4.55, 0., 4.55)


def three(m, c, v):
    """The coin, and below it the three pictures of the video: the ledge, the crossing, the chain."""
    a = v["a"]
    if a < .01: return
    coin(c, 0, v["cy"] + .05 * np.sin(1.5 * m.time), v["cr"], m.time * .8, a)
    for i, x in enumerate(PX):
        o = a * v["pan"] * (.66 + .34 * v[f"p{i}"])
        if o < .01: continue
        glow(c, x, -1.2, 3.6, GOLD, .16 * v[f"p{i}"] * a); box(c, x, -1.2, 4.4, 5.0, .14, "#171B27", o, GOLD if v[f"p{i}"] > .5 else EDGE, .045)
        if i == 0:
            stroke(c, [(x - 2.0, -3.4), (x + 2.0, -3.4)], .04, SOFT, o)
            for j, (h, col) in enumerate(((49, INK), (69, INK), (71, GOLD))): column(c, x - 1.35 + 1.35 * j, -3.4, 1.0, h * min(1, .3 + v["grow"]), .050, col, o, f"{h}%", .40)
        if i == 1:
            X = lambda k: x - 1.85 + 3.6 * np.log10(k) / 3.02; Y = lambda p: -3.4 + 4.3 * p; stroke(c, [(x - 1.85, .95), (x - 1.85, -3.4), (x + 1.95, -3.4)], .04, SOFT, o); u = .15 + .85 * v["draw"]
            for n, col in (("trained", GOLD), ("base", INK)): P = [(X(k), Y(REAL[n](k))) for k in np.geomspace(1, 1024 ** u, 60)]; stroke(c, P, .13, col, o); light(c, *P[-1], .15, col, o)
        if i == 2:
            u = (m.time * .5) % 1; f = clip01((u - .8) * 6) * v["p2"]; stroke(c, [(x + .95, -.2), (x + .95, -2.35), (x + .7, -2.35)], .16, "#59617A", o); bulb(c, x, -2.35, .78, f, .12, GOLD, o); c.save(); c.rectangle(x - 2.2, -3.7, 4.4, 5.); c.clip(); chain(c, [x - .98, x + .98], -.2, 1.38, m.time, o, u, 0, v["p2"]); c.restore()


SIZES = ((-5.6, 1.5, "1.5"), (-3.75, 7, "7"), (-1.9, 8, "8"), (.05, 32, "32"))
def towers(m, c, v):
    """Models as towers whose area grows with their size. dark: the ones nobody has measured in this way."""
    a = v["a"]
    if a < .01: return
    o = a * v["small"]; F = -2.35; stroke(c, [(-6.8, F), (6.8, F)], .05, SOFT, o)
    for i, (x, n, _) in enumerate(SIZES):
        k = clip01(v["n"] * 4 - i); w, h = .62 * n ** .27, .62 * n ** .52 * k
        for f in range(int(np.ceil(h / .26))): y = F + .26 * f; hh = min(.22, h - .26 * f); hh > .02 and rect(c, x - w / 2, y, w, hh, INK, o * (.62 + .3 * np.sin(2 * m.time + 1.7 * f + i)))
        glow(c, x, F + h, w * 1.3, INK, .22 * o * k)
    if v["dark"] > .01:
        d = v["dark"] * a
        for x, w in ((3.2, 2.0), (5.65, 2.2)):
            g = cairo.LinearGradient(0, F, 0, 4); g.add_color_stop_rgba(0, *rgb("#2B3246"), 0); g.add_color_stop_rgba(.35, *rgb("#2B3246"), d); g.add_color_stop_rgba(1, *rgb("#3B4460"), d); c.set_source(g); c.rectangle(x - w / 2, F, w, 6.5); c.fill(); [rect(c, x - w / 2, F + .5 * f, w, .05, BG, d) for f in range(1, 13)]
        for j in range(16): z = (j * 1.7 + m.time * .22) % 7 - 1.; glow(c, 1.6 + z, F + .1 + .22 * np.sin(j * 2.1), 1.15, "#9AA3B8", .10 * d)
CM = {k: curve_of(v) for k, v in FIG["commercial"].items()}
def commercial(m, c, v):
    a = v["a"]
    if a < .01: return
    X = lambda k: -5.4 + 10.2 * np.log10(k) / 3.02; Y = lambda p: -2.5 + 5.0 * (p - .4) / .6; stroke(c, [(-5.4, 2.55), (-5.4, -2.5), (4.9, -2.5)], .05, SOFT, a); u = max(.02, v["u"]); K = np.geomspace(1, 1024 ** u, 90); P = {n: [(X(k), Y(CM[n](k))) for k in K] for n in CM}
    g = P["base"] + P["trained"][::-1]; ink(c, GOLD, .13 * a); c.move_to(*g[0]); [c.line_to(*p) for p in g[1:]]; c.close_path(); c.fill()
    for n, col in (("base", INK), ("trained", GOLD)): stroke(c, P[n], .42, col, .10 * a); stroke(c, P[n], .13, col, a); light(c, *P[n][-1], .16, col, a)


def before_after(m, c, v):
    """What one would have to measure: the same thousand tries, before and after the longest training."""
    a = v["a"]
    if a < .01: return
    for s, col, k in ((-1, INK, v["l"]), (1, GOLD, v["r"])):
        for i in range(100): x, y = s * 3.62 + (i % 10 - 4.5) * .50, 1.35 - .40 * (i // 10); f = .5 + .5 * np.sin(2.3 * m.time + .7 * i * i); bulb(c, x, y, .15, 0., .30 * f * k, col, a * k)


def page(m, c, v):
    """The model's own typing. run: nothing is plugged in. hand: the same sum again, by hand."""
    a = v["a"]
    if a < .01: return
    rect(c, -6.55, .28, 13.1, 3.15, "#000000", .4 * a); box(c, 0, 1.92, 13.1, 3.05, .12, "#141824", a, "#3A4154", .04)
    if v["out"] > .01: o = v["out"] * a; box(c, 0, -.38, 13.1, 1.0, .10, "#2C2817", o, GOLD, .045)
    if v["plug"] > .01:
        o = v["plug"] * a; t = .12 * np.sin(1.7 * m.time); X, Y = 4.55, 1.95; P = [(6.9, 3.3), (6.2, 3.05), (5.5, 2.9), (4.95 + t, 2.55)]; s = np.linspace(0, 1, 30); q = [tuple((1 - u) ** 3 * np.array(P[0]) + 3 * u * (1 - u) ** 2 * np.array(P[1]) + 3 * u * u * (1 - u) * np.array(P[2]) + u ** 3 * np.array(P[3])) for u in s]; stroke(c, q, .12, "#7C8496", o); c.save(); c.translate(4.95 + t, 2.55); c.rotate(.5 * t); box(c, 0, -.28, .62, .56, .1, "#C6CCDA", o); [rect(c, d - .05, -.92, .10, .38, "#C6CCDA", o) for d in (-.16, .16)]; c.restore()
        box(c, 4.95, .88, 1.35, .72, .12, "#262C3B", o, SOFT, .04); [box(c, 4.95 + d, .88, .13, .34, .04, "#0B0D13", o) for d in (-.22, .22)]
    if v["hand"] > .01: o = v["hand"] * a; rect(c, -6.55, -3.42, 13.1, 2.35, "#E6E0D0", o)
def paths(m, c, v):
    a = v["a"]
    if a < .01: return
    A0 = (0, 2.45); L, R = (-3.7, -1.55), (3.7, -1.55); box(c, 0, 2.55, 3.6, 1.25, .16, "#2C2817", a, GOLD, .06); w = .5 + .5 * np.tanh(2.6 * np.sin(1.35 * m.time))
    for (x, y), k, code in ((L, 1 - w, 1), (R, w, 0)):
        stroke(c, [(x, y + 1.55), (x * .32, 1.85)], .10, "#59617A", a); glow(c, x, y, 3.2, "#FFFBEA", .32 * k * a); u = (m.time * .9) % 1; k > .3 and light(c, *mixed((x, y + 1.55), (x * .32, 1.85), u), .13, "#FFFBEA", a * k)
        sheetlet(c, x, y, 2.35, 3.0, code, a, 1.); a * k > .02 and (ink(c, GOLD, k * a), c.set_line_width(.07), rounded(c, x, y, 2.55, 3.2, .2), c.stroke())


CODE = ["import math", "x1, y1 = 2, -6", "x2, y2 = -4, 3", "distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)", "print(distance)"]
class Program(VoiceScene):
    T, sid = T, "s08_program"
    def construct(self):
        H = Painted(three, a=1., cy=.2, cr=2.0, pan=0., p0=0., p1=0., p2=0., grow=0., draw=0.); self.add(H); self.play(FadeIn(H), run_time=.45); self.on("a1", "teach", d=-.2); self.play(H.to("cy", 2.62), H.to("cr", 1.02), H.to("pan", 1.), run_time=.8); self.on("a2", "shown", d=-.2); self.play(H.to("p0", 1.), H.to("grow", 1.), run_time=1.2)
        self.on("b1", "real", d=-.1); self.play(H.to("p0", 0.), H.to("p1", 1.), run_time=.5); self.play(H.to("draw", 1., rate_func=linear), run_time=3.2); self.on("b2", "practice", d=-.2); self.play(H.to("p1", 0.), H.to("p2", 1.), run_time=.5); self.until(self.T["c1"] - .35)
        # ---- how large
        W = Painted(towers, a=0., n=0., small=1., dark=0.); self.add(W); lb = [label(s, x, -2.95, 40, INK, "BOLD") for x, _, s in SIZES]; bl = label("billion parameters", -2.75, -3.5, 30, SOFT); self.play(H.to("a", 0.), W.to("a", 1.), run_time=.45); self.remove(H); self.play(W.to("n", 1., rate_func=linear), LaggedStart(*[FadeIn(x) for x in lb], lag_ratio=.4), FadeIn(bl), run_time=1.6); self.on("c1", "30", d=.1); self.play(W.to("dark", 1.), run_time=.9)
        self.on("c2", "commercial", d=-.4); C = Painted(commercial, a=0., u=0.); self.add(C); src = source("Yue et al. 2025, Figure 9, read off"); h = label("Magistral Medium, size not public", .3, 3.12, 38, INK, "BOLD"); tx = VGroup(label("1 try", -5.2, -3.05, 30, SOFT), label("1,000", 4.7, -3.05, 30, SOFT)); self.play(W.to("a", 0.), *[FadeOut(x) for x in (*lb, bl)], C.to("a", 1.), *[FadeIn(x) for x in (src, h, tx)], run_time=.45); self.remove(W)
        n = [label(s, 5.98, -2.5 + 5 * (p - .4) / .6 + d, 42, col, "BOLD") for s, p, d, col in (("93%", .932, .10, GOLD), ("90%", .899, -.45, INK))]; self.play(C.to("u", 1., rate_func=linear), run_time=self.left("c2", "nothing", d=.2)); self.go(FadeIn(n[0]), FadeIn(n[1])); self.on("d1", d=-.15)
        # ---- nobody has published it
        W.set(a=0., dark=1., small=.4, n=1.); B = Painted(before_after, a=1., l=0., r=0.); self.add(W, B); self.play(C.to("a", 0.), W.to("a", 1.), *[FadeOut(x) for x in (src, h, tx, *n)], run_time=.4); self.remove(C); w1, w2 = label("before", -3.62, 2.5, 46, INK, "BOLD"), label("after", 3.62, 2.5, 46, GOLD, "BOLD"); self.on("d1", "compare", d=-.6); self.play(W.to("a", 0.), B.to("l", 1.), FadeIn(w1), run_time=.5); self.on("d1", "after", d=-.5); self.play(B.to("r", 1.), FadeIn(w2), run_time=.5)
        k = label("the longest training, 1,000 tries each", 0, -3.05, 36, SOFT, "BOLD"); self.go(FadeIn(k)); self.on("d1", "havent", d=-.2); z = VGroup(RoundedRectangle(width=12.4, height=2.35, corner_radius=.16, stroke_color=SOFT, stroke_width=2, fill_color=PANEL, fill_opacity=.95).move_to([0, -.45, 0]), label("not published, as far as I can find", 0, -.18, 50, INK, "BOLD"), label("December 2026", 0, -1.18, 46, SOFT, "BOLD")).set_z_index(20); self.play(FadeIn(z), B.to("l", .7), B.to("r", .7), run_time=.5)
        # ---- the program
        self.on("e1", d=-.15); P = Painted(page, a=0., out=0., plug=0., hand=0.); self.add(P); self.play(B.to("a", 0.), *[FadeOut(x) for x in (w1, w2, k, z)], P.to("a", 1.), run_time=.45); self.remove(B); co = VGroup(*[typed([s], -6.2, 2.94 - .52 * i, 30, 0, col, "SEMIBOLD")[0] for i, (s, col) in enumerate(zip(CODE, (GOLD, INK, INK, "#7FD6C2", GOLD)))]).set_z_index(6); s4 = source("Shao et al. 2025, Figure 22, shortened"); self.play(LaggedStart(*[FadeIn(x) for x in co], lag_ratio=.35), FadeIn(s4), run_time=1.5); self.on("e1", "nobody", d=-.2); self.play(P.to("plug", 1.), run_time=.5)
        self.on("e2", "typed", 1, d=-.3); o1 = typed(["output: 10.816653826391969"], -6.2, -.54, 46, 0, GOLD, "BOLD")[0].set_z_index(6); self.play(P.to("out", 1.), run_time=.3); self.play(AddTextLetterByLetter(o1, time_per_char=.06, rate_func=linear), run_time=1.9); self.on("e3", "did", d=-.3); hw = VGroup(typed(["distance = √((-4 - 2)² + (3 + 6)²)"], -6.2, -1.82, 38, 0, CARDINK, "SEMIBOLD")[0], typed(["= √(36 + 81) = √117 = 3√13"], -6.2, -2.72, 38, 0, CARDINK, "SEMIBOLD")[0]).set_z_index(6); s4.set_opacity(0) if 0 else None
        self.play(P.to("hand", 1.), FadeOut(s4), run_time=.35); self.play(AddTextLetterByLetter(hw[0], time_per_char=.03, rate_func=linear), run_time=1.0); self.play(AddTextLetterByLetter(hw[1], time_per_char=.03, rate_func=linear), run_time=1.0)
        # ---- which way?
        self.on("f1", d=-.15); Q = Painted(paths, a=0.); self.add(Q); an = label("3√13", 0, 2.38, 60, GOLD, "BOLD"); self.play(P.to("a", 0.), FadeOut(co), FadeOut(o1), FadeOut(hw), Q.to("a", 1.), FadeIn(an), run_time=.5); self.remove(P); self.on("f1", "really", d=-.2); q = label("?", 0, -1.75, 130, INK, "BOLD"); self.go(FadeIn(q)); self.until(self.T["f1"] + 4.6)
        en = ending("Next", "Does It Mean What It Thinks?", size=68); self.play(Q.to("a", 0.), FadeOut(an), FadeOut(q), run_time=.4); self.remove(Q); K = Painted(lambda m, c, v: coin(c, 0, -2.3, .75, m.time * .9, v["a"]), a=0.); self.add(K); self.play(FadeIn(en, shift=UP * .2), K.to("a", 1.), run_time=.5); self.finish(END)
