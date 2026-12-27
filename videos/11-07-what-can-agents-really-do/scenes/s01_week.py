"""11.7, scene 1: a week of work tied up with string, and a graph whose last point has a very long range."""
from kit import *

T = dict(a1=0.5, a2=4.4, b1=8.3, b2=16.4, c1=23.3, c2=30.7)
END = 36.7
MUSIC = [(0, .4), (7, .3), (14, .45), (23, .6), (32, .25), (36, .7)]


class Week(Sc):
    sid, T = "s01", T
    def hours(self, m, hs, x=-6.3): return VGroup(*[ride(label(f"{h} h", 0, 0, 44, CREAM, "BOLD"), lambda h=h: (x, m.y(h) + .27)) for h in hs]).set_z_index(5)
    def construct(self):
        # ---- five days land one by one, eight hours each
        m = Desk(lap=1., drop=.75, tie=0., z=1.35, cy=-1.05); d = days(m); m.glide("drop", 5, 1.75, False); self.play(m.come(.3), *fin(d), run_time=.3); h = None
        for k in range(1, 6): self.until(.41 * k - .22); self.remove(*([h] if h else [])); h = gold(f"{8 * k} hours", 0, 2.75, 84); self.add(h)
        self.on("a1", "tied", d=-.3); m.move(1.5, z=1., cy=0.); self.play(m.to("tie", 1), run_time=.9)
        self.on("a2", "hand", d=-.1); m.move(1.6, z=1.3, cx=1.55, cy=-.75); self.play(FadeOut(h), run_time=.3); self.on("a2", "shut", d=-.1); self.play(m.to("zoom", 0), run_time=.5); m.move(1.3, z=1., cx=0., cy=0.); self.play(m.to("evening", 1), run_time=.4); self.play(m.to("evening", 0), run_time=.4); self.on("a2", "friday", d=-.1); f = gold("Friday?", 0, 2.75, 84); self.play(FadeIn(f, scale=.9), run_time=.2)
        # ---- the graph
        self.until(T["b1"] - .15); m = Graph(n=0., top=33.); yr = VGroup(*[label(str(2023 + k), m.X(k), -3.38, 42, CREAM, "BOLD") for k in range(4)]).set_z_index(5); h1 = self.hours(m, (8, 16)); so = source("METR: Time Horizon 1.1 (CC BY 4.0) and its update of 20 November 2026"); self.swap(m, yr, h1, so)
        m.glide("n", 7, 4.6, False); self.on("b1", "long", d=-.3); q = card(["how long a task", "the best models can complete"], -1.2, 2.85, 48); self.play(FadeIn(q), run_time=.35)
        self.on("b2", "november", d=-1.0); self.play(FadeOut(q), run_time=.2); self.play(m.to("top", 46), run_time=.9); h2 = self.hours(m, (24, 32, 40)); self.play(FadeIn(h2), m.to("n", 8), m.to("pulse", 1), run_time=.8); self.on("b2", "40", d=-.2); h = gold("40 hours", 2.35, 2.75, 72); self.play(FadeIn(h, scale=.9), run_time=.3)
        # ---- its range
        self.on("c1", "range", d=-.5); self.play(FadeOut(h), FadeOut(h1), FadeOut(h2), run_time=.25); self.on("c1", "13", d=-.35); self.play(m.to("low", 13), run_time=.45); a = gold("13 hours", 2.55, m.y(13), 56); self.play(FadeIn(a), run_time=.25); self.on("c1", "more", d=-.2); self.play(m.to("high", 2645), FadeOut(a), run_time=.7); self.play(m.to("top", 2850), run_time=1.3)
        b = gold("2,645 hours", 2.2, 3.05, 74); a = card("13 hours", 3.0, -2.0, 54); r = card(["METR\u2019s", "95% range"], 2.9, .75, 50); self.play(FadeIn(b), FadeIn(a), FadeIn(r), run_time=.3); self.on("c2", "day", d=-.2); self.play(bump(a, 1.2), run_time=.6); self.on("c2", "year", d=-.2); self.play(bump(b, 1.12), run_time=.6)
        # ---- title, on the empty road
        self.until(T["c2"] + 3.5); m = Road(m0=0., m1=0., m2=0., m4=0., hi=17.5, lo=0.); t = VGroup(label("What Can Agents", 0, 1.35, 96, INK, "BOLD"), label("Really Do?", 0, -.15, 96, GOLD, "BOLD")).set_z_index(9); self.swap(m, t, t=.4); self.close(END)
