"""5.7, scene 7: counting the later credit as well, and the dial between trusting the critic and waiting for the end."""
from kit import *

T = dict(a1=0.5, b1=16.1, c1=34.5, d1=52.5, e1=60.0)
END = 68.7
MUSIC = [(0, .5), (9, .8), (16, .5), (34.4, .7), (52.4, .6), (64, .8)]
N, WINS = 90, 30; AX = lambda v: -5.35 + (v + 4) * .345; FLOOR = -.95; PHI = np.pi * (3 - 5 ** .5); spiral = lambda k: np.array([.150 * (k + .5) ** .5 * np.cos(k * PHI), .150 * (k + .5) ** .5 * np.sin(k * PHI)])
_r = np.random.default_rng(3); ORDER, LUCK = _r.permutation(N), np.clip(_r.normal(0, 2., N), -3., 2.)
PAY = np.where(np.random.default_rng(0).random(3000) < 1 / 3, 26., -1.); RUNNING = np.cumsum(PAY) / np.arange(1, 3001)


def games(m, c, v):
    """The credit of 5 × 3 in 90 games, by a critic that says 0. lam: the dial. n: games so far. luck: a longer game."""
    a, lam = v["a"], v["lam"]; stroke(c, [(AX(-4), FLOOR), (AX(30), FLOOR)], .05, SOFT, a)
    for q in (-1, 8, 26): stroke(c, [(AX(q), FLOOR), (AX(q), FLOOR - .16)], .05, SOFT, a)
    if v["true"] > .01: dashed(c, (AX(8), FLOOR), (AX(8), 2.35), .05, INK, v["true"] * a)
    for i in range(N):
        f = float(np.clip(v["n"] - ORDER[i], 0, 1))
        if f < .01: continue
        win = i < WINS; o = mix(spiral(N - WINS + i), spiral(i), lam) if win else spiral(i - WINS); x = AX(-1 + (27 * lam if win else 0) + v["luck"] * LUCK[i]) + o[0]; y = .72 + o[1] + 1.2 * (1 - f) ** 2; disc(c, x, y, .115, COIN if win else "#AEB6C8", f * a)
    if v["avg"] > .01: x = AX(-1 + 9 * lam); ink(c, GOLD, v["avg"] * a); c.move_to(x, FLOOR + .02); c.line_to(x - .22, FLOOR - .40); c.line_to(x + .22, FLOOR - .40); c.close_path(); c.fill()
    if v["miss"] > .01 and lam < .97: x = AX(-1 + 9 * lam); arrow(c, (AX(8), 2.12), (x, 2.12), .10, WRONG, v["miss"] * a, .4)
    if v["knob"] > .01: knob(c, 0, -3.05, .80, lam, v["knob"] * a)


CY = lambda v: -2.6 + .186 * (v + 4); CX = lambda k: -5.6 + 11.2 * k / 3000
def long_run(m, c, v):
    a = v["a"]; k = int(v["k"])
    for q in (0, 8, 26): stroke(c, [(CX(0), CY(q)), (CX(3000), CY(q))], .02, EDGE, .8 * a)
    dashed(c, (CX(0), CY(8)), (CX(3000), CY(8)), .05, INK, a)
    for i in range(0, k, 9): disc(c, CX(i + 1), CY(PAY[i]), .05, SOFT, .55 * a)
    if k > 1: pts = [(CX(i + 1), CY(RUNNING[i])) for i in [*range(0, min(k, 200)), *range(200, k, 6)]]; stroke(c, pts, .24, COIN, .15 * a); stroke(c, pts, .09, COIN, a); light(c, *pts[-1], .14, "#FFFBEA", a)
    y = CY(-1 + 9 * v["fix"]); stroke(c, [(CX(0), y), (CX(max(k, 1)), y)], .24, WRONG, .15 * a * (1 - v["fix"])); stroke(c, [(CX(0), y), (CX(max(k, 1)), y)], .09, rgb(WRONG) * (1 - v["fix"]) + rgb(INK) * v["fix"], a)


def later(m, c, v):
    """In a longer game: how much each later step counts."""
    a = v["a"]; knob(c, 3.55, 1.05, 1.25, v["lam"], a)
    for k in range(7): h = 1.55 * v["lam"] ** k; rect(c, 1.05 + .72 * k, -2.95, .56, max(h, .02), COIN, a * (.95 if k else 1))
    stroke(c, [(.95, -2.98), (6.1, -2.98)], .04, EDGE, a)


class Dial(VoiceScene):
    T, sid = T, "s07_dial"
    def construct(self):
        F = Flight((1, 0, 27)); self.play(FadeIn(F), FadeIn(F.text), run_time=.4); self.on("a1", "later", d=-.2); self.go(Indicate(F.creds[1], color=INK, scale_factor=1.3), t=.7); self.on("a1", "1st", d=-.2) if any(clean(w) == "1st" for w, _ in HEARD[self.sid]["a1"]) else self.on("a1", "first", d=-.2)
        self.play(F.to("copy", 1.), run_time=1.3); self.on("a1", "without", d=-.1); stay = plate("a copy", -4.35, 3.05, 54, COIN); self.play(FadeIn(stay), Indicate(F.creds[1], color=INK, scale_factor=1.3), run_time=.7)
        self.on("a1", "look", d=-.2); self.go(Indicate(F.creds[0], color=INK, scale_factor=1.3), t=.8); self.on("a1", "minus", d=-.2); eq = plate("−1 + 27 = 26", -4.35, 3.05, 50, COIN); self.play(FadeOut(stay), FadeIn(eq), run_time=.35)
        self.on("a1", "mistake", d=-.3); self.play(F.to("v1", 9.), run_time=.7); self.play(F.to("v1", 3.), run_time=.6); self.play(F.to("v1", 0.), run_time=.5)
        # ---- many games
        self.until(self.T["b1"] - .1); G = Painted(games, live=False, a=0., lam=1., n=0., luck=0., true=0., avg=0., miss=0., knob=0.); self.add(G); hd = label("credit of 5 × 3, game by game", 0, 3.0, 52, INK, "BOLD"); ti = VGroup(*[label(s, AX(q), FLOOR - .62, 44, INK, "BOLD") for s, q in (("−1", -1), ("26", 26))]); self.play(F.to("a", 0.), FadeOut(F.text), FadeOut(eq), G.to("a", 1.), FadeIn(hd), FadeIn(ti), run_time=.5); self.remove(F)
        outs = VGroup(*[plate(s, x, -3.0, 44, col) for s, x, col in (("+ 7  →  26", -4.4, COIN), ("− 7  →  −1", 0, INK), ("× 7  →  −1", 4.4, INK))])
        self.play(G.to("n", 36.), run_time=self.left("b1", "plus", d=-.2), rate_func=linear); self.play(G.to("n", 45.), FadeIn(outs[0]), run_time=.4, rate_func=linear); self.play(G.to("n", 75.), run_time=self.left("b1", "minus", d=-.6), rate_func=linear); self.play(G.to("n", 90.), FadeIn(outs[1:]), run_time=.5, rate_func=linear); self.on("b1", "average", d=-.3); av = Dialled(lambda: float(np.floor(2 * (-1 + 9 * G["lam"]) + .5) / 2), lambda: AX(-1 + 9 * G["lam"]), lambda: FLOOR - 1.05, [(k / 2, ("−" if k < 0 else "") + (half(k / 2) if abs(k) != 1 else "½"), GOLD) for k in range(-2, 17)], 60); an = label("average", AX(8) + 1.75, FLOOR - 1.0, 40, GOLD); self.play(G.to("avg", 1.), FadeIn(av), FadeIn(an), run_time=.35)
        self.on("b1", "right", d=-.2); tr = label("true: 8", AX(8) + 1.1, 1.95, 42, INK); self.play(G.to("true", 1.), FadeIn(tr), run_time=.35); self.on("b1", "longer", d=-.2); lo = plate("a longer game: illustration", 0, -3.2, 40, INK); self.play(FadeIn(lo), FadeOut(outs), FadeOut(ti), G.to("luck", 1.), run_time=1.0)
        # ---- the dial
        self.until(self.T["c1"] - .1); tc, ws = VGroup(label("trust", -3.3, -2.75, 46, INK, "BOLD"), label("the critic", -3.3, -3.35, 46, INK, "BOLD")), VGroup(label("wait", 3.3, -2.75, 46, INK, "BOLD"), label("and see", 3.3, -3.35, 46, INK, "BOLD")); self.play(FadeOut(lo), FadeOut(an), FadeIn(ti[1]), G.to("luck", 0.), G.to("knob", 1.), FadeIn(tc), FadeIn(ws), run_time=.6); self.on("c1", "up", d=-.4); self.go(Indicate(ws, color=GOLD), t=.7); self.on("c1", "jumps", d=-.3); self.go(Indicate(ti[1], color=GOLD, scale_factor=1.4), t=.7)
        self.on("c1", "down", d=-.4); self.play(G.to("lam", 0.), FadeOut(ti[1]), run_time=1.8); self.go(Indicate(tc, color=GOLD), t=.6); self.on("c1", "repeats", d=-.2); ms = label("the critic’s mistake", AX(8) + 2.8, 1.15, 42, WRONG); self.play(G.to("miss", 1.), FadeIn(ms), run_time=.4)
        self.on("c1", "halfway", d=-.2); mid = label("12½", AX(12.5), FLOOR - .62, 44, INK, "BOLD"); self.play(G.to("lam", .5), FadeOut(ms), run_time=1.3); hh = label("half the mistake, half the jumping", 0, 3.0, 52, GOLD, "BOLD"); self.play(FadeOut(hd), FadeIn(mid), run_time=.2); self.go(FadeIn(hh), t=.3)
        # ---- one kind averages out
        self.until(self.T["d1"] - .1); R = Painted(long_run, live=False, a=0., k=1., fix=0.); self.add(R); al = VGroup(*[label(s, -6.15, CY(q) - .14, 40, INK if q == 8 else SOFT) for s, q in (("0", 0), ("8", 8), ("26", 26))], label("3,000 games", 4.7, -3.25, 38, SOFT)); self.play(G.to("a", 0.), *[FadeOut(m) for m in (tc, ws, av, tr, hh, mid)], R.to("a", 1.), FadeIn(al), run_time=.5); self.remove(G, av); own = tag("our run, seed 0"); self.add(own)
        n1 = plate("wait and see: average so far", 1.6, CY(16.5), 42, COIN); n2 = plate("trust the critic", 2.9, CY(3.4), 42, WRONG); self.on("d1", "jumping", d=-.1); self.play(FadeIn(n1), R.to("k", 500.), run_time=1.2, rate_func=linear); self.play(R.to("k", 3000.), run_time=self.left("d1", "critics", d=-.1), rate_func=linear); self.go(FadeIn(n2), t=.35); self.on("d1", "itself", d=-.4); n3 = plate("a better critic", -2.6, -3.1, 42, INK); self.go(FadeOut(n2), t=.2); self.play(R.to("fix", 1.), FadeIn(n3), run_time=1.0)
        # ---- where it comes from
        self.until(self.T["e1"] - .1); P = VGroup(sheet(6.1, 6.6), typed(["High-Dimensional", "Continuous Control", "Using Generalized", "Advantage Estimation"], -2.6, 2.35, 35, .60, PENCIL, "BOLD"), typed(["Schulman, Moritz, Levine,", "Jordan & Abbeel, 2015"], -2.6, -.55, 30, .50, PENCIL), ink_lines(5.1, 6, .26).move_to([0, -2.2, 0])).move_to([-3.45, .1, 0]); P[0].set_z_index(5); P[1:].set_z_index(6); Z = Painted(later, live=False, a=0., lam=1.); self.add(Z); lm = label("λ", 5.6, 1.5, 110, COIN, "BOLD"); self.play(R.to("a", 0.), *[FadeOut(m) for m in (al, n1, n3, own)], FadeIn(P), Z.to("a", 1.), FadeIn(lm), run_time=.5); self.remove(R); ex = label("each later step counts less", 3.55, -3.55, 34, SOFT); self.on("e1", "schulman", d=-.2) if any(clean(w) == "schulman" for w, _ in HEARD[self.sid]["e1"]) else self.wait(.8)
        self.play(Z.to("lam", .8), FadeIn(ex), run_time=1.4); self.on("e1", "advantage", d=-1.0); hl = VGroup(*[highlight(l) for l in P[1][2:]]).set_z_index(5.5); self.play(FadeIn(hl), run_time=.4); self.play(Z.to("lam", .6), run_time=1.0); self.play(Z.to("lam", .85), run_time=1.0); self.finish(END)
