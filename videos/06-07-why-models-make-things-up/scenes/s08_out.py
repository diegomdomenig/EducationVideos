"""6.7, scene 8: not a glitch, not inevitable. The three dates, the sixth district, and a sum on a closed tile."""
from kit import *
from city import City

T = dict(a1=0.4, b1=9.3, c1=22.0, d1=34.6, e1=43.6)
END = 62.8
SECS = 14.956          # how long the last paragraph lasts
MUSIC = [(0, .5), (12, .4), (24, .3), (37, .7), (48, .4), (57, .3), (63, .5)]
def same(m, c, v):
    """The same draw, twice: one bead is right, the other wrong."""
    for s, x in ((0, -3.6), (1, 3.6)):
        a = v["a"]; mini(c, x, -.55, 2.0, a, None, INK, 1. if s else 0., m.time); f = sm(clip(v["d"] * 1.4 - .4 * s)); col = WRONG if s else INK; z = 2 * np.pi * (.37 if s else .80); p = np.array([x + 1.48 * np.sin(z), -.55 + 1.48 * np.cos(z)]); q = np.array([x, -.55]); r = p + (q - p) * f; s or stroke(c, [p, p + .5 * (p - q) / 1.48], .28, INK, a); light(c, *r, .16 + .10 * f, col if f > .6 else INK, a * (1 - ease(.92, 1, f)))
def library(m, c, v):
    """Shelves of books in the dark; a light goes along and stops at one."""
    a = v["a"]; r = np.random.default_rng(3); L_ = v["l"]
    for row in range(3):
        y = -3.55 + row * 1.42; x = -6.7; rect(c, -6.85, y - .10, 6.3, .10, "#6B4A2C", a)
        while x < -.85:
            w, h = r.uniform(.18, .34), r.uniform(.85, 1.18); lit = np.exp(-((x + .1 - (-6.7 + 4.45 * L_)) / .55) ** 2) * (row == 1); k = rgb(TWO[r.integers(0, 6)][0]) * (.55 + 1.0 * lit); rect(c, x, y, w - .03, h, np.clip(k, 0, 1), a); x += w
    X, Y = -6.6 + 4.45 * L_, -1.6; glow(c, X, Y, 1.6, "#FFF2D6", .55 * a * min(1, 5 * L_))


class Out(VoiceScene):
    T, sid = T, "s08_out"
    def construct(self):
        R_ = Painted(same, a=1., d=0.); g1 = tile("“a mysterious glitch”", 0, 2.85, 66, INK); t0 = tag(); self.play(FadeIn(R_), FadeIn(g1), FadeIn(t0), run_time=.4); self.on("a1", "glitch", d=.1); x1 = Line(g1.get_left() + LEFT * .2, g1.get_right() + RIGHT * .2, color=WRONG, stroke_width=14).set_z_index(9); self.play(Create(x1), run_time=.35); self.on("a1", "wrong", d=-.4); self.play(R_.to("d", 1.), run_time=1.6); ok = tile("12-03", -3.6, -.55, 62); no = tile("15-06", 3.6, -.55, 62, PINK, fill="#3A1C27"); no.r.set_stroke(WRONG); lb = VGroup(big("right", -3.6, -3.1, 60), big("wrong", 3.6, -3.1, 60, PINK)); self.play(FadeIn(ok, scale=.5), FadeIn(no, scale=.5), FadeIn(lb), run_time=.4)
        self.on("a1", "inevitable", d=-.9); g2 = tile("“inevitable”", 0, 2.85, 66, INK); self.play(FadeOut(g1), FadeOut(x1), FadeIn(g2), run_time=.35); x2 = Line(g2.get_left() + LEFT * .2, g2.get_right() + RIGHT * .2, color=WRONG, stroke_width=14).set_z_index(9); self.on("a1", "inevitable", d=.3); self.play(Create(x2), run_time=.35)
        # ---- two ways out
        self.until(self.T["b1"] - .1); B = Painted(library, a=0., l=0.); self.add(B); bq = tile("birthday?", 0, 2.75, 72, INK, w=6.4); self.play(*[FadeOut(m) for m in (R_, g2, x2, ok, no, lb, t0)], B.to("a", 1.), FadeIn(bq), run_time=.45); self.remove(R_); lu = big("look it up", -3.7, 1.35, 60); self.on("b1", "look", d=-.2); self.play(B.to("l", 1.), FadeIn(lu), run_time=1.0); say = big("or say", 3.6, 1.35, 60); out = tile("I don’t know", 3.6, -.45, 72, INK, w=5.6, h=1.7); self.on("b1", "say", d=-.2); self.go(FadeIn(say), FadeIn(out, scale=.7), t=.4); self.on("b1", "guessing", d=-.4); gu = tile("a guess", 3.6, -2.65, 60, PINK, w=5.6, h=1.3, fill="#3A1C27"); self.go(FadeIn(gu), t=.3); self.on("b1", "stops", d=-.1); self.play(gu.animate(rate_func=rush_into).shift(DOWN * 2.6), run_time=.7)
        self.on("b1", "me", d=-.3); li = VGroup(sheet(6.2, 4.6).move_to([-3.45, -.2, 0]), typed(["1. Be honest."], -6.0, 1.15, 56, .5, PENCIL, "BOLD"), ink_lines(4.9, 5, .5).move_to([-3.6, -1.1, 0])).set_z_index(3); my = tag("our view"); self.play(*[FadeOut(m) for m in (B, bq, lu, say, out, gu)], FadeIn(li), FadeIn(my), run_time=.5); self.remove(B); C_ = Painted(lambda m, c, v: [coin(c, 3.55 + (k % 3 - 1) * 1.35, -2.3 + (k // 3) * 1.25 + 7 * (1 - sm(clip(v["n"] - k))), .52, clip(v["n"] - k) * v["a"]) for k in range(9)], a=1., n=0.); self.add(C_); bl = big("bluffing pays", 3.55, 2.55, 66, GOLD); self.play(C_.to("n", 6.), run_time=self.left("b1", "exam", d=-.35), rate_func=linear); self.play(C_.to("n", 9.), FadeIn(bl), run_time=.8, rate_func=linear)
        # ---- it had given itself away
        self.until(self.T["c1"] - .1); Y = Year(grow=1., a=0., m0=1., m1=1., m2=1.); self.add(Y); D = [tile(s, *p, 46, PINK, fill="#3A1C27") for s, p in zip(("03-07", "15-06", "01-01"), ((-1.05, -1.72), (2.05, -1.66), (0, 1.72)))]; [d.r.set_stroke(WRONG) for d in D]; self.play(*[FadeOut(m) for m in (li, my, C_, bl)], Y.to("a", 1.), *[FadeIn(d) for d in D], run_time=.5); self.remove(C_); self.on("c1", "changing", d=-.5); [self.play(d.animate(rate_func=there_and_back).scale(1.15), run_time=.35) for d in D]; nk = big("it never knew", 0, 0, 84); self.on("c1", "never", d=-.2); self.go(FadeIn(nk), t=.3)
        self.on("c1", "other", d=-.2); S3 = [tile("03-07", x, 0, 60, PINK, fill="#3A1C27") for x in (-3.4, 0, 3.4)]; [d.r.set_stroke(WRONG) for d in S3]; self.play(FadeOut(nk), *[FadeOut(d) for d in D], *[Y.to(f"m{k}", 0.) for k in (1, 2)], run_time=.35); [self.play(FadeIn(d, shift=DOWN * .4), run_time=.3) for d in S3]; self.on("c1", "same", d=-.3); st = big("same answer, still wrong", 0, -1.5, 46); self.go(FadeIn(st), t=.3)
        # ---- the sixth district
        self.until(self.T["d1"] - .3); C = City(self, {**{k: "cleared" for k in range(1, 6)}, 6: "named"}, zoom=2.3, cx=-1.6, cy=.2, level=0); self.play(*[FadeOut(m) for m in (Y, st, *S3)], run_time=.3); self.remove(Y); self.add(C); self.play(C.to("level", 1), run_time=.35); self.play(C.state(6, "cleared"), C.flash(6), run_time=1.2); self.on("d1", "weve", d=-.1); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.7); sg = C.sign(6); end = sg[2].get_center(); [m.scale(1.55, about_point=sg[0].get_right()) for m in (sg[0], sg[3])]; VGroup(sg[0], sg[3]).shift(RIGHT * 1.0); sg[1].put_start_and_end_on(sg[0].get_right(), end); sg[0].set_fill(opacity=.85); self.play(FadeIn(sg), C.flash(6), run_time=.9); self.on("d1", "bluff", d=-.4); self.play(C.flash(6), run_time=.9)
        # ---- a sum
        self.until(self.T["e1"] - .1); b = tile("birthday = ?", 0, .1, 100); self.play(FadeOut(sg), C.to("level", 0), FadeIn(b), run_time=.4); self.remove(C); self.on("e1", "nothing", d=-.1); self.play(b.animate.set_opacity(.3), run_time=.4); s = big("17 × 24 = ?", 0, 2.55, 120); s.set_z_index(12); tg = tag(); self.on("e1", "sum", d=-.3); self.play(FadeOut(b), FadeIn(s), FadeIn(tg), run_time=.35)
        L1 = VGroup(big("at once", -3.6, .95, 56, SOFT), tile("398", -3.6, -1.15, 130, w=4.6, h=2.5)); self.on("e1", "once", d=-.2); self.go(FadeIn(L1), t=.35); self.on("e1", "wrong", d=-.2); self.play(*redden(L1[1]), run_time=.35); pg = VGroup(sheet(6.0, 4.35).move_to([3.5, -1.25, 0]), typed(["17 × 20 = 340", "17 × 4 = 68", "340 + 68 = 408"], .95, .05, 46, .82, PENCIL, "SEMIBOLD")).set_z_index(3); self.on("e1", "write", d=-.2); self.go(FadeIn(pg[0]), t=.3); self.play(LaggedStart(*[FadeIn(ch) for l in pg[1] for ch in l], lag_ratio=.3), run_time=1.6); wr = tile("408", 3.5, -2.68, 52, INK); self.on("e1", "right", d=-.2); self.go(FadeIn(wr, scale=.7), t=.35); self.on("e1", "nobody", d=-.1); self.play(L1.animate.set_opacity(.35), run_time=.4); qq = big("what changed?", -3.6, -3.05, 60); self.on("e1", "what", d=-.2); self.go(FadeIn(qq), t=.35)
        self.until(self.T["e1"] + SECS + 1.0); self.play(*[FadeOut(m) for m in (s, L1, pg, wr, qq, tg)], run_time=.4); n1, ti = label("Next", 0, .75, 32, SOFT), label("Thinking Out Loud", 0, -.25, 72, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.45); self.finish(END)
