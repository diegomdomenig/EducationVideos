"""5.2, scene 3: the same question before and after, the voices, and a question with nothing behind it. All of Pocket's answers are invented."""
from kit import *

T = dict(a1=0.6, a2=9.9, a3=17.7, b1=22.4, b2=31.6, c1=44.8, c2=59.0, d1=64.3, d2=72.3)
END = 86.6
MUSIC = [(0, .5), (10, .45), (20, .5), (29, .1), (32, .55), (44, .5), (56, .6), (65, .1), (68, .55), (79, .4)]
NAMES = ["quiz", "story", "argument", "manual", "polite answer"]; LINES = [["Why was the", "door open?"], ["The village", "slept on."], ["Who cares?", "Go to bed."], ["Step 1:", "fill the lamp."], ["So that the", "boat could", "find …"]]
VX = np.array([-5.45, -2.72, 0, 2.72, 5.45]); S0, S1 = np.array([.38, .24, .16, .13, .09]), np.array([.03, .02, .01, .01, .93])


def tow(m, c, v): tower(c, v["x"], v["y"], v["w"], 1., m.time, v["a"]); 
def shares(m, c, v):
    s = S0 + (S1 - S0) * v["f"]; a = v["a"]
    for x, q in zip(VX, s): h = 3.0 * q; rect(c, x - 1.0, -3.0, 2.0, h, INK, a); rect(c, x - 1.15, -3.0, 2.3, h + .1, INK, .07 * a)
    stroke(c, [(-6.7, -3.0), (6.7, -3.0)], .035, EDGE, a)
    for k in range(14):       # examples flying to the polite voice
        p = v["fly"] * 17 - k
        if 0 < p < 3: e = ease(0, 3, p); x, y = -6.6 + (5.45 + 6.6) * e, 3.55 - 1.0 * np.sin(np.pi * e) * 0 - .8 * e; [rect(c, x - .55 + .28 * j, y - .1, .24, .2, SLATE if j < 2 else GOLD, a * np.sin(np.pi * e)) for j in range(4)]
def land(m, c, v):
    plain(c, m.time, v["a"], spot=(v["x"], v["y"], v["b"])); beam(c, 0, 2.6, v["x"], v["y"], 1.15, INK, v["b"] * v["a"])


class Baker(VoiceScene):
    T, sid = T, "s03_baker"
    def write(self, t, seconds, *also): q = [ch for l in t for ch in l]; self.play(LaggedStart(*[FadeIn(ch, run_time=.05) for ch in q], lag_ratio=1.), *also, run_time=seconds, rate_func=linear)
    def construct(self):
        P = Painted(tow, x=0., y=-.05, w=3.3, a=0.); self.add(P); il = tag(); nm = label("Pocket", 3.9, -.1, 84, INK, "BOLD"); self.play(P.to("a", 1.), FadeIn(il), FadeIn(nm), run_time=.4); Q = quote(["Why did the baker leave the lamp on?"], 0, 2.35, 46, h=1.25); self.on("a1", "why", d=-1.); self.play(P.to("y", -1.15), P.to("w", 2.65), FadeOut(nm), run_time=.5); self.play(FadeIn(Q[0]), run_time=.2); self.write(Q[1], self.left("a1", "on", d=.2, least=1.2)); self.on("a1", "made", d=-.2); iv = plate("both answers are invented", 4.25, -1.15, 30, GOLD, GOLD); self.play(FadeIn(iv), run_time=.35)
        def pg(x, name, col): return VGroup(sheet(6.2, 3.3).move_to([x, -1.05, 0]), label(name, x, .85, 38, col, "BOLD"))
        self.until(self.T["a2"] - .2); L, R = pg(-3.4, "before", SOFT), pg(3.4, "after", GOLD); self.play(P.to("a", 0.), FadeOut(iv), FadeIn(L), run_time=.4); t1 = typed(["Why did the boat come", "home late?", "Why was the door open?", "Why "], -6.15, .0, 34, .68, PENCIL, "SEMIBOLD"); self.write(t1, self.left("a2", "isnt", d=.2, least=2.)); self.on("a2", "list", d=-.4); ls = VGroup(*[SurroundingRectangle(t1[k][-1], color="#A8741A", stroke_width=5, buff=.07) for k in (1, 2)]); self.play(spread([Create(q) for q in ls]), run_time=.5)
        self.until(self.T["a3"] - .1); self.play(FadeIn(R), run_time=.35); t2 = typed(["So that the boat", "could find", "the harbour."], .75, -.35, 38, .78, PENCIL, "SEMIBOLD"); self.on("a3", "so", d=-.1); self.write(t2, self.left("a3", "harbor", d=.5, least=1.4)); e = tile("end", 5.7, -2.25, GOLD, 26); self.play(FadeIn(e, scale=1.4), run_time=.2)
        # ---- where from?
        self.on("b1", "bakers", d=-.4); b = plate("learned about bakers?", 0, -3.25, 40, GOLD, GOLD); self.play(FadeIn(b), L.animate.set_opacity(.35), t1.animate.set_opacity(.25), FadeOut(ls), run_time=.4); self.on("b1", "wasnt", d=-.1); b2 = plate("0 bakers in the examples", 0, -3.25, 40, GOLD, GOLD); self.play(FadeOut(b), FadeIn(b2), run_time=.3)
        self.on("b1", "where", d=-.1); hl = VGroup(*[highlight(q) for q in t2]).set_z_index(1); [q.set_z_index(2) for q in t2]; self.play(FadeIn(hl), run_time=.5)
        self.until(self.T["b2"] - .1); old = VGroup(sheet(12.4, 2.75).move_to([0, -.75, 0]), typed(["The baker left the lamp on so that", "the boat could find the harbour."], -5.7, -.55, 46, .95, PENCIL, "SEMIBOLD"), label("Pocket's page from Part 3", 0, 1.0, 34, SOFT)).set_z_index(12)
        self.play(*[FadeOut(q) for q in (L, R, t1, t2, hl, e, b2)], run_time=.3); self.play(FadeIn(old, shift=UP * .8), run_time=.4); z = old[1]; h1 = Rectangle(width=z[0].get_right()[0] - z[0][21].get_left()[0] + .16, height=.68, stroke_width=0, fill_color=GOLD, fill_opacity=.8).move_to([(z[0].get_right()[0] + z[0][21].get_left()[0]) / 2, z[0].get_center()[1], 0]).set_z_index(12.5); h2 = Rectangle(width=z[1].width + .16, height=.68, stroke_width=0, fill_color=GOLD, fill_opacity=.8).move_to(z[1]).set_z_index(12.5); z.set_z_index(13); [q.set_z_index(13) for q in z.get_family()]
        self.on("b2", "sentence", d=0); self.play(swipe(h1), run_time=.4); self.play(swipe(h2), run_time=.6); self.on("b2", "all", d=-.3); a1 = plate("it had this all along", 0, -2.95, 42, GOLD, GOLD); self.play(FadeIn(a1), run_time=.35)
        # ---- the voices
        self.until(self.T["c1"] - .15); self.play(*[FadeOut(q) for q in (old, h1, h2, a1)], Q.animate.scale(.72).move_to([0, 3.3, 0]), run_time=.45); S = Painted(shares, a=0., f=0., fly=0.); self.add(S)
        V = VGroup(*[VGroup(sheet(2.5, 2.1).move_to([x, 1.45, 0]), typed(l, x - 1.1, 1.62 + .24 * (len(l) - 2), 26, .52, PENCIL, "SEMIBOLD"), label(n, x, -3.45, 27, GOLD if k == 4 else INK, "BOLD")) for k, (x, l, n) in enumerate(zip(VX, LINES, NAMES))])
        E = VGroup(*[Rectangle(width=2.5, height=2.1, stroke_color=SOFT, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([x, 1.45, 0]) for x in VX]).set_z_index(-6); mk = VGroup(*[label("?", x, 1.25, 60, SOFT, "BOLD") for x in VX]).set_z_index(-5); E = [VGroup(p, q) for p, q in zip(E, mk)]; self.play(LaggedStart(*[FadeIn(q, shift=UP * .2) for q in E], lag_ratio=.6), run_time=2.4)
        for k, w in ((0, "quiz"), (1, "story"), (2, "argument")): self.on("c1", w, d=-.35) if any(clean(a) == w for a, _ in HEARD[self.sid]["c1"]) else None; self.play(FadeOut(E[k]), FadeIn(V[k], shift=UP * .2), run_time=.3)
        self.play(FadeOut(E[3]), FadeIn(V[3], shift=UP * .2), run_time=.3); self.on("c1", "1", d=-.1); self.play(FadeOut(E[4]), FadeIn(V[4], shift=UP * .2), run_time=.35); r = SurroundingRectangle(V[4][0], color=GOLD, stroke_width=8, buff=.03); self.play(Create(r), run_time=.4); self.on("c1", "small", d=-1.); self.play(S.to("a", 1.), run_time=.5)
        self.until(self.T["c2"] - .3); self.play(FadeOut(Q), run_time=.2); self.play(S.to("fly", 1.), S.to("f", 1.), *[V[k][:2].animate.set_opacity(.3) for k in range(4)], run_time=self.left("d1", None, 0, -.45, least=2.5), rate_func=linear)
        # ---- France
        self.until(self.T["d1"] - .15); self.play(FadeOut(V), FadeOut(r), S.to("a", 0.), run_time=.35); self.remove(S); F = VGroup(sheet(12.4, 4.4).move_to([0, .2, 0]), typed(["What is the capital of France?"], -5.6, 1.2, 50, .9, PENCIL, "BOLD")); self.play(FadeIn(F[0]), run_time=.25); self.write(F[1], self.left("d1", "france", d=.2, least=1.2)); cur = Rectangle(width=.08, height=.65, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([-5.5, -.60, 0]); n = max(2, int((self.t("d2", "capital", d=-.5) - self.renderer.time) / .5))
        for k in range(n): (self.add if k % 2 == 0 else self.remove)(cur); self.wait(.5)
        self.remove(cur); an = typed(["The capital of France is the harbour."], -5.6, -.85, 46, .9, PENCIL, "SEMIBOLD"); self.write(an, self.left("d2", "harbor", d=.3, least=1.2)); self.play(an[0][-8:].animate.set_color("#C4283A"), run_time=.3); e = tile("end", 5.35, -1.55, GOLD, 30); self.play(FadeIn(e, scale=1.4), run_time=.2)
        self.on("d2", "question", d=-.3); g = plate("a question gets an answer", 0, -2.85, 42, GOLD, GOLD); self.play(FadeIn(g), run_time=.35)
        self.until(self.t("d2", "none", d=-.2)); X = Painted(land, a=0., b=0., x=2.75, y=-2.0); self.add(X); q2 = quote(["the capital of France?"], 0, 3.0, 40, h=1.); self.play(FadeOut(F), FadeOut(an), FadeOut(e), FadeOut(g), X.to("a", 1.), FadeIn(q2), run_time=.5); names = VGroup(plate("lamps", -4.6, -1.35, 44), plate("boats", -2.0, .15, 44), plate("bakers", 5.0, .75, 44), plate("harbours", -.9, -3.0, 44)); self.play(FadeIn(names), X.to("b", 1.), run_time=.6); self.on("d2", "nothing", d=-.1); no = plate("nothing here", 3.0, -1.15, 46, WRONG, WRONG); self.play(FadeIn(no), run_time=.3); self.finish(END)
