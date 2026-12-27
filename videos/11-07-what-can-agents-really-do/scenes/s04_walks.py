"""11.7, scene 4: the lanterns stay, the model changes, and the camera walks along the road with the post."""
from rooms import *

T = dict(a1=0.4, a2=10.1, b1=18.3, b2=29.1)
END = 33.2
MUSIC = [(0, .4), (10, .55), (18, .4), (25, .65), (30, .3)]
NEAR, LOW = 1.5, -1.1


class Walks(Sc):
    sid, T = "s04", T
    def model(self, m, k, t, cx=None):
        if cx is not None: m.move(t, z=NEAR, cx=cx, cy=LOW)
        self.play(m.to("model", k), m.to("a", CURVE[k][0]), m.to("b", CURVE[k][1]), run_time=t)
    def construct(self):
        m = Road(rise=1., light=1., stack=1., draw=1., post=1., sway=1., m4=0.); w = stones(m, range(4)); so = source("METR, Time Horizon 1.1, 2026 \u00b7 CC BY 4.0"); self.show(m, w, so); self.on("a1", "change", d=-.4); self.model(m, 0, 2.0, -1.35)
        s = side_sign(m, ["GPT-4, March 2023", "4 minutes"], 50); self.play(*fin(s), run_time=.3); self.on("a1", "egg", d=-.9); self.play(bump(w[0], 1.35), run_time=.7)
        self.until(T["a2"] - .2); self.play(FadeOut(s, suspend_mobject_updating=False), run_time=.2); self.model(m, 1, 1.4, 1.1); s = side_sign(m, ["o1, December 2024", "39 minutes"], 50); self.play(*fin(s), run_time=.3)
        self.on("a2", "april", d=-.2); self.play(FadeOut(s, suspend_mobject_updating=False), run_time=.2); self.model(m, 3, 1.9, 5.4); s = side_sign(m, ["Claude Mythos", "Preview, April 2026", "over 16 hours"], 44, 0.); self.play(*fin(s), run_time=.3)
        # ---- how fast: back to the whole road
        self.until(T["b1"] - .1); self.play(FadeOut(s, suspend_mobject_updating=False), run_time=.2); m.move(3.0, z=1., cx=0., cy=0.); self.on("b1", "every", d=-.6); d = card(["doubles every 7 months", "2019 to 2025"], -2.9, 1.8, 44); self.play(FadeIn(d), run_time=.3); self.on("b1", "newest", d=-.1); e = gold(["every 3.6 months", "(2.1 to 4.9), Nov 2026"], -2.9, -.45, 44); self.play(FadeIn(e), run_time=.3)
        self.on("b1", "and", d=-.1); self.play(FadeOut(d), FadeOut(e), run_time=.2); self.model(m, 0, .7); self.on("b1", "watch", d=-.5); self.model(m, 3, 2.0)
        self.until(T["b2"] - .1); y = stones(m, [4]); self.play(m.to("hi", 17.5), m.to("lo", -.5), m.to("m4", 1), *fin(y), run_time=1.4); c = gold("the last lanterns", 3.9, 3.1, 60); self.on("b2", "end", d=-.2); self.play(FadeIn(c), run_time=.3); self.close(END)
