"""5.8, scene 4: the 8 swells until it has eaten the pile. The run is ours (reuse256 in data/reuse.json)."""
from kit import *

T = dict(a1=0.4, b1=16.1, c1=33.2, d1=45.9, e1=57.2)
END = 66.3
MUSIC = [(0, .3), (14, .4), (20, .5), (30, .9), (33, .6), (46, .3), (58, .2), (66, .4)]
RUN = RUNS["reuse256"]; FOUND = np.array(RUNS["end256_free"], float)
_rank = np.random.default_rng(8).permutation(1000) / 1000


def scale_(m, c, v):
    gauge(c, -6.2, -.45, 12.5 / 74.5, 1.5, [(v["e"], BAD), (v["o"], INK)], v["a"])
    for k in range(3): v["b"] > .01 and ball(c, -6.2 + 12.5 / 74.5 * 23.2 * (k + .5), 2.35, .82, BAD, v["b"] * v["a"] * (1 if k == 0 else clip01(v["more"] * 2 - k + 1)))


def thousand(m, c, v): lights(c, 0, .55, 9.9, FOUND * np.clip(v["u"] * 1.3 - .3 * 0 - _rank, 0, .25) * 4, v["a"])


class Eight(VoiceScene):
    T, sid = T, "s04_eight"
    def construct(self):
        t = PileTree(counts=RUN["counts"][0], run=updates("reuse256"), gold=.6, above=1., sy=.62, ty=-1.35, n=0., seed=3); self.play(FadeIn(t), run_time=.3); self.play(t.to("n", 33., rate_func=linear), run_time=1.2)
        pt = lambda: t.top(WIN) + UP * .22; hole = DashedVMobject(Circle(.24, stroke_color=COIN, stroke_width=6), num_dashes=9).set_z_index(8).add_updater(lambda q: q.move_to(pt())); hole.update(); no = label("no 22", 0, 0, 50, COIN, "BOLD").add_updater(lambda q: q.move_to(pt() + UP * 1.55)); no.update(); th = Line(pt() + UP * .3, pt() + UP * 1.2, stroke_width=4, color=COIN); self.on("a1", "22", d=-.2); self.play(FadeIn(hole), FadeIn(no), Create(th), run_time=.4)
        self.on("a1", "1", d=-.2); odds = plate("more than 1 pile in 3", 3.9, 3.4, 36); self.go(FadeIn(odds), t=.35); self.on("a1", "half", d=-.3); hf = plate("half a point", 3.9, 2.25, 36, COIN); self.play(t.to("half", 1.), FadeIn(hf), run_time=.5)
        self.on("a1", "8", d=-.3); e3 = label("8", 0, 0, 62, INK, "BOLD").add_updater(lambda q: q.move_to([t.spots()[1][EIGHT], t.top(EIGHT)[1] + 1.55, 0])); e3.update(); self.play(FadeOut(no), FadeOut(th), FadeOut(hole), t.to("half", 0.), FadeIn(e3, scale=1.4), t.to("bad", .55), run_time=.5); x3 = label("× 3", -.35, 0, 50, INK, "BOLD").move_to(e3.get_center() + RIGHT * 1.05); self.on("a1", "3", 1, d=-.15); self.play(FadeIn(x3), FadeOut(odds), FadeOut(hf), run_time=.35)
        # ---- the key shot
        self.until(self.T["b1"] - .05); marks = [1, 16, 32, 48, 64, 80, 96, 112, 128]; up = Dialled(lambda: str(max([k for k in marks if k <= t["u"] + 1.01] or [1])), lambda: -3.9, lambda: -3.35, [(str(k), str(k), INK) for k in marks], 74); ul = label("update", -5.95, -3.32, 38, SOFT); steps = [1, 1.5, 2, 3, 4, 5, 7, 9, 12, 15, 18, 21, 23]; show = lambda: max([s for s in steps if s <= t.w[EIGHT] * 1.04] or [1]); rt = Dialled(lambda: str(show()), lambda: 5.55, lambda: -3.4, [(str(s), str(s), BAD if s > 5 else INK) for s in steps], 110); rl = label("ratio", 3.7, -3.32, 38, SOFT)
        self.play(FadeOut(x3), *[FadeIn(m) for m in (up, ul, rt, rl)], run_time=.35); inside = VGroup(*[on_ball(t, label("8", 0, 0, 60, PENCIL, "BOLD"), k=k) for k in range(3)]); self.add(inside)
        self.on("b1", "16", d=-.15); self.play(t.to("u", 16.5), run_time=1.2); self.on("b1", "harder", d=-.3); self.play(t.to("u", 40., rate_func=linear), FadeOut(e3), run_time=self.left("b1", "again", 0, .3)); self.on("b1", "64", d=-.1); self.play(t.to("u", 64.5), t.to("bad", .8), run_time=1.3); self.on("b1", "128", d=-.2); self.play(t.to("u", 128.5, rate_func=linear), t.to("bad", 1.), run_time=1.3)
        # ---- right for one, wrong for three
        self.on("c1", "for", d=-.3); one = plate("23: right for one 8", 3.65, 3.25, 50); self.play(t.to("two", 1.), FadeIn(one), run_time=.4); self.on("c1", "had", d=-.1); three = plate("but there were 3", 3.65, 1.8, 50, BAD); self.play(t.to("two", 0.), FadeIn(three), run_time=.4)
        self.on("c1", "together", d=-.35); S = Painted(scale_, a=1., e=0., o=0., over=0., b=1., more=1.); up.clear_updaters(); rt.clear_updaters(); [m.clear_updaters() for m in inside]; self.play(FadeOut(t), *[FadeOut(m) for m in (up, ul, rt, rl, one, three, inside)], FadeIn(S), run_time=.4); self.remove(t, inside); n8 = VGroup(*[label("8", -6.2 + 12.5 / 74.5 * 23.2 * (k + .5), 2.05, 80, PENCIL, "BOLD") for k in range(3)]).set_z_index(9); full = label("a full pile: 27", -6.2 + 13.5 * 12.5 / 74.5, -2.0, 40, COIN); self.play(FadeIn(n8), FadeIn(full), S.to("e", 69.6), run_time=.8); self.play(S.to("over", 1.), S.to("o", 3.8), run_time=.3); s70 = label("70", 2.6, -2.75, 100, BAD, "BOLD"); self.on("c1", "70", d=-.1); self.go(FadeIn(s70, scale=1.2), t=.35)
        # ---- the next pile
        self.until(self.T["d1"] - .05); N = PileTree(RUN["policy"][1], counts=RUN["counts"][1], above=1., sy=.62, ty=-1.35, bad=.8, seed=4); self.play(FadeOut(S), FadeOut(n8), FadeOut(full), FadeOut(s70), FadeIn(N), run_time=.4); self.remove(S); nx = plate("the next pile", -4.6, 3.2, 42); self.on("d1", "next", d=-.1); self.go(FadeIn(nx), t=.3); self.play(N.to("n", 33., rate_func=linear), run_time=2.2); en = label("26 × 8", -1.1 + N.top(EIGHT)[0] - 1.6, 1.35, 60, BAD, "BOLD"); self.on("d1", "8s" if False else "eights", d=-.1); self.go(FadeIn(en), t=.3)
        rows = VGroup(plate("every score: ½", 4.2, 3.3, 40), plate("usual: ½", 4.2, 2.1, 40), plate("to learn: 0", 4.2, .9, 40, BAD)); self.on("d1", "half", d=-.2); self.go(FadeIn(rows[0]), t=.3); self.on("d1", "usual", d=-.6); self.go(FadeIn(rows[1]), t=.3); self.on("d1", "nothing", d=-.2); self.go(FadeIn(rows[2]), t=.3)
        # ---- a thousand runs
        self.on("e1", "a", d=0); W = Painted(thousand, a=1., u=0.); self.play(FadeOut(N), *[FadeOut(m) for m in (nx, en, rows)], FadeIn(W), run_time=.45); self.remove(N); self.play(W.to("u", 1.), run_time=2.8); self.on("e1", "thousand", d=-.1); k1 = label("705 found the 22", -3.3, -3.45, 46, COIN, "BOLD"); self.go(FadeIn(k1), t=.3); self.on("e1", "quarter", d=-.3); k2 = label("295 still lost", 3.6, -3.45, 46, INK, "BOLD"); self.go(FadeIn(k2), t=.3); self.finish(END)
