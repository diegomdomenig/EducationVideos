"""10.11, scene 1: the specification sheet of Kimi K3, seven lines word for word from the model's page, and the tower of GPT-2."""
from kit import *

T = dict(a1=0.4, b1=10.6, c1=22.1, d1=32.8)
END = 50.0
MUSIC = [(0, .5), (11, .4), (21, .6), (26, .4), (33, .5), (44.5, .15), (47.5, .9)]


def loupe(rows, y, size=80):
    """A few words under a magnifier."""
    h = 1.75 * len(rows) * size / 80 + .3; p = RoundedRectangle(width=12.9, height=h, corner_radius=.2, stroke_color=GOLD, stroke_width=7, fill_color="#F1EAD8", fill_opacity=1).move_to([0, y, 0]).set_z_index(8); g = VGroup(p)
    for i, s in enumerate(rows): q = label(s, 0, y + (len(rows) / 2 - .5 - i) * 1.75 * size / 80 - .30 * size / 80, size, PENCIL).set_z_index(9); q.may_overlap = True; g.add(q)
    return g


class Paper(S):
    sid, T = "s01", T
    def construct(self):
        s = Sheet(rows=7.); tx = printed(); self.play(s.come(.25), FadeIn(tx[0]), run_time=.3); so = src("Kimi K3, Moonshot AI, July 2026, from the model's page"); self.play(LaggedStart(*[FadeIn(q, shift=UP * .1) for q in tx[1:]], lag_ratio=.35), FadeIn(so), run_time=1.6)
        self.on("a1", "2", d=-.2); s.set(mark=0.); self.on("a1", "one", d=-.1); self.play(s.to("q0", 1), run_time=.6)
        # ---- two lines to try
        self.on("b1", "69kda", d=-.3); s.set(mark=-1.); L = loupe(["69 KDA + 24 Gated MLA"], ROWY(3), 76); self.play(FadeIn(L, scale=.7), run_time=.2); self.on("b1", "or", d=-.1); self.play(FadeOut(L, scale=.7), run_time=.3); self.on("b1", "896", d=-.3); L = loupe(["896 experts"], ROWY(3.2), 88); self.play(FadeIn(L, scale=.7), run_time=.35); self.on("b1", "16", d=-.35); M = loupe(["16 selected per token"], ROWY(5.25), 88); self.play(FadeIn(M, scale=.7), run_time=.35)
        # ---- noise
        self.until(T["c1"] - .15); self.play(FadeOut(L), FadeOut(M), run_time=.3); W = "THE BUTLER DID IT".split(); ts = VGroup(); x = 0
        for w in W:
            q = label(w, 0, 0, 76, INK); q.may_overlap = True; b = RoundedRectangle(width=q.width + .5, height=1.55, corner_radius=.16, stroke_color=INK, stroke_width=4, fill_color="#1B1F2B", fill_opacity=1); g = VGroup(b, q.move_to(b)); g.shift(RIGHT * (x + b.width / 2)); x += b.width + .2; ts.add(g)
        ts.move_to([0, .18, 0]).set_z_index(9); self.on("c1", "sentence", d=-.2); self.play(LaggedStart(*[FadeIn(q, shift=LEFT * .5) for q in ts], lag_ratio=.25), run_time=.8); self.on("c1", "all", d=-.1); self.play(tx.animate.set_opacity(0), s.to("static", 1), run_time=.35); self.on("c1", "by", d=-.2); self.play(FadeOut(ts), run_time=.25); self.play(s.to("static", 0), tx.animate.set_opacity(1), run_time=.6); self.on("c1", "nearly", d=-.4); s.set(sweep=0.); self.play(s.to("sweep", 6), run_time=1.3, rate_func=linear); s.set(sweep=-1.)
        # ---- the tower of GPT-2
        self.on("c1", "from", d=-.35); b = Build(up=.3); self.swap(b, t=.4); self.play(b.to("up", 1), run_time=1.1); n = label("GPT-2", -4.75, .55, 88, INK); y = label("2019, 12 floors", -4.75, -.25, 36, SOFT); self.until(T["d1"] - .05); self.show(n, y, t=.3)
        self.on("d1", "pull", d=-.1); self.play(b.to("hg", 1), run_time=.4); self.on("d1", "one", d=-.1); self.play(b.to("hg", 0), b.to("hr", 1), run_time=.4); self.on("d1", "put", 1, d=-.1); self.play(b.to("hr", 0), b.to("hv", 1), run_time=.4); self.on("d1", "something", d=-.2); self.play(b.to("hv", 0), run_time=.4); self.on("d1", "still", d=-.2); b.set(light=0.); self.play(b.to("light", 1, rate_func=linear), run_time=1.7); b.set(light=-1.)
        self.on("d1", "what", d=-.15); q = VGroup(label("What will still", -4.75, .55, 46, GOLD), label("be standing?", -4.75, -.15, 46, GOLD)); self.trade([n, y], q, .4); self.until(T["d1"] + 11.1)
        for k in ("hs", "hp", "hg", "hr", "hv", "ht"): self.play(b.to(k, 1), run_time=.22); self.play(b.to(k, 0), run_time=.22)
        self.off(q, t=.2); self.play(b.to("level", .22), run_time=.35); a, z = label("How a Frontier Model", 0, .35, 86, INK).set_z_index(6), label("Is Built Today", 0, -1.0, 86, GOLD).set_z_index(6); self.show(a, z, t=.4); self.close(END, .35)
