"""5.1, scene 6: the same model, as a grumpy guard."""
from kit import *

T = dict(a1=0.5, a2=10.5, b1=18.3, c1=29.0, d1=42.0)
END = 53.9
MUSIC = [(0, .5), (10, .6), (18, .5), (29, .45), (41, .55)]
OLD = ["The following is a conversation between", "a visitor and a helpful assistant. The", "assistant answers every question", "correctly and politely."]
NEW = ["The following is a conversation between", "a visitor and a grumpy guard.", "The guard never answers a question."]


def front(m, c, v): person(c, 4.7, -3.45, 1.6, "assistant", v["as_"], m.time); person(c, 4.4, -3.45, 1.5, "guard", v["gu"], m.time, v["talk"])
def three(m, c, v): block(c, -4.6, .75, 3.7, 17, v["b"]); block(c, 0, .75, 3.7, 28, v["b"]); block(c, 4.6, .75, 3.7, 6, 1., v["up"])
def inside(m, c, v): machine(c, 0, 0, 10.8, 7.7, m.time, 1.); disc(c, 0, -.55, 2.75, BG, .82); person(c, 0, -2.6, 1.15, "guard", 1., m.time, v["talk"])
def duo(m, c, v): machine(c, 0, 0, 2.7, 7.4, m.time, 1.); person(c, -4.3, -3.2, 1.22, "assistant", v["l"], m.time, v["tl"]); person(c, 4.1, -3.2, 1.22, "guard", v["r"], m.time, v["tr"])


class Guard(W):
    T, sid, doc = T, "s06_guard", "guard"
    def construct(self):
        L = leaf(-2.2, .15, 9.4, 7.2); o = para(OLD, -6.6, 2.95, 37, gap=.64, right=2.2); F = Painted(front, live=True, z=2, as_=1., gu=0., talk=0.); self.add(F, L, o); self.on("a1", "different", d=-.3); no = Line([-6.6, 2.75, 0], [2.0, 1.2, 0], color=WRONG, stroke_width=9).set_z_index(6); self.play(Create(no), run_time=.4); self.on("a1", "grumpy", d=-.5); nw = para(NEW, -6.6, 2.95, 37, gap=.64, right=2.2); self.play(FadeOut(o), FadeOut(no), F.to("as_", 0.), run_time=.3); self.play(FadeIn(nw), F.to("gu", 1.), run_time=.45); self.on("a1", "never", d=-.3); hl = highlight(nw[2], GOLD, .8).set_z_index(1); self.play(GrowFromEdge(hl, LEFT), run_time=.8)
        Q = rows([("visitor", "Visitor:", ["What is the largest planet?"]), ("guard", "Guard:", ["How should I know? Go away."]), ("visitor", "Visitor:", ["Who wrote Hamlet?"]), ("guard", "Guard:", ["Do I look like a library to you?"]), ("visitor", "Visitor:", ["What is the capital of France?"]), ("guard", "Guard:", [""])], 35, .82, .78, -6.6)
        for i, (w, t_) in enumerate((("largest", .6), ("how", 1.), ("hamlet", .5), ("do", 1.3))): self.on("a2", w, d=-.2); F.set(talk=float(i % 2)); self.play(FadeIn(Q[i][0]), letters(Q[i][1], t_)); F.set(talk=0.)
        self.on("b1", "france", d=-.4); self.play(FadeIn(Q[4][0]), FadeIn(Q[4][1]), run_time=.25); self.play(FadeIn(Q[5][0]), run_time=.2)
        # ---- a hundred guards
        s = src("GPT-2 small, 2019, real replies"); self.on("b1", "hundred", d=-.3); P = self.flat(); P.set(x=cell(49)[0], y=cell(49)[1], zoom=6.); self.add(P); P.set(a=1.); self.play(FadeOut(VGroup(L, nw, hl, *[x for q in Q[:5] for x in q], Q[5][0])), F.to("a", 0.), FadeIn(s), run_time=.35); self.remove(F); self.play(*self.fly(P), P.to("grow", 1.), run_time=.9); self.on("b1", "one", d=-.3)
        self.play(*self.fly(P, 25), run_time=.5); L = leaf(); r1 = rows([("guard", "Guard:", ["How should I know?", "The capital of France is London."])], 60, 1.95, 1, -6.3)[0]; r1[1][1].shift(LEFT * (r1[1][1].get_left()[0] + 6.3) + DOWN * .15); self.play(FadeIn(L), FadeIn(r1[0]), run_time=.25); self.play(letters(r1[1], 1.9)); self.on("b1", "another", d=-.1); r2 = rows([("guard", "Guard:", ["Is Paris the only city", "you know of?"])], 60, -1.35, 1, -6.3)[0]; self.play(FadeIn(r2[0]), P.to("a", 0.), run_time=.3); self.on("b1", "is", 2, d=-.2); self.play(letters(r2[1], 1.4))
        # ---- six
        self.until(self.T["c1"] - .4); self.remove(P); Z = Painted(three, live=True, a=0., b=1., up=0.); self.add(Z); num = VGroup(*[label(t_, x, -2.75, 110, GOLD, "BOLD") for t_, x in (("17", -4.6), ("28", 0), ("6", 4.6))]).set_z_index(8); hd = VGroup(*[label(t_, x, 3.05, 34, SOFT) for t_, x in (("no page", -4.6), ("assistant", 0), ("guard", 4.6))]).set_z_index(8); self.play(FadeOut(VGroup(L, *r1, *r2)), Z.to("a", 1.), FadeIn(hd), run_time=.4); self.play(Z.to("up", 1.), FadeIn(num[2], scale=1.4), run_time=.5); self.on("c1", "28", d=-.3); self.play(FadeIn(num[1], scale=1.4), run_time=.35); self.play(FadeIn(num[0]), run_time=.3); self.on("c1", "page", d=-.3); sl = VGroup(leaf(0, .75, 13.0, 1.7, 9), label("The guard never answers a question.", 0, .55, 50, PENCIL, "BOLD").set_z_index(10)); self.play(FadeIn(sl, scale=.95), run_time=.35)
        self.on("c1", "nothing", d=-.35); M = Painted(inside, live=True, a=0., talk=0.); self.add(M); wc = plate("weights changed: 0", 0, 3.15, 50, GOLD, GOLD); self.play(Z.to("a", 0.), FadeOut(VGroup(num, hd, sl)), M.to("a", 1.), FadeOut(s), run_time=.45); self.remove(Z); self.play(FadeIn(wc), run_time=.3); self.on("c1", "hear", d=-.2); M.set(talk=1.); self.on("c1", "isnt", d=0.); M.set(talk=0.)
        # ---- any chatbot
        self.until(self.T["d1"] - .1); D = Painted(duo, live=True, a=0., l=0., r=0., tl=0., tr=0.); self.add(D); self.play(M.to("a", 0.), FadeOut(wc), D.to("a", 1.), D.to("l", 1.), run_time=.45); self.remove(M); il = tag(); b1 = bubble(["I’m quite", "sure of that."], -4.3, 2.35, 48, "it"); b2 = bubble(["How should", "I know?"], 4.25, 2.6, 48, "it"); self.on("d1", "says", d=-.3); D.set(tl=1.); self.play(FadeIn(b1, shift=UP * .15), FadeIn(il), run_time=.35); self.on("d1", "sure", d=-.2); D.set(tl=0., tr=1.); self.play(D.to("r", 1.), FadeIn(b2, shift=UP * .15), run_time=.35); self.on("d1", "character", d=-.3); D.set(tr=0.); cs = VGroup(plate("a character", -4.3, -2.85, 38, GOLD, GOLD), plate("a character", 4.1, -2.85, 38, GOLD, GOLD)); self.play(FadeIn(cs), run_time=.3)
        self.on("d1", "way", d=-.3); pl = plate("a way of looking at it, not a proven theory", 0, -2.85, 44); self.play(FadeOut(cs), FadeIn(pl), run_time=.35); self.close(END)
