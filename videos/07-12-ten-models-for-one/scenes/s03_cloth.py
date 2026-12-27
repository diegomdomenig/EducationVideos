"""7.12, scene 3: the hero. One sheet of cloth, and what happens when you pull it."""
from kit import *

T = dict(a1=0.6, b1=14.5, c1=25.9)
END = 32.8
MUSIC = [(0, .4), (8, .7), (15, .9), (26, .6), (31, .4)]
SPOTS = [(-2.25, 2.1, 1.05), (1.95, 2.5, 1.05), (-.5, 6.2, 1.2), (6.5, 5.7, 1.3)]; NAMES4 = ("maths", "programs", "a poem", "manners")


class Sheet(VoiceScene):
    T, sid = T, "s03_cloth"
    def construct(self):
        C = Cloth(SPOTS, [.22, .30, .30, .40], folds=.75, bright=.0); self.add(C); tg = tag(); self.play(C.to("bright", 1.), FadeIn(tg), run_time=.9); N = [C.pin(s, i, x, 3.4) for i, (s, x) in enumerate(zip(NAMES4, (-3.05, 2.40, -.42, 5.45)))]
        self.on("a1", "every", d=-.3); self.play(LaggedStart(*[FadeIn(n) for n in N], lag_ratio=.45), run_time=1.8)
        self.on("a1", "height", d=-.15); self.play(C.to("p1", 1.6), run_time=1.0); self.play(C.to("p1", .40), run_time=1.0); self.on("a1", "one", d=-.2); hd = sign("one sheet of cloth", 0, -2.85, 60); self.play(FadeIn(hd), C.to("folds", 1.35), run_time=1.0); self.play(C.to("folds", .9), run_time=1.6)
        # ---- pull
        self.until(self.T["b1"]); self.play(C.to("b0", 1.), FadeOut(hd), run_time=.35); self.play(C.to("p0", 1.95), C.to("p1", .80), C.to("p2", -.35), C.to("p3", .85), C.to("folds", 1.2), run_time=self.left("b1", "along", d=.3)); up = sign("+", 0, 0, 48); dn = sign("−", 0, 0, 48, PINK, WRONG); up.move_to([3.15, 2.55, 0]); dn.move_to([.35, 2.55, 0])
        self.on("b1", "up", 1, d=-.15); self.go(FadeIn(up), t=.3); self.on("b1", "down", d=-.15); self.go(FadeIn(dn), t=.3)
        self.on("b1", "next", d=-.1); self.play(C.to("b0", 0.), C.to("b1", 1.), FadeOut(up), FadeOut(dn), run_time=.7); self.play(C.to("p1", 1.35), C.to("p0", 1.45), run_time=1.6); self.on("b1", "pull", 1, d=-.2); self.play(C.to("folds", 1.7), C.to("crumple", .8), C.to("p1", 1.75), C.to("p0", 1.15), C.to("p2", .2), C.to("p3", .2), run_time=2.0)
        # ---- see-saw
        self.until(self.T["c1"]); self.play(C.to("folds", 1.1), C.to("crumple", 0.), run_time=.6); ss = sign("see-saw", 0, -2.65, 92, GOLD, GOLD); ss.set_z_index(20); so = source("MiMo-V2-Flash, 2026, p. 11"); self.on("c1", "csaw", d=-.1); self.play(FadeIn(ss), FadeIn(so), run_time=.35)
        self.on("c1", "you", d=-.1); self.play(C.to("p0", 1.95), C.to("p1", .45), C.to("b0", 1.), C.to("b1", 0.), run_time=.9); self.play(C.to("p1", 1.9), C.to("p0", .45), C.to("b1", 1.), C.to("b0", 0.), run_time=self.left("c1", "down", d=.1)); self.play(C.to("p0", 1.9), C.to("p1", .5), C.to("b0", 1.), C.to("b1", 0.), run_time=.9); self.finish(END)
