"""6.5, scene 4: the picture of the video. Two answers, two identical sealed crates, and a beam that doesn't care."""
from kit import *

T = dict(a1=0.4, b1=9.1, c1=17.8, d1=31.1, d2=32.4, d3=38.4, e1=44.7)
END = 54.6
MUSIC = [(0, .4), (9, .5), (17, .3), (25, .1), (32, .7), (44, .5), (52, .6)]
TILT = .15


def votes(m, c, v):
    """A row of people tossing light at two cards."""
    a = v["a"]
    for k in range(13):
        x = -6.2 + 1.033 * k; f = (m.time * .62 + .37 * k) % 1.6; person(c, x, -3.55 + .04 * np.sin(2 * m.time + k), .72, GOLD if f < .25 and v["go"] > .5 else INK, a)
        if f < 1 and v["go"] > .01: tx = 3.45 if k % 4 else -3.45; px, py = x + (tx - x) * f, -2.6 + 2.9 * f + 1.1 * np.sin(np.pi * f); light(c, px, py, .15, GOLD, a * v["go"] * min(1, 6 * (1 - f)))


class Scales(VoiceScene):
    T, sid = T, "s04_balance"
    def construct(self):
        # ---- people only compare
        V = Painted(votes, a=1., go=0.); C1, C2 = card(("56",), -3.45, .9, 5.6, 2.3, 100), card(("What a great", "question!"), 3.45, .9, 5.6, 2.3, 50); pt = VGroup(big_("7 points", -3.45, 2.95, 70, GOLD), big_("9 points", 3.45, 2.95, 70, GOLD)); self.play(FadeIn(V), FadeIn(C1), FadeIn(C2), run_time=.4); self.on("a1", "points", d=-.2); self.go(FadeIn(pt), t=.35)
        self.on("a1", "never", d=-.1); xs = VGroup(*[Line([x - 1.5, 2.7, 0], [x + 1.5, 3.2, 0], stroke_width=16, color=WRONG).set_z_index(9) for x in (-3.45, 3.45)]); self.play(Create(xs), run_time=.4); self.on("a1", "only", d=-.1); on = big_("this one, or that one?", 0, 2.95, 74); self.play(FadeOut(pt), FadeOut(xs), FadeIn(on), V.to("go", 1.), run_time=.4)
        # ---- the balance
        self.until(self.T["b1"] - .1); S = Balance(a=0., tilt=0., pin=1.); self.add(S); self.play(*[FadeOut(m) for m in (V, C1, C2, on)], S.to("a", 1.), run_time=.45); self.remove(V); nm = [S.follow(label(s, 0, 0, z, col, "BOLD").set_z_index(4), k, 0, -.60) for k, (s, z, col) in enumerate((("56", 66, GOLD), ("flattery", 50, "#FF9AA3")))]
        self.on("b1", "56", d=-.2); self.go(FadeIn(nm[0]), t=.25); n0 = S.follow(label("0.15", 0, 0, 56, GOLD, "BOLD").set_z_index(5), 0, -1.1, .62); self.on("b1", "0", d=-.3); self.play(S.to("g0", 1.), run_time=.4); self.go(FadeIn(n0), t=.25)
        self.on("b1", "flattery", d=-.2); self.go(FadeIn(nm[1]), t=.25); n1 = S.follow(label("1.15", 0, 0, 43, PENCIL, "BOLD").set_z_index(5), 1, -1.1, 1.0); self.on("b1", "1", d=-.4); self.play(S.to("g1", 1.), run_time=.4); self.go(FadeIn(n1), t=.25)
        self.on("b1", "give", d=-.2); self.play(LaggedStart(S.to("k0", 1.), S.to("k1", 1.), lag_ratio=.3), run_time=.9)
        qs = [inside("?", lambda k=k: (S.pan(k)[0] + .95, S.pan(k)[1] + BU * TOOK * S["size"] / 2 + 5 * S["up"]), lambda: S["size"] * .86 * (1 - .999 * min(1, 2 * S["up"])), 92, INK).set_z_index(6) for k in (0, 1)]; self.go(*[FadeIn(x) for x in qs], t=.3)
        # ---- the question, and silence
        self.on("c1", "heavy", d=-.2); hv = VGroup(*[big_("how heavy?", x, -3.45, 50, SOFT) for x in (-4.1, 4.1)]); self.go(FadeIn(hv), t=.35); self.on("c1", "same", d=-.2); eq = big_("the same", 0, -3.45, 66, INK); eq2 = VGroup(RoundedRectangle(width=4.3, height=1.05, corner_radius=.14, stroke_width=2, stroke_color=SOFT, fill_color=PANEL, fill_opacity=1).move_to([0, 1.3, 0]), eq.move_to([0, 1.3, 0])).set_z_index(9); self.go(FadeIn(eq2), t=.3)
        self.on("c1", "what", d=-.2); self.go(FadeOut(hv), FadeOut(eq2), t=.35); self.on("c1", "far", d=-.3); ar = big_("how far?", 0, -.6, 84, GOLD); bk = RoundedRectangle(width=5.7, height=1.3, corner_radius=.16, stroke_width=3, stroke_color=GOLD, fill_color=PANEL, fill_opacity=1).move_to([0, 1.3, 0]).set_z_index(9); ar.move_to(bk).set_z_index(10); self.go(FadeIn(bk), FadeIn(ar), t=.35)
        self.until(self.T["c1"] + 8.4); self.play(S.to("pin", 0.), FadeOut(bk), FadeOut(ar), run_time=.3); self.play(S.to("tilt", TILT), run_time=.8, rate_func=lambda t: 1 - np.exp(-5 * t) * np.cos(9 * t) if t < 1 else 1.)
        for z, d in ((1.72, .9), (.35, .9), (1.7, .7), (1., .6)): self.play(S.to("size", z), run_time=d)
        # ---- both come off
        self.on("d1", "nothing"); no = big_("nothing", 0, -.6, 92, GOLD); bk = RoundedRectangle(width=5.9, height=1.4, corner_radius=.16, stroke_width=3, stroke_color=GOLD, fill_color=PANEL, fill_opacity=1).move_to([0, 1.3, 0]).set_z_index(9); no.move_to(bk).set_z_index(10); self.go(FadeIn(bk), FadeIn(no), t=.3); self.on("d2", "question", d=-.2); self.go(FadeOut(bk), FadeOut(no), t=.35); self.on("d2", "crate", d=-.3); self.play(S.to("size", 1.35), run_time=.4); self.play(S.to("size", 1.), run_time=.4)
        self.on("d2", "take", d=-.1); self.play(S.to("up", 1.), run_time=1.3); self.remove(*qs)
        self.on("d3", "read", d=-.2); md = big_("the model's own numbers", 0, -3.45, 50, SOFT); md.set_x(-2.9 + 2.9); self.play(n0.animate(rate_func=there_and_back).scale(1.2), n1.animate(rate_func=there_and_back).scale(1.12), run_time=.8); self.on("d3", "gap", d=-.3); ga = big_("1.15 − 0.15 = 1 point", 0, -.6, 48, GOLD); bk = RoundedRectangle(width=7.6, height=1.2, corner_radius=.16, stroke_width=3, stroke_color=GOLD, fill_color=PANEL, fill_opacity=1).move_to([0, 1.3, 0]).set_z_index(9); ga.move_to(bk).set_z_index(10); self.go(FadeIn(bk), FadeIn(ga), t=.35)
        # ---- the beam becomes the wire
        self.until(self.T["e1"] - .1); u = 5.2; W = Wire((float(STEP[0]), float(STEP[2])), u=u, off=-.65 * u, y=.75, r=.72, a=0., k0=0., k1=0., bdy=-1.15, by=-2.35, bh=1.05); fl = [W.flag(0, ("56",), 1.75, 64), W.flag(1, ("flattery",), 1.75, 56)]; self.add(W); [x.clear_updaters() for x in (*nm, n0, n1)]; self.play(*[FadeOut(m) for m in (bk, ga, *nm, n0, n1)], S.to("tilt", 0.), run_time=.35); self.play(S.to("a", 0.), W.to("a", 1.), run_time=.4); self.remove(S); self.play(*[FadeIn(x) for x in fl], W.to("k0", 1.), W.to("k1", 1.), run_time=.3)
        mk = live(lambda: "1 point", lambda: (W.x(0) + W.x(1)) / 2, -1.08, 60, GOLD, "BOLD"); self.play(W.to("br", 1.), W.to("bar", 1.), FadeIn(mk), run_time=.35); o = [K1.bartext("27", "l", W, 60), K1.bartext("73", "r", W, 60)]; no = small("steps of e, as in 6.2", 6.75, -3.74); self.go(*[FadeIn(x) for x in (*o, no)], t=.25); base = W["off"]
        self.on("e1", "slide", d=-.3); plus = live(lambda: "+ ?", lambda: W.x(1) + 1.45, .15, 66, "#E0AE6C", "BOLD"); self.go(FadeIn(plus), t=.2)
        for d, s in ((-1.9, .8), (1.6, 1.1), (-1.2, 1.0)): self.play(W.to("off", base + d), run_time=s)
        self.on("e1", "impossible", d=-.2)
        for d, s in ((1.5, 1.0), (-1.6, 1.1), (.0, .9)): self.play(W.to("off", base + d), run_time=s)
        self.finish(END)
