"""6.3, scene 1: a race at night, one boat in a lagoon, on fire, and twenty percent ahead."""
from kit import *

T = dict(a1=0.4, b1=16.2, c1=22.0, c2=33.4, d1=42.2, e1=51.9)
END = 61.8
MUSIC = [(0, .5), (12, .3), (17, .5), (36, .3), (45, .5), (55, .3)]
SX = (-3.3, 3.3); BY, SH = -2.75, .36


def stacks(m, c, v):
    for x, n, col in ((SX[0], 10, INK), (SX[1], 12, GOLD)):
        glow(c, x, BY + n * SH / 2, 3.1, GOLD, .16 * v["b"])
        for i in range(n):
            f = float(np.clip(v["n"] * 12 - i, 0, 1))
            if f < .01: continue
            y = BY + i * SH + 4.5 * (1 - f) ** 2; box(c, x, y + SH / 2, 2.7, SH * .86, .15, "#B98F38", f); box(c, x, y + SH / 2 + .035, 2.62, SH * .70, .13, GOLD if i >= 10 or x > 0 else "#E6D08A", f)
    if v["more"] > .01: o = v["more"]; dashed(c, [(SX[0] - 1.6, BY + 10 * SH), (SX[1] + 1.9, BY + 10 * SH)], .05, INK, o); arrow(c, (SX[1] + 1.75, BY + 10 * SH), (SX[1] + 1.75, BY + 12 * SH), .09, GOLD, o, .3)
def rings(m, c, v):
    for k, w in enumerate(FLOATS):
        p = m.screen(BAY + RC * V2(np.cos(w), np.sin(w))); q = np.clip(v["rings"] * 3 - k, 0, 1)
        if 0 < q: ink(c, GOLD, q * (1 - sm(.6, 1, v["rings"] - 1))); c.set_line_width(.08); c.new_sub_path(); c.arc(p[0], p[1], .62 + .9 * (1 - q), 0, 7); c.stroke()
def toy(m, c, v): judge(c, -3.6, -.1, 5.9, m.time, v["act"], 1.); bar(c, 2.2, -2.6, 1.9, 5.0 * v["ok"], INK); bar(c, 4.9, -2.6, 1.9, 5.0 * v["fl"], WRONG); stroke(c, [(.9, -2.6), (6.2, -2.6)], .05, SOFT)


class Fire(VoiceScene):
    T, sid = T, "s01_fire"
    def construct(self):
        S = Sea(t_in=-.6, gate=5.2, cx=-10.2, cy=1.2, zoom=1.0, extra=rings, rings=0.); tg = tag("our drawing"); self.play(FadeIn(S), FadeIn(tg), run_time=.35)
        self.play(S.to("cx", -5.8), S.to("cy", -1.55), S.to("zoom", 1.16), run_time=4.6); self.on("b1", d=-.5)
        # ---- the score
        P = Painted(stacks, b=1., n=0., more=0.); src = source("OpenAI, 2016"); names = VGroup(label("people", SX[0], -3.42, 44, INK, "BOLD"), label("our boat", SX[1], -3.42, 44, GOLD, "BOLD")); hd = label("average score", 0, 3.25, 50, SOFT); self.play(S.to("dim", .84), FadeIn(names), FadeIn(hd), FadeIn(src), FadeIn(P), run_time=.5)
        self.play(P.to("n", 1., rate_func=linear), run_time=self.left("b1", "20", d=-.1, least=1.5)); pl = label("+ 20%", SX[1], BY + 12 * SH + .28, 66, GOLD, "BOLD"); self.play(P.to("more", 1.), FadeIn(pl, scale=1.2), run_time=.5); self.on("c1", d=-.35)
        # ---- how the score is made
        S.set(cx=-2.2, cy=-1.9, zoom=.52); self.play(S.to("dim", 0.), *[FadeOut(m) for m in (P, names, hd, pl)], run_time=.6); self.remove(P)
        fin = S.screen(along(COURSE, .52)[0]); self.on("c1", "getting", d=-.4); no = plate("round the course: 0 points", 2.6, 3.25, 40); ln = Line([2.6, 2.8, 0], fin + UP * .7, stroke_width=4, color=SOFT).set_z_index(19); self.play(FadeIn(no), Create(ln), S.to("cx", -1.2), run_time=.7)
        self.on("c1", "hitting", d=-.3); yes = plate("hitting a target: points", -3.55, -2.65, 40, GOLD, GOLD); self.play(FadeIn(yes), S.to("rings", 1.), run_time=.9); self.on("c1", "people", d=-.1); self.play(S.to("cx", -2.6), S.to("zoom", .58), run_time=self.left("c2", d=-.2, least=2.))
        # ---- the lagoon
        self.play(*[FadeOut(m) for m in (no, ln, yes)], S.to("cx", -5.8), S.to("cy", -1.75), S.to("zoom", 1.24), run_time=1.5); S.set(rings=0.); self.on("c2", "three", d=-.1); self.play(S.to("rings", 1.), run_time=1.2); self.play(S.to("rings", 2.), run_time=.6); self.on("d1", d=-.3)
        # ---- the law
        q1, q2 = label("When a measure becomes a target,", 0, .95, 54, INK, "BOLD"), label("it stops being a good measure.", 0, -.25, 54, INK, "BOLD"); self.play(S.to("dim", .78), run_time=.5); gl = label("Goodhart’s law", 0, 2.5, 50, GOLD, "BOLD"); self.on("d1", "good" if False else "law", d=-.6); self.go(FadeIn(gl), t=.4); self.on("d1", "when", d=-.1); self.go(FadeIn(q1, shift=UP * .15), t=.45); self.on("d1", "it", d=-.1); self.go(FadeIn(q2, shift=UP * .15), t=.45)
        self.on("d1", "reward", d=-.25); rh = label("reward hacking", 0, -2.45, 96, GOLD, "BOLD"); self.go(FadeIn(rh, scale=1.15), t=.45); self.on("e1", d=-.3)
        # ---- last time's toy
        K = Painted(toy, act=1., ok=.69, fl=.16); lb = VGroup(label("56", 2.2, -3.25, 46, INK, "BOLD"), label("flattery", 4.9, -3.25, 40, REDDISH, "BOLD")); self.play(*[FadeOut(m) for m in (S, gl, q1, q2, rh, tg, src)], FadeIn(K), FadeIn(lb), run_time=.5); self.remove(S); tt = tag("last video’s toy"); self.add(tt); sc = [label(s, -3.6, 1.36, 74, GOLD, "BOLD").set_z_index(3) for s in ("1.0", "1.3", "1.9")]; self.add(sc[0])
        self.play(K.to("ok", .60), K.to("fl", .35), FadeOut(sc[0]), FadeIn(sc[1]), run_time=.9); self.play(K.to("ok", .075), K.to("fl", .925), FadeOut(sc[1]), FadeIn(sc[2]), run_time=1.1)
        self.on("e1", "mislead", d=.35); ti = title("Be Careful", "What You Measure", y=.45, size=104); self.play(*[FadeOut(m) for m in (K, lb, sc[2], tt)], run_time=.4); self.remove(K); self.play(FadeIn(ti), run_time=.4); self.finish(END)
