"""5.8, scene 5: PPO's line. Schulman et al. 2017, Figure 1, redrawn; the height has no scale."""
from kit import *

T = dict(a1=0.4, b1=20.1, c1=27.4, d1=37.7, e1=47.5, f1=52.2, g1=64.7)
END = 72.0
MUSIC = [(0, .4), (10, .5), (20, .7), (26, .5), (36, .15), (41, .7), (46, .4), (60, .6), (72, .4)]


def guesses(m, c, v):
    """Where might this one bend? Dotted level lines that hover at both sides."""
    g = v["gu"] if "gu" in v else 0
    if g > .01: X = m.X; b = .55 + .45 * np.sin(3 * m.time); y = m.line(.8, 0); dashed(c, (X(.8), y), (X(.32), y), .10, COIN, g * b * v["a"]); y = m.line(1.2, 0); dashed(c, (X(1.2), y), (X(2.1), y), .10, COIN, g * (1 - b + .1) * v["a"])
    p = v["push"] if "push" in v else 0
    if p > .01: X = m.X; x, y = X(v["r"]), m.line(v["r"]); [(stroke(c, [(x, y), (x + 2.4, y + d)], .05, COIN, p * v["a"]), ball(c, x + 2.4, y + d, .20, COIN, p * v["a"])) for d in (1.3, .45, -.4)]


class Bend(VoiceScene):
    T, sid = T, "s05_bend"
    def construct(self):
        pg = sheet(8.2, 6.6); tx = VGroup(typed(["Proximal Policy", "Optimization Algorithms"], -3.1, 2.1, 38, .62, PENCIL, "BOLD"), typed(["John Schulman, Filip Wolski,", "Prafulla Dhariwal, Alec Radford, Oleg Klimov"], -3.1, .72, 23, .42, PENCIL), typed(["OpenAI, 2017"], -3.1, -.30, 24, .4, PENCIL), ink_lines(6.2, 10, .24).move_to([0, -1.95, 0])); hl = highlight(tx[1][0][:12]); G = VGroup(pg, hl, tx); hl.set_opacity(0); self.play(FadeIn(G, shift=UP * .3), run_time=.5); self.on("a1", "2017", d=.1); self.play(G.animate.scale(1.06), run_time=1.0); self.on("a1", "schulman", d=-.3); hl.set_opacity(.75); self.play(swipe(hl), run_time=.5); self.until(self.t("a1", "let", d=-.2))
        B = Bent(1, ext=0., bead=0., push=0., gu=0., extra=guesses); L = axes_labels(B); up = VGroup(label("credit", 0, 0, 56, INK), label("× ratio", 0, -.75, 56, INK)); up.move_to([-4.45, 2.75, 0]); hd = plate("a page better than usual", 2.2, 3.35, 48, COIN); self.play(FadeOut(G), FadeIn(B), run_time=.5); self.on("a1", "better", d=-.3); self.go(FadeIn(hd), t=.3); self.on("a1", "ratio", d=-.3); self.play(FadeIn(L), B.to("bead", 1.), run_time=.4); self.on("a1", "raise", d=-.2); self.go(FadeIn(up[0]), t=.3); self.on("a1", "multiplied", d=-.1); self.go(FadeIn(up[1]), t=.3)
        self.until(self.T["b1"] - .3); self.play(B.to("ext", 1.), B.to("force", 1.), run_time=.6); self.on("b1", "likelier", d=-.1); self.play(B.to("r", 1.72), run_time=2.4); self.on("b1", "8", d=-.5); e8 = label("8", 0, 0, 60, PENCIL, "BOLD").set_z_index(9).add_updater(lambda q: q.move_to(B.at(B["r"]))); e8.update(); self.go(FadeIn(e8), B.to("lines", 0.), t=.3)
        self.until(self.T["c1"] - .05); self.play(FadeOut(e8), B.to("lines", 1.), B.to("r", 1.), run_time=.7); m12 = mark(B, 1.2); self.on("c1", "1", d=-.2); self.go(FadeIn(m12), t=.3); self.on("c1", "flat", d=-.7); self.play(B.to("bend", 1.), run_time=.9); self.on("c1", "become", d=-.2); self.play(B.to("r", 1.2), run_time=.9); self.on("c1", "stops", d=-.2); self.play(B.to("flat", 1., rate_func=there_and_back), B.to("r", 1.33), run_time=1.6)
        # ---- a page that did worse
        self.until(self.T["d1"] - .15); C = Bent(-1, push=0., gu=0., extra=guesses, ext=1., force=1.); L2 = axes_labels(C); hd2 = plate("a page worse than usual", 2.2, 3.35, 48, INK); up2 = up.copy().move_to([-4.45, -1.95, 0]); self.play(FadeOut(B), *[FadeOut(m) for m in (L, m12, hd, up)], FadeIn(C), FadeIn(L2), FadeIn(hd2), FadeIn(up2), run_time=.5); self.remove(B)
        self.on("d1", "rarer", d=-.3); self.play(C.to("r", .64), run_time=1.0); self.on("d1", "where", d=-.2); self.play(C.to("r", 1.), C.to("gu", 1.), run_time=.6); m1, m2 = label("?", -4.6, 2.75, 110, COIN, "BOLD"), label("?", 2.8, .95, 110, COIN, "BOLD"); self.play(FadeIn(m1), FadeIn(m2), run_time=.4)
        self.on("e1", "left", d=-.25); m8 = mark(C, .8); self.play(C.to("gu", 0.), FadeOut(m1), FadeOut(m2), C.to("bend", 1.), FadeIn(m8), run_time=.7); self.on("e1", "rarer", d=-.3); self.play(C.to("r", .8), run_time=.7); self.play(C.to("flat", 1., rate_func=there_and_back), run_time=.9)
        self.on("f1", "second", d=-.2); no = label("no bend here", 3.9, 1.0, 60, INK); self.play(C.to("slope", 1.), FadeIn(no), run_time=.5); self.on("f1", "bad", d=-.3); self.play(C.to("slope", 0.), FadeOut(no), run_time=.3); self.on("f1", "dragged", d=-1.3); self.play(C.to("push", 1.), run_time=.3); self.play(C.to("r", 1.55), run_time=1.6); self.on("f1", "full", d=-.2); self.play(C.to("push", 0.), run_time=.25); self.play(C.to("r", .8), run_time=1.6)
        # ---- both
        self.until(self.T["g1"] - .05); B = Bent(1, bend=1., r=1.2, sx=.53, sy=.80, tx=-3.6, ty=-.6, force=1.); self.play(*[FadeOut(m) for m in (L2, m8, hd2, up2)], C.to("sx", .53), C.to("sy", .80), C.to("tx", 3.45), C.to("ty", -.6), FadeIn(B), run_time=.6); H = VGroup(label("better than usual", -3.45, 1.98, 54, COIN), label("worse than usual", 3.5, 1.98, 54, INK)); marks = VGroup(*[label(s, b.spot(b.X(k), 0)[0], -3.68, 54, COIN, "BOLD") for s, b, k in (("1.2", B, 1.2), ("0.8", C, .8))]); self.play(FadeIn(H), FadeIn(marks), run_time=.3)
        self.on("g1", "become", d=-.4); self.play(B.to("r", .55), run_time=.6); self.play(B.to("slope", 1.), C.to("slope", 1.), run_time=.35); self.on("g1", "flat", d=-.4); self.play(B.to("slope", 0.), C.to("slope", 0.), B.to("flat", 1.), C.to("flat", 1.), B.to("r", 1.2), run_time=.6); dn = plate("the push has done its job", 0, 3.38, 48, COIN); self.on("g1", "push", d=-.1); self.go(FadeIn(dn), t=.35); self.finish(END)
