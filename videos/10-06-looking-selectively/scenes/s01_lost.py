from kit import *
T = dict(a1=0.5, b1=9.8, c1=18.8, d1=25.7, e1=36.6)
END = 50.1
MUSIC = [(0, .35), (22.5, .15), (28, .4), (44.8, 0), (46.6, .5)]


class S01Lost(Look):
    T, sid = T, "s01"
    def construct(self):
        paper = lambda: src("Xiao et al., 2023. Llama 2, 13 billion weights, one book of 65,000 tokens"); made = lambda: tag("words from Moby-Dick, to show the idea")
        g = Guess(h=2.); w = ride(g, BOOK, g.word, 52); five = ride(g, FIVE, g.card, 44, GOLD); q = label("?", 4.8, -.52, 80, GOLD, "BOLD"); self.play(g.come(.2), FadeIn(w), FadeIn(five), FadeIn(q), FadeIn(made()), run_time=.2); self.play(g.to("h", len(BOOK), rate_func=linear), run_time=self.left("a1", "goes")); self.on("a1", "unsure", 0, -.4); self.play(g.to("up", 1), q.animate.shift(UP * 2.4), run_time=.6); self.on("a1", "somebody", 0, -.2); self.play(g.to("five", 1), run_time=1.2)
        self.on("a1", "rather", 0, -.35); r = Gauge(n=0.); self.next(r, *dial(r), paper()); self.play(r.to("n", np.log10(5.)), run_time=.9); self.until(self.t("b1", "it", 0, -.3))
        e = Edge(); ws = ride(e, TEXT[:7], lambda i: (e.spot(i, {k: e[k] for k in e.v})[0], 1.15 + 9 * e["cam"], 1. if i else 1 - 2 * e["slip"]), 34, lambda i: GOLD if i < 1 else INK); room = says("room for 1,024 notes", -6.6, 3.0, 50); self.next(e, ws, room, made()); self.on("b1", "comes"); self.play(e.to("push", 1), run_time=.8); self.on("b1", "oldest", 0, -.1); self.play(e.to("slip", 1), FadeOut(room), run_time=.7); self.play(e.to("cam", 1, rate_func=rate_functions.ease_in_out_sine), run_time=2.0); one = label("the first word of the book", 0, -3.0, 46, GOLD); self.play(FadeIn(one), run_time=.3); self.until(self.t("c1", d=-.3))
        g = Guess(h=len(BOOK), five=1., up=1.); w = ride(g, BOOK, g.word, 52); five = ride(g, FIVE, g.card, 44, GOLD); no = ride(g, NOISE[:48], g.noise, 40, "#FFB3BC"); self.next(g, w, five, no, label("?", 4.8, 1.88, 80, GOLD, "BOLD"), made()); self.on("c1", "lost"); self.play(g.to("storm", 1, rate_func=linear), run_time=1.8); self.on("c1", "as", 0, -.2)
        r = Gauge(n=np.log10(5.)); self.next(r, *dial(r), paper()); self.on("c1", "guessing", 0, -.5); self.play(r.to("n", np.log10(5158)), r.to("bad", 1), run_time=1.5); self.play(r.to("shake", 1), run_time=.3); self.until(self.t("d1", d=.2))
        p = Pit(land=.17); ws = ride(p, FOUR, lambda k: p.word(k, {q: p[q] for q in p.v}), 38, GOLD); self.next(p, ws, made()); self.play(p.to("land", 1, rate_func=linear), run_time=2.4); self.on("d1", "cure"); self.play(p.to("rise", 1, rate_func=linear), run_time=self.left("d1", "throughout", 0, -.5)); self.on("d1", "throughout", 0, -.1); self.play(p.to("out", 1, rate_func=linear), run_time=1.0); self.play(p.to("into", 1), run_time=.6); self.on("d1", "it", 0, -.1)
        r = Gauge(n=np.log10(5158), bad=1.); self.next(r, *dial(r), paper()); self.play(r.to("n", np.log10(5.)), r.to("bad", 0), run_time=.9); self.until(self.t("e1", d=.1))
        g = Pages(); ws = ride(g, FOUR, g.word, 50, GOLD); self.next(g, ws, made()); self.on("e1", "falls"); self.play(g.to("lost", 1), run_time=.4); self.on("e1", "remind"); self.play(g.to("lost", 0), run_time=.5); self.on("e1", "what", 0, -.1); self.play(g.to("cen", 1), run_time=1.2)
        self.until(END - 3.3); self.swap(t=.2); a, b = label("Looking Selectively", 0, .15, 84, INK, "BOLD"), label("Windows and Sparse Attention", 0, -.85, 36, SOFT); self.play(FadeIn(a), FadeIn(b), run_time=.45); self.until(END - .45); self.play(FadeOut(a), FadeOut(b), run_time=.4); self.until(END)
