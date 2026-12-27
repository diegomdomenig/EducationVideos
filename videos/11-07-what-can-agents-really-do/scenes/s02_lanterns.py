"""11.7, scene 2: METR's lanterns along the road, and where the post for GPT-5 belongs."""
from rooms import *

T = dict(a1=0.5, b1=9.7, b2=20.0, c1=28.6, c2=37.2, d1=48.1, d2=58.1)
END = 64.5
MUSIC = [(0, .35), (10, .45), (28, .5), (38, .7), (45, .4), (49, .55), (60, .4)]


class Lanterns(Sc):
    sid, T = "s02", T
    def construct(self):
        # ---- along the path, close to the ground, then back to see it all
        m = Road(m0=0., m1=0., m2=0., m3=0., m4=0., hi=17.5, lo=0., z=2.1, cx=-4., cy=-2.2); w = stones(m); so = source("METR, Time Horizon 1.1, 2026 \u00b7 CC BY 4.0"); m.glide("cx", 4., 3.4); self.show(m, t=.25)
        for k, at in enumerate((.3, .8, 1.2, 1.6, 2.3)): self.until(at); self.play(m.to(f"m{k}", 1), *fin(w[k]), run_time=.25)
        self.until(3.75); m.move(1.5, z=1., cx=0., cy=0.); c = card("METR, a research group in Berkeley", 0, 2.75, 50); self.play(FadeIn(c), run_time=.3); self.until(5.5); self.play(FadeIn(so), run_time=.2); self.on("a1", "collection", d=-.3); self.play(FadeOut(c), run_time=.2); m.glide("rise", 1, 1.9, False); self.on("a1", "tasks", d=-.1); c = gold("228 tasks", 4.6, 2.9, 72); self.play(FadeIn(c), run_time=.3)
        # ---- three of them
        self.until(T["b1"] - .65); m = Trio(); so = source("METR, Time Horizon 1.1, 2026 \u00b7 CC BY 4.0 \u00b7 pictures after the tasks\u2019 names"); self.swap(m, so); L = VGroup(*[card(s, x, -.95, 41) for x, s in ((-4.55, "2 minutes"), (0, "27 minutes"), (4.55, "nearly 6 hours"))]); N = VGroup(*[card(s, x, 3.4, 33) for x, s in ((-4.55, "count a word"), (0, "practice break-in"), (4.55, "recover lost files"))])
        for k, w_ in enumerate(("counting", "breaking", "finishing")): self.on("b1", w_, d=-.1); self.play(m.to(f"u{k}", 1), FadeIn(N[k]), run_time=.7); self.on("b1", ("two", "half", "six")[k], d=-.2); self.play(FadeIn(L[k], scale=.9), run_time=.3)
        self.on("b2", "paid", d=-.3); self.play(m.to("timed", 1), run_time=.5); self.on("b2", "timed", d=-.1); self.play(*[bump(q, 1.12) for q in L], run_time=.7)
        # ---- all of them
        self.on("b2", "so", d=-.2); m = Road(rise=1.); w = stones(m, range(4)); so = source("METR, Time Horizon 1.1, 2026 \u00b7 CC BY 4.0"); p = on("a person\u2019s time \u2192", -5.0, -2.75, 34); self.swap(m, w, p, so, t=.4)
        # ---- a model goes along the road
        self.on("c1", "gpt", d=-.3); g5 = card(["GPT-5", "August 2025"], 5.35, 2.85, 40); self.play(FadeIn(g5), run_time=.3); self.on("c1", "lantern", d=-.3); self.play(m.to("orb", 1), m.to("light", 1), run_time=3.2, rate_func=linear); m.set(orb=0.)
        self.on("c2", "put", d=-.2); m.set(at=2.2); self.play(m.to("post", 1), FadeOut(g5), run_time=.6); s = post_sign(m, "about half?", 40); self.play(FadeIn(s), run_time=.25); self.until(T["c2"] + 6.9); self.play(m.to("at", 10.6), run_time=2.0); self.play(m.to("at", 6.6), run_time=1.6)
        # ---- the smooth curve
        self.on("d1", "easy", d=0.); self.play(FadeOut(s), m.to("post", 0), run_time=.3); self.play(m.to("stack", 1), run_time=1.4); m.set(at=-99.); so2 = source("each stretch stacked up, lit ones at the bottom", False); self.play(FadeIn(so2), run_time=.2); self.on("d1", "smooth", d=-.2); m.glide("draw", 1, 2.6, False)
        a = card("nearly always", -4.9, 2.35, 38); b = card("hardly ever", 5.5, -.1, 38); self.on("d1", "always", d=-.3); self.play(FadeIn(a), run_time=.25); self.on("d1", "hardly", d=-.1); self.play(FadeIn(b), run_time=.25); self.on("d1", "half", d=-.3); self.play(m.to("post", 1), run_time=.5); s = post_sign(m, "3 h 23 min", 52, 1.0, .9, "#FFE27A"); self.on("d1", "three", d=-.2); self.play(FadeIn(s, scale=.9), run_time=.3)
        self.until(T["d2"] - .1); self.play(FadeOut(a), FadeOut(b), m.to("fade", 1), m.to("draw", 0), run_time=1.0); self.on("d2", "with", d=0.); n = Graph(n=5., top=6.); g = gold("GPT-5: 3 h 23 min", -1.1, 2.1, 64); y = VGroup(*[label(str(2023 + k), n.X(k), -3.38, 42, CREAM, "BOLD") for k in range(4)]).set_z_index(5); self.swap(n, g, y, t=.4); self.close(END)
