"""1.6, scene 6: the answer the code wasn't allowed to give. Results from Nissim et al. 2020, Table 1; star positions invented."""
from kit import *

T = dict(a1=0.4, a2=8.0, a3=11.4, b1=17.9, c1=24.2, c2=30.2, c3=35.2, c4=41.0)
END = 45.2
MUSIC = [(0, .3), (8, .4), (15, .15), (19, .6), (26, .3), (36, .2), (43, .5)]


class Doctor(Spoken):
    NO, TT = "s06", T
    def construct(self):
        # two skies side by side: the same question asked in two ways
        pos = {}; self.data = data = (("man", "woman", "gynecologist", -3.4), ("he", "she", "nurse", 3.4)); src = cite("Nissim, van Noord & van der Goot 2020, Table 1"); note = corner("illustration: star positions")
        for k, (a, b, c, x) in enumerate(data): pos[f"d{k}"] = A(x - 1.15, .15); pos[f"o{k}"] = A(x + 1.35, 1.25)
        sky = Sky(self, pos, dust=.8); [t["b"].set_value(0) for t in sky.s.values()]; self.add(sky); self.play(sky.level(1), FadeIn(src), FadeIn(note), run_time=.5)
        nd = [sky.called(f"d{k}", 0, -.70, 34, "doctor") for k in (0, 1)]; no = [sky.called(f"o{k}", 0, .36, 34, data[k][2]) for k in (0, 1)]; self.add(*nd, *no); hd = [VGroup(label(f"{a} : doctor", x, 3.1, 32), label(f"{b} : ?", x, 2.55, 32, GOLD)) for a, b, c, x in data]; R = [A(x - .35, .8) for *_, x in data]; r = [ring(p, .2) for p in R]; dv = Line([0, 3.3, 0], [0, -1.05, 0], stroke_width=2, color="#4A5268")
        big = label("king − man + woman", 0, .3, 52); self.play(FadeIn(big), run_time=.5); self.on("a1", "show", d=-.2); b2 = label("doctor − man + woman", 0, .3, 52); self.play(FadeOut(big, shift=UP * .3), FadeIn(b2, shift=UP * .3), run_time=.5)
        self.until(T["a2"] - .1); sw = Switch(-1.15, -2.3, True); self.play(FadeOut(b2), FadeIn(hd[0]), FadeIn(dv), run_time=.4); self.on("a2", "doctor", d=-.2); self.play(*sky.light(1, "d0"), *show(nd[0]), FadeIn(sw), run_time=.4); self.play(*sky.light(.12, "d0"), run_time=.4); self.on("a2", "what", d=.1); self.play(FadeIn(r[0], scale=.4), run_time=.4)
        th = [Thread(lambda p=p: p, sky.at(f"o{k}"), .2) for k, p in enumerate(R)]; self.add(*th); self.on("a3", "gynecologist", d=-.3); self.play(th[0].out(), *sky.gold(1, "o0"), *sky.light(1, "o0"), *show(no[0]), run_time=.3, rate_func=rush_into)
        self.on("a3", "and", d=-.1); self.play(FadeIn(hd[1]), *sky.light(.12, "d1"), *show(nd[1]), FadeIn(r[1], scale=.4), run_time=.4); self.on("a3", "nurse", d=-.3); self.play(th[1].out(), *sky.gold(1, "o1"), *sky.light(1, "o1"), *show(no[1]), run_time=.3, rate_func=rush_into)

        # ---- off
        self.on("b1", "turned", d=.2); self.play(sw.flip(False)); self.play(*sky.light(1, "d0", "d1"), th[0].out(.3), th[1].out(.3), *sky.gold(0, "o0", "o1"), run_time=.4); self.on("b1", "doctor", d=-.45); self.play(*[x for k in (0, 1) for x in th[k].to(sky.at(f"d{k}"))], *sky.light(.45, "o0", "o1"), run_time=.25); self.play(th[0].out(), th[1].out(), *sky.gold(1, "d0", "d1"), run_time=.2, rate_func=rush_into)
        G = [Circle(.2, color=GOLD, stroke_width=4).move_to(sky.at(f"d{k}")) for k in (0, 1)]; self.play(*[g.animate.scale(5).set_stroke(opacity=0) for g in G], run_time=.8); self.remove(*G)

        # ---- neither answer tells
        self.until(T["c1"] - .1); [t.clear_updaters() for t in th]; self.play(*[FadeOut(o) for o in (*th, *r, *hd, dv, sw, note, src)], *show(*nd, *no, v=0), *sky.light(0, *sky.s), sky.level(.4), run_time=.45); C = []
        for x, on, a, t1, t2 in ((-3.4, False, "doctor", "you mostly get your", "own words back"), (3.4, True, "nurse", "“doctor” wasn't", "allowed")):
            C.append((Switch(x, 1.85, on, caption=False), VGroup(tile(a, x, -.25, GOLD, 38, 1.0, 3.0)), VGroup(label(t1, x, -1.6, 32, SOFT), label(t2, x, -2.1, 32, SOFT))))
        self.play(FadeIn(C[0][0]), FadeIn(C[0][1]), run_time=.4); self.on("c1", "without", d=-.1); self.play(FadeIn(C[0][2]), run_time=.4); self.on("c2", "nurse", d=-.2); self.play(FadeIn(C[1][0]), FadeIn(C[1][1]), run_time=.4); self.on("c2", "code", d=-.1); self.play(FadeIn(C[1][2]), run_time=.4)
        self.until(T["c3"] - .05); self.play(*[FadeOut(o) for c in C for o in c[1:]], *[c[0].animate.fade(.55) for c in C], run_time=.35); f = VGroup(label("The prejudice in the vectors is real.", 0, -.55, 46), label("Nissim et al. 2020, p. 487  ·  measured in other ways, e.g. Caliskan et al. 2017", 0, -1.15, 24, SOFT)); self.play(FadeIn(f[0]), run_time=.4); self.on("c3", "Nissim's"); self.play(FadeIn(f[1]), run_time=.4); self.until(T["c4"] - .05); w = label("This sum can't show it, or rule it out.", 0, -2.5, 46, GOLD); self.play(FadeIn(w, shift=UP * .1), run_time=.4)
        self.until(END - .4); self.play(FadeOut(f), FadeOut(w), FadeOut(C[0][0]), FadeOut(C[1][0]), sky.level(0), run_time=.4); print("animations:", self.renderer.num_plays)
