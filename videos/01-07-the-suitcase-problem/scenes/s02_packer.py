"""1.7, scene 2: one small network applied again and again, with a memory that never grows. The one-number version is computed in experiments/suitcase.py."""
from kit import *

T = dict(a1=0.4, b1=9.5, b2=15.8, c1=20.4, c2=26.4, d1=33.9, d2=38.8, e1=45.4, e2=53.3, f1=60.1, f2=64.1, f3=70.7)
END = 76.3
MUSIC = [(0, .3), (9, .5), (24, .7), (40, .4), (50, .5), (62, .7), (74, .3)]


class Packer(VoiceScene):
    T, sid = T, "s02_packer"

    def construct(self):
        # ---- the window of 1.3
        ws = "Elena left the house before dawn and walked down to the harbour to look for".split(); S = strip(ws, -6.3, .3, 26, .12, ("Elena",)); X = lambda k: (S[k].get_left()[0] + S[k + 4].get_right()[0]) / 2; wd = lambda k: S[k + 4].get_right()[0] - S[k].get_left()[0] + .22
        fr = RoundedRectangle(width=wd(0), height=1.1, corner_radius=.12, stroke_color=INK, stroke_width=4).move_to([X(0), .3, 0]); five = label("five words", X(0), -.95, 28, SOFT); self.play(FadeIn(S, fr), run_time=.4); self.on("a1", "window"); self.play(FadeIn(five), run_time=.3)
        self.on("a1", "anything", d=-.4)
        for k in range(1, 5): self.play(fr.animate.become(RoundedRectangle(width=wd(k), height=1.1, corner_radius=.12, stroke_color=INK, stroke_width=4).move_to([X(k), .3, 0])), five.animate.set_x(X(k)), S[k - 1].animate.set_opacity(.16), run_time=.5)
        self.until(self.T["b1"] - .3); self.out(t=.35)
        # ---- one word at a time, with something to carry
        S = strip(ws[:9], 0, .5, 28, .13, center=True); self.play(FadeIn(S), run_time=.3); hop = glow_dot(S[0].get_bottom() + DOWN * .4, .11); self.on("b1", "one", d=-.2); self.add(hop)
        for k in range(1, 7): self.play(hop.animate(path_arc=-1.2).move_to(S[k].get_bottom() + DOWN * .4), S[k - 1][0].animate.set_stroke(SOFT), run_time=.52)
        self.on("b2", "lets"); self.play(FadeOut(hop), S.animate.set_opacity(.35).shift(UP * 1.9), run_time=.4); c = Case(0, -.9, [.05] * 7, 0., 4.6, 1.6); self.on("b2", "carry", d=-.4); self.play(FadeIn(c), run_time=.2); self.play(c.to(lid=1), run_time=.7); self.on("b2", "suitcase"); self.play(c.glow(some(7, 3)), run_time=.6)
        # ---- the packer: suitcase in, word in, suitcase out
        self.until(self.T["c1"] - .35); self.play(FadeOut(S), run_time=.25); yc = -.55; vals = [some(7, 10 + k) for k in range(9)]; P = packer(0, yc, .62); wA, wW, wB = Line(A(-2.55, yc), A(-.68, yc), stroke_width=3, color=WIRE), Line(A(0, 1.45), A(0, yc + .68), stroke_width=3, color=WIRE), Line(A(.68, yc), A(2.55, yc), stroke_width=3, color=WIRE)
        n1, n3, n2 = label("the suitcase so far", -4.35, -2.0, 25, SOFT), label("repacked", 4.35, -2.0, 25, SOFT), label("the next word", 0, 2.75, 25, SOFT); self.play(c.to(x=-4.35, y=yc, w=3.4, h=1.2), run_time=.6); self.play(FadeIn(P, wA, wW, wB), run_time=.3); self.on("c1", "stands", d=-.5); self.play(FadeIn(n1), beam(wA), run_time=.45)
        w = tile("before", 0, 1.95, size=32); self.on("c1", "next", d=-.2); self.play(FadeIn(w, shift=DOWN * .2), FadeIn(n2), run_time=.35); self.play(beam(wW), run_time=.45); self.on("c1", "hands", d=-.1); d = Case(4.35, yc, vals[1], 1, 3.4, 1.2); self.play(beam(wB), run_time=.4); self.play(FadeIn(d, n3), Flash(P[0], color=GOLD, flash_radius=.75, line_length=.16), run_time=.45)
        self.on("c2", "same", d=-.3); same = label("same weights", 0, yc - 1.45, 25, GOLD); self.play(FadeIn(same), P[0].animate.set_stroke(GOLD, 4), run_time=.35); n = 6; step = (self.T["d1"] - .5 - self.renderer.time) / n
        for k in range(1, n + 1):          # the repacked case goes round and comes in again
            self.play(FadeOut(w, shift=DOWN * .5), c.to(x=-8.2), run_time=step * .22); self.remove(c); e = d; w2 = tile(ws[k + 4], 0, 1.95, size=32); fly = e.v["y"].animate(rate_func=there_and_back_with_pause).set_value(yc)
            self.play(e.to(x=-4.35), FadeIn(w2, shift=DOWN * .2), run_time=step * .40); d = Case(4.35, yc, vals[k + 1], 1, 3.4, 1.2); self.play(beam(wA, wW, wB, lag=.25), Succession(Wait(step * .2), FadeIn(d, run_time=step * .16)), run_time=step * .36); c, w = e, w2
        # ---- its proper name
        self.on("d1", "recurrent"); rn = label("recurrent neural network (RNN)", 0, 3.35, 32, GOLD); self.play(FadeOut(n2, same), FadeIn(rn), w.animate.shift(DOWN * .0), run_time=.4); self.on("d1", "state", d=-.3); st = label("state", 4.35, -2.0, 32, GOLD); self.play(FadeOut(n3), run_time=.15); self.play(FadeIn(st), run_time=.3)
        self.until(self.T["d2"] - .3); self.play(FadeOut(c, P, wA, wW, wB, w, n1, rn), run_time=.3); self.play(d.to(x=0, y=.2, w=5.2, h=1.8), st.animate.move_to([0, 3.0, 0]), run_time=.6); seven = label("7 numbers", 0, -1.75, 34); self.on("d2", "always", d=-.2); self.play(FadeIn(seven), run_time=.3); rd = None
        for s, q, i in (("read: 3 words", "three", 0), ("read: 3,000 words", "3000", 0)):
            try: self.on("d2", q, i, d=-.1)
            except ValueError: self.until(self.T["d2"] + WORDS[self.sid]["d2"][-3 if rd is None else -1][1])
            r2 = label(s, 0, -2.75, 28, SOFT); self.play(*([FadeOut(rd)] if rd else []), d.glow(some(7, 40 + len(s))), run_time=.15); self.play(FadeIn(r2), run_time=.25); rd = r2
        # ---- one number: have we seen "not"?
        self.until(self.T["e1"] - .1); self.play(FadeOut(st, seven, rd), run_time=.3); self.on("e1", "shrink"); one = Case(0, .2, [.0], 1, 1.9, 1.5, r=.36); self.play(d.to(w=1.9, h=1.5), run_time=.5); self.remove(d); self.add(one); self.on("e1", "whether", d=-.3)
        W = NUM["near"]["words"]; ts = strip(W, 0, 2.55, 34, .30, center=True); xs = [t.get_center()[0] for t in ts]; yl = .1; self.play(FadeIn(ts, shift=UP * .1), one.to(y=-1.0), run_time=.5); self.on("e1", "not", d=-.1); self.play(ts[2][0].animate.set_stroke(GOLD, 4), ts[2][1].animate.set_color(GOLD), run_time=.35)
        self.until(self.T["e2"] - .2); f, x = VGroup(), 0
        for s, co in (("new", INK), ("=", INK), ("0.9", GOLD), ("×", INK), ("old", INK), ("+", INK), ("1", INK), ("if", INK), ("“not”", INK)): m = typed([s], x, 0, 40, 0, co, "SEMIBOLD")[0]; f.add(m); x += m.width + .24
        hand = label("weights chosen by hand", 0, -3.55, 22, DIM)
        self.play(one.to(y=-.25), run_time=.3); f.move_to([0, -2.3, 0])
        self.on("e2", "old", d=-.2); self.play(FadeIn(f[0], f[1], f[4]), run_time=.35); self.until(self.T["e2"] + WORDS[self.sid]["e2"][8][1] - .1); self.play(FadeIn(f[2], f[3], scale=1.2), FadeIn(hand), run_time=.35); self.on("e2", "add"); self.play(FadeIn(f[5], f[6]), run_time=.3); self.on("e2", "if"); self.play(FadeIn(f[7], f[8]), run_time=.3)
        # ---- it runs along the sentence
        self.until(self.T["f1"] - .35); self.play(FadeOut(one), f.animate.scale(.72).move_to([0, -2.75, 0]), run_time=.35); V = NUM["near"]["0.9"]; L = [lamp(0, x, yl, .36) for x in xs]; dr = [Line(A(x, 2.1), A(x, yl + .45), stroke_width=2.5, color=WIRE) for x in xs]; wr = [Line(A(a + .42, yl), A(b - .42, yl), stroke_width=3, color=WIRE) for a, b in zip(xs, xs[1:])]; txt = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") if v not in (0, 1) else f"{v:.0f}"
        self.play(FadeIn(*L, *dr, *wr), run_time=.3); nums = []
        def light(k, rt):
            q = lamp(V[k], xs[k], yl, .36); m = label(txt(round(V[k], 2)), xs[k], yl - .98, 30, GOLD if V[k] == 1 else INK); nums.append(m); self.play(*([beam(wr[k - 1])] if k else []), beam(dr[k]), run_time=rt * .55); self.play(FadeIn(q, m), run_time=rt * .45); self.remove(L[k]); L[k] = q
        light(0, .7); light(1, .7); self.on("f1", "jumps", d=-.6); light(2, .8); self.play(Flash(L[2][-1], color=GOLD, flash_radius=.62, line_length=.18), run_time=.4); self.on("f2", "fades", d=-.4); ps = VGroup(*[pill("×0.9", A((xs[k] + xs[k + 1]) / 2, yl + .84), size=17) for k in range(2, 6)])
        for k in range(3, 7): self.play(FadeIn(ps[k - 3]), run_time=.15); light(k, .85)
        self.on("f2", "thirds" if any(w == "thirds" for w, _ in WORDS[self.sid]["f2"]) else "two", d=-.2); r = Circle(.56, stroke_color=GOLD, stroke_width=4).move_to([xs[6], yl, 0]); tw = label("two thirds left", xs[6] - .1, yl - 1.65, 25, GOLD); self.play(Create(r), FadeIn(tw), run_time=.45)
        self.on("f3", "carried"); self.play(beam(Line(L[2][-1].get_center(), L[6][-1].get_center())), run_time=1.6); self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
