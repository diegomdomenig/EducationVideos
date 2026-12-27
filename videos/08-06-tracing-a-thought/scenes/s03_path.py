"""8.6, scene 3: the path from Dallas to Austin lights up. Lindsey et al. 2025, Multi-step Reasoning; simplified there and here."""
from kit import *

T = dict(a1=0.5, b1=14.5, c1=26.5, d1=35.1)
END = 48.4
MUSIC = [(0, .5), (10, .9), (15, 1.), (26, .6), (35, .4)]
INSIDE = [("Houston", -3.9, 1.55), ("Texan law", 0, 2.42), ("El Paso", 3.9, 1.55), ("cowboy boots", -3.4, -1.75), ("the Alamo", 3.3, -1.75)]


def asked(m, c, v):
    s = v["sweep"]
    if 0 < s < 1: y = mix(-3.6, 3.4, s)[()]; g = cairo.LinearGradient(0, y - 1.1, 0, y + .25); [g.add_color_stop_rgba(q, *rgb(WARM), o) for q, o in ((0, 0), (.85, .42 * np.sin(np.pi * s) ** .4), (1, 0))]; c.set_source(g); c.rectangle(-6.65, y - 1.1, 13.3, 1.35); c.fill()
    z = v["halo"]
    if z > .01: p = .5 + .5 * np.sin(3.2 * m.time); x, y = m.at["tex"]; glow(c, x, y, 2.2, GOLD, (.35 + .3 * p) * z); box(c, x, y, 2.3, 1.15, .57, "#241F10", z, GOLD, .08); stamp(c, T_("?", 90, GOLD), x, y, z, 1 + .08 * p)
def inside(m, c, v):
    glow(c, 0, 0, 7.5, GOLD, .20); box(c, 0, 0, 13.2 * (.4 + .6 * v["o"]), 6.6 * (.3 + .7 * v["o"]), 1.6, "#1B1910", .96, GOLD, .10)
    for i, (w, x, y) in enumerate(INSIDE):
        z = clip(v["n"] * 7 - i); s = T_(w, 46); lamp(c, x, y + .1, .56, z * (.8 + .2 * np.sin(2 * m.time + i)), clip(3 * v["n"] + .0) , GOLD); stamp(c, s, x, y - .85, z)
    g = v["g"]; capsule(c, "Texas", 0, 0, 1., GOLD, 84, g, .8 + .2 * g, 1.5)


class ThePath(VoiceScene):
    T, sid = T, "s03_path"
    def construct(self):
        T_("?", 90, GOLD); [T_(w, 46) for w, _, _ in INSIDE]; T_("Texas", 84)
        M = Map(extra=asked, tiles=0., panels=0., sweep=0.); so = credit("simplified from Lindsey et al. 2025"); M.set(tiles=1., panels=1.); self.go(FadeIn(M), FadeIn(so), t=.4)
        self.play(M.to("sweep", 1.), run_time=1.5, rate_func=linear); M.set(sweep=0.); self.on("a1", "watch", d=-.2)
        for n in ("cap", "sta", "dal"): self.play(M.to(f"n_{n}", 1.), M.to(f"s_{n}", .42), run_time=.75)
        for w, n in (("capital", "cap"), ("state", "sta"), ("dallas", "dal")): self.on("a1", w, d=-.2); self.play(M.to(f"s_{n}", 1.), run_time=.5)
        self.on("a1", "what", d=0.); self.play(M.to("halo", 1.), run_time=.5); self.until(self.T["b1"] - 1.5)
        # ---- the path lights up
        self.play(M.to("e_dt", 1.), M.to("halo", 0.), run_time=1.1, rate_func=linear); self.play(M.to("n_tex", 1.), M.to("s_tex", 1.), run_time=.7, rate_func=rate_functions.ease_out_back); self.on("b1", "route", d=-.2); self.play(M.to("e_cs", 1.), M.to("e_ss", 1.), run_time=1.4, rate_func=linear); self.on("b1", "group", d=-.2); self.play(M.to("n_say", 1.), M.to("s_say", 1.), run_time=.7)
        self.on("b1", "meet", d=-1.3); self.play(M.to("e_sa", 1.), M.to("e_ta", 1.), run_time=1.5, rate_func=linear); self.on("b1", "austin", d=-.5); self.play(M.to("n_aus", 1.), M.to("s_aus", 1.), run_time=.6, rate_func=rate_functions.ease_out_back); self.on("c1", "thin", d=-.2); self.play(M.to("e_da", 1.), M.to("halo", 0.), run_time=1.3, rate_func=linear)
        self.on("c1", "shortcut", d=-.2); self.play(*[M.to(k, .25) for k in ("s_tex", "s_say", "s_cap", "s_sta")], run_time=.4); self.on("c1", "texas", d=-.3); self.play(M.to("s_tex", 1.), run_time=.4); self.on("c1", "both", d=-.4); self.play(*[M.to(k, 1.) for k in ("s_say", "s_cap", "s_sta")], run_time=.4); b = plate("both", -1.05, 3.35, 42, GOLD, GOLD); self.go(FadeIn(b, scale=.8), t=.35); self.on("d1", "names", d=-.2)
        # ---- two warnings
        I = Painted(inside, o=0., n=0., g=1.); tg = tag(); self.swap([M, b, so], [I, tg], t=.45); self.play(I.to("o", 1.), I.to("g", 0.), run_time=.7); self.on("d1", "looked", d=-.2); self.play(I.to("n", 1.), run_time=1.5, rate_func=linear); self.on("d1", "under", d=-.3); self.play(I.to("g", 1.), run_time=.5); self.on("d1", "and", 1, d=-.1)
        self.swap([I, tg], [M, so], t=.45); self.on("d1", "stand", d=-.4); self.play(M.to("grey", 1.), run_time=1.0); self.on("d1", "about", d=-.2); q = plate("about the real model: a guess", 0, 3.33, 42, GOLD, GOLD); self.go(FadeOut(so), t=.15); q.shift(RIGHT * 2.4); self.play(FadeIn(q), M.to("dim", .0), run_time=.4); self.finish(END)
