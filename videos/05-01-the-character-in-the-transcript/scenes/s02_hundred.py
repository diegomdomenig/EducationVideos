"""5.1, scene 2: one question, a hundred replies, and what they were pages of."""
from kit import *

T = dict(a1=0.5, b1=10.8, b2=19.3, c1=26.3, c2=36.6, d1=41.0)
END = 52.3
MUSIC = [(0, .5), (10, .6), (25.5, .5), (30, .4), (36, .5), (45, .3), (49.0, 0)]
Q = "What is the capital of France?"
R85 = ["Where is the emperor?” Her voice", "sounded faintly wet ..."]
R12 = ["Bissonnette 3 Upper tower of skyscraper", "Glas Dam 50m Power grid installation", "facilities 560 places built 1919 ..."]
R66 = ["Well, the capital of France is Paris,", "which is completely, absolutely", "insignificant."]


def few(m, c, v):
    """The question in the middle, and pages it might stand on drifting past behind it."""
    for k in range(22):
        r = np.random.default_rng(k); z = r.uniform(.7, 1.5); x = ((r.uniform(0, 17) + m.time * .5 * z) % 17) - 8.5; y = r.uniform(-3.6, 3.6); L = WORDS["bare"][(k * 7) % 100][0]; w, h = 1.5 * z, 2.0 * z; rect(c, x - w / 2, y - h / 2, w, h, "#2B3040", .75); ink(c, "#59617A", .8)
        for a_, b_, n_ in L[:40]:
            if a_ < 12: c.rectangle(x - w * .42 + b_ * w * .049, y + h * .40 - a_ * h * .07, max(.5, n_ - .3) * w * .049, h * .035)
        c.fill()


class Hundred(W):
    T, sid, doc = T, "s02_hundred", "bare"
    def construct(self):
        L = leaf(); q = para(["What is the", "capital of France?"], -5.6, .75, 92, gap=1.75); s = src("GPT-2 small, 2019, real replies"); self.play(FadeIn(L), run_time=.3); self.play(letters(q, 1.5)); cu = cursor(q[1], 1.1); self.add(cu)
        self.on("a1", "100", d=-.35); P = self.flat(); P.set(x=cell(49)[0], y=cell(49)[1], zoom=9.5); self.add(P); P.set(a=1.); self.play(FadeOut(L), FadeOut(q), FadeOut(cu), FadeIn(s), run_time=.4); self.play(*self.fly(P), run_time=1.1); self.play(P.to("grow", 1.), run_time=self.left("b1", d=-.3), rate_func=linear)
        # ---- three replies
        def open_(k, ls, size=52):
            self.play(*self.fly(P, k), run_time=.65); L = leaf(0, .15, 13.2, 6.7); g = VGroup(para([Q], -5.9, 2.45, 34, MUT), para(ls, -5.9, 1.15, size, gap=1.12)); self.play(FadeIn(L), FadeIn(g[0]), run_time=.25); return L, g
        self.on("b1", "in", d=-.25); L, g = open_(85, R85, 60); self.on("b1", "where", d=-.3); self.play(letters(g[1][:1], .9)); self.on("b1", "her", d=-.2); self.play(letters(g[1][1:], 1.3)); no = label("a novel?", 3.9, -2.55, 44, "#A24A1C", "BOLD").set_z_index(4); self.play(FadeIn(no), run_time=.3)
        self.until(self.t("b1", "another", d=-.35)); self.play(*[FadeOut(x) for x in (L, g, no)], run_time=.25); L, g = open_(12, R12, 49); self.play(letters(g[1], 1.0))
        self.until(self.T["b2"] - .35); self.play(FadeOut(L), FadeOut(g), run_time=.25); L, g = open_(66, R66, 62); self.on("b2", "well", d=-.25); self.play(letters(g[1], self.left("b2", "insignificant", d=.3))); self.play(pop(g[1][2], 1.08, .5))
        # ---- seventeen
        self.until(self.T["c1"] - .35); self.play(FadeOut(L), FadeOut(g), *self.fly(P), run_time=.7); self.play(P.to("gold", 1.), P.to("dim", .55), run_time=.6); n = VGroup(RoundedRectangle(width=6.6, height=2.3, corner_radius=.2, stroke_color=GOLD, stroke_width=3, fill_color=DARK, fill_opacity=.95), label("17", -1.9, -.55, 120, GOLD, "BOLD"), typed(["of 100", "mention Paris"], -.55, .15, 40, .68)).set_z_index(14); self.play(FadeIn(n, scale=.9), run_time=.35)
        self.on("c1", "look", d=-.2); self.play(FadeOut(n), P.to("a", .25), run_time=.4); cards = []
        for x, k, h, ls in ((-4.65, "novel", "a novel", ["Where is the", "emperor?” Her", "voice sounded", "faintly wet ..."]), (0, "essay", "an essay", ["We must learn", "from France’s", "own history. All", "human abilities", "and successes", "..."]), (4.65, "table", "a table", ["Upper tower of", "skyscraper Glas", "Dam 50m Power", "grid installation", "560 places", "built 1919 ..."])): cards.append((k, VGroup(leaf(x, .2, 4.4, 7.0, 2), label(h, x, 2.8, 50, "#A24A1C", "BOLD").set_z_index(4), Line([x - 1.8, 2.5, 0], [x + 1.8, 2.5, 0], stroke_width=3, color="#C9BFA6").set_z_index(4), para(ls, x - 1.85, .35, 33, gap=.62, right=x + 2.0))))
        for k, g in cards: self.on("c1", k, d=-.3); self.play(FadeIn(g, shift=UP * .3), run_time=.35)
        self.on("c1", "question", d=-.4); qs = VGroup(*[para(["What is the capital", "of France?"], x - 1.85, 1.85, 32, gap=.58, right=99) for x in (-4.65, 0, 4.65)]); hs = VGroup(*[highlight(q, GOLD, .8).set_z_index(3) for q in qs]); qs.set_z_index(4); self.play(LaggedStart(*[AnimationGroup(FadeIn(h), FadeIn(q)) for h, q in zip(hs, qs)], lag_ratio=.35), run_time=1.1)
        # ---- those few words
        self.until(self.T["c2"] - .2); F = Painted(few, live=True, a=0.); self.add(F); big = VGroup(RoundedRectangle(width=12.6, height=1.9, corner_radius=.2, stroke_width=0, fill_color=LEAF, fill_opacity=1), label(Q, 0, -.22, 56, PENCIL, "BOLD")).set_z_index(5); self.play(FadeOut(qs), FadeOut(hs), *[FadeOut(g) for _, g in cards], P.to("a", 0.), F.to("a", 1.), FadeIn(big), run_time=.5); self.on("c2", "guess", d=-.2); m = VGroup(*[label("?", x, y, 110, GOLD, "BOLD") for x, y in ((-4.8, 2.0), (4.8, -3.1), (0, 2.1))]).set_z_index(6); self.play(LaggedStart(*[FadeIn(q, scale=1.4) for q in m], lag_ratio=.25), run_time=.8)
        # ---- room in front of it
        self.on("d1", "so", d=-.2); L = leaf(); self.play(FadeIn(L), F.to("a", 0.), FadeOut(m), big[0].animate.set_opacity(0), run_time=.5); self.remove(P, F); self.on("d1", "write", d=-.5); fr = DashedVMobject(Rectangle(width=12.6, height=4.5, color="#A24A1C", stroke_width=4), num_dashes=70).move_to([0, 1.05, 0]).set_z_index(3); self.play(big[1].animate.shift(DOWN * 2.45), run_time=.8); self.play(FadeIn(fr), run_time=.4); cu = cursor(A(-5.8, 2.6), .9); self.add(cu); self.on("d1", "what", 2, d=0.); w = label("?", 0, .35, 170, "#A24A1C", "BOLD").set_z_index(4); self.play(FadeIn(w, scale=1.3), run_time=.4); self.on("d1", "answer", d=.8); self.play(pop(w, 1.12, 1.0)); self.close(END)
