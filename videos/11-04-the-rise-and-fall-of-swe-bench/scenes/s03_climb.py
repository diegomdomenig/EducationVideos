"""11.4, scene 3: the climb, and the notice."""
from kit import *

T = dict(a1=0.4, a2=6.9, b1=14.0, c1=19.6)
END = 30.8
MUSIC = [(0, .45), (7, .5), (15, .75), (20, .25), (28, .35)]

KEEP = np.sort(np.random.default_rng(21).permutation(2294)[:500]); SEEN_ = np.random.default_rng(21).permutation(2294)[:1699]
class Sieve(Canvas):
    """2,294 lamps. look: ninety-three programmers go through 1,699 of them. keep: 500 come forward, the others leave."""
    base = dict(look=0., keep=0.)
    def draw(self, g, v, t):
        planks(g, t, .75, 3); x, y = place(2294, 74, -6.95, 6.95, -3.05, 3.85); X, Y = place(500, 25, -6.7, 6.7, -3.0, 3.8); order = np.full(2294, 9.); order[SEEN_] = np.arange(1699) / 1699; now = (order < v["look"]).astype(float); hot = np.exp(-((order - v["look"]) / .015) ** 2) * (0 < v["look"] < 1); lit = .25 * now + .75 * hot; f = ease(0, 1, v["keep"]); a = np.full(2294, 1 - f); r = np.full(2294, .062); a[KEEP] = 1; x, y = x.copy(), y - 1.2 * f * (~np.isin(np.arange(2294), KEEP)); x[KEEP] += (X - x[KEEP]) * f; y[KEEP] = y[KEEP] + (Y - y[KEEP]) * f; r[KEEP] += .07 * f; lit[KEEP] = np.maximum(lit[KEEP], .75 * f); lamps(g, x, y, r, lit, t, a)


class Climb(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Towers(l=2., cloth=1.); p = card("SWE-bench, passes the tests", 0, 3.1, 32); self.play(m.start(), FadeIn(p), run_time=.35); n = score(m, "l", 1.65); self.add(n)
        L = [card("look", 0, 1.6, 50), card("try", -2.0, .1, 46), card("run the tests", 1.45, .1, 38)]; self.on("a1", "loop", d=-.3); self.play(*[FadeIn(q) for q in L], run_time=.35)
        self.on("a1", "look", d=-.15); self.play(bump(L[0], 1.2), run_time=.6); self.on("a1", "try", d=-.15); self.play(bump(L[1], 1.2), run_time=.6); self.play(bump(L[2], 1.2), m.to("l", 6), run_time=.6); self.on("a1", "climb", d=-1.1); self.play(m.to("l", 20), bump(L[0], 1.2), run_time=1.5)
        self.until(T["a2"] - .3); s = Sieve(); self.show(s); self.on("a2", "93", d=-.2); c = card("93 programmers check", 0, .4, 64); self.play(FadeIn(c), run_time=.25); self.play(s.to("look", 1), run_time=2.6, rate_func=linear); self.on("a2", "kept", d=-.1); self.play(FadeOut(c), s.to("keep", 1), run_time=.9); c = card("500 kept", 0, .4, 88); self.play(FadeIn(c), run_time=.3)
        # ---- 33 to 81
        self.until(T["b1"] - .3); m = Towers(l=0., cloth=1.); p = card(["SWE-bench Verified:", "500 problems"], .3, 2.8, 34); q = source("OpenAI, 13 August 2024 and 23 February 2026"); self.show(m, p, q); n = score(m, "l", 1.65); self.add(n); self.play(m.to("l", 33), run_time=.8); d = card("August 2024", .3, .95, 38); self.play(FadeIn(d), run_time=.25); self.until(T["b1"] + 2.4); d2 = card("February 2026", .3, .95, 38); self.play(m.to("l", 75), run_time=1.0); self.play(m.to("l", 81), FadeOut(d), FadeIn(d2), run_time=.8)
        # ---- the notice
        self.on("c1", "openai", d=-.2); self.play(FadeOut(d2), FadeOut(p), FadeOut(n), run_time=.25); c = card(["OpenAI, 23 February 2026:", "\u201cwe have stopped reporting", "SWE-bench Verified scores\u201d"], .1, 1.0, 36, tilt=-.02); self.play(FadeIn(c, scale=1.25), run_time=.35); self.play(m.to("flick", .35), run_time=.4); self.play(m.to("flick", 0), run_time=.6)
        self.on("c1", "everybody", d=-.2); self.play(bump(c, 1.06), run_time=.7); self.on("c1", "what", d=-.2); self.play(FadeOut(c), run_time=.25); w = card("what had they seen?", 0, 1.0, 46); self.play(FadeIn(w), m.to("night", .5), run_time=.6); self.close(END, .3)
