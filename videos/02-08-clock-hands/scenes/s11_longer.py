"""2.8, scene 11: past the trained length, and back into the light by slowing the clock."""
from kit import *

T = dict(a1=0.5, a2=6.3, b1=15.1, b2=25.6)
END = 33.0
MUSIC = [(0, .45), (12, .35), (18, .6)]


class Longer(TimedScene):
    def construct(self):
        w = cues("s11_longer", T); tl = VGroup(*[tile(s, -5.0 + 2.5 * k, 1.2, c, 40, 1.0, 2.2, PANEL, 4) for k, (s, c) in enumerate((("1,021", SOFT), ("1,022", SOFT), ("1,023", SOFT), ("1,024", INK)))]); gone = VGroup(DashedVMobject(RoundedRectangle(width=2.2, height=1.0, corner_radius=.15, stroke_color=WRONG, stroke_width=4).move_to([5.0, 1.2, 0]), num_dashes=30)); lt = left_of("a table", -6.1, 2.25, 32, SOFT); up = VGroup(tl, gone, lt).shift(DOWN * 1.2); self.play(LaggedStart(*[FadeIn(t, shift=LEFT * .3) for t in tl], lag_ratio=.12), FadeIn(lt), run_time=.7); self.until(w("a1", "ended", d=-.1)); self.play(Create(gone), run_time=.5)
        row = Painted(lambda m, c, v: [(face(c, -5.0 + 2.5 * k, -1.75, 1.05, v["on"]), needle(c, -5.0 + 2.5 * k, -1.75, .95, (k + m.time * 1.2) * .045, INK, v["on"], "place", .06)) for k in range(5)], True, on=0.); self.until(w("a1", "clocks", d=-.3)); l2 = left_of("clocks", -6.1, -.25, 32, DIM); self.add(row); self.play(up.animate.shift(UP * 1.2), row.to("on", 1), FadeIn(l2), run_time=.4)

        # ---- one slow clock; the trained angles are lit
        self.until(w("a2", "model", d=-.6)); everything_out(self, t=.35); cx, cy, R = -3.3, .55, 2.95; lit = .36
        def paint(m, c, v):
            face(c, cx, cy, R, 1.); n = 60; pts = [(cx, cy)] + [(cx + p[0], cy + p[1]) for u in np.linspace(0, lit * v["sec"], n) for p in [hand(u, R * .97)]]
            if v["sec"] > .01: c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); ink(c, WARM, .22); c.fill(); stroke(c, pts[1:], .07, WARM, .95)
            over = v["t"] > lit + .002; needle(c, cx, cy, R * .90, v["t"], WRONG if over else INK, 1., "place", .11)
            L = .85
            c.rectangle(L, .1, 5.6, .62); ink(c, "#1B1F2B", 1); c.fill(); done = 5.6 * v["read"]; known = min(done, 5.6 * v["known"]); c.rectangle(L, .1, known, .62); ink(c, WARM, .92); c.fill()
            if done > known + .004: c.rectangle(L + known, .1, done - known, .62); ink(c, WRONG, .92); c.fill()
        ck = Painted(paint, sec=0., t=0., read=0., known=.5); self.play(FadeIn(ck), run_time=.4); tx = left_of("the text", .85, .95, 32, SOFT); mk = Line(A(.85 + 2.8, -.15), A(.85 + 2.8, .95), stroke_color=INK, stroke_width=5); ml = label("trained up to here", 3.65, -.65, 28, SOFT); an = label("angles seen in training", cx, -3.15, 28, WARM); self.play(FadeIn(tx), FadeIn(mk), FadeIn(ml), run_time=.3)
        self.play(ck.to("t", lit, rate_func=linear), ck.to("sec", 1, rate_func=linear), ck.to("read", .5, rate_func=linear), FadeIn(an), run_time=max(1.5, w("a2", "past", d=0) - self.renderer.time)); self.until(w("a2", "slow", d=-.3)); self.play(ck.to("t", 2 * lit, rate_func=linear), ck.to("read", 1, rate_func=linear), run_time=max(1.2, w("a2", "never", d=.3) - self.renderer.time)); nv = label("never seen", 5.05, 1.15, 34, WRONG, "BOLD"); self.play(FadeIn(nv), run_time=.3); wait = w("b1", "slow", d=-.5) - self.renderer.time
        if wait > 3: self.until(self.renderer.time + .6); self.play(ck.to("t", 0), ck.to("read", 0), run_time=.6); self.play(ck.to("t", 2 * lit, rate_func=linear), ck.to("read", 1, rate_func=linear), run_time=wait - 1.4)
        # slow the clock
        self.until(w("b1", "slow", d=-.2)); hf = label("½ speed", 3.65, 2.65, 72, GOLD, "BOLD"); self.play(FadeIn(hf, scale=1.3), run_time=.35); self.until(w("b1", "half", d=-.1)); self.play(ck.to("t", lit), ck.to("known", 1), FadeOut(nv), run_time=1.5); self.until(w("b1", "twice", d=-.2)); self.play(ck.to("t", 0), ck.to("read", 0), run_time=.7); self.play(ck.to("t", lit, rate_func=linear), ck.to("read", 1, rate_func=linear), run_time=max(1.6, w("b1", "already", d=.3) - self.renderer.time)); src = cite("Chen et al. 2023"); self.play(FadeIn(src), run_time=.3)

        # ---- 2,048 to 32,768
        self.until(T["b2"] - .1); everything_out(self, src, t=.35); g = ValueTracker(1.); W0 = 12.6 / 16; bar = redraw(lambda: Rectangle(width=W0 * g.get_value(), height=1.3, stroke_width=0, fill_color=WARM, fill_opacity=.95).move_to([-6.3, -.9, 0], aligned_edge=LEFT)); b0 = Rectangle(width=W0, height=1.3, stroke_width=0, fill_color=SOFT, fill_opacity=.95).move_to([-6.3, 1.7, 0], aligned_edge=LEFT); l0 = left_of("2,048 tokens", -5.2, 1.5, 60, INK); self.play(FadeIn(b0), FadeIn(l0), run_time=.4); self.until(w("b2", "2000", d=.3)); cn = counter(lambda: 2048 * g.get_value(), -4.75, -2.55, 72, INK, None); un = label("tokens", -1.75, -2.5, 46, SOFT); self.play(FadeIn(bar), FadeIn(cn), FadeIn(un), run_time=.3); self.play(g.animate.set_value(16), run_time=1.7); self.until(END - .4); [q.clear_updaters() for q in (bar, cn)]; everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
