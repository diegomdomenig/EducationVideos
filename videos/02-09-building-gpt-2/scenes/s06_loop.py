"""2.9, scene 6: where the numbers came from."""
from kit import *

T = dict(a1=0.4, a2=2.7, b1=8.2, b2=16.4, b3=22.6, c1=28.0, c2=31.7)
END = 39.5
MUSIC = [(0, .4), (9, .5), (28, .75), (32, .6)]
TEXT = [WORDS, "The old man sat down by the fire and waited for the rain".split(), "In the morning the ships had left and the harbour was very quiet".split(), "He opened the letter and read it twice before he said a word".split(), "A small bird landed on the wall and looked at us for long".split(), "They walked along the river until the sun went down behind the hills".split()]
XC = -5.5 + np.arange(12.)


class Dots(Painted):
    """512 x 1,024 points: every guess of one round. on: the share that has been made; hot: how many of them glitter."""
    def __init__(self, **v): super().__init__(0, 0, 14.0, 7.0, **(dict(on=0., level=1.) | v)); r = np.random.default_rng(2); self.r = r.random((512, 1024)).astype(np.float32); self.set_z_index(-5); self.fresh()
    def pic(self):
        i, j = (np.arange(self.H) * 512 // self.H), (np.arange(self.W) * 1024 // self.W); up = np.clip((self["on"] * 1.15 - i / 512) / .15, 0, 1)[:, None]; tw = .5 + .5 * np.sin(6 * self.r + self.now * 3.1); v = (.12 + .88 * self.r ** 2 * tw)[np.ix_(i, j)] * up + .05; out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = rgb(BG) + (rgb(WARM) - rgb(BG)) * v[..., None]; out[..., 3] = self["level"]; return out


class Loop(VoiceScene):
    T, sid = T, "s06_loop"
    def construct(self):
        h = House(0, 0, 13.2, 7.2, lit=.8, real=1.); h.set_z_index(-4); self.add(h); c = tag("GPT-2 small, its own weights"); self.play(FadeIn(c), run_time=.3); self.on("a1", "chose", d=-.2); self.play(h.to("bright", .35), run_time=.7); self.play(h.to("bright", 0), run_time=.7)
        self.on("a2", "training", d=-.2); p = plate("random numbers", 0, 0, 64, INK); il = tag(); self.play(h.to("real", 0), FadeOut(c), FadeIn(il), run_time=1.6); self.play(FadeIn(p), run_time=.35); self.on("a2", "nothing", d=-.3); self.play(h.to("lit", .65), run_time=.5)
        # ---- one piece of text, twice
        self.until(T["b1"] - .2); self.play(FadeOut(p), h.animate.stretch_to_fit_width(12.0).stretch_to_fit_height(3.7).move_to([0, -.35, 0]), run_time=.8); lay = lambda ws, y, col=INK: VGroup(*[tile(w, x, y, col, 18, .62, .94) for w, x in zip(ws, XC)]); low = lay(TEXT[0][:12], -2.75); self.on("b1", "text", d=-.4); self.play(LaggedStart(*[FadeIn(t, shift=UP * .2) for t in low], lag_ratio=.05), run_time=.7)
        up = VGroup(*[tile(w, x, -2.75, GOLD, 18, .62, .94) for w, x in zip(TEXT[0], np.r_[XC, 6.5])]).set_z_index(4); self.on("b1", "second", d=-.2); self.play(FadeIn(up[:12]), run_time=.2); self.play(up[:12].animate.shift(UP * 6.05), run_time=.9); up[12].shift(UP * 6.05); self.on("b1", "shifted", d=-.2); self.play(FadeOut(up[0], shift=LEFT), FadeIn(up[12], shift=LEFT), *[u.animate.shift(LEFT) for u in up[1:12]], run_time=.9); core = (h, il, low); self.mobjects = [m for m in self.mobjects if m in core or m in low.submobjects]; ans = lay(TEXT[0][1:13], 3.30, GOLD); self.add(ans)
        self.on("b1", "every", d=-.2); q = VGroup(*[Rectangle(width=.97, height=6.85, stroke_color=GOLD, stroke_width=4).move_to([x, .27, 0]) for x in XC]); self.play(LaggedStart(*[ShowPassingFlash(z, time_width=1.) for z in q], lag_ratio=.05), run_time=1.6)
        # ---- up, compare, down
        r = np.random.default_rng(9); hs = [r.uniform(.12, .5, 12) for _ in TEXT]; know = ValueTracker(0.); which = [0]
        rv = VGroup(*[Line([x, -2.35, 0], [x, 1.6, 0], color=BLUE, stroke_width=9, stroke_opacity=.8) for x in XC]); self.on("b2", "run", d=-.3); h.set(wave=-1.); self.play(LaggedStart(*[Create(l) for l in rv], lag_ratio=.03), h.to("wave", 13), run_time=1.4, rate_func=linear)
        bars = redraw(lambda: VGroup(*[VGroup(Rectangle(width=.26, height=.12 + .75 * (hs[which[0]][k] * (1 - know.get_value()) + know.get_value() * (.55 + .4 * hs[which[0]][k])), stroke_width=0, fill_color=FOAM, fill_opacity=1).move_to([x - .2, 1.85, 0], aligned_edge=DOWN), Rectangle(width=.26, height=.92, stroke_color=GOLD, stroke_width=3).move_to([x + .2, 1.85, 0], aligned_edge=DOWN)) for k, x in enumerate(XC)])); self.play(FadeIn(bars), run_time=.4); self.on("b2", "compared", d=-.1); self.play(LaggedStart(*[t.animate(rate_func=there_and_back).scale(1.12) for t in ans], lag_ratio=.04), run_time=.9)
        dn = VGroup(*[Arrow([x, 1.6, 0], [x, -2.35, 0], buff=0, color=WARM, stroke_width=9, max_tip_length_to_length_ratio=.08) for x in XC]); self.on("b2", "blame", d=-.2); self.play(rv.animate.set_stroke(opacity=.15), LaggedStart(*[GrowArrow(a) for a in dn], lag_ratio=.03), h.to("wave", -1), run_time=2.0, rate_func=linear)
        self.on("b3", "124", d=-.4); n = Counter(0, 0, -.62, 74, GOLD); n.set_z_index(8); nb = RoundedRectangle(width=7.2, height=1.5, corner_radius=.15, stroke_color=GOLD, stroke_width=4, fill_color="#0E1017", fill_opacity=.94).move_to([0, -.35, 0]).set_z_index(7); self.play(FadeOut(dn), FadeIn(nb), FadeIn(n), run_time=.3); self.play(n.to(TOTAL), h.to("real", .12), h.to("lit", .7), run_time=1.3); self.on("b3", "tiny", d=-.3); self.play(h.to("bright", .5), run_time=.35); self.play(h.to("bright", 0), run_time=.45)
        # ---- again and again
        self.until(T["c1"] - .2); self.play(FadeOut(nb), FadeOut(n), run_time=.25); t1 = self.left("c2", None, d=-.2); ts = np.array([1.5, 1.15, .8, .6, .5]); ts = ts / ts.sum() * t1
        for k, t in enumerate(ts):
            a, b = lay(TEXT[k + 1][:12], -2.75), lay(TEXT[k + 1][1:13], 3.30, GOLD); h.set(wave=-1.); which[0] = k + 1; self.mobjects = [m for m in self.mobjects if m in (h, il, rv, bars) or m in rv.submobjects]; low, ans = a, b; self.add(low, ans); rv.set_stroke(opacity=.8); self.play(h.to("wave", 13), run_time=t * .45, rate_func=linear); rv.set_stroke(opacity=.15); self.play(h.to("wave", -1), h.to("real", .12 + .88 * (k + 1) / 5), know.animate.set_value((k + 1) / 5), run_time=t * .55, rate_func=linear)
        # ---- how much
        bars.clear_updaters(); d = Dots(); self.add(d); ct = tag("Radford et al. 2019, pages 3 and 4", 6.75); self.swap(ct, d.to("on", .3), keep=(d,), t=.45); self.play(d.to("on", 1), run_time=self.left("c2", "half", d=-.2), rate_func=linear); p1 = plate("512 pieces × 1,024 guesses", 0, 1.2, 54, INK); p2 = plate("about half a million per round", 0, -.15, 54, GOLD); self.play(FadeIn(p1), run_time=.35); self.play(FadeIn(p2), run_time=.35); self.on("c2", "8", d=-.3); p3 = plate("8 million web pages", 0, -1.9, 64, INK); self.play(FadeIn(p3, shift=UP * .2), run_time=.45); self.until(END - .1); print("animations:", self.renderer.num_plays)
