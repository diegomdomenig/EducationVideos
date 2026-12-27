"""11.7, scene 9: agents do well where a score can be watched, and worse where somebody has to judge."""
from rooms import *

T = dict(a1=0.4, a2=11.5, b1=16.4, b2=25.1, b3=39.8)
END = 44.5
MUSIC = [(0, .35), (10, .5), (15, .35), (24, .4), (33, .3), (40, .35)]


class Checks(Sc):
    sid, T = "s09", T
    def construct(self):
        m = Five(post=0.); so = source("METR, 20 November 2026"); self.show(m, so); self.on("a1", "surprise", d=-.5); m = Dials(); so = source("METR, Nov 2026 \u00b7 3 tasks, 7 attempts, partly \u201cartificially unfriendly to humans\u201d"); d = drawn("heights: drawn"); n = VGroup(card("copied program", -4.0, -3.04, 36), card("block world", 3.2, -3.04, 36)); self.swap(m, n, so, d)
        self.on("a1", "specialists", d=-.2); self.play(m.to("people", 1), run_time=1.4); p = card(["hired", "experts"], -.75, -.55, 36); self.play(FadeIn(p), run_time=.3); self.on("a1", "best", d=-.3); self.play(m.to("score", 1), run_time=1.4); q = card(["best", "model"], -.75, 1.35, 36, fill="#F0B45C"); self.play(FadeIn(q), run_time=.3)
        self.on("a2", "hours", d=-.6); self.play(m.to("need", 1), run_time=.6); r = gold("the 40-hour line", -.35, 3.2, 38); self.play(FadeIn(r), run_time=.25)
        self.on("b1", "score", d=-.3); self.play(FadeOut(p), FadeOut(q), FadeOut(r), run_time=.2); g = card(["a score", "to watch"], -.6, .6, 40); self.play(m.to("flow", 1), FadeIn(g), run_time=.4)
        # ---- somebody has to judge
        self.on("b1", "its", d=-.2); m = Judge(); so = source("METR, 20 November 2026"); c = card(["nothing to measure:", "who judges?"], 0, .2, 50); self.swap(m, c, so); self.until(T["b2"] - .1); self.play(FadeOut(c), run_time=.2); c = card("invent a useful test task", 0, 3.35, 46); self.on("b2", "invent", d=-.3); self.play(FadeIn(c), m.to("drafts", 1), run_time=.7); self.play(m.to("drafts", 3), run_time=1.3)
        self.on("b2", "none", d=-.4); m.set(stamp=.01); self.play(m.to("stamp", 1), run_time=.35, rate_func=rush_into); self.on("b2", "good", d=-.1); self.play(m.to("stamp", .01), run_time=.4); m.set(stamp=0.); s = VGroup(label("not useful enough", 0, 0, 46, "#B5402C", "BOLD")).set_z_index(6); s.add(RoundedRectangle(width=s.width + .4, height=.95, corner_radius=.1, stroke_color="#B5402C", stroke_width=7).move_to(s)); s.rotate(.10).move_to([0, -.8, 0]); self.play(FadeIn(s), run_time=.15)
        self.on("b2", "other", d=-.2); self.play(m.to("orb2", 1), FadeOut(s), run_time=.7); self.on("b2", "too", d=-.2); self.play(m.to("stars", 5), run_time=1.1); v = card("too generous", 0, -1.6, 50); self.play(FadeIn(v), run_time=.25)
        self.until(T["b3"] - .15); self.play(FadeOut(c), FadeOut(v), FadeOut(so), m.to("stars", 0), m.to("orb2", 0), run_time=.3); self.play(m.to("near", 1), run_time=.5); g = gold(["December 2026: \u201cnear the bar\u201d", "a version of Claude Opus 5.6"], 0, -.2, 46); so = source("tested version, stronger than the released one \u00b7 METR, in Anthropic\u2019s system card"); self.play(FadeIn(g), FadeIn(so), run_time=.3); self.close(END)
