"""11.7, scene 5: new lanterns, forty hours, and only five that reach a week."""
from rooms import *

T = dict(a1=0.4, a2=8.7, b1=22.4, b2=24.0, c1=32.9, d1=44.2, d2=52.6)
END = 57.7
MUSIC = [(0, .35), (12, .5), (19, .15), (22, .1), (24, .4), (34, .2), (42, .1), (45, .5), (54, .4)]


class FiveOfThem(Sc):
    sid, T = "s05", T
    def construct(self):
        A0, B0 = CURVE[3]; m = Road(rise=1., light=1., stack=1., draw=1., post=1., model=3., a=A0, b=B0, lo=-.5, hi=17.5); w = stones(m); so = source("lanterns: our drawing from here on"); self.show(m, w, so); self.on("a1", "put", d=-.2); self.play(m.to("rise", 0), run_time=.8); self.play(m.to("new", 1), m.to("five", 1), run_time=1.7)
        self.on("a1", "harder", 1, d=-.3); s = side_sign(m, "the same model", 44, .5); self.play(FadeIn(s), run_time=.3); self.on("a1", "slips", d=-.4); self.play(m.to("a", A0 * .945), run_time=1.1); self.until(T["a2"] - .2); self.play(FadeOut(s), run_time=.2)
        # ---- forty hours
        so2 = source("METR, 20 Nov 2026 \u00b7 95% range 13 to 2,645 h \u00b7 Claude Opus 5.5: 39 h"); self.play(m.to("a", ALL[0]), m.to("b", ALL[1]), m.to("lo", 1.), FadeOut(so), run_time=1.3); self.on("a2", "182", d=-.2); c = card("182 tasks", -4.8, 3.2, 60); self.play(FadeIn(c), FadeIn(so2), FadeIn(drawn("lanterns: our drawing")), run_time=.3); self.on("a2", "40", d=-.2); s = side_sign(m, ["GPT-6 Astra,", "by OpenAI:", "40 hours"], 44, .9, "#FFE27A", .9); self.play(FadeIn(s), run_time=.3)
        self.on("a2", "how", d=-.2); self.play(FadeOut(s), run_time=.2); q = card("how many reach a week?", -2.9, -.6, 46); self.play(FadeIn(q), run_time=.3); self.until(T["a2"] + 10.5); self.play(m.to("dim", 12.3), m.to("big", 1), m.to("draw", 0), m.to("post", 0), FadeOut(c), run_time=2.7, rate_func=linear)
        self.until(T["b1"] - .1); f = gold("5 of 182", -2.7, 1.5, 110); self.play(FadeOut(q), run_time=.12); self.play(FadeIn(f, scale=.9), run_time=.25)
        # ---- the five
        self.until(T["b2"] - .35); m = Five(up=0., post=0., sway=1.); so = source("tasks from METR, 20 November 2026, counted by us \u00b7 one lantern: one task, all its lines"); N = [name5(m, k) for k in range(5)]; self.swap(m, so); R8 = VGroup(ride(label("8 h", 0, 0, 42, CREAM, "BOLD"), lambda: m.P(ROADX(8), -3.30))).set_z_index(5); self.add(R8); self.play(m.to("up", 1), run_time=1.2)
        self.play(*fin(*N), run_time=.3); self.on("b2", "estimates", d=-.5); e = card(["nobody was timed for most:", "the hours are METR\u2019s estimates"], 0, -1.75, 48); self.play(FadeIn(e), run_time=.3)
        # ---- close to the lit one
        self.on("b2", "astra", d=-.3); self.play(FadeOut(e), run_time=.2); m.move(1.1, z=1.65, cx=-3.2, cy=1.45); g = name5(m, 0, "#FFE27A"); self.on("b2", "managed", d=.1); self.play(FadeOut(N[0], suspend_mobject_updating=False), *fin(g), run_time=.25)
        # ---- take it down
        self.on("c1", "repeated", d=.2); m.move(1.5, z=1., cx=0., cy=0.); d = drawn("our own sum with METR\u2019s numbers"); at = lambda h: ROADX(h); L = lambda s, h, fill=PAPERC: card(s, at(h), -3.27, 44, fill=fill); h40 = L("40 hours", 40); self.play(FadeOut(so), run_time=.15); self.play(FadeIn(d), m.to("post", 1), run_time=.3); self.on("c1", "40", d=-.2); self.play(FadeIn(h40), run_time=.3); self.on("c1", "take", d=-.1); self.play(m.to("l0", 1), FadeOut(g, suspend_mobject_updating=False), run_time=1.5)
        self.on("c1", "where", d=-.2); q = gold("?", 0, 0, 56); ride(q, lambda: (m.P(m.px(), 0)[0], -.35)); self.play(FadeOut(h40), *fin(q), run_time=.3); self.until(T["c1"] + 8.3); self.play(m.to("hours", 47), run_time=1.); self.play(m.to("hours", 34), run_time=1.1)
        self.until(T["d1"] - .1); self.play(FadeOut(q), run_time=.15); self.play(m.to("hours", 24.3), run_time=.7); h24 = L("about 24", 24.3, "#FFE27A"); self.on("d1", "24", d=-.2); self.play(FadeIn(h24), run_time=.25); self.on("d1", "put", d=0.); self.play(FadeOut(h24), run_time=.2); self.play(m.to("l0", 0), m.to("hours", 40.3), run_time=.9)
        # ---- close to the card game, and away with it
        self.on("d1", "take", d=0.); m.move(1.1, z=1.65, cx=-2.65, cy=1.45); self.on("d1", "card", d=-.4); self.play(m.to("l1", 1), FadeOut(N[1], suspend_mobject_updating=False), run_time=1.0); m.move(.9, z=1., cx=0., cy=0.); self.on("d1", "jumps", d=-.2); self.play(m.to("hours", 81.6), run_time=.6); h80 = L("about 80", 81.6, "#FFE27A"); self.play(FadeIn(h80), run_time=.2)
        # ---- down to the road: both places
        self.until(T["d2"] - .3); self.play(FadeOut(h80), run_time=.15); [n.clear_updaters() for n in N[2:]]; m.move(1.0, z=1.5, cx=1.6, cy=-1.6); self.play(m.to("ghost", 1), *[FadeOut(n) for n in N[2:]], run_time=.25); a = ride(card(["24 hours:", "three days"], 0, 0, 60), lambda: (m.P(ROADX(24.3), 0)[0], 2.45)); b = ride(gold(["80 hours:", "two weeks"], 0, 0, 60), lambda: (m.P(ROADX(81.6), 0)[0], 2.45)); self.play(*fin(a), run_time=.25); self.on("d2", "two", d=-.2); self.play(*fin(b), run_time=.25); self.close(END)
