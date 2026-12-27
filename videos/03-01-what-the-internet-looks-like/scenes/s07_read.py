"""3.1, scene 7: what the model has really read, and what comes next."""
from kit import *
import s05_harp as H5

T = dict(a1=0.5, a2=7.3, b1=16.4, c1=25.1, c2=35.9)
END = 43.9
MUSIC = [(0, .55), (15, .5), (25, .65), (40, .4), (46, .7)]
G = [-3.0, .7, 4.6]; r = np.random.default_rng(41); NS = 400; FATE = r.choice(4, NS, p=[.70, .14, .08, .08]); SY = r.uniform(-1.7, 2.5, NS); SK = [("bread" if k % 3 == 0 else str(r.choice(["forum", "plain", "table"]))) if f == 3 else str(r.choice(["menu", "words", "hose", "code", "prize", "parked", "photo", "plain", "wedding"])) for k, f in enumerate(FATE)]


def gates(m, c, v):
    """A stream of pages through three gates. Each page is stopped at the gate of its fate, and falls."""
    for k in range(NS):
        x = -8.2 + 2.6 * (m.time + 3.6) - .30 * k; g = FATE[k]
        if x < -8.2 or x > 8.4: continue
        stop = G[g] - .45 if g < 3 else 99
        if x > stop: u = (x - stop) / 2.6; y = SY[k] - 5.5 * u * u; put(c, SK[k], stop - .5 * u, y, 1.25, 1.6 * u, max(.12, 1 - 1.6 * u)) if y > -5 else None
        else: put(c, SK[k], x, SY[k], 1.25, .10 * np.sin(k * 2.1), 1)
    for j, x in enumerate(G): o = v["g"] - j; a = .35 + .65 * float(np.clip(o, 0, 1)); rect(c, x - .07, -2.35, .14, 5.5, INK, a)


def height(x, f):
    bowl = -2.6 + 5.4 * (np.abs(x) / 6.2) ** 2; flat = -1.75 + 4.6 * np.exp(-(x + 6.6) / 1.05) - .085 * (x + 6.6); return bowl + (flat - bowl) * f


def slope(m, c, v):
    """A ball on a hillside. f = 0: a bowl.  f = 1: one steep step and then a long, almost level valley.  steps: the marks it leaves."""
    X = np.linspace(-7.3, 7.3, 220); Y = height(X, v["f"]); ink(c, "#1C212D"); c.move_to(-7.3, -4.2); [c.line_to(x, y) for x, y in zip(X, Y)]; c.line_to(7.3, -4.2); c.close_path(); c.fill(); stroke(c, list(zip(X, Y)), .06, "#A7B0C4")
    x = v["x"]; x0 = v["x0"]; e = 1e-3
    for k in range(60):
        q = x0 + v["d"] * k
        if q < x - .1: ink(c, INK, .5); c.arc(q, height(q, v["f"]), .06, 0, 7); c.fill()
    s = (height(x + e, v["f"]) - height(x - e, v["f"])) / (2 * e); n = np.array([-s, 1]) / np.hypot(s, 1); R = .34; px, py = x + n[0] * R, height(x, v["f"]) + n[1] * R; ink(c, INK); c.arc(px, py, R, 0, 7); c.fill(); a = -x / R; stroke(c, [(px, py), (px + .24 * np.cos(a), py + .24 * np.sin(a))], .06, "#59617A")
    if v["goal"] > .01: gx = 6.6; gy = height(gx, v["f"]); stroke(c, [(gx, gy), (gx, gy + 1.3)], .05, INK, v["goal"]); ink(c, INK, v["goal"]); c.move_to(gx, gy + 1.3); c.line_to(gx - .75, gy + 1.05); c.line_to(gx, gy + .8); c.close_path(); c.fill()


class Read(VoiceScene):
    T, sid = T, "s07_read"
    def construct(self):
        SLOT = {k: A(-5.3 + 2.65 * (i % 5), 1.87 - 3.62 * (i // 5)) for i, k in enumerate(KINDS)}; S = {k: sheet10(k).move_to(SLOT[k]) for k in KINDS}; shade = {k: Rectangle(width=2.6, height=3.45, stroke_width=0, fill_color=BG, fill_opacity=0).move_to(SLOT[k]).set_z_index(10) for k in KINDS}
        self.play(LaggedStart(*[FadeIn(S[k], shift=UP * .15) for k in KINDS], lag_ratio=.08), FadeIn(ill := tag()), run_time=1.3); self.add(*shade.values()); self.on("a1", "10", d=-.3); self.play(S["bread"].animate(rate_func=there_and_back).scale(1.04), run_time=.6); self.on("a1", "most")
        self.play(LaggedStart(*[shade[k].animate.set_fill(opacity=.82) for k in ("menu", "code", "parked", "prize", "words", "hose", "table", "wedding", "forum")], lag_ratio=.22), run_time=1.6)
        # ---- three gates
        self.until(self.T["a2"] - .2); P = Painted(gates, g=0.); self.play(*[FadeOut(q) for q in (*S.values(), *shade.values())], run_time=.35); self.add(P)
        for j, (w, s) in enumerate((("rules", "rules"), ("judge", "a small judge"), ("models", "small models"))): self.on("a2", w, d=-.25); self.play(P.to("g", j + 1.), FadeIn(plate(s, G[j], 3.35, 32)), run_time=.35)
        labs = [m for m in self.mobjects if isinstance(m, VGroup) and m is not ill]
        # ---- what the tidy rule left
        self.until(self.T["b1"] - .15); H = Painted(H5.harp, thread=10., rule=12., fall=0., lit=1., orph=1.); y = label("2013", H5.HX0 + 1.75, -3.90, 26, INK); H.set(_o=0.); self.add(H); self.play(P.to("_o", 0.), *[FadeOut(q) for q in labs], H.to("_o", 1.), FadeIn(y), run_time=.4); self.on("b1", "tidiest", d=-.5); self.play(H.to("rule", -1., rate_func=linear), run_time=1.2); self.on("b1", "left", d=-.1); self.play(H.to("fall", 1.), run_time=1.4)
        self.on("b1", "nobody", d=-.3); big = [sheet10(k, 1.45, x, .25).rotate(a) for k, x, a in (("words", -4.55, .03), ("prize", 0, -.02), ("code", 4.55, .025))]; self.play(H.to("_o", 0.), FadeOut(y), LaggedStart(*[FadeIn(q, scale=.6) for q in big], lag_ratio=.15), run_time=.8); y2 = plate("what is left of 2013", 0, -3.2, 32); self.play(FadeIn(y2), run_time=.3)
        # ---- something to read, and a blank machine
        self.until(self.T["c1"] - .2); Mx = M.Machine(cam=22.5, camx=-14., zoom=.147, stretch=2.3, water=0., gold=0., merge=1., foot=99., top=99.); kinds = [str(k) for k in np.random.default_rng(3).choice(["bread", "forum", "plain", "table", "photo", "wedding"], 60, p=[.2, .2, .3, .12, .1, .08])]
        def flow(m, c, v):
            for j in range(44):
                u = (m.time * .16 + j / 44) % 1; w = np.sin(j * 2.4); x = -7.8 + 10.6 * u ** .9; yy = (-1.3 + 2.6 * w) * (1 - u) ** .8 - 2.75 * u ** 1.6; put(c, kinds[j], x, yy, 1.45 * (1 - .72 * u), .35 * np.sin(j + 2 * u), 1., v["on"] * float(np.clip((1 - u) * 9, 0, 1)))
        F = Painted(flow, on=0., start=2.); F.set_z_index(-4); cv = cover(); self.add(Mx, cv); self.play(*[FadeOut(q) for q in (*big, y2)], FadeOut(cv), run_time=.4); self.add(F); self.play(F.to("on", 1.), run_time=.5)
        # ---- rolling downhill
        self.until(self.T["c1"] + 4.25); B = Painted(slope, live=False, f=0., x=-5.6, x0=-5.6, d=.62, goal=0.); cv = cover(); self.play(FadeIn(cv), run_time=.2); self.remove(F, Mx); self.add(B, cv); self.play(FadeOut(cv), run_time=.25); self.on("c1", "rolling", d=-.3); x = -5.6; dt = max(.2, (self.T["c1"] + 8.5 - self.renderer.time) / 9)
        for k in range(9): x += .62; self.play(B.to("x", x if k < 8 else 0.), run_time=dt)
        self.on("c1", "same", d=-.3); self.play(B.to("f", 1.), B.to("x", -6.0), B.to("x0", -6.0), B.to("goal", 1.), run_time=.8); self.until(self.T["c2"] - .3); self.play(B.to("x", -3.4, rate_func=rate_functions.ease_in_out_sine), B.to("d", .5), run_time=1.3)
        self.play(B.to("x", -2.0, rate_func=rate_functions.ease_out_cubic), run_time=max(1., self.T["c2"] + 4.3 - self.renderer.time)); self.play(FadeOut(B), FadeOut(ill), run_time=.4)
        nx, ti = label("Next", 0, .85, 38, SOFT), label("Rolling Downhill", 0, -.35, 80, INK, "BOLD"); self.play(FadeIn(nx, shift=UP * .1), FadeIn(ti, shift=UP * .1), run_time=.5); self.finish(END)
