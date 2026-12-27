"""10.11, scene 3: the first click. Three floors in four get a suitcase, every fourth keeps notes. K3: 69 and 24 of 93 floors."""
from kit import *

T = dict(a1=0.4, b1=15.1, c1=28.6)
END = 43.6
MUSIC = [(0, .5), (9, .6), (15, .5), (28, .5), (38, .8)]
N_ = 620; _r = np.random.default_rng(4); PX = _r.uniform(-7.1, 7.1, N_); PH = np.arange(N_) / N_; PT = _r.random(N_)


class Click(Build):
    """pour: notes stream out of the gallery and bury the picture. sink: they go again."""
    base = Build.base | dict(pour=0., sink=0.)
    def draw(self, g, v, t):
        super().draw(g, v, t); p = v["pour"]
        if p <= .01: return
        for i in range(int(N_ * min(1, p * 1.15))):
            goal = -4.0 + 4.9 * PH[i] + .25 * np.sin(PX[i] * 1.3) * PH[i]; f = clip((p * 1.15 - PH[i]) * 7); y = mix(4.6, goal, f * f) - 5.5 * v["sink"]; c = C["teal"] if i % 2 else C["violet"]
            if y > -4.4: g.rect(PX[i] - .16, y - .22, PX[i] + .16, y + .22, c * (.62 + .5 * PT[i]), 1, .10, .04)


class Whole(Canvas):
    """All 93 floors, and a slip of the sheet above."""
    base = dict(new=0., gold=0., slip=0., q=0.)
    def draw(self, g, v, t): wall(g, (-6.7, -3.65, 18.3, 2.45), KI, t, 1., v["new"], 0., 1.1, gold=v["gold"]); v["slip"] > .01 and strip_(g, 3, 3.18, t, v["slip"], q=v["q"])


class Cases(S):
    sid, T = "s03", T
    Z, CX = 2.95, (GAL[0] + GAL[1]) / 2 + .05
    def spot(self, x, y, i, r): return Circle(r, stroke_color=GOLD, stroke_width=8).move_to([(x - self.CX) * self.Z, (y - (FY0 + (i + .5) * FH)) * self.Z, 0]).set_z_index(6)
    def construct(self):
        b = Click(shelf=0.); self.play(b.come(.18), run_time=.2); self.on("a1", "galleries", d=-.4); self.play(b.to("hg", 1), run_time=.35); k = label("galleries", -4.75, .1, 52, INK); self.show(k); self.on("a1", "every", d=-.45); self.off(k, t=.15); b.set(only=1.); self.play(b.to("hg", 0), b.to("rest", .22), b.to("cx", self.CX), b.to("cy", FY0 + 1.5 * FH), b.to("z", self.Z), run_time=.9)
        self.on("a1", "back", d=-.2); self.play(b.to("hot", 1), run_time=.4); self.on("a1", "notes", d=-.2); k = plate("notes on every earlier word", 0, 2.75, 52, INK); self.show(k); self.on("a1", "up", d=-.3); k2 = plate("up to 1,000,000 tokens", 0, 2.75, 60, GOLD); self.trade(k, k2, .35); self.on("a1", "seen", d=-.5); self.play(b.to("pour", 1), run_time=2.0, rate_func=linear)
        # ---- the suitcase
        self.until(T["b1"] - .1); self.play(FadeOut(k2), b.to("sink", 1), b.to("hot", 0), run_time=.45); b.set(pour=0., sink=0.); self.play(b.to("g1", .5), run_time=.75, rate_func=linear); self.on("b1", "suitcase", d=-.35); self.play(b.to("g1", 1), run_time=.6, rate_func=linear); self.on("b1", "never", d=-.2); k = plate("a table that never grows", 0, 2.75, 52, INK); self.show(k)
        self.on("b1", "kda", d=-.1); k2 = plate("KDA", 0, 2.7, 84, GOLD); self.trade(k, k2, .3); xm = (GAL[0] + GAL[1]) / 2; y = FY0 + 1.5 * FH; self.on("b1", "gate", d=-.15); c = self.spot(xm - 1.375 - .74 * .42, y, 1, .82); k3 = plate("gate: the old contents fade", 0, -2.85, 46, INK); self.play(Create(c), FadeIn(k3), run_time=.35); self.on("b1", "only", d=-.2); c2 = self.spot(xm + 1.375 + .74 * .46, y, 1, .82); self.play(FadeOut(c), FadeOut(k3), run_time=.2); k3 = plate("only the difference: delta", 0, -2.85, 46, GOLD); self.play(Create(c2), FadeIn(k3), run_time=.35)
        # ---- the fourth floor
        self.until(T["c1"] - .35); self.play(FadeOut(k2), FadeOut(k3), FadeOut(c2), run_time=.2); b.set(only=3.); self.play(b.to("cy", FY0 + 3.5 * FH), run_time=.55); self.play(b.to("g3", .5), run_time=.6, rate_func=linear); self.on("c1", "keep", d=-.2); self.play(b.to("g3", 1), run_time=.5, rate_func=linear); self.on("c1", "short", d=-.2); k = plate("MLA: short summaries", 0, 2.75, 56, INK); self.show(k); self.on("c1", "gated", d=-.1); c = self.spot(GAL[1] - .25, FY0 + 3.5 * FH, 3, 1.05); k2 = plate("gated: a volume control", 0, -2.85, 50, INK); self.play(Create(c), FadeIn(k2), run_time=.35)
        # ---- all of them
        self.on("c1", "so", d=-.5); w = Whole(slip=1.); st = strip_text(3, 3.18); self.swap(w, st, t=.35); self.play(w.to("new", 1), run_time=.6, rate_func=linear); self.on("c1", "69", d=-.2); a = plate("69 with a suitcase", -3.75, -.1, 50, INK); self.show(a, t=.25); self.on("c1", "24", 1, d=-.2); z = plate("24 with notes", 2.55, -.1, 50, INK); self.play(FadeIn(z), w.to("gold", 1), w.to("q", 1), run_time=.35); self.close(END, .35)
