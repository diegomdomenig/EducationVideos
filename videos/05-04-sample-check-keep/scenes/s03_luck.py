"""5.4, scene 3: sample, check, keep. The first win is luck, and the loop turns it into a habit. Our own run, seed 0."""
from kit import *

T = dict(a1=0.5, b1=10.2, c1=20.3, d1=31.6, e1=41.1, e2=49.4, f1=56.8, g1=71.4)
END = 81.6
MUSIC = [(0, .4), (9, .2), (12, .35), (18, .1), (20, .9), (28, .2), (32, .5), (42, .5), (57, .7), (68, .9), (74, .6), (80, .4)]


class Luck(VoiceScene):
    T, sid = T, "s03_luck"
    def construct(self):
        t = Game(tally=0., bin=0.); L = t.labels(); nm, pl, S = L; self.add(t); clock = lambda x: t.time + (self.real(x) - self.renderer.time)      # the narration's clock on the tree's
        self.play(t.to("tally", 1.), t.to("bin", 1.), *[FadeIn(m) for m in L], run_time=.4); rd = label("round 1", -5.2, -1.62, 44, INK, "BOLD"); self.play(FadeIn(rd), run_time=.2)
        t.play_round(ROUNDS[0], clock(self.t("a1", "times")), clock(self.T["b1"] - .35), 1.0); self.on("a1", "expect"); q = plate("about 1 win?", 5.0, -1.9, 34, GOLD, GOLD); self.play(FadeIn(q), run_time=.3)
        self.on("b1", "none", d=-.15); z = plate("0 of 27", -5.0, -3.43, 28, WRONG, WRONG); self.play(FadeOut(q), FadeIn(z, scale=1.2), run_time=.3); self.on("b1", "more", d=-.2); p = plate("more than 1 in 3", 4.8, -1.9, 34); self.play(FadeIn(p), run_time=.3)
        self.on("b1", "play", d=-.2); r2 = label("round 2", -5.2, -1.62, 44, INK, "BOLD"); t.first = len(t.shots); self.play(FadeOut(p), FadeOut(z), FadeOut(rd), FadeIn(r2), run_time=.3); end = clock(self.T["c1"] - .15)
        t.play_round(ROUNDS[1][:8], t.time + .9, end - 1.5, .8); t.shoot(end - 1.5, 1.5, WIN)
        # ---- the first win
        self.until(self.T["c1"] - .12); self.play(t.to("gold", 1.), t.to("dim", .75), *[n.animate.set_opacity(.25) for j, n in enumerate(nm) if j != WIN], Flash(t.leaf(WIN) + UP * .5, color=GOLD, flash_radius=.8, line_length=.6, num_lines=18, line_stroke_width=6), run_time=.6)
        self.on("c1", "solution", d=-.5); pg = paper(["5 × 3 = 15", "15 + 7 = 22"], 1.6, -.55, 60, 5.0, 2.7, 1.05); self.play(FadeIn(pg, shift=UP * .4), *[p_.animate.set_opacity(.25) for i, p_ in enumerate(pl) if i != 2], run_time=.5)
        hl = highlight(pg[1][0], GOLD, .6).set_z_index(12); h2 = highlight(pg[1][1], GOLD, .6).set_z_index(12); pg[1].set_z_index(13); self.on("c1", "step", d=-.1); self.play(swipe(hl), run_time=.35); self.on("c1", "step", 1, d=-.1); self.play(swipe(h2), run_time=.35)
        self.on("c1", "where", d=-.1); w = label("written by whom?", 1.6, 1.15, 44, INK, "BOLD").set_z_index(21); wb = Rectangle(width=w.width + .6, height=.85, stroke_width=0, fill_color=BG, fill_opacity=.88).move_to(w).set_z_index(20); self.play(FadeIn(wb), FadeIn(w), run_time=.35)
        pulse = always_redraw(lambda: Circle(.0, stroke_width=0)); self.until(self.T["d1"] + .1)
        t.lit = WIN; w2 = label("by the model itself", 1.6, 1.15, 44, GOLD, "BOLD").set_z_index(21); self.play(FadeOut(w), FadeIn(w2), t.to("dim", .4), run_time=.35); t.show(t.time, 1.6, WIN); self.on("d1", "luck", d=-.2); lk = plate("luck", -4.9, -2.4, 60, GOLD, GOLD); self.play(FadeIn(lk, scale=.9), t.to("tally", 0.), FadeOut(r2), run_time=.3)
        self.on("d1", "fine", d=-.3); allp = VGroup(hl, h2, pg); self.play(FadeOut(w2), FadeOut(wb), FadeOut(lk), allp.animate.scale(.12).move_to([t.on(WIN, -.1)[0], -2.6, 0]).set_opacity(.0), run_time=1.1); self.remove(allp)
        # ---- a win adds a strand
        self.until(self.T["e1"]); self.play(t.to("dim", 0.), t.to("strands", 1.), t.to("tally", 1.), FadeIn(r2), *[n.animate.set_opacity(1) for j, n in enumerate(nm) if j != WIN], *[p_.animate.set_opacity(1) for i, p_ in enumerate(pl) if i != 2], run_time=.6); self.on("e1", "adds", d=-.3)
        one = plate("+1 strand", 4.9, -1.9, 38, GOLD, GOLD); t.show(t.time, 1.3, WIN); self.play(t.policy(tickets(1)), FadeIn(one), run_time=1.3)
        rest = ROUNDS[1][9:]; 
        self.on("e1", "choice", d=-.5); t.play_round(rest, clock(self.T["e2"] - 1.2), clock(self.T["e2"] + .9), .8, new=False); self.on("e2", "wins", d=0.2); self.play(t.policy(tickets(2)), run_time=.7)
        n3 = plate("3 of 29 strands", 4.7, -1.9, 34, GOLD, GOLD); self.on("e2", "3", d=-.2); self.play(FadeOut(one), FadeIn(n3), run_time=.3); self.on("e2", "10", d=-.4); n4 = plate("1 in 10", 4.9, -1.9, 40, GOLD, GOLD); self.play(FadeOut(n3), FadeIn(n4), run_time=.3)
        # ---- round after round
        self.until(self.T["f1"]); t.bars = [1 / 27, 3 / 29]; bl = label("chance of winning", 4.5, -3.65, 32, SOFT); self.play(t.to("bin", 0.), t.to("bars", 1.), FadeOut(n4), FadeIn(bl), t.to("strands", 0.), run_time=.4); cur = r2
        ends = [self.t("f1", "1") + .3, self.t("f1", "2") + .3, self.t("f1", "10") + .45, *np.linspace(self.t("f1", "every") + .4, self.t("f1", "8") - .1, 3)]; begin = self.renderer.time
        for i, e in enumerate(ends):
            k = i + 2; e = self.real(e); s = self.renderer.time; new = label(f"round {k + 1}", -5.2, -1.62, 44, INK, "BOLD"); self.remove(cur); self.add(new); cur = new; t.play_round(ROUNDS[k], t.time + .35, t.time + max(e - s - .1, .5), .6)
            self.wait(max(e - s - .02, .1)); t.bars = t.bars + [(1 + AFTER[k]) / (27 + AFTER[k])]
            nxt = self.real(ends[i + 1]) if i + 1 < len(ends) else e + 1.; self.play(t.policy(tickets(AFTER[k])), run_time=min(.5, max(.2, (nxt - e) * .35)))
        s7 = plate("7 in 10", 3.5, -1.92, 34, GOLD, GOLD); t.play_round(ROUNDS[8], t.time + .8, clock(self.T["g1"] - .3), .8); self.remove(cur); r9 = label("round 9", -5.2, -1.62, 44, INK, "BOLD"); self.add(r9); self.on("f1", "7", d=-.2); self.play(FadeIn(s7, scale=.9), run_time=.3)
        # ---- the whole method
        self.on("g1", "whole", d=-.3); v = veil(.72, 7); self.play(FadeIn(v), FadeOut(s7), FadeOut(r9), FadeOut(bl), t.to("bars", 0.), t.to("tally", 0.), run_time=.4); X = (-4.5, 0, 4.5); W3 = [plate(s, x, .55, 74, INK if s != "keep" else GOLD, INK if s != "keep" else GOLD) for s, x in zip(("sample", "check", "keep"), X)]
        ar = [Arrow([W3[i].get_right()[0] + .08, .55, 0], [W3[i + 1].get_left()[0] - .08, .55, 0], buff=0, stroke_width=9, color=SOFT, max_tip_length_to_length_ratio=.45).set_z_index(21) for i in (0, 1)]
        t.play_round(ROUNDS[9], t.time + .8, t.time + 6, .9)
        self.on("g1", "sample", d=-.15); self.play(FadeIn(W3[0], scale=.9), run_time=.25); self.on("g1", "check", d=-.25); self.play(GrowArrow(ar[0]), FadeIn(W3[1], scale=.9), run_time=.25); self.on("g1", "keep", d=-.2); self.play(GrowArrow(ar[1]), FadeIn(W3[2], scale=.9), run_time=.25)
        self.on("g1", "repeat", d=-.2); loop = CurvedArrow([4.5, -.15, 0], [-4.5, -.15, 0], angle=-PI / 3.2, color=SOFT, stroke_width=9, tip_length=.45).set_z_index(21); self.play(Create(loop), run_time=.6)
        l1 = label("luck", -2.2, -3.2, 60, INK, "BOLD").set_z_index(22); l2 = label("habit", 2.2, -3.2, 60, GOLD, "BOLD").set_z_index(22); a3 = Arrow([-1.1, -3.0, 0], [.95, -3.0, 0], buff=0, stroke_width=9, color=GOLD).set_z_index(22); bk = Rectangle(width=8, height=1.3, stroke_width=0, fill_color=BG, fill_opacity=.85).move_to([0, -3.0, 0]).set_z_index(21.5)
        self.on("g1", "luck", d=-.2); self.play(FadeIn(bk), FadeIn(l1), run_time=.3); self.on("g1", "habit", d=-.4); self.play(GrowArrow(a3), FadeIn(l2), run_time=.4); self.finish(END)
