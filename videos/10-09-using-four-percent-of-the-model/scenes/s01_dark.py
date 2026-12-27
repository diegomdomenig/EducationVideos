"""10.9, scene 1: one word and 2.78 trillion weights. Counts: Kimi K3 report, Table 1. Which rooms light up is random (illustration)."""
from kit import *

T = dict(a1=0.4, a2=11.6, a3=21.6)
END = 33.3
MUSIC = [(0, .6), (5, .8), (11, .6), (20, .5), (27, .4), (30, .7), (34, .4)]


class Whole(Canvas):
    """The model as one bar on top of a dim wall."""
    base = dict(on=0.)
    def draw(self, g, v, t): share_bar(g, -6.6, 6.6, -1.3, 1.5, v["on"], t)


class DarkScene(Sc):
    sid, T = "s01", T
    def construct(self):
        f = Facade(far=0., head=24., word=1.); s = src("Kimi K3, Moonshot AI, 2026 · open rooms: illustration"); self.play(f.come(.2), FadeIn(s), f.to("head", 27), run_time=.4, rate_func=linear)
        self.play(f.to("head", 38), run_time=self.left("a1", "largest", d=0), rate_func=linear); self.play(f.to("far", 1), f.to("head", 92), run_time=self.left("a1", "k3", d=-.1), rate_func=smooth); k = plate("Kimi K3", 0, 2.6, 62, INK); self.play(FadeIn(k), run_time=.3)
        self.on("a1", "trillion", d=-.4); n = plate("2.8 trillion weights", 0, .3, 62, INK); self.play(FadeIn(n), run_time=.3); self.on("a1", "16", d=-.1); q = plate("16 × GPT-3", 0, -1.7, 48, GREY); self.play(FadeIn(q), run_time=.3)
        self.until(T["a2"] - .3); self.play(FadeOut(VGroup(k, n, q)), f.to("glow", 0), run_time=.3); f.set(head=0., glow=1.); c = count(lambda: ACTIVE * f["head"] / FLOORS, 0, 2.5, 66, GOLD, "{:.0f} billion"); bk = RoundedRectangle(width=5.2, height=1.15, corner_radius=.14, stroke_width=0, fill_color="#0E1017", fill_opacity=.88).move_to([0, 2.72, 0]).set_z_index(4); self.play(FadeIn(bk), run_time=.15); self.add(c); self.play(f.to("head", 92), run_time=self.left("a2", "billion", d=.3), rate_func=smooth); c.clear_updaters()
        self.on("a2", "which", d=-.1); self.play(FadeOut(VGroup(bk, c)), f.gone(.25), run_time=.25); w = Whole(); l = label("2.8 trillion weights", 0, 2.35, 48, INK); self.play(w.come(.25), FadeIn(l), run_time=.3); self.play(w.to("on", 1), run_time=.6); p = says("3.7% for this word", -6.6, -2.3, 60, GOLD); self.play(FadeIn(p), run_time=.3)
        self.on("a2", "next", d=-.35); self.play(FadeOut(VGroup(l, p)), w.gone(.2), run_time=.2); self.remove(w); f.set(head=0., word=2., level=1.); f.v["level"].set_value(0.); self.play(f.to("level", 1), f.to("head", 6), run_time=.3, rate_func=linear); self.play(f.to("head", 92), run_time=1.5, rate_func=linear); f.set(word=3., head=0.); self.play(f.to("head", 92), run_time=self.left("a3", "would", d=-.1), rate_func=linear)
        self.on("a3", "leave", d=-.3); self.play(f.to("glow", 0), f.to("river", 0), run_time=.6); q = plate("96% dark", 0, .1, 96, INK); self.play(FadeIn(q), run_time=.3); self.on("a3", "how", d=-.2); q2 = plate("Which rooms?", 0, -2.1, 60, GOLD); self.play(FadeIn(q2), run_time=.3)
        self.until(self.t("a3", "needs", d=1.5)); self.play(FadeOut(VGroup(q, q2, s)), run_time=.3); f.set(head=0., glow=1., word=4., river=1.); a = plate("Using 4% of the Model", 0, .75, 84, INK); b = plate("Mixture of Experts", 0, -.75, 46, GOLD); self.play(FadeIn(a), f.to("head", 30), run_time=.45, rate_func=linear); self.play(FadeIn(b), f.to("head", 60), run_time=.45, rate_func=linear); self.play(f.to("head", 92), run_time=max(.4, END - .4 - self.renderer.time), rate_func=linear); self.close(END, .35)
