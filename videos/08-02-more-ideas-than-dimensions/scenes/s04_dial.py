"""8.2, scene 4: the dial. Elhage et al. 2022 show three settings (page 2); all arrows here are from our own runs of their recipe, data/five_in_two.json. Each setting is a run of its own, and the way from one to the next is drawn."""
from itertools import permutations
from kit import *

T = dict(a1=0.4, b1=20.5, c1=26.4, d1=40.2, e1=56.5, f1=67.6, g1=76.6)
END = 83.6
MUSIC = [(0, .5), (20, .5), (26, .5), (40, .8), (46, .6), (56, .4), (63, .1), (65.6, 0), (66.2, 1.), (75, .8), (83, .6)]
RUNS = json.loads((DATA / "five_in_two.json").read_text())["dial"]; OFTEN = [r["present"] for r in RUNS]; SAID = ["always", "9 in 10", "8 in 10", "7 in 10", "6 in 10", "1 in 2", "4 in 10", "3 in 10", "1 in 5", "1 in 6", "1 in 7", "1 in 8", "1 in 10", "1 in 20"]
SX, SY, SR = 3.6, -.15, 2.55; DX, DY, DR = -4.05, -.62, 2.15


def follow():
    """Every run turned, and its arrows numbered, so that as little as possible moves from one run to the next: a run knows neither which way is up nor which arrow is whose."""
    first = np.array(RUNS[0]["W"]).T; i, j = np.argsort(-np.hypot(*first.T))[:2]; a, b = (np.arctan2(first[k][1], first[k][0]) for k in (i, j)); s = np.pi / 2 - a; flip = np.sin(b - a) > 0
    def turn(P, t, f): z = (P[:, 0] + 1j * P[:, 1]) * np.exp(1j * t); z = -np.conj(z) if f else z; return np.c_[z.real, z.imag]
    out = [turn(first, s, flip)]; PM = np.array(list(permutations(range(5))))
    for r in RUNS[1:]:
        P = np.array(r["W"]).T; best = None
        for f in (0, 1):
            for t in np.radians(np.arange(0, 360, 2)): Q = turn(P, t, f); D = ((out[-1][:, None] - Q[None]) ** 2).sum(-1); cost = D[np.arange(5), PM].sum(1); k = int(cost.argmin()); best = min(best or (9e9,), (cost[k], t, f, k))
        out.append(turn(P, best[1], best[2])[PM[best[3]]])
    return out
PLACES = follow(); LONG = [np.hypot(*P.T) for P in PLACES]; WAY = []
for P in PLACES:
    a = np.degrees(np.arctan2(P[:, 1], P[:, 0])); WAY.append(a if not WAY else WAY[-1] + (a - WAY[-1] + 180) % 360 - 180)
where = lambda p: np.radians(220 - 260 * np.log(1 / p) / np.log(20))


def dial(m, c, v):
    """q: which run the needle points at, in between it glides. three: the paper's settings, more: ours."""
    q = v["q"]; g = float(np.interp(q, range(14), [where(p) for p in OFTEN])); glow(c, DX, DY, 3.3, "#5A6B96", .28); ink(c, "#2A3145"); c.set_line_width(.34); c.new_sub_path(); c.arc(DX, DY, DR, where(.05), where(1)); c.stroke(); ink(c, GOLD, .95); c.set_line_width(.13); c.new_sub_path(); c.arc(DX, DY, DR, g, where(1)); c.stroke()
    for i, p in enumerate(OFTEN):
        big_ = p in (1, .2, .1); z = v["three"] if big_ else v["more"] * clip(v["more"] * 2 - i / 14); u = np.array([np.cos(where(p)), np.sin(where(p))]); O = np.array([DX, DY]); r = .17 if big_ else .10
        if z > .01: disc(c, *(O + u * DR), r * 1.45 * z, BG); disc(c, *(O + u * DR), r * z, INK if big_ else GOLD)
        if big_ and v["mark"] > .01: glow(c, *(O + u * DR), .9, INK, .8 * v["mark"])
    u = np.array([np.cos(g), np.sin(g)]); disc(c, DX, DY, 1.42, "#1B2030"); ink(c, EDGE); c.set_line_width(.04); c.arc(DX, DY, 1.42, 0, 7); c.stroke(); O = np.array([DX, DY]); n = np.array([-u[1], u[0]]); poly(c, [O + u * (DR - .30), O + u * 1.44 + n * .20, O + u * 1.44 - n * .20], WARM); glow(c, *(O + u * (DR - .1)), .8, GOLD, .6)
IN = np.linspace(2.75, -2.75, 5); SIZE = [.52, .47, .42, .37, .32]
def network(m, c, v):
    """Five numbers through two, and back. go: how far the light has come. size: some count more."""
    g = v["go"]; X = (-5.0, 0, 5.0); val = [.9, .15, .7, .3, .55]; mid = [(0, 1.25), (0, -1.25)]
    for i, y in enumerate(IN):
        for j, (mx, my) in enumerate(mid):
            for x0, y0, x1, y1, s in ((X[0], y, mx, my, 0), (mx, my, X[2], y, 1)):
                stroke(c, [(x0, y0), (x1, y1)], .035, "#3A4460"); z = clip(g - s)
                if 0 < z < 1: k = min(1, z + .18); beamline(c, mix((x0, y0), (x1, y1), z), mix((x0, y0), (x1, y1), k), .9 * val[i], .06, WARM)
    for i, y in enumerate(IN): r = float(mix(.42, SIZE[i], v["size"])); lamp(c, X[0], y, r, val[i], 1., WARM); lamp(c, X[2], y, r, val[i] * clip(g * 4 - 7), 1., WARM)
    for x, y in mid: lamp(c, x, y, .72, .75 * clip(g * 3 - 2.4), 1., WAVE)
SHOW = [0, 8, 12]
def shapes(m, c, v):
    """The three settings of the paper, side by side."""
    for k, i in enumerate(SHOW):
        X = (-4.6, 0, 4.6)[k]; z = v["n"]; box(c, X, -.75, 4.2, 4.2, .12, "#161B28", 1, "#3A4460", .035); stroke(c, [(X - 2.05, -.75), (X + 2.05, -.75)], .025, "#46536F"); stroke(c, [(X, -2.8), (X, 1.3)], .025, "#46536F"); O = np.array([X, -.75]); glow(c, *O, 1.9, WARM, .20)
        for P in PLACES[i]: arrow(c, O, O + P * 1.62 * z, .085, INK if np.hypot(*P) < .5 else GOLD, 1., .34, .8)
        disc(c, *O, .09, INK)


class Dial(VoiceScene):
    T, sid = T, "s04_dial"
    def to_run(self, W, i): return W.lay(L=LONG[i], angles=WAY[i])
    def snap(self, W, D, i, t=.55, shock=True): W.set(shock=.001 if shock else 0.); self.play(*[a for a in self.to_run(W, i)], D.to("q", float(i)), W.to("shock", 1. if shock else 0., rate_func=linear), run_time=t, rate_func=rate_functions.ease_out_back if False else smooth); W.set(shock=0.)
    def construct(self):
        # ---- the paper, then its network
        pg = VGroup(sheet(8.6, 6.6)); t1 = label("Toy Models of Superposition", 0, 1.95, 40, "#20232C", "BOLD"); t2 = label("Nelson Elhage, and fifteen others", 0, .95, 34, "#20232C"); t3 = label("Anthropic, Harvard · September 2022", 0, .30, 28, "#5B5F6B"); hl = highlight(label("Nelson Elhage", 0, .95, 34)).move_to([t2.get_left()[0] + 1.37, 1.07, 0]); li = ink_lines(7.2, 9, .30).move_to([0, -1.65, 0]); page = VGroup(pg, li); self.go(FadeIn(page), FadeIn(t1), FadeIn(t2), FadeIn(t3), t=.35); t1.may_overlap = t2.may_overlap = True; self.on("a1", "nelson", d=-.1); self.add(hl); self.bring_to_front(t2); self.play(swipe(hl), run_time=.6); self.on("a1", "let", d=-.2)
        N = Painted(network, go=0., size=0.); so = source("Elhage et al. 2022"); self.swap([page, t1, t2, t3, hl], [N, so], t=.45); self.on("a1", "squeeze", d=-.4); self.play(N.to("go", 1., rate_func=linear), run_time=1.2); h = plate("only two", 0, -2.85, 46, FOAM, WAVE); self.go(FadeIn(h)); self.on("a1", "all", d=-.2); self.play(N.to("go", 2., rate_func=linear), run_time=1.3); self.on("a1", "count", d=-.3); self.play(N.to("size", 1.), run_time=.9); self.on("a1", "dial", d=-.5)
        # ---- the dial and the sheet
        D = Painted(dial, z=-4, q=0., three=0., more=0., mark=0.); W = Wheel(x=SX, y=SY, R=SR / 1.12, **{f"l{i}": .02 for i in range(5)}, **{f"o{i}": 0. for i in range(5)}); hd = VGroup(big("how often each", DX + .1, 3.52, 42, SOFT), big("idea comes up", DX + .1, 2.96, 42, SOFT)).set_z_index(22); self.swap([N, h], [D, W, hd], t=.45); now = live(lambda: SAID[int(round(D["q"]))], DX, DY - .16, 52, GOLD, all=SAID); self.add(now)
        self.on("a1", "often", d=-.2); self.play(D.to("q", 13., rate_func=there_and_back), run_time=2.2); self.until(self.T["b1"] - .1); L = [label(s, x, y, 46, INK, "BOLD") for s, x, y in (("always", -5.65, -3.02), ("1 in 5", -3.5, 1.92), ("1 in 10", -.98, .78))]; self.on("b1", "three", d=-.3); self.play(D.to("three", 1.), D.to("mark", 1.), *[FadeIn(q) for q in L], run_time=.5); self.on("b1", "i", d=-.2); tg = small("their recipe, run again by us, one run per setting. Movement: drawn", -6.75, -3.66, INK, 31); self.play(FadeOut(so), D.to("mark", 0.), run_time=.25); self.play(D.to("more", 1.), FadeIn(tg), run_time=1.2)
        # ---- always: two of them
        self.on("c1", "every", d=-.3); r = np.random.default_rng(3); W.set(**{f"a{i}": float(WAY[0][i] + r.uniform(-90, 90)) for i in range(5)}, **{f"l{i}": .02 for i in range(5)}); self.play(*W.lay(L=r.uniform(.35, .75, 5), on=[1] * 5), run_time=.6); self.play(*W.lay(angles=[W[f"a{i}"] + q for i, q in enumerate(r.uniform(-30, 30, 5))]), run_time=.6); self.on("c1", "keeps", d=-.4); self.play(*self.to_run(W, 0), run_time=1.5); k = live(lambda: f"{int(kept.get_value())} ideas kept", SX, 3.14, 52, GOLD, all=[f"{i} ideas kept" for i in range(2, 6)]) if (kept := ValueTracker(2)) else None; self.on("c1", "right", d=-.3)
        x0, y0 = SX, SY; sq = Square(.34, stroke_color=GOLD, stroke_width=4).move_to([x0 + .17, y0 + .17, 0]).set_z_index(4); self.play(FadeIn(k), Create(sq), run_time=.4); self.on("c1", "turn", d=-.2); self.go(FadeOut(sq), t=.2)
        for i in (1, 2, 3): self.snap(W, D, i, .42, False)
        self.until(self.T["d1"] - .1); kept.set_value(3); self.snap(W, D, 4, .5, False); self.on("d1", "other", d=-.35)
        # ---- the cross
        self.play(D.to("q", 4.8), *W.lay(angles=[a + d for a, d in zip(WAY[4], (4, -5, 5, -4, 6))]), run_time=.5); self.on("d1", "squeezed", d=-.25); kept.set_value(4); self.snap(W, D, 5, .6); self.on("d1", "opposite", d=-.6)
        four = sorted([i for i in range(5) if LONG[5][i] > .5], key=lambda i: WAY[5][i] % 360); up = min(four, key=lambda i: abs((WAY[5][i] - 90 + 180) % 360 - 180)); down = min(four, key=lambda i: abs((WAY[5][i] + 90 + 180) % 360 - 180)); a = np.radians(WAY[5][up]); tip = [float(np.cos(a)), float(np.sin(a))]; self.play(W.to(f"lit{up}", .9), W.to(f"lit{down}", .9), run_time=.35); self.play(W.to(f"lit{up}", 0.), W.to(f"lit{down}", 0.), run_time=.35); self.on("d1", "mention", d=-.1); W.set(b=1.); self.play(W.to("bx", .85 * tip[0]), W.to("by", .85 * tip[1]), W.to(f"lit{up}", 1.), run_time=.6)
        self.on("d1", "falls", d=-.2); lo = plate("below zero", SX, SY - SR - .02, 44, "#AAB3C6"); self.play(FadeIn(lo), W.to(f"o{down}", .25), run_time=.4); self.on("d1", "removes", d=-.1); self.play(FadeOut(lo), run_time=.4); self.on("d1", "both", d=-.4); self.play(W.to(f"o{down}", 1.), W.to(f"lit{down}", 1.), run_time=.3); self.play(W.to("bx", .12 * tip[0]), W.to("by", .12 * tip[1]), W.to(f"lit{up}", 0.), W.to(f"lit{down}", 0.), run_time=1.1); self.until(self.T["e1"] - .4); self.play(W.to("b", 0.), run_time=.25)
        # ---- nothing for a long time
        self.on("e1", "nothing", d=-.6)
        for i in (6, 7, 8): self.play(*self.to_run(W, i), D.to("q", float(i)), run_time=.95, rate_func=linear)
        self.on("e1", "same", d=-.1); self.play(W.to("ring", 1.), run_time=.3); self.play(W.to("ring", 0.), run_time=.5); self.on("e1", "expect", d=-.2); q = big("?", SX + 1.62, 1.05, 130, GOLD); L[2].set_color(GOLD); self.go(FadeIn(q, scale=.6)); self.until(self.T["f1"] - 1.75); self.play(FadeOut(q), D.to("q", 8.8), *W.lay(angles=[a + d for a, d in zip(WAY[8], (5, -6, 5, -5, 9))]), run_time=.55); kept.set_value(5); self.snap(W, D, 12, .7)
        # ---- the wheel
        t0 = W["a0"]; near = min(range(5), key=lambda i: abs((W[f"a{i}"] - 90 + 180) % 360 - 180)); d = (90 - W[f"a{near}"] + 180) % 360 - 180; self.on("f1", "wheel", d=-.2); self.play(W.to("turn", d), W.to("ring", 1.), run_time=.8); order = sorted(range(5), key=lambda i: -((W[f"a{i}"] + d - 90) % 360 - 360) % 360); self.on("f1", "spokes", d=-.3)
        for i in order: self.play(W.to(f"lit{i}", 1.), run_time=.13)
        self.play(*[W.to(f"lit{i}", 0.) for i in range(5)], run_time=.5); g = big("about 72°", SX, -.42, 44, GOLD) if False else plate("about 72° each", SX, SY - SR - .02, 44, GOLD, GOLD); self.on("f1", "72", d=-.2); self.go(FadeIn(g)); self.on("f1", "rare", d=-.6); self.play(now.animate(rate_func=there_and_back).set_opacity(.4), W.to("shock", .99, rate_func=linear), run_time=.9); W.set(shock=0.); self.until(self.T["g1"] - .3)
        # ---- the name
        X = Painted(shapes, n=0.); ti = big("superposition", 0, 3.05, 84, GOLD); M = [label(s, x, 1.62, 44, INK, "BOLD") for s, x in (("always", -4.6), ("1 in 5", 0), ("1 in 10", 4.6))]; so = source("settings of Elhage et al. 2022, page 2"); tg2 = tag("our runs"); self.swap([m for m in self.mobjects if not isinstance(m, ValueTracker)], [X, *M, so, tg2], t=.5); self.play(X.to("n", 1.), run_time=1.0, rate_func=rate_functions.ease_out_back); self.on("g1", "superposition", d=-.2); self.play(FadeIn(ti, scale=1.2), run_time=.5); self.finish(END)
