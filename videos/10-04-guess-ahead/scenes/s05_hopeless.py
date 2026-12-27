"""10.4, scene 5: a helper that is nearly always wrong. 5, 5, 90 against 40, 40, 20: kept 5, 5, 20, missing 35, 35, 0 (counted here)."""
from kit import *

T = dict(a1=0.4, b1=7.2)
END = 17.0
MUSIC = [(0, 0.4), (5.5, 0.2), (7.4, 0.8), (13, 0.6), (17.0, 0.4)]

BAD = [5, 5, 90]; KEEP = [min(a, b) for a, b in zip(BIG, BAD)]; NEED = tuple(a - k for a, k in zip(BIG, KEEP)); assert sum(NEED) == 100 - sum(KEEP) == 70
OLD = stacks_of(SMALL); NEW = stacks_of(BAD); PEN = np.full(100, PENCIL_); CUT = PEN.copy(); CUT[:10] = INK_; CUT[10:30] = INK_; CUT[30:] = OUT_
END_ = NEW.copy(); dest = [slot(c, 5 + k) for k in range(35) for c in (0, 1)]; q = np.lexsort((NEW[30:, 0], -NEW[30:, 1])); END_[30 + q] = dest


class HopelessScene(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Hundred([(OLD, PEN, "line"), (NEW, PEN, "fall"), (NEW, CUT, "line"), (END_, np.full(100, INK_), "pour")], need=NEED); n = feet(None); il = tag(); self.play(m.come(.3), FadeIn(n), FadeIn(il), run_time=.35); self.on("a1", "hopeless", d=-.4); self.play(m.to("stage", 1), run_time=1.5); self.play(FadeOut(n), run_time=.15); n = feet(BAD, gold=(2,)); self.play(FadeIn(n), run_time=.3); self.on("a1", "spoil", d=-.1); q = label("Does it spoil the text?", -2.2, 1.3, 50, INK); self.play(FadeIn(q), m.to("over", 1), run_time=.3); self.play(m.to("tease", .999), run_time=T["b1"] - .05 - self.renderer.time, rate_func=linear)
        self.until(T["b1"]); self.play(FadeOut(q), m.to("over", 0), run_time=.3); self.play(m.to("stage", 2), run_time=.8); k = label("70 rubbed out", -2.2, 1.3, 50, WRONG); self.play(FadeIn(k), run_time=.3); self.on("b1", "gaps", d=-.1); self.play(m.to("gap", 1), run_time=.4); g = VGroup(label("35", CX[0], -.27, 46, GOLD), label("35", CX[1], -.27, 46, GOLD)); self.play(FadeIn(g), run_time=.3)
        self.on("b1", "fill", d=-.5); self.play(FadeOut(k), FadeOut(g), FadeOut(n), run_time=.25); self.play(m.to("stage", 3), run_time=2.7, rate_func=linear); m.set(gap=0.); n = feet(BIG); self.play(m.to("gold", 1), FadeIn(n), run_time=.35); self.play(m.to("gold", .2), run_time=.4); l = label("the same bars as before, only slower", 0, 1.6, 52, INK); self.on("b1", "all", d=-.2); self.play(FadeIn(l), run_time=.25); self.play(m.to("sweep", .999), run_time=1.1, rate_func=linear); self.close(END, .2)
