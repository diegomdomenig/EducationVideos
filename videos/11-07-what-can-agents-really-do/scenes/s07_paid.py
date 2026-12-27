"""11.7, scene 7: paid projects in a workshop, and Google's own people at a hundred desks."""
from rooms import *

T = dict(a1=0.4, b1=11.6, b2=23.9, c1=29.8, c2=42.2)
END = 46.8
MUSIC = [(0, .35), (12, .4), (18, .6), (24, .4), (30, .35), (43, .3)]


class Paid(Sc):
    sid, T = "s07", T
    def construct(self):
        # ---- three projects in close-up, then all of them
        m = Bench(z=1.12, cx=-.35); m.move(4.4, cx=.25, z=1.03); so = source("Remote Labor Index \u00b7 Scale AI and the Center for AI Safety"); dr = drawn("our drawings of such projects"); n = VGroup(*[ride(card(s, 0, 0, 46), lambda x=x: m.P(x, -2.72)) for x, s in ((-4.65, "a floor plan"), (0, "a game"), (4.65, "a ring"))]); self.show(m, n, so, dr); self.on("a1", "240", d=-.1); c = card("240 paid projects", 0, 3.3, 60); self.play(FadeIn(c), run_time=.3)
        self.on("a1", "freelancers", d=.5); m = Workshop(cz=2.9, cx=-3.2, cy=1.6); self.swap(m, keep=(so, c, dr), t=.4); m.move(2.4, cz=1., cx=0., cy=0.)
        self.on("a1", "11", d=-.5); d = card("typically 11\u00bd hours", 0, 3.2, 70); self.trade(c, d); self.on("a1", "judge", d=-.3); m.move(3.6, cz=1.6, cx=2.3, cy=-.6); e = card("would a client accept it?", 0, 3.2, 70); self.trade(d, e)
        self.until(T["b1"] - .1); self.off(e, t=.2); m.move(1.4, cz=1., cx=0., cy=0.); m.glide("on", 6, 1.6, False); c = card(["October 2025", "2.5%"], 0, 2.6, 78); self.on("b1", "judges", d=0.); self.play(FadeIn(c), run_time=.3)
        # ---- the lamps go on one after another while the number is named
        self.on("b1", "by", d=-.3); self.play(FadeOut(c), run_time=.2); m.glide("on", 127, 5.6, False); c = gold(["December 2026", "53%"], 0, 2.6, 78); self.on("b1", "53", d=-.2); self.play(FadeIn(c, scale=.95), run_time=.3)
        self.on("b1", "model", d=-.3); e = card("Claude Opus 5.6, by Anthropic", 0, -1.55, 54); f = source("Remote Labor Index, 23 Dec 2026 \u00b7 next companies: Gemini 4 Neon 23%, GPT-6 Astra 21%"); self.play(FadeIn(e), FadeOut(so), FadeOut(dr), run_time=.15); self.play(FadeIn(f), run_time=.15); self.on("b1", "me", d=-.4); h = card("it helps make this film", 0, -2.85, 50); self.play(FadeIn(h), run_time=.3)
        self.until(T["b2"] - .05); self.play(FadeOut(e), FadeOut(h), FadeOut(c), run_time=.2); m.move(5.4, cz=1.9, cx=-2.4, cy=.9); a, b = card("with a finished description", 0, 1.2, 62), card("without talking to the client", 0, -1.0, 62); self.on("b2", "finished", d=-.2); self.play(FadeIn(a), run_time=.3); self.on("b2", "talking", d=-.3); self.play(FadeIn(b), run_time=.3)
        # ---- Google
        self.until(T["c1"] + .4); m = Office(); g = card("Google, October 2026: sorted by another AI", 0, 3.2, 44); so = source("Google\u2019s Gemini 4 Argon report, Fig. 3.16 \u00b7 157 and 59 tasks, drawn as 10 and 8 desks"); le = source("lamp alone: no help \u00b7 person: somebody stepped in \u00b7 dark: failed or unclear"); self.swap(m, g, so)
        self.on("c1", "own", d=-.3); self.play(m.to("h0", 10), m.to("h1", 8), run_time=1.6); self.on("c1", "jobs", d=-.3); self.play(FadeOut(g), run_time=.2); a, b0 = card("a day to a week", -3.45, 3.12, 42), card("more than a week", 3.6, 3.12, 42); self.play(FadeIn(a), FadeIn(b0), run_time=.3); self.on("c1", "four", d=-.7); m.set(h0=10.); self.play(m.to("a0", 4), m.to("h0", 5), run_time=.9); a2 = gold("a day to a week: 38%", -3.62, 3.12, 38); self.play(FadeOut(a), FadeOut(so), run_time=.12); self.play(FadeIn(a2), FadeIn(le), run_time=.2)
        self.on("c1", "beyond", d=-.3); m.set(h1=8.); self.play(m.to("h1", 7), m.to("a1", 1), run_time=1.0); b = gold("more than a week: 13%", 3.6, 3.12, 38); self.play(FadeOut(b0), run_time=.12); self.play(FadeIn(b), run_time=.2)
        self.on("c2", "test", d=-.3); q = card("a record of use, not a test", 0, -.4, 62); self.play(FadeOut(le), run_time=.12); self.play(FadeIn(q), FadeIn(so), run_time=.25); self.close(END)
