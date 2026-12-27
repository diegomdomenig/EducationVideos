"""10.7, scene 8: two labs on the same day. The tower is a drawing with 16 floors; the pattern of its floors is MiniMax's (one in eight) and Moonshot's (one in four). Scores: Wang et al. 2025, Tables 5 and 7."""
from kit import *

T = dict(a1=0.4, b1=11.5, c1=31.0, d1=42.4, e1=48.6, f1=68.7)
END = 78.9
MUSIC = [(0, .5), (11, .4), (30, .5), (42, .3), (49, .5), (69, .6)]
MINI, MOON, NOTES, CASES = [0] * 7 + [1] + [0] * 7 + [1], [0, 0, 0, 1] * 4, [1] * 16, [0] * 16
BX, BY, BK = 3.65, -2.75, .108          # the bar beside the tower: middle, foot, height of a point


class Place(Tower):
    """The tower at the left. At the right: two large suitcases (two), or one bar (bar) with a dashed line (line)."""
    base = Tower.base | dict(two=0., bar=0., line=0., bx=BX)
    def draw(self, g, v, t):
        super().draw(g, v, t); a = v["two"]
        if a > .01: mini(g, 3.75, 1.55, 4.0, 1.5, t, 3, a); mini(g, 3.75, -1.75, 4.0, 1.5, t, 8, a, 1., 1.)
        s, x = float(np.clip(v["bar"] / 2, 0, 1)), v["bx"]          # no bar, no baseline: nothing that could be read as a score of 0
        if s > .01: g.line([(1.0, BY), (6.75, BY)], C["edge"], .06, s); g.rect(x - 1.3, BY, x + 1.3, BY + max(.05, BK * v["bar"]), C["ink"], s, .3, .08)
        if v["line"] > .01: y = BY + 42.3 * BK; g.line([(1.0, y), (1.0 + 5.75 * v["line"], y)], C["gold"], .07, 1, .7, dash=(.22, .17))


class Close(Canvas):
    """Four floors, near. Light climbs through the suitcases; on the fourth floor a question flies back along the notes and lands on one."""
    base = dict(look=0., dim=0.)
    def draw(self, g, v, t):
        for i in range(4):
            y = -2.8 + i * 1.87; g.rect(-6.85, y - .86, 6.85, y + .86, C["panel"], 1, 0, .1, C["edge"], .035, 1)
            if i < 3:
                p = float(np.clip(1 - abs(((t * .9) % 4) - i - .5), 0, 1)); a = 1 - .55 * v["look"]; mini(g, 3.1, y, 5.4, 1.35, t, i, a, 1., 1., glow=1 + 2 * p); g.rect(.4, y - .67, 5.8, y + .67, C["ink"], .10 * p * a, .3 * p, .25)
            else:
                pile(g, -6.6, 5.4, y, 1.3, t, 9, .45 + .55 * v["look"]); q = v["look"]; g.disc(6.05, y, .38, C["orange"], 1, .8 * (1 + q))
                if q > .01: x = 6.05 - q * 8.7; g.line([(6.05, y + .95 - .3), (x, y + .95 - .3)], C["orange"], .09, 1, .9)
                if q > .97: s = 12.0 / max(4, int(12.0 / (1.3 * .62))); k = round((x + 6.6) / s - .5); X = -6.6 + (k + .5) * s; g.rect(X - s * .55, y - .7, X + s * .55, y + .7, C["orange"], 0, 0, .06, C["orange"], .09, 1)


class OctoberScene(S):
    sid, T = "s08", T
    def construct(self):
        w = Place(CASES, MINI); R = 3.65; self.play(w.come(.35), run_time=.4); q = label("a memory that costs", R, 1.2, 42, SOFT), label("next to nothing", R, .3, 52, INK); self.on("a1", "costs", d=-.3); self.show(*q, t=.3); q2 = label("and forgets", R, -.75, 52, RED); self.on("a1", "forgets", d=-.2); self.show(q2, t=.3); ta = tag(); self.on("a1", "on", d=-.1); self.off(*q, q2, t=.25); d = label("30 October 2025", R, 2.3, 58, GOLD); self.show(d, ta, t=.3)
        self.on("a1", "two", d=-.1); m1, m2 = plate("MiniMax", R, .6, 56, INK, INK), plate("Moonshot AI", R, -1.4, 56, INK, INK); self.show(m1, t=.3); self.show(m2, t=.3); self.on("a1", "opposite", d=-.1); self.play(m1.animate.shift(UP * .25), m2.animate.shift(DOWN * .25), run_time=.4)
        # ---- MiniMax
        self.until(T["b1"] - .1); self.off(d, m2, t=.2); self.play(m1.animate.move_to([R, 3.0, 0]), run_time=.3); n = label("suitcases on 7 of 8 floors", R, 1.75, 40, INK); self.on("b1", "seven", d=-.9); self.play(w.to("pull", 1), FadeIn(n), run_time=1.2); self.on("b1", "back", d=-.25); w.next(NOTES); n2 = label("notes on every floor", R, 1.75, 40, INK); self.play(w.to("pull", 1), FadeOut(n), run_time=1.6); self.show(n2, t=.25)
        self.on("b1", "leaderboards", d=-.6); k = label("leaderboards: just as good", R, .75, 34, SOFT); self.show(k, t=.3); self.on("b1", "model", d=-.3); z = typed(["“the model had", "clear deficits in", "complex, multi-hop", "reasoning tasks”"], 1.05, -.35, 46, .78, INK); so = src("MiniMax, 30 October 2025, about its own models"); self.show(z[0], so, t=.25)
        for i, x in ((1, "clear"), (2, "complex"), (3, "reasoning")): self.on("b1", x, d=-.1); self.show(z[i], t=.25)
        self.on("b1", "repair", d=-.3); self.off(z, k, t=.25); r1 = label("a repair", R, .2, 50, INK); self.show(r1, t=.3); self.on("b1", "couldn't".replace("'", ""), d=-.1); r2 = label("in a bigger model?", R, -.75, 50, GOLD); self.show(r2, t=.3)
        # ---- Moonshot
        self.until(T["c1"] - .2); self.off(m1, n2, r1, r2, so, t=.25); m2 = plate("Moonshot AI", R, 3.0, 56, INK, INK); so = src("Kimi Linear, 30 October 2025, own model and tests"); w.next(MOON, gate2=1., diff2=1.); self.show(m2, so, t=.3); self.on("c1", "full", d=-.2); n = label("notes on every 4th floor", R, 1.75, 40, INK); self.play(w.to("pull", 1), FadeIn(n), run_time=1.9); self.on("c1", "gate", d=-.2); a = label("gate", R - 2.35, .55, 42, INK); self.show(a, t=.25); self.on("c1", "difference", d=-.5); b = label("+  difference ±", R + .55, .55, 42, GOLD); self.show(b, t=.25); self.on("c1", "twin", d=-.2); e = label("against its twin with notes only", R, -.95, 31, SOFT); self.show(e, t=.3); self.on("c1", "won", d=-.2); f = label("won most tests", R, -1.85, 56, INK); self.show(f, t=.3)
        # ---- not the same suitcase
        self.until(T["d1"] - .15); self.off(m2, n, a, b, e, f, so, t=.25); u1, u2 = label("MiniMax's", R, 2.65, 42, INK), label("Moonshot's", R, -.65, 42, INK); self.play(w.to("two", 1), FadeIn(u1), FadeIn(u2), run_time=.4); self.on("d1", "suspect", d=-.2); g = label("our guess: this matters", R, -3.3, 38, GOLD); self.show(g, t=.3)
        # ---- Wang et al.
        self.until(T["e1"] - .15); self.off(u1, u2, g, t=.2); w.next(CASES, gate2=1., diff2=0.); so = src("Wang et al., 2025: models with 1.3 billion weights"); h = label("finding things in a long text", R, 3.3, 35, INK); self.play(w.to("pull", 1), FadeIn(so), FadeIn(h), run_time=1.3); k0 = label("several kinds of suitcase", R, -3.35, 36, SOFT); self.on("e1", "several", d=-.1); self.show(k0, t=.3); self.on("e1", "kinds", 1, -.5); self.play(w.to("two", 0), FadeOut(k0), run_time=.3); val = None
        def number(q, s, t=.2): return label(s, BX, BY + BK * q + .16, 64, INK)
        def kind(s, col, floors, q, t, old=None, **g):
            """Another kind: its label, its floors and its bar arrive together."""
            if old: self.play(*[FadeOut(m) for m in old], w.to("bar", 0), run_time=.25)
            z = label(s, R, -3.35, 36, col)
            if floors: w.next(floors, **g)
            self.play(FadeIn(z, run_time=.3), *([w.to("pull", 1, run_time=1.2)] if floors else []), w.to("bar", q, run_time=t)); return z
        k1 = kind("suitcases with a gate", SOFT, None, 14.4, .8); self.on("e1", "14", d=-.1); val = number(14.4, "14"); self.show(val, t=.2); self.on("e1", "20", d=-.45); self.off(val, t=.1); self.play(w.to("bar", 20.3), run_time=.35); val = number(20.3, "20"); self.show(val, t=.2)
        self.on("e1", "those", d=-.3); k2 = kind("± only the difference", GOLD, CASES, 32.0, 1.2, (k1, val), gate2=1., diff2=1.); val = number(32.0, "32"); self.show(val, t=.2); self.on("e1", "30", d=0); self.off(val, t=.1); self.play(w.to("bar", 35.6), run_time=.3); val = number(35.6, "36"); self.show(val, t=.2)
        self.on("e1", "with", 3, d=.1); k3 = kind("+ notes on every 4th floor", INK, MOON, 43.6, 2.1, (k2, val), gate2=1., diff2=1.); self.on("e1", "44", d=-.15); val = number(43.6, "44"); self.show(val, t=.2); self.on("e1", "full", 1, -.3); y = BY + 42.3 * BK; self.play(w.to("bx", 2.5), val.animate.shift(LEFT * (BX - 2.5)), run_time=.4); l2 = VGroup(says("notes", 4.05, y - .5, 34, GOLD), says("everywhere:", 4.05, y - .98, 34, GOLD), says("42", 4.05, y - 1.75, 64, GOLD)); self.play(w.to("line", 1), run_time=.4); self.show(l2, t=.3)
        # ---- division of labour
        self.until(T["f1"] - .15); c = Close(); self.swap(c, t=.5); self.on("f1", "enough", d=-.2); p = VGroup(label("a sense of", -3.7, -.8, 44, INK), label("what has happened", -3.7, -1.45, 44, INK)); self.show(p, t=.3); self.on("f1", "but", d=-.1); self.off(p, t=.2); self.on("f1", "exact", d=-.3); self.play(c.to("look", 1), run_time=.9); p = label("the exact words", -3.7, .8, 50, ORANGE_); self.show(p, t=.3); self.close(END, .35)
