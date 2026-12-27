"""10.4, scene 1: thirty-seven tokens in nine runs. The text, its cuts and the replaced guesses: Leviathan et al. 2022, Figure 1. The count is ours."""
from kit import *

T = dict(a1=0.4, b1=14.8, c1=17.4, d1=25.5)
END = 39.2
MUSIC = [(0.0, 0.5), (9.5, 0.6), (14.2, 0.8), (18.9, 0.5), (25.6, 0.4), (35.0, 0.3), (36.9, 0.7), (39.2, 0.4)]

class Two(Canvas):
    """The two models as towers, sixteen to one in weights."""
    def draw(self, g, v, t): tower(g, (-6.7, -3.1, -.4, 3.5), t, 6, .4, [-3.55], climb((t * .3) % 1.15, 6), wide=.24); tower(g, (2.6, -3.1, 5.0, -1.5), t, 3, .55, [3.8], climb((t * 1.4) % 1.15, 3), wide=.12, feet=.2)


class NineScene(Sc):
    sid, T = "s01", T
    def construct(self):
        b = Behind(); ink = sheet_of(lambda e: "ink"); ghost = sheet_of(lambda e: "pencil"); self.play(b.come(.25), *[FadeIn(q) for q in ghost[:5]], run_time=.3); s = src("Leviathan et al. 2022, Figure 1"); self.play(FadeIn(s), run_time=.2)
        shown = ValueTracker(0); n = count(lambda: shown.get_value(), -5.35, -3.5, 42, INK, "{:.0f} tokens"); self.add(n); i = 0; first = 1.0; gap = (self.t("a1", "stop", d=.1) - first) / 9
        for r in range(9):
            self.until(first + r * gap); k = sum(e[1] == r for e in WORDS); own = [ink[j] for j in range(i, i + k)]; b.set(run=0.); nxt = [ghost[j] for j in range(i + k, min(37, i + k + (sum(e[1] == r + 1 for e in WORDS) if r < 8 else 0)))]
            shown.set_value(i + k); self.play(*[FadeOut(q) for q in ghost[i:i + k]], *[FadeIn(q) for q in own], *[FadeIn(q) for q in nxt], b.to("done", r + 1.), b.to("run", .999), run_time=.55); i += k
        # ---- one by one: thirty-seven times
        self.on("a1", "one", 1, -.1); n.clear_updaters(); times = ValueTracker(0); r37 = count(lambda: times.get_value(), 4.9, -3.3, 50, INK, "{:.0f} runs"); self.add(r37); b.set(run=0.)
        self.play(times.animate.set_value(37), b.animate_run(12), LaggedStart(*[bump(q, 1.2) for q in ink], lag_ratio=.3), run_time=self.left("a1", "times", d=.5), rate_func=linear); r37.clear_updaters()
        self.until(T["b1"] - .15); r9 = label("9 runs", 4.9, -3.3, 60, GOLD); b.set(done=0.); self.play(FadeOut(r37), run_time=.15); self.play(b.to("done", 9), FadeIn(r9), run_time=.9); self.play(Indicate(r9, 1.2, GOLD), run_time=.7)
        # ---- who guessed what
        self.on("c1", "29", d=-.2); g = [j for j, e in enumerate(WORDS) if e[2] == "guess"]; o = [j for j in range(37) if j not in g]; pen = [ghost[j] for j in g]; k29 = says("29 guessed", -6.7, -3.4, 50, GREY)
        self.play(FadeOut(VGroup(*[ink[j] for j in g])), FadeOut(n), b.to("beads", 0), run_time=.25); self.play(*[FadeIn(q) for q in pen], FadeIn(k29), run_time=.35)
        self.on("c1", "second", d=-.1); sm = says("by a model 16 times smaller", -2.6, -3.4, 42, GREY); self.play(FadeOut(r9), run_time=.2); self.play(FadeIn(sm), run_time=.3)
        # ---- close to the eight that were replaced
        X = VGroup()
        for j in o:
            c = ink[j][0].get_center(); dot = WORDS[j][3] in ",."; w = label(WORDS[j][3], c[0], c[1] + (.60 if not dot else .70), 40 if not dot else 72, "#FF7C88"); X.add(VGroup(w, strike(c[0], c[1] + .62, max(.42, w.width + .16)).set_stroke(width=9 if not dot else 6)))
        page = VGroup(*pen, *[ink[j] for j in o]); Z = 1.8; home = page.copy(); near = lambda x, y: np.array([-x * Z, -y * Z, 0]); self.on("c1", "looked", d=-.25); self.play(FadeOut(VGroup(k29, sm)), FadeOut(s), run_time=.2); self.add(X.set_opacity(0)); both = VGroup(page, X); self.play(b.to("mid", .12), both.animate.scale(Z, about_point=ORIGIN).shift(near(2.55, 1.35)), run_time=.75)
        self.play(LaggedStart(*[x.animate.set_opacity(1) for x in X[:6]], lag_ratio=.12), run_time=.9); self.on("c1", "eight", d=.1); k8 = plate("8 replaced", 0, -3.3, 60, INK); self.play(both.animate.shift(near(-1.9, -1.35) - near(2.55, 1.35)), run_time=.8); self.play(FadeIn(k8), *[x.animate.set_opacity(1) for x in X[6:]], run_time=.3)
        # ---- nothing has changed
        self.on("d1", "but", d=-.1); own_src = src("our count from Leviathan et al. 2022, Figure 1. The paper says 38, with the start mark"); self.play(FadeOut(k8), FadeOut(X), run_time=.2); self.play(Transform(page, home), b.to("mid", .34), FadeIn(own_src), run_time=.6)
        self.on("d1", "nothing", d=-.1); self.play(*[FadeOut(q) for q in pen], *[FadeIn(ink[j]) for j in g], run_time=.4); self.on("d1", "exactly", d=-.2); same = label("exactly as likely", 0, -3.2, 60, GOLD); self.play(FadeIn(same), run_time=.25)
        self.on("d1", "big", d=-.2); self.play(LaggedStart(*[bump(q, 1.15) for q in ink], lag_ratio=.12), run_time=self.left("d1", "alone", d=.5))
        self.on("d1", "be", d=.45); bye(self, .2); w = Two(); t1 = label("Guess Ahead", 0, .35, 100, INK); t2 = label("Speculative Decoding", 0, -.75, 46, GOLD); self.play(w.come(.2), FadeIn(t1), FadeIn(t2), run_time=.25); self.close(END, .2)
