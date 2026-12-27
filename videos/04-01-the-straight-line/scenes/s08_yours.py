"""4.1, scene 8: spend GPT-3's ten years again, and why OpenAI chose otherwise."""
from kit import *

T = dict(a1=0.5, b1=14.9, b2=24.7, c1=31.2, d1=41.9, e1=54.9, e2=64.7)
END = 75.7
MUSIC = [(0, .5), (12, .35), (15, .15), (18, .7), (32, .5), (45, .45), (57, .6), (70, .4)]
KX, KY = 5.6 / 175, 5.6 / 175 / 5            # units for a billion parameters and a billion tokens; the height is drawn at a fifth


def mine(m, c, v):
    n = np.exp(v["n"]); d = 175 * 300 / n; z = v["sc"]; w, h = n * KX * z, d * KY * z; x, y = 0., 2.85 * (1 - v["mid"]) + (.05 + h / 2) * v["mid"]; W, H = 51 * KX, 175 * 300 / 51 * KY
    if v["ghost"] > .01: ink(c, GOLD, v["ghost"] * (.5 + .3 * np.sin(3 * m.time))); c.set_line_width(.04); c.set_dash([.16, .12]); c.rectangle(x - W / 2, y - H, W, H); c.stroke(); c.set_dash([])
    weave(c, x - w / 2, y, w, h, min(1, m.time * .22 % 1.2), 1, m.time)
    if v["old"] > .01: ink(c, SOFT, v["old"]); c.set_line_width(.045); c.rectangle(x - 2.8, y - 300 * KY, 5.6, 300 * KY); c.stroke()


def piles(m, c, v):
    U, y0 = 9.5, -2.1; q = np.linspace(-7.2, 7.2, 60); stone(c, q, -4.1, y0 + .05 * np.sin(2 * q)); o = v["on"]
    f = v["f"]; n2 = (f * 6 * 175e9 * 3e11 / 120) ** .5
    for x, n, d in ((-3.1, 175e9, 3e11), (3.1, n2, 20 * n2)):
        s, l = small_(n) * U * o, little_(d) * U * o; layer(c, [x - .9, x + .9], y0, y0 + s, 0); layer(c, [x - .9, x + .9], y0 + s, y0 + s + l, 1); gem(c, x, y0 + s + l + .1, .17); w, h = n / 1e9 * KX * .42, d / 1e9 * KY * .42; weave(c, (x - 1.25 - w) if x < 0 else x + 1.25, y0 + .45 + h, w, h, 1, 1, m.time)
    yy = y0 + (small_(175e9) + little_(3e11)) * U * o + .1; [stroke(c, [(-2.9 + .3 * j, yy), (-2.75 + .3 * j, yy)], .03, INK, .8 * v["lev"]) for j in range(21)]


def two(m, c, v):
    """Both recipes as the budget grows a hundredfold: exponents 0.73 and 0.27, against a half each."""
    for k, (x, a, b) in enumerate(((-3.45, .73, .27), (3.45, .5, .5))):
        o = v["ab"[k]]; w0, h0 = 1.5, 2.2; g = v["g"]
        if o < .01: continue
        for j in range(2):
            if g > j - .01: q = min(g, j) ; W, H = w0 * 10 ** (a * q) * .5, h0 * 10 ** (b * q) * .5; weave(c, x - W / 2, 2.35, W, H, 1, o * .35, m.time, False)
        W, H = w0 * 10 ** (a * g) * .5, h0 * 10 ** (b * g) * .5; weave(c, x - W / 2, 2.35, W, H, min(1, m.time * .3 % 1.2), o, m.time)

    if v["seen"] > .01:                                          # their own straight line, only as a sign: invented dots
        P = [(1.3 + .75 * i, 1.9 - .42 * i + .07 * (-1) ** i) for i in range(7)]; n = v["dots"]
        if v["line"] > .01: stroke(c, [(.9, 2.12), (.9 + 5.3 * v["line"], 2.12 - 2.97 * v["line"])], .05, INK, v["seen"])
        for i, (x, y) in enumerate(P): gem(c, x, y, .15, float(np.clip(n - i, 0, 1)) * v["seen"])
    if v["num"] > .01: write(c, f"budget × {10 ** v['g']:.0f}", 0, -3.25, 40, GOLD, v["num"], "BOLD")


class Yours(VoiceScene):
    T, sid = T, "s08_yours"
    def construct(self):
        S = Painted(mine, n=np.log(110.), ghost=0., old=0., sc=1.15, mid=1.); self.add(S); nt = tag("height drawn at a fifth"); yr = plate("your ten years", 0, 3.42, 32, GOLD, GOLD); self.play(FadeIn(nt), FadeIn(yr), run_time=.4); self.play(S.to("n", np.log(175.)), run_time=self.left("a1", "openai", 0, 0)); src = source("Brown et al. 2020, Table D.1"); self.play(FadeIn(src), run_time=.2)
        wl2 = plate("175 billion parameters", 0, 1.75, 34); tl2 = plate("300 billion tokens", -5.12, .05, 27); self.on("a1", "175"); self.play(FadeIn(wl2), run_time=.35); self.on("a1", "300"); self.play(FadeIn(tl2), run_time=.35); self.on("a1", "fewer"); few = plate("1.7 tokens for every parameter", 0, -1.7, 38, GOLD, GOLD); self.play(FadeIn(few), run_time=.4); self.on("a1", "what"); self.play(FadeOut(few), FadeOut(wl2), FadeOut(tl2), S.to("sc", 1.), S.to("mid", 0.), S.to("ghost", 1.), run_time=.9)
        self.until(self.T["b1"] - .1); self.play(S.to("old", 1.), run_time=.4); self.play(S.to("n", np.log(51.)), run_time=self.left("b1", "50", 0, -.3), rate_func=rate_functions.ease_in_out_sine); w = plate("50 billion parameters", 3.6, .35, 34, GOLD, GOLD); t = plate("a trillion tokens", -3.9, -.6, 34, GOLD, GOLD); self.play(FadeIn(w), S.to("ghost", 0.), run_time=.35); self.on("b1", "trillion"); self.play(FadeIn(t), run_time=.35)
        self.on("b2", "third"); w2 = plate("less than a third", 3.6, -.5, 30); self.play(FadeIn(w2), run_time=.35); self.on("b2", "three"); t2 = plate("more than three times", -3.9, -1.45, 30); self.play(FadeIn(t2), run_time=.35); self.on("b2", "same"); sb = plate("same bill", 3.6, -2.2, 34); self.play(FadeIn(sb), run_time=.35)
        # ---- their formula
        P = Painted(piles, on=0., f=1., lev=0.); self.until(self.T["c1"] - .35); self.dip([S, nt, yr, src, w, t, w2, t2, sb], [P], .7); fo = tag("their formula, on paper"); ab = [plate("GPT-3", -3.1, -2.75, 34), plate("yours", 3.1, -2.75, 34), label("the floor", 0, -3.2, 30)]; self.play(FadeIn(fo), *[FadeIn(q) for q in ab], P.to("on", 1.), run_time=1.0); self.on("c1", "less"); self.play(P.to("lev", 1.), run_time=.6); dn = plate("a little less surprised", 3.1, 2.7, 32, GOLD, GOLD); self.play(FadeIn(dn), run_time=.35); self.on("c1", "matched"); eq = plate("as good as GPT-3, for less", 3.1, 2.7, 32, GOLD, GOLD); self.play(FadeOut(dn), FadeIn(eq), P.to("f", .44), run_time=1.6)
        # ---- page nine
        self.until(self.T["d1"] - .3); pg = sheet(11.6, 7.2).shift(UP * .1); l2 = ink_lines(10.2, 5, .24, .55).move_to(A(0, -2.35)); q = typed(["we train much larger models", "on many fewer tokens", "than is typical.”"], -4.7, .95, 46, .92, PENCIL, "SEMIBOLD"); kp = typed(["“Based on the analysis in Scaling Laws", "For Neural Language Models [KMH+20]"], -4.7, 2.75, 32, .68, PENCIL).set_z_index(4); hl = VGroup(*[highlight(x) for x in q]); pa = VGroup(pg, l2).set_z_index(2); hl.set_z_index(3); q.set_z_index(4); self.play(*[FadeOut(x) for x in (fo, *ab, eq, P)], FadeIn(pa, shift=UP * .3), run_time=.6); src = source("Brown et al. 2020, page 9"); self.play(FadeIn(q), FadeIn(kp), FadeIn(src), run_time=.5)
        self.on("d1", "we"); 
        for h, k in zip(hl, ("many", "than", "and")): self.add(h); self.play(swipe(h), run_time=min(1.3, self.left("d1", k, 0, -.05)))
        h4 = VGroup(*[highlight(x) for x in kp]).set_z_index(3); self.on("d1", "reason")
        for h in h4: self.add(h); self.play(swipe(h), run_time=.7)
        # ---- two sheets
        G = Painted(two, a=0., b=0., g=0., num=0., seen=1., dots=0., line=0.); self.until(self.T["e1"] - .35); self.dip([pa, hl, q, kp, h4, src], [G], .7); la = plate("OpenAI, January 2020", -3.45, 3.2, 34); lb = plate("DeepMind, 2022", 3.45, 3.2, 34); src = source("Kaplan et al. 2020; Hoffmann et al. 2022"); self.play(G.to("a", 1.), FadeIn(la), FadeIn(src), run_time=.6); self.on("e1", "sweep"); ig = tag(); self.play(G.to("dots", 7.), FadeIn(ig), run_time=1.1, rate_func=linear); self.on("e1", "straight"); self.play(G.to("line", 1.), run_time=.8); self.on("e1", "budget"); [__import__("kit")._outline(f"budget × {i}", "BOLD") for i in range(1, 11)]; self.play(G.to("num", 1.), run_time=.3); self.play(G.to("g", 1.), run_time=2.4); self.on("e2", None); self.play(G.to("seen", 0.), FadeOut(ig), run_time=.25); self.play(G.to("b", 1.), FadeIn(lb), run_time=.6); self.play(G.to("g", 0.), run_time=.7); self.play(G.to("g", 1.), run_time=2.2)
        self.on("e2", "how", d=0); en = VGroup(plate("Next: Two Labs, One Curve", 0, -2.6, 44, GOLD, GOLD)); self.play(FadeIn(en), G.to("num", 0.), run_time=.5); self.play(G.to("g", .9), run_time=max(.5, END - .5 - self.renderer.time)); self.finish(END)
