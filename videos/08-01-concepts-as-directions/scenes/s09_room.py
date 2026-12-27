"""8.1, scene 9: what is known, what is messier, and a river that has to hold everything. Lin et al., July 2024 (a blog post, its authors' best guess)."""
from kit import *

T = dict(a1=0.4, b1=19.3, c1=27.0)
END = 49.6
MUSIC = [(0, .5), (18, .5), (26, .6), (42, .8), (49, .5)]
S = {}; R = np.random.default_rng(21); XB, SB = 2.0, 6.8


def known(m, c, v):
    water(m, c, XB, 7.7, bright=.78, seed=5); r = v["r"]; o = 1 - v["t"]; n = v["t"]; legal = {q: r * ((q in BEFORE) * o + (q in AFTER) * n) for q in {*BEFORE, *AFTER}}; board(c, XB, .05, SB, 8., v["b"], inner=True, t=m.time, legal={k: z * v["b"] for k, z in legal.items()}, over=dict(E4=v["t"]), rim=dict(E4=v["rim"])); beam(c, *spot(XB, .05, SB, "E4"), v["hand"], .9)
CELLS = [(i, j) for i in range(0, 6) for j in range(0, 6)]; PICK = [CELLS[k] for k in R.permutation(36)]; AWAY = (np.array([(-6.0 + 1.5 * i, -3.0 + 2.0 * j) for i in range(9) for j in range(4)]) + R.uniform(-.35, .35, (36, 2)))[R.permutation(36)]; TILT = R.uniform(-.5, .5, 36); NOW = GAME["steps"][7]["board"]
def bag(m, c, v):
    """Many small rules, each three squares wide, laid over one another until they cover the board."""
    q = 7.3 / 8
    for k, (i, j) in enumerate(PICK):
        z = sm(0, 1, clip(v["set"] * 1.8 - .8 * k / 36)); g = spot(0, 0, 7.3, (i + 1, j + 1)); w = AWAY[k] + .25 * np.array([np.sin(.6 * m.time + k), np.cos(.5 * m.time + 2 * k)]); X, Y = mix(w, g, z); s = float(mix(.78, 1., z)); on = clip(np.sin(1.7 * m.time + 1.9 * k) * 2 - 1); c.save(); c.translate(X, Y); c.rotate(TILT[k] * (1 - z)); c.scale(s, s); a = clip(v["n"] * 1.6 - k / 50)
        glow(c, 0, 0, 2.2, GOLD, .35 * on * a); box(c, .05, -.07, 3 * q, 3 * q, .1, "#04050A", .5 * a * (1 - z)); box(c, 0, 0, 3 * q, 3 * q, .1, "#1D3438", .93 * a, mix(rgb("#59617A"), rgb(GOLD), on), .05)
        for e in (-.5, .5): stroke(c, [(e * q, -1.5 * q), (e * q, 1.5 * q)], .022, "#0B1418", a); stroke(c, [(-1.5 * q, e * q), (1.5 * q, e * q)], .022, "#0B1418", a)
        for di in range(3):
            for dj in range(3):
                b = NOW.get("ABCDEFGH"[i + di] + str(j + dj + 1))
                if b: coin(c, (di - 1) * q, (1 - dj) * q, .36 * q, int(b == "W"), a)
        c.restore()
WORDS = "weather mother because river Paris yesterday seven music blue code angry Monday ferret window money running London why sleep green doctor three goal bread maybe winter French story law kiss tiger salt dream north engine tax yellow chess old laugh sea verb king rain".split(); LX = np.linspace(-5.7, 5.7, 7); LS = R.uniform(0, 12, 7); LP = R.uniform(1.0, 2.0, 7)
def rain(m, c, a, wide=15., near=1., special=None):
    for i, x in enumerate(LX):
        for j in range(8):
            y = 5.2 - (j * 1.625 + LS[i] + LP[i] * m.time) % 13; k = (i * 8 + j) % len(S["w"]); z = .45 + .55 * abs(np.sin(i * 2.3 + j))
            if abs(y) < 4.6: stamp(c, S["w"][k], x, y, a * z * (.55 + .45 * clip((4 - abs(y)) / 1.5)), .75 + .35 * z)
def small_world(m, c, v):
    k = v["k"]; water(m, c, 0, float(mix(3.4, 15., k)), bright=.75 - .2 * k, seed=7); rain(m, c, .9 * k); s = float(mix(6.6, 2.0, k)); x, y = mix((0, .3), (-5.6, 2.5), k); board(c, x, y, s, 8., t=m.time, legal={q: 1. for q in BEFORE})
ANG = R.uniform(0, 2 * np.pi, 64)
def fit(m, c, v):
    """Sixty-four squares with an arrow each, which then lie down in the river."""
    z = v["in"]; water(m, c, 0, float(mix(8.6, 14.6, v["wide"])), max(z, .001), bright=.62, seed=8); rain(m, c, .95 * v["words"])
    a = 1 - .9 * v["words"]
    if a > .01:
        for i in range(8):
            for j in range(8):
                n = i * 8 + j; o = clip(v["n"] * 3 - 2 * (i + j) / 14); x, y = spot(0, .1, 7.4, (i, j)); q = 7.4 / 8; box(c, x, y, q * .95, q * .95, .06, "#1D3438", o * (1 - z) * a, "#0B1418", .03); g = ANG[n] + .25 * np.sin(.8 * m.time + n); d = np.array([np.cos(g), np.sin(g)]) * .36; w = np.array([np.sin(1.1 * m.time + n), np.cos(.9 * m.time + 1.7 * n)]) * .10 * z; X, Y = (np.array([x, y]) * [1, 1] + w); arrow(c, (X - d[0], Y - d[1]), (X + d[0], Y + d[1]), .075, GOLD if n == 28 else INK, o * a, .24, .5 * z)


class Room(VoiceScene):
    T, sid = T, "s09_room"
    def construct(self):
        P = Painted(known, b=0., r=0., t=0., rim=0., hand=0.); G = moves([(x, y) for y in (2.55, .85, -.85, -2.55) for x in (-5.9, -4.2)]); self.go(FadeIn(P), *[FadeIn(g) for g in G], t=.4); self.on("a1", "does", d=-.2); self.play(P.to("b", 1.), run_time=1.0); self.on("a1", "read", 1, d=-.3); self.play(P.to("r", 1.), run_time=.6); self.on("a1", "turn", d=-.5); self.play(P.to("hand", 1.), P.to("rim", 1.), run_time=.5); self.play(P.to("t", 1.), run_time=.9); self.play(P.to("hand", 0.), run_time=.5); self.on("a1", "how", d=-.2)
        S["w"] = [sprite(w, 44) for w in WORDS]; B = Painted(bag, n=0., set=0.); self.swap([P, *G], [B], t=.4); self.play(B.to("n", 1.), run_time=1.6); self.on("a1", "guess", d=-.3); so = source("Lin et al. 2024, a first report"); w = plate("a bag of small rules?", 0, 3.3, 58, GOLD, GOLD); self.go(FadeIn(so), FadeIn(w)); self.on("a1", "each", d=-.5); self.play(B.to("set", 1.), FadeOut(w), run_time=1.9); self.until(self.T["b1"] - .1)
        # ---- a small world
        W = Painted(small_world, k=0.); self.swap([B, so], [W], t=.45); g = plate("one game", 0, -3.35, 54); self.on("b1", "1", d=-.2); self.go(FadeIn(g)); self.on("b1", "for", d=-.2); self.play(W.to("k", 1.), FadeOut(g), run_time=1.1); self.on("b1", "directions", d=-.8); a = plate("concepts as directions", .5, .2, 76, GOLD, GOLD); self.go(FadeIn(a)); self.on("b1", "idea", 1, d=-.4); b = plate("still an idea", .5, -1.35, 56); self.go(FadeIn(b)); self.until(self.T["c1"] - .1)
        # ---- room
        F = Painted(fit, n=0., wide=0., words=0., **{"in": 0.}); tg = tag(); self.swap([W, a, b], [F, tg], t=.4); self.play(F.to("n", 1., rate_func=linear), run_time=self.left("c1", "64", d=.5)); self.on("c1", "fit", d=-.2); self.play(F.to("in", 1.), run_time=1.0); self.on("c1", "512", d=-.1); n = plate("512 numbers", 0, 3.3, 60, FOAM, BLUE); self.go(FadeIn(n)); self.on("c1", "gpt", d=-.6); self.play(F.to("wide", 1.), F.to("words", .55), FadeOut(n), run_time=.8); self.on("c1", "768", d=-.1); n = plate("GPT-2: 768 numbers", 0, 3.3, 60, FOAM, BLUE); self.go(FadeIn(n))
        self.on("c1", "room", d=-.2); self.play(F.to("words", 1.), run_time=.8)
        for w, s, x, y in (("weekdays", "Monday", -4.0, 1.2), ("ferrets", "ferret", 3.9, 1.3), ("parrots", "Paris", -3.8, -1.6), ("everything", "everything else", 3.3, -2.5)): self.on("c1", w, d=-.15); self.go(FadeIn(plate(s, x, y, 70), scale=1.5), t=.4)
        self.on("c1", "where", d=-.2); q = big("?", 0, .2, 330, GOLD, 26); self.go(FadeIn(q, scale=.5), t=.5); self.until(self.T["c1"] + 18.4); X = [m for m in self.mobjects if not isinstance(m, (ValueTracker, Painted))]; pl = RoundedRectangle(width=13.2, height=3.3, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, .1, 0]).set_z_index(18); e = VGroup(big("Next", 0, 1.0, 50, SOFT), big("More Ideas Than Dimensions", 0, -.3, 66)); self.go(*[FadeOut(m) for m in X], t=.25); self.go(FadeIn(pl), FadeIn(e), t=.5); self.finish(END)
