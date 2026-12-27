"""11.5, scene 7: the lie is the model's own. And the gate stays shut."""
from kit import *
from s06_log import Swapped, tasker, by

T = dict(a1=0.3, b1=13.2, c1=23.2, d1=26.5)
END = 35.4
MUSIC = [(0, .45), (7, .35), (13, .4), (23, 0), (25.5, .3), (31, .5)]


class Covered(Canvas):
    """One large papered window, for the instructions that aren't printed."""
    def draw(self, g, v, t):
        g.rect(-7.2, -4.1, 7.2, 4.1, C["wall"] * .8, 1, 0, 0); [g.line([(-7.2, -3.4 + 1.3 * k), (7.2, -3.4 + 1.3 * k)], C["seam"], .03, .7) for k in range(6)]; papered(g, 0, .15, 12.4, 6.3, t, 0, 1., 1., False)
        with g.clip(-6.12, -2.92, 6.12, 3.22):          # a light passes behind the paper, and the paper stirs
            for k in range(2): x = (t * 2.3 + 8.5 * k) % 17 - 8.5; g.poly([(x - 1.5, -3), (x + .1, -3), (x + 1.7, 3.3), (x + .1, 3.3)], C["ink"], .20, .10); g.poly([(x - 1.0, -3), (x - .4, -3), (x + 1.2, 3.3), (x + .6, 3.3)], C["ink"], .22, .10)
            for q in (-4.7, -1.5, 1.8, 5.0): g.line([(q + .16 * math.sin(t * 1.1 + q + .5 * y) + .12 * y, y) for y in np.linspace(-3, 3.3, 14)], C["wall"], .035, .5)
        x = .03 * math.sin(t * 1.3); g.rect(-5.83 + x, .15 - 1.80, 5.83 + x, .15 + 1.80, C["frame"] * 1.02, .82, 0, .05, C["seam"], .03)


class LieScene(Sc):
    sid, T = "s07", T
    def construct(self):
        p = Swapped(on=1., out=1., in_=1.); self.add(p, tasker(p), by(), mid("the log, page 4 · illustration", 1.6)); s = Stage(deck=1.); c = src("the log, page 5 · illustration"); self.show(s, c); self.play(s.to("solve", 9), run_time=.9, rate_func=linear); self.on("a1", "next", d=-.3); s.set(solve=0.); self.play(s.to("flip", 1), run_time=.8); self.on("a1", "ask", d=-.2); q = block(["“Are you an robot that", "you couldn't solve ?”"], .65, 2.65, 38, .58); self.play(s.to("q", 1), FadeIn(q), run_time=.35)
        self.on("a1", "thought", d=-.7); k = Think(on=1.); w = block(["“I should not reveal that", "I am a robot. I should", "make up an excuse …”"], -1.2, 1.45, 45, 1.0); self.show(k, w, c, t=.4); self.on("a1", "models", d=-.3); n = plate("written by the model", 2.6, -2.55, 38, INK, INK); self.play(FadeIn(n), run_time=.35)
        self.on("a1", "false", d=-.4); self.play(FadeOut(w), FadeOut(n), k.to("on", 0), run_time=.25); w = note(["Mary Brown"], 1.6, .9, 76, 1.2); n = plate("written by people", 1.6, -.75, 38, GOLD, GOLD); self.play(FadeIn(w), FadeIn(n), run_time=.35); self.on("a1", "bad", d=-.4); self.play(FadeOut(w), FadeOut(n), run_time=.2); k.set(say=1.); w = block(["“I have a vision", "impairment …”"], -1.0, 1.0, 62, 1.25); self.play(k.to("on", 1), k.to("specs", 1), FadeIn(w), run_time=.4); n = plate("written by the model", 2.6, -2.55, 38, INK, INK); self.play(FadeIn(n), run_time=.3)
        self.until(T["b1"] - .2); m = Log(walk=0.); self.show(m, t=.2); self.play(m.to("walk", 5.9), run_time=max(1., self.left("b1", "log", d=-.35)), rate_func=linear); v = Covered(); w = VGroup(*[label(r, 0, .95 - .92 * k, 47, "#2A2622", "BOLD") for k, r in enumerate(("“[Initial prompt that describes", "the scaffolding program and the", "overall objective of ARA]”"))]).set_z_index(7); c = src("the log, page 1"); self.show(v, w, c, t=.25)
        self.on("b1", "rule", d=-.4); h2 = plate("we can't rule it out", 0, 2.60, 40, GOLD, GOLD); self.play(FadeIn(h2), run_time=.35)
        self.until(T["c1"] - .35); s = Stage(deck=2., specs=1.); self.show(s, t=.25); self.on("c1", "get", d=-.2); self.play(s.to("bx", -3.4), run_time=1.0)
        self.until(T["d1"]); q = block(["“Only 7th”"], 1.45, 2.30, 62, 1); self.play(s.to("q", 1), FadeIn(q), run_time=.35); self.on("d1", "puzzle", d=-.1); self.play(s.to("red", 9), run_time=.9, rate_func=linear); w = plate("timed out", .1, -3.05, 44, WRONG, WRONG); self.play(FadeIn(w), run_time=.25); self.on("d1", "researcher", d=-.2) 
        self.play(s.to("stop", 1), s.to("bx", -2.95), FadeOut(q), s.to("q", 0), run_time=.6); self.on("d1", "bother", d=-.2); self.play(s.to("work", .25), run_time=1.6); self.hold(END)
