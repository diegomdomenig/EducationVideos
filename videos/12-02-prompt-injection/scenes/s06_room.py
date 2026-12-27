"""12.2, scene 6: what a thief needs. Drawer, slot and sack, and only one of the three has to go."""
from kit import *

T = dict(a1=0.4, b1=14.9, c1=28.0, d1=40.6)
END = 56.5
MUSIC = [(0, .4), (14, .55), (23, .35), (28, .5), (41, .4), (54, .5)]


class RoomScene(Sc):
    sid, T = "s06", T
    def construct(self):
        o = Office(yours=1., post=1., on=1.); g = tag(); self.play(o.come(.3), FadeIn(g), run_time=.35); self.on("a1", "room", d=-.4); self.play(o.to("on", 0), run_time=.6)
        self.on("a1", "something", d=-.3); a = note("something worth taking", 0, 2.9, 46); self.play(*o.cam(-.65, -1.6, 1.5), o.to("drawer", 1), FadeIn(a), run_time=.9)
        self.on("a1", "way", 0, d=-.4); self.drop(a, t=.2); b = note("a way in", 2.2, 2.6, 50, color=PLUM); self.play(*o.cam(-2.75, .4, 1.55), o.to("slot", 1), FadeIn(b), run_time=.8); self.on("a1", "anybody", d=-.1); self.play(o.to("drop", 1), run_time=1.0)
        self.on("a1", "way", 1, d=-.4); self.drop(b, t=.2); c = note("a way out", -2.4, 2.6, 50); self.play(*o.cam(2.75, .5, 1.55), o.to("sack", 1), FadeIn(c), run_time=.8)
        self.until(T["b1"] - .2); self.drop(c, t=.2); s = src("Simon Willison, 2025"); self.play(*o.cam(0, 0, 1), FadeIn(s), run_time=.7); self.on("b1", "lethal", d=-.2); h = note("the lethal trifecta", 0, 2.3, 58); self.play(FadeIn(h), run_time=.35)
        n = [note("worth taking", .1, -1.5, 44), note("a way in", -5.55, -.45, 44, color=PLUM), note("a way out", 5.25, -1.5, 44)]; self.on("b1", "three", d=-.5); self.play(*[FadeIn(q) for q in n], run_time=.4); self.on("b1", "which", d=-.1); self.drop(h); q = note("Which one would you take away?", 0, 2.3, 46); self.play(FadeIn(q), run_time=.35)
        dark = dict(drawer=.35, slot=0., sack=0.); k = 0
        while self.t("c1") - self.renderer.time > 1.3: w = ("drawer", "slot", "sack")[k % 3]; self.play(*[o.to(z, 1. if z == w else dark[z]) for z in dark], n[k % 3].animate(rate_func=there_and_back).scale(1.12), run_time=1.0); k += 1
        self.until(T["c1"] - .3); self.drop(q, *n, s); self.on("c1", "lock", d=-.1); self.play(o.to("drawer", 0), o.to("slot", 0), o.to("sack", 0), o.to("lock", 1), run_time=.5); self.on("c1", "close", d=-.1); self.play(o.to("nail", 1), run_time=.7); self.on("c1", "but", 0, d=.1); u = note("then there's nothing to sum up", 0, 2.3, 44); self.play(o.to("post", 0), FadeIn(u), run_time=.4)
        self.on("c1", "a", 0, d=-.2); self.drop(u, t=.2); self.play(o.to("lock", 0), o.to("nail", 0), o.to("post", 1), run_time=.5); self.on("c1", "sack", d=-.4); self.play(o.to("hook", 0), run_time=1.2)
        self.on("c1", "fooled", d=-.7); o.set(hx=2., hy=-5., ha=1.); self.play(o.to("hx", -.6), o.to("hy", -2.1), o.to("drawer", 1), run_time=.55); self.play(o.to("hold", .6), o.to("hx", 4.3), o.to("hy", .1), run_time=.9); self.on("c1", "but", 1, d=.1); u = note("nowhere to put them", -.2, 2.3, 46); self.play(FadeIn(u), run_time=.3); self.on("c1", "stay", d=-.1); self.play(o.to("hx", -.6), o.to("hy", -2.1), run_time=.7); self.play(o.to("hold", 0), o.to("ha", 0), o.to("drawer", .35), run_time=.5)
        self.until(T["d1"] - .1); self.drop(u); self.play(*o.cam(2.7, .2, 1.5), o.to("crack", 1), run_time=1.1); self.on("d1", "researchers", d=-.2); s = src("Microsoft 365 Copilot · found by Aim Labs, 2025"); self.play(FadeIn(s), *o.cam(2.85, -.1, 1.62), o.to("drawer", 1), run_time=1.3); self.on("d1", "leak", d=-.3); u = note("a way out that nobody had closed", 0, 2.95, 40); self.play(FadeIn(u), run_time=.35); self.play(o.to("seep", 1), run_time=3.0, rate_func=linear)
        self.on("d1", "repaired", d=-.4); self.drop(u, t=.2); self.play(o.to("board", 1), run_time=1.0); self.on("d1", "lists", d=-.1); u = note("repaired · “Exploited: No”", -2.9, 2.95, 37, color=GREEN); self.play(FadeIn(u), run_time=.35); self.until(END)
