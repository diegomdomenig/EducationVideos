"""8.6, scene 5: Texas out, California in. Lindsey et al. 2025, figure "Interventions replacing Texas with other states, provinces, and countries"."""
from kit import *

T = dict(a1=0.6, b1=16.4, c1=23.5, d1=37.5)
END = 55.2
MUSIC = [(0, .7), (4.5, 1.), (15.5, .4), (16.6, .9), (24, .5), (38, .5)]
SETS = dict(cal=[("Sacramento", 97)], geo=[("Atlanta", 78)], byz=[("Constantinople", 93)])
SW = ("Texas", "California", "Georgia", "Byzantine Empire"); ANS = ("say Austin", "say Sacramento", "say Atlanta", "say Constantinople")


def right(m, c, v):
    if v["ask"] > .01: p = .5 + .5 * np.sin(3.4 * m.time); x, y = m.at["aus"]; glow(c, x, y + .1, 3.0, GOLD, (.35 + .35 * p) * v["ask"]); box(c, x, y, 3.0, 1.35, .67, "#241F10", v["ask"], GOLD, .09); stamp(c, T_("?", 110, GOLD), x, y, v["ask"], 1 + .08 * p)
    if v["same"] > .01: x, w = m.seat[SAID.index("Dallas")]; box(c, x, -3.38, w + .2, .92, .16, GOLD, .28 * v["same"], GOLD, .09)
    if v["hole"] > .01: x, y = m.at["tex"]; box(c, x, y, 2.3, .96, .48, "#07090E", v["hole"], "#59617A", .05)
def handle(m, c, v):
    water(m, c, 0, 15, 1., bright=.55, scale=1.5, seed=6); f = v["f"]; arrow(c, (-8 + 1.6 * f, -2.2), (mix(-8, 4.8, f)[()], 1.5), .42, GOLD, 1., 1.25, 1.)


class Swap(VoiceScene):
    T, sid = T, "s05_swap"
    def construct(self):
        T_("?", 110, GOLD); M = Map(swaps=SW, tops=ANS, plus=("", "+2×", "+2×", "+8×"), sets=SETS, extra=right, ask=0., same=0., hole=0., test=1., **Map.ALL); so = credit("Lindsey et al. 2025", -3.38, 26)
        self.go(FadeIn(M), t=.4); self.on("a1", "stays", d=-.2); self.play(M.to("same", 1.), run_time=.4); self.on("a1", "inside", d=-.1); self.play(M.to("same", 0.), run_time=.3)
        # ---- the swap
        self.on("a1", "out", d=-.5); self.play(M.to("w_0", -1.), M.to("s_tex", 0.), M.to("s_aus", .0), run_time=1.5); self.play(M.to("top_0", 0.), run_time=.3); self.on("a1", "lamps", d=-.2); self.play(M.to("w_1", 0.), run_time=2.1, rate_func=rate_functions.ease_in_out_cubic); self.play(M.to("s_tex", 1.), M.to("u_1", 1.), run_time=.6); self.on("a1", "what", d=-.1); self.play(M.to("ask", 1.), run_time=.5)
        self.until(self.T["b1"] - .35); self.play(M.to("s_aus", 1.), M.to("ask", 0.), M.to("top_1", 1.), run_time=.35)
        self.on("b1", "97", d=-.3); self.play(*[M.to(k, x) for k, x in Map.SMALL.items()], M.to("next", 1.), run_time=.7); self.play(M.to("b_cal", 1.), FadeIn(so), run_time=.8); self.on("b1", "question", d=-.1); hh = column_text("nobody", "asked", y=-.9, size=56, color=INK, step=1.0); self.go(FadeIn(hh)); self.on("b1", "state", d=-.1); h2 = column_text("nobody", "mentioned", y=-.9, size=52, color=INK, step=1.0); self.go(FadeOut(hh), t=.18); self.go(FadeIn(h2), t=.25); self.until(self.T["c1"] - .1)
        # ---- a guess anyway?
        self.go(FadeOut(h2), t=.25); self.on("c1", "guesses", d=-.3); g = column_text("a guess", "anyway?", y=-.75, size=60, step=1.05); self.go(FadeIn(g, scale=.8), t=.4); self.on("c1", "but", d=-.2)
        for i, w, k in ((2, "georgia", "geo"), (3, "byzantine", "byz")):
            old = i - 1; self.on("c1", w, d=-.75); self.play(*([FadeOut(g)] if i == 2 else []), M.to(f"b_{'cal' if i == 2 else 'geo'}", 0.), M.to(f"u_{old}", 0.), M.to(f"w_{old}", -1.), M.to("s_aus", 0.), run_time=.5); self.play(M.to(f"top_{old}", 0.), M.to(f"w_{i}", 0.), run_time=.7); M.set(**{f"top_{i}": 1.}); self.on("c1", {"geo": "atlanta", "byz": "constantinople"}[k], d=-.3); self.play(M.to("s_aus", 1.), M.to(f"u_{i}", 1.), M.to(f"b_{k}", 1.), run_time=.7)
        self.on("c1", "4", d=-.4); f = column_text("4 times", "the push", y=-.75, size=60, step=1.05); self.go(FadeIn(f, scale=.8), t=.35); self.play(M.v["u_3"].animate(rate_func=there_and_back).set_value(.55), run_time=.8); self.until(self.T["d1"] - .1)
        # ---- more than a handle
        H = Painted(handle, f=0.); hd = plate("only a handle?", 0, -2.9, 66, GOLD, GOLD); self.swap([M, f, so], [H], t=.4); self.play(H.to("f", 1.), run_time=.7); self.on("d1", "handle", d=-.3); self.go(FadeIn(hd), t=.35); self.on("d1", "time", 1, d=-.4)
        M.set(b_byz=0., u_3=0., w_3=-1., top_3=0., w_1=0., top_1=1., s_tex=0., s_aus=0., s_dal=1., test=0., s_say=1., u_1=0., s_cap=1., next=0.); self.swap([H, hd], [M], t=.4); p1 = plate("state in", CX, 1.3, 62, GOLD, GOLD); p2 = plate("capital out", CX, -.6, 50, GOLD, GOLD); self.on("d1", "beforehand", d=-.3); self.play(FadeIn(p1), run_time=.35); self.play(FadeIn(p2), run_time=.35)
        self.on("d1", "they", d=-.1); self.play(M.to("test", 1.), M.to("s_tex", 1.), M.to("u_1", 1.), run_time=.7); self.on("d1", "capital", d=-.4); self.play(M.to("s_aus", 1.), run_time=.5); self.on("d1", "other", d=-.2); self.play(*[M.v[k].animate(rate_func=there_and_back).set_value(.35) for k in ("s_say", "s_cap", "s_sta")], run_time=1.0)
        self.on("d1", "so", d=-.1); M.set(); self.play(FadeOut(p1), FadeOut(p2), M.to("w_1", -1.), M.to("u_1", 0.), M.to("s_aus", 0.), run_time=.5); M.set(w_0=.97, top_1=0., top_0=1.); self.play(*[M.to(k, x) for k, x in Map.WIDE.items()], M.to("w_0", 0.), M.to("s_aus", 1.), run_time=.9); self.on("d1", "step", d=-.3); st = plate("a step the answer depends on", 3.25, 3.33, 34, GOLD, GOLD); self.go(FadeIn(st, scale=.9), t=.4); self.play(M.v["s_tex"].animate(rate_func=there_and_back).set_value(.3), run_time=1.0); self.finish(END)
