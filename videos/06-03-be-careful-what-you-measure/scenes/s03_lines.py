"""6.3, scene 3: the two lines. The judge's only ever goes up; the true one turns and falls all the way back."""
from kit import *

T = dict(a1=0.4, a2=12.2, b1=17.1, c1=30.5, d1=38.2, e1=50.4, f1=54.2)
END = 65.0
MUSIC = [(0, .3), (16, .4), (32, .5), (36, .15), (39, .5), (51, 0), (54, 0), (56, .4)]
F = Frame()
def crowd(m, c, v):
    t = m.time; a = 1 - v["big"]
    for k in range(36):
        x = 8 - ((k * 1.37 + 1.5 * t) % 17); y = 2.75 - .78 * (k % 3) + .08 * np.sin(2 * t + k); w = .95; k_ = v["flow"]; rect(c, x - w / 2, y - .26, w, .52, "#CFC8B8", .9 * k_); [rect(c, x - w * .40, y + .11 - .15 * i, w * (.8 if i < 1 else .5), .05, "#5B5A58", .9 * k_) for i in range(2)]
    for i in range(9): s = np.sin(2.6 * t + 1.9 * i); person(c, -5.6 + 1.4 * i, -3.1, 2.5, "#AEB6C8", a, max(0, s) * a)
    if v["big"] > .01: judge(c, mixed(0, -3.9, v["side"]), -1.05, 5.2 * (.8 + .2 * v["big"]), t, 1., v["big"])
    if v["side"] > .01: judge(c, 4.6, -1.7, 3.3, t, v["learn"], v["side"])
    if v["votes"] > .01:
        for i in range(44):
            f = (t * .55 + i / 44) % 1; p0, p1 = V2(-1.8, -1.0), V2(3.2, -1.6); q = mixed(p0, p1, f) + V2(0, 1.5 * np.sin(np.pi * f) * (.35 + .65 * ((i * .618) % 1))); disc(c, *q, .085, INK, v["votes"] * min(1, 6 * f, 6 * (1 - f)))


def lines(m, c, v):
    axes(c, F, v["ax"]); two(c, F, "3M", v["g"], v["w"], 1., v["red"], m.time, .12)
    if v["zero"] > .01: stroke(c, [F.xy(0, 0), F.xy(10, 0)], .10, INK, .5 * v["zero"])
    p = F.xy(0, 0)
    if v["dot"] > .01: glow(c, *p, .8 + .15 * np.sin(4 * m.time), INK, .8 * v["dot"]); disc(c, *p, .17, INK, v["dot"])
    if v["js"] > .01:
        k = v["js"]; judge(c, 2.0, 1.45, 2.9, m.time, 1., k); judge(c, 5.4, 1.05, 2.1, m.time, 1., k)
        for i in range(16): f = (m.time * .5 + i / 16) % 1; disc(c, 3.25 + 1.2 * f, 1.35 - .2 * f + .5 * np.sin(np.pi * f) * (.4 + .6 * ((i * .618) % 1)), .06, INK, k * min(1, 6 * f, 6 * (1 - f)))
    if v["trav"] > .001 and v["tr"] > .01:
        x = F.x0 + F.w * .92 * v["trav"]; stroke(c, [(x, F.y0), (x, F.y0 - .52)], .03, ROPE, .7 * v["tr"]); glow(c, x, F.y0, .9, INK, .8 * v["tr"]); disc(c, x, F.y0, .19, INK, v["tr"])
    if v["walk"] > .01:
        x = F.x0 + F.w * .92 * v["walk"]; y = F.y0 - .52; stroke(c, [(F.x0, y), (x, y)], .06, ROPE, v["ax"]); disc(c, F.x0, y, .12, ROPE, v["ax"]); disc(c, x, y, .12, ROPE, v["ax"])


class Lines(VoiceScene):
    T, sid = T, "s03_lines"
    def construct(self):
        C = Painted(crowd, flow=1., big=0., side=0., votes=0., learn=0.); hd = plate("How good is each answer, really?", 0, .55, 50); src = source("Gao, Schulman, Hilton 2022"); self.play(FadeIn(C), FadeIn(src), run_time=.4); self.on("a1", "how", d=-.1); self.go(FadeIn(hd), t=.4)
        self.on("a1", "large", d=-.4); self.play(FadeOut(hd), C.to("big", 1.), C.to("flow", .0), run_time=.8); n1 = label("plays the people", 0, 2.35, 62, INK, "BOLD"); self.on("a1", "part", d=-.2); self.go(FadeIn(n1), t=.4); self.on("a1", "truth", d=-.4); n2 = label("its word = the truth", 0, 2.35, 62, INK, "BOLD"); self.play(FadeOut(n1), FadeIn(n2), run_time=.4)
        self.on("a2", d=-.1); self.play(C.to("side", 1.), n2.animate.scale(.72).move_to([-3.9, 2.35, 0]), run_time=.6); self.play(C.to("votes", 1.), C.to("learn", 1.), run_time=.4); n3 = label("90,000 pairs", .75, 1.35, 46, INK, "BOLD"); self.go(FadeIn(n3), t=.35); self.on("a2", "small", d=-.1); n4 = label("small judge", 4.6, .55, 44, GOLD, "BOLD"); self.go(FadeIn(n4), t=.35); self.on("b1", "right", d=-1.0)
        # ---- the axes
        L = Painted(lines, ax=1., g=0., w=0., red=0., zero=0., dot=0., walk=0., js=1., trav=0., tr=1.); jl = VGroup(label("the truth", 2.0, 3.12, 36, INK, "BOLD"), label("small judge", 5.4, 2.32, 36, GOLD, "BOLD")); self.play(*[FadeOut(m) for m in (C, n2, n3, n4)], FadeIn(L), FadeIn(jl), run_time=.5); self.remove(C)
        self.on("b1", "right", d=-.2); xl = label("how far from the start", F.x0 + F.w * .5, -3.98 + .13, 40, SOFT); xl.set_x(-1.6); self.go(FadeIn(xl), t=.3); self.play(L.to("walk", 1., rate_func=linear), L.to("trav", 1., rate_func=linear), run_time=self.left("b1", "upwards", d=-.4, least=1.3))
        self.on("b1", "upwards", d=-.1); yl = label("average score", 0, 0, 40, SOFT).rotate(PI / 2).move_to([-6.45, F.y0 + F.h * .55, 0]); self.play(FadeIn(yl), L.to("trav", 0.), run_time=1.0); L.set(tr=0.); self.on("b1", "0" if any(clean(w) == "0" for w, _ in HEARD["s03_lines"]["b1"]) else "zero", d=-.2); z = label("0", F.x0 - .42, F.y0 - .20, 50, INK, "BOLD"); zl = plate("the model before training", F.x0 + 3.6, F.y0 + .55, 36); self.play(L.to("dot", 1.), L.to("zero", 1.), FadeIn(z), FadeIn(zl), run_time=.45)
        self.on("c1", d=-.15); self.play(FadeOut(zl), FadeOut(jl), L.to("js", 0.), L.to("zero", 0.), run_time=.35); self.play(L.to("g", .949, rate_func=linear), run_time=self.left("c1", "what", d=.1, least=1.6)); gl = label("the small judge", 1.0, F.y0 + F.h - .55, 48, GOLD, "BOLD"); gl.move_to([.7, 2.55, 0]); self.go(FadeIn(gl), t=.35)
        self.on("c1", "true", d=-.2); wl = label("the true score?", -.6, -1.55, 54, INK, "BOLD"); self.go(FadeIn(wl), t=.4); self.play(L.v["dot"].animate(rate_func=there_and_back).set_value(.3), run_time=.9); self.play(L.v["dot"].animate(rate_func=there_and_back).set_value(.3), run_time=.9); self.on("d1", d=.0)
        # ---- the reveal
        self.play(FadeOut(wl), run_time=.3); L.set(dot=0.); up = float(np.sqrt(4.5)) / 10; self.play(L.to("w", up, rate_func=linear), run_time=self.left("d1", "but", d=-.2, least=2.)); self.play(L.to("w", .42, rate_func=linear), L.to("red", 1.), run_time=self.left("d1", "levels", d=.2, least=2.)); self.play(L.to("w", .56, rate_func=linear), run_time=self.left("d1", "turns", d=.5, least=1.)); tl = label("the true score", -.2, .65, 48, INK, "BOLD"); tl.move_to([-.4, .15, 0])
        self.until(self.T["e1"] - .05); self.play(L.to("w", ENDS["3M true"] / 10, rate_func=linear), run_time=3.2)
        self.on("f1", "smallest", d=-.2); s1 = plate("the smallest judge: the worst case", -1.2, 3.42, 38); self.play(FadeOut(gl), run_time=.2); self.go(FadeIn(s1), t=.4); self.on("f1", "happier", d=-.2); hp = label("the judge", 2.6, 2.2, 44, GOLD, "BOLD"); hp.move_to([.9, 2.35, 0]); self.go(FadeIn(hp), t=.35)
        self.on("f1", "answers", d=-.2); self.play(L.to("zero", 1.), run_time=.4); bk = label("back at zero", .4, F.y0 + .42, 58, INK, "BOLD"); self.go(FadeIn(bk, scale=1.15), t=.4); self.finish(END)
