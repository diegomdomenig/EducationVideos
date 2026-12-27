"""10.7, scene 6: a gate on the old memory. The numbers of the small table are worked out by hand; the gate settings in the first and third pictures are an illustration."""
from kit import *

T = dict(a1=0.3, b1=16.1, c1=32.5, d1=44.3)
END = 53.8
MUSIC = [(0, .5), (16, .3), (33, .5), (45, .5), (54, .4)]
SEQ = "the ferret sleeps while the dog barks".split(); KEEP = (.85, .35, .7, .95, .5, .25, .8)


class Valve(Canvas):
    """The old case, a gate on its wire, and the new case. Every 1.9 seconds another word sets the gate."""
    P = 1.9
    def now_at(self, t): return min(int(t / self.P), 99), (t % self.P) / self.P
    def memory(self, k):
        m = rnd(3, 5) ** .5
        for j in range(k + 1): old = m; m = np.clip(m * KEEP[j % 7] + (1 - KEEP[j % 7]) * rnd(200 + j, 5) ** .4, 0, 1)
        return old, m
    def draw(self, g, v, t):
        k, u = self.now_at(t); keep = KEEP[k % 7]; old, new = self.memory(k); y = .55; g.shade([(-7.2, -4), (7.2, -4), (7.2, -1), (-7.2, -1)], 0, -4, 0, -1, C["panel"], .9, 0)
        a = ease(.05, .4, u); g.line([(-2.0, y), (2.0, y)], C["edge"], .14, 1); q = ease(.35, .7, u); g.line([(-2.0, y), (-2.0 + 4.0 * q, y)], C["ink"] * keep, .10, 1 if q > 0 else 0, .5)
        seen = old * (1 + (keep - 1) * q); seen = seen + (new - old * keep) * ease(.7, .92, u); mini(g, -4.5, y, 4.7, 2.3, 0, 1, 1, vals=old); mini(g, 4.5, y, 4.7, 2.3, 0, 1, 1, vals=np.clip(seen, 0, 1)); prev = KEEP[(k - 1) % 7]; kk = prev + (keep - prev) * a
        g.disc(0, y, .95, C["dark"], 1); g.disc(0, y, .95, C["ink"], 1, .2, .08); th = PI / 2 * (1 - kk); g.line([(-.7 * np.cos(th), y - .7 * np.sin(th)), (.7 * np.cos(th), y + .7 * np.sin(th))], C["gold"], .14, 1, .6)
        g.line([(0, -2.05), (0, y - 1.0)], C["edge"], .1, 1); p = ease(0, .3, u); g.line([(0, -2.05), (0, -2.05 + p * (y + 1.05))], C["gold"], .08, 1 - ease(.5, .7, u), .5); p = ease(.5, .85, u); pts = [(.95, -2.6), (4.5, -2.6), (4.5, y - 1.3)]; g.line(pts, C["edge"], .1, 1)
        if 0 < p < 1: L = 3.55 + 1.85; d = p * L; x, yy = (.95 + d, -2.6) if d < 3.55 else (4.5, -2.6 + d - 3.55); g.disc(x, yy, .14, C["ink"], 1, 1)


class Reading(Canvas):
    """Above: every gate waits for the case before it. Below: every gate looks only at its own word. a, b: how far each row is lit. up: the first row makes room for the second."""
    base = dict(a=0., b=0., up=0.); N, D, K = 6, 2.25, 1.25
    def draw(self, g, v, t):
        k = self.K
        for low, y, u, w in ((0, .35 + 1.25 * v["up"], v["a"] * self.N, 1.), (1, -2.05, v["b"], ease(.4, 1, v["up"]))):
            if w < .01: continue
            for i in range(self.N):
                x = (i - (self.N - 1) / 2) * self.D; on = float(u) if low else float(np.clip(u - i, 0, 1)); g.rect(x - .72 * k, y - 1.35 * k, x + .72 * k, y - .55 * k, C["panel"], w, .25 * on, .1, C["ink"] if on > .5 else C["edge"], .05, w); g.rect(x - .5 * k, y - 1.02 * k, x + .5 * k, y - .88 * k, C["ink"] * (.5 + .5 * on), w, .3 * on, .04); gold = C["gold"] * (.45 + .55 * on)
                g.line([(x, y - .5 * k), (x, y + .06 * k)], gold, .1, w, .5 * on); cy = y + .42 * k; g.disc(x, cy, .34 * k, C["dark"], w); g.disc(x, cy, .34 * k, gold, w, .5 * on, .08); th = 1.35 * (1 - on); c, s = .24 * k * np.cos(th), .24 * k * np.sin(th); g.line([(x - c, cy - s), (x + c, cy + s)], gold, .09, w)
                if not low and i < self.N - 1: q = float(np.clip(u - i - .4, 0, .6) / .6); a, b = x + .42 * k, x + self.D - .42 * k; g.line([(a, cy), (b, cy)], C["edge"], .09, w); g.line([(a, cy), (a + (b - a) * q, cy)], C["ink"], .1, w if q > 0 else 0, .7)


class MambaScene(S):
    sid, T = "s06", T
    def construct(self):
        c = Valve(); la = [label("old memory", -4.5, 2.35, 42, SOFT), label("gate", 0, 1.85, 42, GOLD), label("new memory", 4.5, 2.35, 42, SOFT)]; ta = tag(); g = VGroup(*[VGroup(label(w, 0, -2.75, 42, INK), label(f"keep {int(round(k * 100))}%", -3.6, -2.75, 40, GOLD)) for w, k in zip(SEQ, KEEP)])
        def word(q, dt=0): k = c.now_at(c.now)[0] % 7; [m.set_opacity(float(i == k)) for i, m in enumerate(q)]
        word(g); g.add_updater(word); self.play(c.come(.3), *map(FadeIn, la), FadeIn(ta), FadeIn(g), run_time=.35); self.on("a1", "roughly", d=.2); g.clear_updaters(); so = src("Gu & Dao, December 2023"); m = label("Mamba", 0, 2.85, 70, INK); self.on("a1", "mamba", d=-.2); self.off(la[0], la[2], t=.2); self.show(m, t=.3); g.add_updater(word); self.on("a1", "published", d=-.2); self.show(so, t=.3)
        # ---- half a memory
        self.until(T["b1"] - .2); q = Grid(((0, 1), (1, 0)), -3.9, -.3, 1.9); q.heads[2].set_opacity(0); q.heads[3].set_opacity(0); [q.heads[i].become(says(s, -.0 - 1.75, y, 38, TEALTEXT)) for i, s, y in ((2, "bottle", .6), (3, "cup", -1.45))]; g.clear_updaters(); self.swap(q, t=.45); d = label("gate × 0.5", 4.0, 1.6, 66, GOLD); self.show(d, t=.3); self.on("b1", "half", d=-.1); (a1, r1), (a2, r2) = q.change(0, (0, .5)), q.change(1, (.5, 0)); self.play(*a1, *a2, run_time=.4)
        self.on("b1", "news", d=-.2); n = chips((0, 1), 4.0, -1.35, 1.35, VIOLET); nl = label("the cup's news", 4.0, -.25, 40, INK); self.show(n, nl, t=.3); self.on("b1", "row", d=-.4); f = n.copy().set_z_index(7); self.play(f.animate.move_to(r2).scale(1.4), run_time=.45); an, r3 = q.change(1, (.5, 1)); self.play(*an, FadeOut(f), run_time=.25); self.on("b1", "bottles", 0, -.2) if False else self.on("b1", "but", d=.1); an, r4 = q.change(0, (0, .5), color=RED); self.play(*an, run_time=.35); self.on("b1", "nothing", d=-.1); self.play(r4.animate(rate_func=there_and_back).scale(1.1), run_time=1.)
        self.on("b1", "gate", 1, -.25); self.off(n, nl, d, t=.25); hx = label("a gate", -3.9, -3.3, 44, GOLD); self.show(hx, t=.3); self.on("b1", "while", d=-.2); p = Grid(((0, 1), (1, 0)), 4.1, -.3, 1.9); p.heads[2].set_opacity(0); p.heads[3].set_opacity(0); h2 = label("the delta rule", 4.1, -3.3, 44, GOLD); self.show(p, h2, t=.3); self.on("b1", "repairs", d=0); an, r5 = p.change(1, (0, 1)); self.play(*an, run_time=.35); self.on("b1", "several", d=-.1); pl = label("+", .3, -3.3, 60, INK); bo = [SurroundingRectangle(z, color=GOLD, buff=.12, corner_radius=.1, stroke_width=4) for z in (hx, h2)]; self.play(FadeIn(pl), *map(Create, bo), run_time=.5)
        # ---- all words at once
        self.until(T["c1"] - .15); r = Reading(); self.swap(r, t=.45); t1 = label("older gates: one word after another", 0, 2.6, 50, INK); self.show(t1, t=.3); self.on("c1", "looked", d=-.2); self.play(r.to("a", 1), run_time=self.left("c1", "mambas", d=-.45), rate_func=linear); t2 = label("Mamba's gates: all words at once", 0, -.72, 46, GOLD); self.play(r.to("up", 1), t1.animate.scale(.92).move_to([0, 3.3, 0]), run_time=.5); self.show(t2, t=.25); self.on("c1", "incoming", d=-.25); self.play(r.to("b", 1), run_time=.5); self.on("c1", "it", d=-.35); self.play(r.to("b", .15), run_time=.3); self.play(r.to("b", 1), run_time=.35)
        # ---- the same table
        self.until(T["d1"] - .15); E1 = lambda y: VGroup(*[label(s, x, y, 48, col) for s, x, col in (("old table", -4.75, INK), ("×", -2.75, INK), ("gate", -1.45, GOLD), ("+", -.1, INK), ("key", 1.35, TEALTEXT), ("×", 2.8, INK), ("value", 4.5, VIOLET))]); box = lambda y, col: RoundedRectangle(width=13.2, height=2.7, corner_radius=.25, stroke_color=col, stroke_width=4, fill_color="#171B26", fill_opacity=1).move_to([0, y, 0]); a = VGroup(box(1.75, INK), label("Mamba-2", 0, 2.4, 40, SOFT), E1(1.25)); b = VGroup(box(-1.75, INK), label("attention without softmax, with a gate", 0, -1.1, 40, SOFT), E1(-2.25)); self.swap(a, b, t=.5); self.on("d1", "written", d=-.2); so = src("Dao & Gu, 2024"); self.show(so, t=.2); self.on("d1", "table", d=0); self.play(b[1].animate.set_opacity(0), a[1].animate.set_opacity(0), run_time=.25); self.play(a.animate.shift(DOWN * 1.75), b.animate.shift(UP * 1.75), run_time=.8); [setattr(q, "may_overlap", True) for q in a.get_family()]; self.remove(a); w = label("the same table", 0, .55, 48, GOLD); self.play(b[0].animate.set_stroke(GOLD, 7), FadeIn(w), run_time=.35); self.close(END, .35)
