"""3.2, scene 1: two balls in one landscape. One gets down, the other gets stuck."""
from kit import *

T = dict(a1=0.5, b1=8.6, c1=13.3, c2=23.7, d1=29.7, d2=38.6)
END = 43.0
MUSIC = [(0, .5), (6.5, .3), (7.5, .75), (14, .5), (27, .6), (37, .5), (39, .7)]
FAST, SLOW = fast(24), slow(60)


def over(m, c, v):
    for pts, ad, s, r in ((SLOW, 0, v["ss"], .032), (FAST, 1, v["sf"], .032)):
        q, p = along(pts, s); trail(m, c, v, q, r, ad); x, y, k, seen = m.at(*p, .15, v); ball(c, x, y, max(.17 * k, .115), ad)


class Race(VoiceScene):
    T, sid = T, "s01_race"
    def construct(self):
        near = dict(camy=-3.6, camh=7.6, hor=5.6, lens=6.); L = Land(valley, over, near=1.5, slices=360, ss=0., sf=0., **(near | dict(camy=-5.4, camh=9.6))); self.add(L); ill = tag(); self.play(FadeIn(ill), run_time=.4)
        home = {k: L.CAM[k] for k in near}; cam = lambda q: [L.to(k, x) for k, x in q.items()]
        n1 = follow(plate("plain", 0, 0, 28), L, lambda: along(SLOW, L["ss"])[1], -1.25, .25); n2 = follow(plate("Adam", 0, 0, 28), L, lambda: along(FAST, L["sf"])[1], 1.3, -.05)
        self.play(L.to("camy", -3.3), L.to("camh", 7.3), run_time=self.left("a1", "watch", 0, .2)); self.until(6.35)
        self.play(*cam(home), L.to("sf", 9.), L.to("ss", 12.), run_time=self.t("b1") - .1 - self.renderer.time, rate_func=rate_functions.ease_in_out_sine)
        self.play(L.to("sf", 23.), L.to("ss", 26.), L.to("camy", -6.2), run_time=3.6, rate_func=rate_functions.ease_out_sine)
        # ---- height is surprise
        up = VGroup(Arrow(A(-6.1, -2.6), A(-6.1, 2.4), color=INK, stroke_width=7, buff=0, max_tip_length_to_length_ratio=.07), plate("more surprise", -5.0, 2.85, 28), plate("less surprise", -5.0, -2.95, 28)).set_z_index(18); self.until(self.T["c1"] - .1); self.play(FadeIn(up), L.to("ss", 38.), run_time=.6); self.play(L.to("ss", 59.), L.to("camy", -5.6), run_time=self.left("c1", "race", 0, -.1), rate_func=linear)
        # ---- the paper's curves
        S = CURVES["steps"]; C = Chart(0, 15000, 0, 12, (0, 5000, 10000, 15000), (0, 4, 8, 12), "steps", "surprise (training loss)"); dark = veil(.94); src = source("values read from Kunstner et al. 2024, Figure 1"); self.play(FadeIn(dark), FadeIn(C.axes), FadeOut(up), FadeOut(ill), FadeIn(src), run_time=.5)
        a, b = C.curve(S, CURVES["all_sgd"], PLAIN, 9), C.curve(S, CURVES["all_adam"], INK, 9); la, lb = label("plain", C.at(8800, 0)[0], C.at(0, 5.75)[1] + .28, 34, PLAIN, "BOLD"), label("Adam", C.at(8800, 0)[0], C.at(0, 3.8)[1] - .55, 34, INK, "BOLD")
        self.on("c1", "vancouver"); self.play(Create(a), Create(b), run_time=3.0, rate_func=linear); self.play(FadeIn(la), FadeIn(lb), run_time=.3)
        end, hit = C.at(15000, 5.39), C.at(1344, 5.39); d1, d2 = glow_dot(end, .11, GOLD), glow_dot(hit, .11, GOLD); lev = DashedLine(hit, end, color=GOLD, stroke_width=4, dash_length=.12)
        self.on("c2", "fast"); self.play(FadeIn(d2), run_time=.3); t2 = plate("1,350 steps", hit[0] + .8, hit[1] - 1.45, 32, GOLD, GOLD); self.play(FadeIn(t2, shift=UP * .1), run_time=.3); self.on("c2", "slow"); self.play(Create(lev), run_time=1.2); t1 = plate("15,000 steps", end[0] - 1.1, end[1] + .85, 32, GOLD, GOLD); self.play(FadeIn(d1), FadeIn(t1, shift=UP * .1), run_time=.3)
        # ---- how do they turn blame into a step?
        self.until(self.T["d1"] - .3); L.set(ss=0., sf=0., **near); self.play(*[FadeOut(m) for m in self.mobjects if m not in (L,) and not isinstance(m, ValueTracker)], FadeIn(ill), run_time=.5)
        self.play(FadeIn(n1), L.to("ss", 5.), run_time=1.2, rate_func=linear); self.play(L.to("ss", 9.), run_time=self.left("d1", "fast", 0, -.1), rate_func=linear); self.play(FadeIn(n2), L.to("sf", 1.6), run_time=1.2); self.play(L.to("sf", 4.2), L.to("ss", 12.), L.to("camy", -4.2), L.to("camh", 8.5), run_time=self.left("d2", None, 0, -.35), rate_func=linear)
        ti = title("Rolling Downhill", "From SGD to AdamW", y=.75, size=80); ti[1].become(label("From SGD to AdamW", 0, -.45, 46, SOFT, "SEMIBOLD").set_z_index(25)); sh = veil(.55, 15); self.play(FadeOut(n1), FadeOut(n2), FadeIn(sh), FadeIn(ti, shift=UP * .1), *cam(home), L.to("sf", 7.), run_time=.7); self.play(L.to("sf", 21.), L.to("ss", 20.), run_time=max(.5, END - .45 - self.renderer.time), rate_func=linear); self.finish(END)
