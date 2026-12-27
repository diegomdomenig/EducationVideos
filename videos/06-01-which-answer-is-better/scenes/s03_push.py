"""6.1, scene 3: every vote pushes two beads. Twelve small pushes and three big ones cancel."""
from kit import *

T = dict(a1=0.5, b1=11.7, c1=32.4, c2=48.4, d1=57.3, d2=69.7, e1=75.8, f1=84.0, g1=89.8)
END = 103.2
MUSIC = [(0, .5), (12, .5), (33, .5), (49, .4), (55, .15), (59, .7), (72, .6), (78, .3), (84, .7), (90, .5), (100, .4)]
PATH = [[p[k] for k in ("Seven minutes.", "Seven for soft, ten for hard.", "Until it's done.")] for p in BEADS["path_first_10_passes"]]      # places of the short, the longer and the third answer
PU = 5.5          # how wide a push of 1 is: twelve of 0.2 fill the frame, and so do three of 0.8


def rows(m, c, v):
    """Twelve arrows of 0.2 to the right, three of 0.8 to the left, end to end. meet: every four white ones run into a golden one, and nothing is left."""
    a = v["a"]; x0 = -1.2 * PU; y1, y2, y0 = -.55, -2.0, -1.28; glow(c, 0, y0, 6.5, GOLD, .10 * a * min(1, v["m"] / 3) * (1 - sm(v["meet"] / 3)))
    for k in range(12):
        f = float(np.clip(v["n"] - k, 0, 1)); e = float(np.clip(v["meet"] - k // 4, 0, 1)); y = y1 + (y0 - y1) * sm(e / .6); al = a * min(1, 2 * f) * (1 - sm((e - .5) / .3)); w = .2 * PU
        if f > .01: xx = x0 + w * k - 1.2 * (1 - sm(f)); chunk(c, xx + .02, xx + w - .02, y, 1.10, INK, al)
    for k in range(3):
        f = float(np.clip(v["m"] - k, 0, 1)); j = 2 - k; e = float(np.clip(v["meet"] - j, 0, 1)); y = y2 + (y0 - y2) * sm(e / .6); al = a * min(1, 2 * f) * (1 - sm((e - .5) / .3)); w = .8 * PU; x1 = x0 + w * (j + 1)
        if f > .01: xx = x1 + 1.5 * (1 - sm(f)); chunk(c, xx - .03, xx - w + .03, y, 1.25, GOLD, al)
        if .42 < e < 1:                       # they meet
            g = (e - .42) / .58; xm = x0 + w * (j + .5); glow(c, xm, y0, 2.4 + 1.2 * g, GOLD, .95 * (1 - g) * a)
            for q in range(26): th = 2.399 * q; r = (.3 + 2.0 * ((q * .618) % 1)) * g ** .6; disc(c, xm + 1.25 * r * np.cos(th), y0 + .55 * r * np.sin(th), .085 * (1 - g) + .008, "#FFFBEA" if q % 2 else GOLD, (1 - g) * a)


def curve(m, c, v):
    a = v["a"]; f = lambda x: -1.9 + 4.2 * chance(x / 1.9); xs = np.linspace(-5.1, 6.4, 120); n = max(2, int(120 * v["n"])); [stroke(c, [(-5.25, y), (6.6, y)], .035, EDGE, a) for y in (-1.9, .2, 2.3)]; pts = [(x, f(x)) for x in xs[:n]]; [stroke(c, pts, w, GOLD, .05 * a) for w in (.7, .5, .32)]; stroke(c, pts, .14, GOLD, a); x = .65 + 5.7 * np.sin(.9 * m.time)
    if v["n"] > .99: glow(c, x, f(x), 1.1, GOLD, .9 * a); disc(c, x, f(x), .20, "#FFFBEA", a)


class Push(VoiceScene):
    T, sid = T, "s03_push"
    def construct(self):
        W = Wire((0., 2., -1.), u=3.2, off=-1.9, v2=0., k2=0., y=1.3); fs, fl = W.flag(0, SHORT, 1.62, 42), W.flag(1, LONG, 1.62, 42); C = Crowd((2, 5, 8, 11, 14), come=0., h=1.75, y=-3.45); self.add(C, W); self.play(FadeIn(fs), FadeIn(fl), run_time=.35)
        self.on("a1", "until", d=-.4); fd = W.flag(2, DONE, 1.62, 42); W.v["h2"].set_value(1.6); self.play(W.to("v2", 1.), W.to("k2", 1.), W.to("h2", 0.), FadeIn(fd), run_time=.4, rate_func=lambda t: t * t); W.hits.append((W.time, 2, 1.2))
        il = tag(); self.on("a1", "15", d=-.3); self.play(C.to("come", 1.05), FadeIn(il), run_time=.8); self.on("a1", "10", d=-.7); self.play(C.to("go", 15.), run_time=1.3, rate_func=linear); n5, n10 = label("5", -4.4, -.75, 110, INK, "BOLD"), label("10", 2.2, -.75, 110, GOLD, "BOLD"); self.play(FadeIn(n5), FadeIn(n10), C.to("l1", 1.), run_time=.3); self.wait(.4); self.play(C.to("l1", 0.), run_time=.3)
        # ---- the camera goes in: all together at one spot
        self.on("a1", "allow", d=-.3); self.play(C.to("a", .0), *[FadeOut(q) for q in (n5, n10, fs, fl, fd, il)], *[W.to(f"k{i}", 0.) for i in range(3)], run_time=.4); self.play(W.to("p1", .24), W.to("p2", -.24), W.to("off", 0.), W.to("Z", 1.6), W.to("y", .2), run_time=.8); self.play(W.to("p1", 0.), W.to("p2", 0.), run_time=.25); W.hits.append((W.time, 0, 1.4)); self.play(W.to("l0", 1.), run_time=.2); self.play(W.to("l0", 0.), run_time=.6)
        # ---- the first vote: from one of the fifteen
        self.on("b1", "50", d=-.5); W.set(even=1., v2=0.); W.v["by"].set_value(3.3); W.v["bh"].set_value(.9); C.set(go=0., h=1.3, y=-3.45, come=1.05); self.play(W.to("bar", 1.), W.to("y", .55), W.to("Z", 1.3), C.to("a", 1.), FadeIn(il), run_time=.45); o = [label("short 50%", -3.3, 3.3 - .0045 * 56, 56, INK, "BOLD").set_z_index(8), label("longer 50%", 3.3, 3.3 - .0045 * 56, 56, PENCIL, "BOLD").set_z_index(8)]; self.play(*[FadeIn(q) for q in o], run_time=.3)
        self.on("b1", "1", d=-.9); self.play(C.to("dim", 1.), run_time=.3); C.cast(W, 11, 1, 0., 1.0); vt = label("a vote for the longer one", 0, -1.95, 52, GOLD, "BOLD"); self.play(FadeIn(vt), run_time=.3); self.on("b1", "half", 0, d=-.2)
        half = RoundedRectangle(width=6.6, height=.98, corner_radius=.16, stroke_color=GOLD, stroke_width=11).move_to([-3.3, 3.3, 0]).set_z_index(9); self.play(Create(half), run_time=.5); hf = label("½", 0, 1.75, 96, GOLD, "BOLD"); self.on("b1", "push", d=-.5); self.play(TransformFromCopy(half, hf), run_time=.5)
        # a push of one half moves a bead by half a point
        st = .5 * W["u"] * W["Z"]; self.on("b1", "winner", d=-.1); self.play(FadeOut(hf), run_time=.15); W.kicks.append((W.time, self.real(self.T["c1"]) - self.renderer.time - .45, 1, .5 * PU, 1)); hr, hl = label("½", 5.5, 1.8, 80, GOLD, "BOLD"), label("½", -5.5, 1.8, 80, GOLD, "BOLD"); self.play(FadeIn(hr), W.to("p1", .5), W.to("l1", 1.), run_time=.55)
        W.v["k1"].set_value(0.); n1, n0 = label("longer", st, -1.2, 50, INK, "BOLD"), label("short", -st, -1.2, 50, INK, "BOLD"); self.play(FadeIn(n1), W.to("l1", 0.), run_time=.25); self.on("b1", "loser", d=-.1); W.kicks.append((W.time, self.real(self.T["c1"]) - self.renderer.time - .45, 0, -.5 * PU, 1)); self.play(FadeIn(hl), W.to("p0", -.5), run_time=.55); self.play(FadeIn(n0), run_time=.2)
        self.on("b1", "blame", d=-.4); bl = label("blame: the share on the wrong side", 0, -1.95, 52, GOLD, "BOLD"); self.play(FadeOut(vt), run_time=.15); self.play(FadeIn(bl), run_time=.3); self.on("b1", "wrong", 1, d=-.3); self.play(Indicate(half, color=GOLD, scale_factor=1.03), run_time=.6)
        # ---- the gap has reached two. An expected vote, from close by
        self.until(self.T["c1"] - .1); self.play(*[FadeOut(m) for m in (half, *o, bl, hr, hl, n0, n1)], C.to("a", 0.), run_time=.35); C.set(go=0.); C.left = (3, 7, 12); C.set(go=15., h=1.05); fs, fl = W.flag(0, SHORT, -1.42, 40), W.flag(1, LONG, -1.42, 40); W.set(bdy=1.02)
        self.play(W.to("even", 0.), W.to("p0", -1.), W.to("p1", 1.), W.to("Z", 1.2), W.to("y", .75), W.to("k0", 1.), W.to("k1", 1.), W.to("br", 1.), FadeIn(fs), FadeIn(fl), C.to("dim", 0.), C.to("a", 1.), run_time=.7); gp = label("a gap of 2", 0, 2.12, 54, GOLD, "BOLD"); o = [bartext("20%", "l", W, 56), bartext("80%", "r", W, 56)]; self.play(FadeIn(gp), *[FadeIn(q) for q in o], run_time=.3)
        self.on("c1", "wins", 0, d=-.75); C.cast(W, 9, 1, 0., .7, s=.45); self.play(W.to("Z", 1.5), W.to("cx", 1.9), W.to("y", 1.35), W.to("br", 0.), FadeOut(gp), C.to("dim", 1.), run_time=.6); self.wait(.1); self.play(W.to("p1", 1.05), W.to("p0", -1.05), run_time=.3)
        self.on("c1", "push", 0, d=-.6); self.play(W.to("Z", 1.2), W.to("cx", 0.), W.to("y", .75), W.to("p1", 1.), W.to("p0", -1.), run_time=.55); W.kicks.append((W.time, self.left("c1", "short") - .1, 1, .2 * PU, 0)); s2 = label("0.2", 5.95, 1.88, 80, INK, "BOLD"); self.on("c1", "0", 0, d=-.1); self.play(FadeIn(s2), run_time=.25)
        # ---- an upset
        self.on("c1", "short", d=-.35); C.cast(W, 7, 0, 0., .75, s=1.); self.play(FadeOut(s2), W.to("Z", 1.5), W.to("cx", -1.9), W.to("y", 1.35), run_time=.6); self.wait(.15); fsh = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=GOLD, fill_opacity=.14).set_z_index(18); self.add(fsh); self.play(FadeOut(fsh), W.to("ring", 1.), W.to("p1", .8), W.to("p0", -.8), run_time=.35); self.play(W.to("ring", 0.), run_time=.55)
        self.play(W.to("Z", 1.2), W.to("cx", 0.), W.to("y", .75), W.to("p1", 1.), W.to("p0", -1.), run_time=.6); self.on("c1", "1", 1, d=-.2); self.play(Indicate(o[0], color=GOLD, scale_factor=1.35), run_time=.6); self.on("c1", "other", d=-.4); W.kicks.append((W.time, self.real(self.T["c2"]) - self.renderer.time - .1, 1, -.8 * PU, 1)); s8 = label("0.8", -2.4, 1.75, 96, GOLD, "BOLD"); self.on("c1", "0", 1, d=-.1); self.play(FadeIn(s8, scale=1.2), run_time=.3)
        # ---- twelve against three, across the whole frame
        self.until(self.T["c2"] - .05); self.play(FadeOut(s8), FadeOut(fs), FadeOut(fl), *[FadeOut(q) for q in o], W.to("bar", 0.), W.to("k0", 0.), W.to("k1", 0.), W.to("p1", 1.), W.to("p0", -1.), W.to("Z", 1.), W.to("y", 2.35), C.to("a", 0.), FadeOut(il), run_time=.55); nb = [label("short", -2.9, 3.33, 46, SOFT, "BOLD"), label("longer", 2.9, 3.33, 46, INK, "BOLD")]; R = Painted(rows, a=1., n=0., m=0., meet=0.); self.add(R); a12 = label("12 votes", -4.95, .45, 60, INK, "BOLD"); a3 = label("3 votes", 4.95, -3.5, 58, GOLD, "BOLD"); self.play(*[FadeIn(q) for q in nb], run_time=.2)
        self.on("c2", "12", d=-.1); self.play(FadeIn(a12), R.to("n", 1.), run_time=.35); self.on("c2", "3", d=-.1); self.play(FadeIn(a3), R.to("m", 1.), run_time=.35); q = label("?", 0, 2.8, 92, GOLD, "BOLD"); self.on("c2", "where", d=-.1); self.play(FadeIn(q), W.to("l0", 1.), W.to("l1", 1.), run_time=.3)
        while self.renderer.time < self.real(self.T["d1"]) - 1.5:
            for z in (1.12, .88): self.play(W.to("p1", z), W.to("p0", -z), run_time=.42)
        self.play(W.to("p1", 1.), W.to("p0", -1.), run_time=.3); self.until(self.T["d1"] - .2); self.play(FadeOut(q), W.to("l0", 0.), W.to("l1", 0.), run_time=.25)
        self.on("d1", "12", d=-.1); self.play(R.to("n", 12.), run_time=1.8, rate_func=linear); b2 = label("12 × 0.2 = 2.4", 1.4, .45, 72, INK, "BOLD"); self.on("d1", "2", 1, d=-.2); self.play(FadeIn(b2), run_time=.25); self.on("d1", "3", d=-.1); self.play(R.to("m", 3.), run_time=1.3, rate_func=linear); b3 = label("3 × 0.8 = 2.4", -1.2, -3.5, 66, GOLD, "BOLD"); self.on("d1", "2", 2, d=-.2); self.play(FadeIn(b3), run_time=.25)
        self.on("d1", "cancel", d=-.55); self.play(R.to("meet", 3.), run_time=1.8, rate_func=linear); W.set(by=-1.35, bh=.95, bdy=-.95); C.set(dim=0., h=1.35); gp = label("2 points", 0, .48, 62, GOLD, "BOLD")
        self.play(*[FadeOut(m) for m in (a12, a3, b2, b3)], R.to("a", 0.), W.to("bar", 1.), W.to("br", 1.), C.to("a", 1.), FadeIn(gp), FadeIn(il), run_time=.45); self.remove(R); o = [bartext("20%", "l", W, 60), bartext("80%", "r", W, 66)]; self.play(*[FadeIn(x) for x in o], C.to("l0", 1.), C.to("l1", 1.), run_time=.4); self.play(C.to("l0", 0.), C.to("l1", 0.), W.to("ring", .7), run_time=.4); self.play(W.to("ring", 0.), run_time=.6)
        # ---- all thirty votes, from the start: the script's own path, at the true places
        self.until(self.T["d2"] - .5); W.kicks.clear(); W.balls.clear(); W.hits.clear(); self.play(*[FadeOut(m) for m in (gp, *o, *nb)], W.to("bar", 0.), W.to("br", 0.), W.to("p0", 0.), W.to("p1", 0.), W.to("v2", 1.), W.to("y", .6), W.to("Z", 1.15), run_time=.45)
        dur, n = 2.5, len(PATH) - 1; end = (-1 / 3, 5 / 3, -4 / 3)
        def run(m, f):
            k = f * n; i = min(int(k), n - 1); late = sm((f - .55) / .45)
            for j in range(3): x = PATH[i][j] + (PATH[i + 1][j] - PATH[i][j]) * (k - i); W.v[f"p{j}"].set_value(x * (1 - late) + end[j] * late)
        for k in range(24): C.cast(W, (k * 7) % 15, k % 3, .085 * k, .5, s=.22)
        self.play(UpdateFromAlphaFunc(ValueTracker(0.), run, rate_func=lambda t: 1 - (1 - t) ** 1.7), run_time=dur)
        W.fl.clear(); W.set(k0=0., k1=0., k2=0.); fs, fl, fd = W.flag(0, SHORT, 1.62, 42), W.flag(1, LONG, 1.62, 42), W.flag(2, DONE, 1.62, 42); self.play(*[W.to(f"k{j}", 1.) for j in range(3)], *[FadeIn(f) for f in (fs, fl, fd)], W.to("Z", 1.), W.to("y", 1.3), W.to("off", 3.2 / 3 - 1.9), run_time=.6)
        # ---- which numbers? slide the wire until the short answer is at 0
        M = W.marks(range(-4, 5), zero=W["off"] - 3.2 / 3); W.v["ma"].set_value(0.); self.add(M); self.play(W.to("ma", 1.), W.to("mo", W.x(0)), run_time=.6)
        # ---- never compared: thirty people, and none of them for this pair
        self.on("e1", "nobody", d=-.3); N = Painted(nobody, a=0., live=False); self.add(N); self.play(C.to("a", 0.), N.to("a", 1.), W.to("v0", .3), fs.animate.set_opacity(.3), W.to("k0", 0.), run_time=.4); self.on("e1", "compared", d=0); W.pair = (2, 1); W.set(bdy=-2.0); nc = label("never compared", (W.x(2) + W.x(1)) / 2, -1.4, 66, SOFT, "BOLD"); self.play(FadeIn(nc), W.to("l1", 1.), W.to("l2", 1.), run_time=.3)
        self.on("e1", "what", d=-.1); qq = label("?", nc.get_x(), -2.0, 112, GOLD, "BOLD"); self.play(FadeOut(nc), W.to("br", 1.), run_time=.25); self.play(FadeIn(qq), run_time=.25); self.wait(.6)
        while self.renderer.time < self.real(self.T["f1"]) - .9: self.play(qq.animate.scale(1.18), run_time=.4); self.play(qq.animate.scale(1 / 1.18), run_time=.4)
        self.on("f1", "3", d=-.2); g3 = label("3 points", qq.get_x(), -1.45, 58, GOLD, "BOLD"); self.play(FadeOut(qq), N.to("a", 0.), run_time=.15); self.play(FadeIn(g3), run_time=.2); self.remove(N); W.set(by=-2.33, bh=.95); self.on("f1", "8", d=-.4); self.play(W.to("bar", 1.), run_time=.3); o = [bartext("1", "l", W, 66), bartext("8", "r", W, 72)]; self.play(*[FadeIn(q) for q in o], run_time=.25); self.on("f1", "bet", d=-.2); bet = label("the bet: one number is enough", 0, -3.52, 46, GOLD, "BOLD"); self.play(FadeIn(bet), run_time=.4)
        # ---- 1952, and chess
        self.until(self.T["g1"] - .1); V_ = veil(.90, 24); page = VGroup(sheet(12.6, 6.8).move_to([0, 0, 0]), label("Rank Analysis of", 0, 1.95, 66, PENCIL, "BOLD"), label("Incomplete Block Designs", 0, 1.0, 66, PENCIL, "BOLD"), label("Ralph A. Bradley and Milton E. Terry", 0, -.25, 48, PENCIL, "SEMIBOLD"), label("Biometrika, 1952", 0, -1.1, 44, "#5C584C"), ink_lines(10.2, 4, .34).move_to([0, -2.3, 0])).set_z_index(26)
        self.play(FadeIn(V_), FadeIn(page, shift=UP * .3), run_time=.45); hl = highlight(page[3], GOLD, .7).set_z_index(26); page[3].set_z_index(27); self.on("g1", "2", d=-.1); self.add(hl); self.play(swipe(hl), run_time=.6)
        self.on("g1", "usual", d=-.3); Y = Painted(curve, a=0., n=0., z=25); self.add(Y); M1 = VGroup(*[label(str(k), 1.9 * k, -2.75, 64, SOFT, "BOLD") for k in range(-2, 4)]).set_z_index(26); pc = VGroup(*[label(s, -6.02, y, 44, SOFT, "BOLD") for s, y in (("100%", 2.17), ("50%", .07))]).set_z_index(26); hd = label("chance to win, by gap", 0, 3.15, 60, INK, "BOLD").set_z_index(26); self.play(FadeOut(page), FadeOut(hl), V_.animate.set_opacity(1.), Y.to("a", 1.), FadeIn(M1), FadeIn(pc), FadeIn(hd), run_time=.45); self.play(Y.to("n", 1.), run_time=1.0)
        self.on("g1", "different", d=-.2); M2 = VGroup(*[label(str(120 * k), 1.9 * k, -2.75, 52, GOLD, "BOLD") for k in range(-2, 4)]).set_z_index(26); h2 = label("the same curve in chess", 0, 3.15, 60, GOLD, "BOLD").set_z_index(26); self.play(FadeOut(M1), FadeOut(hd), run_time=.2); self.play(FadeIn(M2), FadeIn(h2), run_time=.3); un = label("rating points ahead (about)", 0, -3.55, 46, SOFT, "BOLD").set_z_index(26); self.play(FadeIn(un), run_time=.3); self.on("g1", "120", d=-.2); self.play(Indicate(M2[3], color=GOLD, scale_factor=1.35), run_time=.7); self.finish(END)
