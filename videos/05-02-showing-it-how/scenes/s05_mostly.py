"""5.2, scene 5: practice can teach a skill, judges fall for the voice, and new facts are risky. Gudibande 2023, Raghavendra 2024, Gekhman 2024."""
from kit import *

T = dict(a1=0.6, b1=14.1, b2=28.0, c1=39.4, d1=51.3)
END = 67.8
MUSIC = [(0, .5), (11, .65), (18, .5), (28, .6), (40, .5), (50, .4), (60, .6)]


def cards(m, c, v): wall(c, -2.1, .1, 9.0, 7.2, v["n"], v["a"])
def twins(m, c, v):
    a = v["a"]; t = m.time
    for s, x in enumerate((-3.4, 3.4)):
        p = v["split"]; x *= p; tower(c, x, -.25 - .95 * p, 3.1 - .85 * p, 1., t + 3 * s * p, a)
        for k in range(16):       # examples raining into the tower
            y = 2.6 - ((t * .55 + k / 16) % 1) * 1.6; o = a * v["rain"] * np.clip((y - 1.0) / .3, 0, 1); xx = x - 2.4 + (k * 7 % 16) * .32; w = .9
            rect(c, xx - w / 2 + .3, y, w, .20, (SLATE if s == 0 else GOLD), o)
            rect(c, xx - w / 2 + .3, y, .25, .20, "#39415A", o)
def two(m, c, v): wall(c, -3.4, .05, 6.0, 5.0, v["l"], v["a"]); wall(c, 3.4, .05, 6.0, 5.0, v["r"], v["a"])


_q = np.random.default_rng(7); JX = _q.uniform(-.5, .5, 100); BIN = np.array([0] * 84 + [1] * 14 + [2, 2])[_q.permutation(100)]; RK = np.array([np.sum(BIN[:k] == BIN[k]) for k in range(100)])
def judge(m, c, v):
    """A hundred verdicts drop to the answer that was preferred. Two of a hundred stay unassigned, as in the paper's rounded table."""
    a = v["a"]
    for k in range(98):
        if BIN[k] == 2: continue
        p = np.clip(v["n"] * 1.25 - .25 * 0 - k / 100, 0, .25) * 4
        if p <= 0: continue
        n = RK[k]; x1, y1 = ((-5.75 + (n % 12) * .43, -2.55 + (n // 12) * .43) if BIN[k] == 0 else (-.42 + (n % 3) * .43, -2.55 + (n // 3) * .43)); e = 1 - (1 - p) ** 2; x, y = JX[k] * (1 - e) + x1 * e, 2.4 + (y1 - 2.4) * p ** 2; disc(c, x, y, .17, GOLD if BIN[k] == 0 else SOFT, a)
def facts(m, c, v):
    plain(c, m.time, v["a"], red=v["bad"])
    for k in range(9):
        f = np.clip(v["new"] * 9 - k, 0, 1)
        if f > 0: x, y = 1.9 + .42 * (k % 5) - .2 * (k // 5), -1.35 - .32 * (k // 5); glow(c, x, y, .5, GOLD, .7 * f * v["a"]); disc(c, x, y, .09, GOLD, f * v["a"]); stroke(c, [(x, y), (x, y + 5 * (1 - f) + .01)], .02, GOLD, (1 - f) * v["a"])


class Mostly(VoiceScene):
    T, sid = T, "s05_mostly"
    def construct(self):
        C = Painted(cards, a=0., n=20.); self.add(C); s = source("Gudibande et al. 2023, Table 1"); R = VGroup(label("trivia", 4.75, 2.75, 40, SOFT), label("20%", 4.75, 1.75, 66, INK, "BOLD"), label("untouched", 4.75, 1.3, 28, SOFT)); self.play(C.to("a", 1.), FadeIn(s), FadeIn(R), run_time=.5)
        r2 = VGroup(label("15%", 4.75, .15, 66, SOFT, "BOLD"), label("100,000 answers", 4.75, -.30, 28, SOFT), label("about everything", 4.75, -.66, 28, SOFT)); self.on("a1", "instead", d=-.1); self.play(C.to("n", 15.), FadeIn(r2), run_time=.8); self.on("a1", "6000" if any(w == "6000" for w, _ in HEARD[self.sid]["a1"]) else "trivia", d=-.3); r3 = VGroup(label("6,000 trivia questions", 4.75, -2.6, 32, GOLD)); self.play(FadeIn(r3), run_time=.3); self.on("a1", "score", d=-.3); self.play(C.to("n", 27.), run_time=self.left("a1", "27", d=-.1, least=1.), rate_func=linear); n3 = label("27%", 4.75, -2.05, 84, GOLD, "BOLD"); self.play(FadeIn(n3, scale=1.2), run_time=.35)
        # ---- the twins
        self.until(self.T["b1"] - .1); self.play(C.to("a", 0.), *[FadeOut(q) for q in (s, R, r2, r3, n3)], run_time=.35); self.remove(C); W = Painted(twins, a=0., rain=0., split=0.); self.add(W); s2 = source("Raghavendra et al. 2024, Llama-3 8B"); self.play(W.to("a", 1.), FadeIn(s2), run_time=.4); sm = label("one model", 4.1, 0, 56, INK, "BOLD"); self.play(FadeIn(sm), run_time=.3); self.on("b1", "researchers", d=-.4); self.play(FadeOut(sm), run_time=.25); self.play(W.to("split", 1.), run_time=.9); self.on("b1", "thousand", d=-.4); p1 = plate("1,000 general examples", -3.4, 3.3, 36); self.play(FadeIn(p1), W.to("rain", 1.), run_time=.5); self.on("b1", "maths", d=-.6); p2 = plate("1,000 maths problems", 3.4, 3.3, 36, GOLD, GOLD); self.play(FadeIn(p2), run_time=.35)
        self.until(self.T["b2"] - .1); B = Painted(two, a=0., l=0., r=0.); self.add(B); s3 = source("Raghavendra et al. 2024, Table 2"); self.play(W.to("a", 0.), B.to("a", 1.), FadeOut(s2), FadeIn(s3), run_time=.4); self.remove(W); self.play(B.to("l", 14.7), run_time=.7); a1 = label("15% of new problems", -3.4, -3.1, 42, INK, "BOLD"); self.play(FadeIn(a1), run_time=.25); self.on("b2", "47", d=-1.1); self.play(B.to("r", 46.5), run_time=1.0); a2 = label("47%", 3.4, -3.1, 42, GOLD, "BOLD"); self.play(FadeIn(a2), run_time=.25)
        self.on("b2", "improving", d=-.4); u = label("47%, and improving", 3.4, -3.1, 42, GOLD, "BOLD"); self.play(FadeOut(a2, run_time=.15), FadeIn(u), run_time=.35)
        # ---- the judge
        self.until(self.T["c1"] - .1); self.play(B.to("a", 0.), *[FadeOut(q) for q in (p1, p2, a1, u)], run_time=.35); self.remove(B); J = Painted(judge, a=1., n=0.); self.add(J); hd = plate("an AI compares the answers", 0, 3.3, 40); X = VGroup(*[RoundedRectangle(width=w, height=4.4, corner_radius=.15, stroke_color=c, stroke_width=4, fill_color=NODE, fill_opacity=.6).move_to([x, -.75, 0]) for x, w, c in ((-3.4, 5.5, INK), (0, 1.0, SOFT), (3.4, 5.5, GOLD))]).set_z_index(-8); X[1].stretch_to_fit_width(1.25); T1 = VGroup(label("got 15% right", -3.4, 1.72, 34, INK, "BOLD"), label("got 47% right", 3.4, 1.72, 34, GOLD, "BOLD"), label("neither", 0, 1.72, 28, SOFT)); X[0].move_to([-3.45, -.75, 0]); self.play(FadeIn(hd), FadeIn(X), FadeIn(T1), run_time=.45)
        self.on("c1", "side", d=-.3); self.play(J.to("n", 1.), run_time=self.left("c1", "time", d=.3, least=2.), rate_func=linear); v1 = VGroup(label("preferred 84%", -3.45, .72, 40, GOLD, "BOLD"), label("0.2%", 3.4, .72, 40, INK, "BOLD"), label("14%", 0, .72, 30, SOFT, "BOLD")); self.play(FadeIn(v1), run_time=.35); self.on("c1", "people", d=-.4); hv = plate("the voice wins again", 0, -3.47, 34, GOLD, GOLD); self.play(FadeIn(hv, scale=.9), run_time=.4)
        # ---- new facts
        self.until(self.T["d1"] - .1); self.play(J.to("a", 0.), *[FadeOut(q) for q in (hd, X, T1, v1, hv, s3)], run_time=.35); self.remove(J); F = Painted(facts, a=0., new=0., bad=0.); self.add(F); il = tag(); s4 = source("Gekhman et al. 2024"); self.play(F.to("a", 1.), FadeIn(il), FadeIn(s4), run_time=.4); n = plate("new facts", 2.7, -.45, 46, GOLD, GOLD); self.on("d1", "picked", d=-.5); self.play(FadeIn(n), run_time=.3); self.play(F.to("new", 1.), run_time=self.left("d1", "learned", d=.1, least=2.), rate_func=linear); self.on("d1", "mistakes", d=-.3); w = plate("old facts, now wrong", -3.3, .75, 46, WRONG, WRONG); self.play(F.to("bad", 1.), FadeIn(w), run_time=.8)
        self.on("d1", "so", d=-.1); g1 = plate("how it behaves", 0, 1.9, 58, GOLD, GOLD); self.play(FadeOut(n), FadeOut(w), FadeOut(s4), F.to("a", .6), F.to("bad", 0.), F.to("new", 0.), run_time=.35); self.play(FadeIn(g1), run_time=.35); self.on("d1", "behaves", d=-.3); k1 = polyline([(3.7, 1.9), (4.1, 1.45), (4.9, 2.6)], GOLD, 16); self.play(Create(k1), run_time=.5); self.on("d1", "usually", d=-.1); g2 = plate("what it knows", 0, -.3, 58); k2 = VGroup(polyline([(3.7, -.75), (4.6, .15)], WRONG, 16), polyline([(3.7, .15), (4.6, -.75)], WRONG, 16)); self.play(FadeIn(g2), run_time=.4); self.on("d1", "poor", d=-.1); self.play(Create(k2), run_time=.4); us = plate("usually", 0, -1.55, 34, SOFT); self.play(FadeIn(us), run_time=.3); self.finish(END)
