"""9.4, scene 5: two hundred pages on one slip."""
from kit import *
from kit import _rnd

T = dict(a1=0.5, b1=12.1, b2=21.4, c1=27.0, d1=35.9, d2=46.3, d3=58.9, e1=64.7, e2=76.6)
END = 83.8
MUSIC = [(0, .5), (5, .6), (11, .4), (23.5, .2), (24.3, 0), (26.6, 0), (27.5, .5), (36, .55), (47, .45), (56, .65), (64, .4), (77, .5), (83, .45)]
SLIP = ["Party for 12, Saturday, 2:00, in the garden", "The band is booked", "The tent is paid for", "Parking: at the school", "Still to do: dessert"]


def inbox(m, c, v):
    """A wall of mail. red: the share that has been deleted."""
    order = m.order
    for i in range(40): x, y = -5.95 + 1.70 * (i % 8), 1.35 - 1.08 * (i // 8); envelope(c, x, y, 1.42, .88, float(order[i] < v["red"] * 40), v["a"])


def notes(m, c, v):
    """Two blocks of a hundred notes. A wind takes 6 from the first and 37 from the second. n: how many have been written. blow1, blow2: 0 to 1."""
    for b, (cx, lost, key) in enumerate(((-3.4, 6, "blow1"), (3.4, 37, "blow2"))):
        for i in range(int(v["n"])):
            x, y = cx - 2.84 + .632 * (i % 10), 2.26 - .52 * (i // 10); r = m.rank[b][i]; p = ease(0, 1, v[key] * 1.7 - .7 * r / 100) if r < lost else 0.
            if r < lost: rect(c, x, y, .56, .45, "#2A3040", v["a"] * p)
            if p < 1: u = _rnd[i]; q = p * p; c.save(); c.translate(x + 7.5 * q + .8 * np.sin(5 * p + 6 * u[0]) * p, y + 3.2 * (u[1] - .3) * q); c.rotate(9 * (u[2] - .5) * p); rect(c, 0, 0, .56, .45, CREAM, v["a"] * (1 - ease(.6, 1, p))); [rect(c, -.03, .11 - .12 * k, .40, .042, "#8B8470", v["a"] * (1 - ease(.6, 1, p))) for k in range(3)]; c.restore()


def around(m, c, v): ring(c, 4.55, .1, 1.95, .3 * m.time, v["a"], m.time)


class Slip(S):
    T, sid = T, "s05_slip"
    def construct(self):
        # ---- the crowd goes home
        C = City(n=5., d=118., tilt=15.5, turn=80., gx=-1., gy=.75, reach=2.6); self.add(C); self.on("a1", "send", d=-.2); self.play(C.to("dim", 0., rate_func=rush_into), run_time=1.1)
        P = Press(a=0.); self.on("a1", "when", d=-.3); self.swap([C], [P], t=.45); il = tag("illustration: this run is written by hand"); self.play(FadeIn(il), run_time=.2); self.on("a1", "right", d=-.3); self.play(P.to("down", 1., rate_func=rush_into), run_time=2.0); self.on("a1", "thats", d=-.1); nm = big("compaction", 0, 1.1, 100); self.play(FadeIn(nm, scale=1.15), run_time=.4); self.on("a1", "heres", d=-.2); self.play(FadeOut(nm), P.to("up", 1.), run_time=.9)
        L = Letter(SLIP, hole=1, n=0., a=0., pitch=1.08, size=48); L.set(k=.45, py=-3.); self.add(L); self.play(L.to("a", 1), L.to("k", 1.), L.to("py", 0.), P.to("a", 0), run_time=.7); self.remove(P)
        for i, (w, n, d) in enumerate((("party", 1, 2.0), ("the", 2, .9), ("the", 3, 1.0), ("and", 1, 1.4), ("still", 1, .9))): self.on("b1", w, n, d=-.1); self.play(L.to("n", i + 1., rate_func=linear), run_time=d)
        # ---- what's missing
        self.until(self.T["c1"] - .25); self.play(L.to("gap", 1.), run_time=.7); self.on("c1", "if", d=-.2); q = card("Is there anything a guest can’t eat?", 0, -3.2, 40, INK, INK); self.play(L.to("k", .80), L.to("py", .85), FadeIn(q, shift=UP * .3), FadeOut(il), run_time=.5); L.set(seek=0.); self.play(L.to("seek", 5., rate_func=linear), run_time=1.6); L.set(seek=-9.)
        a_ = card("Nobody mentioned anything.", 0, -3.2, 46, INK, INK); self.on("c1", "nobody", d=-.2); self.play(FadeOut(q), run_time=.15); self.play(FadeIn(a_), run_time=.3)
        # ---- somebody's inbox
        I = Painted(inbox, a=0., red=0.); I.order = np.random.default_rng(3).permutation(40); s = src("reported in February 2026"); hook = Line([0, 4.2, 0], [0, 3.75, 0], stroke_width=7, color=SOFT).set_z_index(18); rule = VGroup(card("Only suggest. Don’t delete.", 0, 3.12, 52, INK, INK), label("rule in our words", 0, 2.02, 30, SOFT).set_z_index(24)); self.until(self.T["d1"] - .3); self.swap([L, a_], [I], t=.5); self.play(FadeIn(hook), FadeIn(rule), FadeIn(s), run_time=.4)
        self.on("d1", "started", d=-.1); self.play(I.to("red", .55, rate_func=linear), run_time=self.left("d1", "although", d=.2)); self.on("d1", "only", d=-.2); self.play(rule.animate(rate_func=there_and_back).scale(1.12), run_time=.8); self.on("d1", "compaction", d=-.1); self.play(FadeOut(rule, shift=DOWN * 5, run_time=.8), I.to("red", 1., rate_func=linear), run_time=1.5); self.remove(rule)
        # ---- a hundred times
        H = Hundred(a=0., n=0.); s2 = src("Wang et al. 2026, Table 1, gpt-oss-120b"); self.until(self.T["d2"] - .3); self.swap([I, hook, s], [H], t=.5); h0 = big("100 inboxes", 0, 3.15, 62); self.play(FadeIn(h0), FadeIn(s2), H.to("n", 100., rate_func=linear), run_time=self.left("d2", "with", d=.2)); self.on("d2", "before", d=-.2); h1 = big("before the compaction: 0", 0, 3.15, 62); self.play(FadeOut(h0), run_time=.15); self.play(FadeIn(h1), run_time=.3); H.set(scan=0.); self.play(H.to("scan", 1., rate_func=linear), run_time=self.left("d2", "afterwards", d=-.25)); self.on("d2", "afterwards", d=-.2); h2 = big("after: 30", 0, 3.15, 62); self.play(FadeOut(h1), run_time=.15); self.play(FadeIn(h2), H.to("red", 30., rate_func=linear), run_time=1.1)
        self.on("d3", "75", d=-.2); self.play(FadeOut(h2), H.to("sort", 1.), run_time=1.2); g1, g2 = big("rule kept: 25", -4.75, 3.2, 46), big("rule lost: 75", 1.9, 3.2, 60); self.play(FadeIn(g1), FadeIn(g2), run_time=.3); self.on("d3", "nearly", d=-.1); b1, b2 = big("mail deleted: 2", -4.75, -2.9, 38), big("mail deleted: 28", 1.9, -2.95, 58); self.play(FadeIn(b1), FadeIn(b2), run_time=.35)
        # ---- which lines get lost
        N = Painted(notes, a=0., n=0., blow1=0., blow2=0.); r = np.random.default_rng(9); N.rank = [r.permutation(100), r.permutation(100)]; s3 = src("Salle et al. 2026, sessions with Claude Code"); self.until(self.T["e1"] - .3); self.swap([H, g1, g2, b1, b2, s2], [N], t=.5); t1, t2 = big("what to build", -3.4, 3.18, 50), big("what to leave alone", 3.4, 3.18, 50); self.play(FadeIn(s3), FadeIn(t1), FadeIn(t2), N.to("n", 100., rate_func=linear), run_time=self.left("e1", "found", d=0)); self.on("e1", "lost", d=-.1); self.play(N.to("blow1", 1., rate_func=linear), run_time=1.3); p1 = big("6% lost", -3.4, -3.1, 52); self.play(FadeIn(p1), run_time=.25); self.on("e1", "but", 2, d=-.1); self.play(N.to("blow2", 1., rate_func=linear), run_time=1.5); p2 = big("37% lost", 3.4, -3.1, 52); self.play(FadeIn(p2), run_time=.25)
        # ---- it carries on
        R = Painted(around, a=0.); L.set(n=5., k=.62, px=-2.7, py=.1, gap=1., seek=-9.); self.until(self.T["e2"] - .3); self.swap([N, t1, t2, p1, p2, s3], [L, R], t=.5); m_ = card("Mia?", -2.7, 1.42, 40, SOFT, EDGE); self.on("e2", "without", d=-.2); self.play(FadeIn(m_), run_time=.35); self.close(END)
