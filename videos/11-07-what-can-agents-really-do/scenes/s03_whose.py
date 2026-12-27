"""11.7, scene 3: the hours belong to a person, and the lanterns round the post are not coins."""
from rooms import *

T = dict(a1=0.4, b1=9.0, c1=20.6, c2=32.4)
END = 37.5
MUSIC = [(0, .3), (9, .35), (20, .45), (32, .3)]


class Whose(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Road(rise=1., light=1., stack=1., draw=1., post=1.); w = stones(m, range(4)); so = source("METR, Time Horizon 1.1, 2026 \u00b7 CC BY 4.0"); s = post_sign(m, "GPT-5: 3 h 23 min", 46); self.show(m, w, s, so); self.on("a1", "easy", d=-.2); self.play(bump(s, 1.08), run_time=.6)
        self.on("a1", "question", d=-.4); m = Paper(); L = VGroup(*[on(q, -5.6, 2.35 - .82 * k, 41, left=True) for k, q in enumerate(("\u201cDoes \u2018time horizon\u2019 mean the length of", "time that current AI agents can act", "autonomously?\u201d"))]); n = on("\u201cNo.\u201d", -5.6, -1.2, 120, "#8E2F1E", left=True); so = source("METR, time horizon page, questions and answers"); self.swap(m, L, so); self.on("a1", "no", d=-.15); self.play(FadeIn(n, scale=1.2), run_time=.25)
        # ---- whose hours
        self.until(T["b1"] - .15); m = Hours(); so = source("clocks: our drawing \u00b7 METR: \u201ctypically several times faster than humans\u201d, on tasks it completes"); h = card("3 hours", -5.6, 3.3, 46); self.swap(m, so, h); self.play(m.to("p", .35), run_time=1.6); c = card(["skilled, but new", "to the project"], -5.5, 2.15, 27); self.on("b1", "skilled", d=-.2); self.play(FadeIn(c), m.to("proj", 1), run_time=.4); self.play(m.to("p", .999), run_time=3.4)
        self.on("b1", "model", d=-.3); self.play(m.to("q", .22), run_time=2.0); d = card(["several times", "faster"], 5.6, 2.6, 32, fill="#FFE27A"); self.on("b1", "several", d=-.2); self.play(m.to("done", 1), FadeIn(d), run_time=.35)
        # ---- twelve lanterns
        self.until(T["c1"] - .15); m = Twelve(); so = source("METR, Time Horizon 1.1, CC BY 4.0 \u00b7 GPT-5, tasks of 1\u00bd to 3 hours \u00b7 our count"); self.swap(m, so); self.play(m.to("on", 1), run_time=.8); q = gold("a toss of a coin?", 0, -2.75, 52); self.on("c1", "toss", d=-.3); self.play(FadeIn(q), run_time=.3); self.on("c1", "12", d=-.3); self.play(FadeOut(q), run_time=.2)
        self.on("c1", "gpt", d=-.3); self.play(m.to("sort", 1), run_time=1.6); K = [card(s, x, -2.6, 46) for s, x in (("3 every time", -4.7), ("6 never", 0), ("3 sometimes", 4.7))]; self.on("c1", "three", d=-.1); self.play(FadeIn(K[0]), run_time=.25); self.on("c1", "six", d=-.1); self.play(FadeIn(K[1]), run_time=.25); self.on("c1", "three", 1, d=-.1); self.play(FadeIn(K[2]), run_time=.25)
        self.on("c2", "over", d=-.1); self.play(*[FadeOut(k) for k in K], m.to("ask", 1), m.to("sort", 0), run_time=.9); q = gold("which kind is yours?", 0, -2.6, 58); self.on("c2", "which", d=.1); self.play(FadeIn(q), run_time=.3); self.close(END)
