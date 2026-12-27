"""5.5, scene 10: the answer, and ten points for everybody."""
from kit import *
from s08_round import machine

T = dict(a1=0.5, b1=9.4, c1=19.1)
END = 30.6
MUSIC = [(0, .6), (8, .5), (10, .3), (18, .4), (23, .15), (24.5, .7), (28, .5)]


class Ten(VoiceScene):
    T, sid = T, "s10_ten"
    def construct(self):
        M = Painted(machine, a=1., s=1., f=1., p=.2, flow=1., hand=1., loose=0., hook=1.); K = calc(4.3, .35, 3.6); s1 = shown(K, "1"); ch = VGroup(label("the model's", -4.6, 1.4, 38, SOFT), label("own chance", -4.6, .85, 38, SOFT)); wl = label("weights", -6.1, -3.0, 30, SOFT); self.play(FadeIn(M), FadeIn(K), FadeIn(s1), FadeIn(wl), run_time=.4)
        self.on("a1", "you", 1, d=-.2); no = label("no need", 4.3, -2.15, 46, GOLD, "BOLD"); self.go(FadeIn(no), t=.3); self.on("a1", "gradient", 1, d=-.2); self.play(FadeIn(ch), M.to("p", .45), run_time=.8); self.on("a1", "calculator", 1, d=-.2); s2 = shown(K, "½"); self.play(M.to("s", .5), FadeOut(s1), FadeIn(s2), FadeOut(no), run_time=.4); self.on("a1", "hard", d=-.3); s3 = shown(K, "1"); hw = label("how hard", 4.3, -2.15, 46, GOLD, "BOLD"); self.play(M.to("s", 1.), M.to("p", .8), FadeOut(s2), FadeIn(s3), FadeIn(hw), run_time=.6)
        # ---- ten for everybody
        self.until(self.T["b1"] - .1); t = Tree(gold=1., a=0.); t.v["a"].set_value(0); self.add(t); L = t.numbers(), t.plates(), t.tiles(); self.play(*[FadeOut(x) for x in (K, s3, ch, wl, hw)], M.to("a", 0.), t.to("a", 1.), *[FadeIn(x) for x in L], run_time=.45); self.remove(M)
        lx = [t.leaf(j)[0] for j in range(27)]; pts = lambda w, l, s: VGroup(*[label(w if j == WIN else l, lx[j], 2.80 if j % 2 == 0 else 3.32, s + 14 if j == WIN else s, GOLD if j == WIN else INK, "BOLD") for j in range(27)]).set_z_index(4); z = pts("1", "0", 38); hd = label("points for each path", 0, 1.0, 40, SOFT)
        self.on("b1", "generous", d=-.6); self.play(FadeOut(L[0]), FadeIn(z), run_time=.4); w = plate("+10 for everybody", 4.2, -2.6, 36, GOLD, GOLD); self.on("b1", "everybody", d=-.2); ten = pts("11", "10", 34); self.go(FadeIn(w, scale=.9), t=.3); self.play(LaggedStart(*[AnimationGroup(FadeOut(a, shift=UP * .3), FadeIn(b, shift=UP * .3)) for a, b in zip(z, ten)], lag_ratio=.03), run_time=1.1)
        self.on("b1", "win", d=-.3); a = plate("win   1 → 11", -4.4, -1.8, 40, GOLD, GOLD); self.go(FadeIn(a), t=.3); self.on("b1", "miss", d=-.2); b = plate("miss   0 → 10", -4.4, -3.1, 40); self.go(FadeIn(b), t=.3)
        self.on("c1", "best", d=-.3); self.go(Indicate(ten[WIN], color=GOLD, scale_factor=1.6), t=.35); self.on("c1", "1", d=-.3); g = plate("still 1 apart", 4.2, -2.6, 42); self.go(FadeOut(w), FadeIn(g), t=.3); [t.shoot(t.time + .35 * k, .9, j) for k, j in enumerate((14, 2, 22, 9, 6, 18, 0, 25))]
        self.on("c1", "does", d=-.1); q = label("?", 0, -.95, 210, GOLD, "BOLD").set_z_index(12); vl = veil(.55, 9); self.go(FadeIn(vl), FadeIn(q, scale=1.3), t=.4); self.until(END - 3.7); e = VGroup(label("Next", 0, 1.0, 40, SOFT), label("Better Than Expected", 0, -.3, 82, INK, "BOLD"), label("baselines", 0, -1.3, 54, GOLD, "BOLD")).set_z_index(25); v2 = veil(.9, 10); self.go(FadeIn(v2), FadeOut(q), *[FadeOut(x) for x in (a, b, g)], t=.3); self.go(FadeIn(e), t=.4); self.finish(END)
