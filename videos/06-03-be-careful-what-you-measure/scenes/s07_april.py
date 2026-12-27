"""6.3, scene 7: votes that lean, three days in April 2025, and one line that nobody could measure."""
from kit import *

T = dict(a1=0.4, b1=18.7, c1=34.6, d1=48.1, e1=61.5)
END = 71.1
MUSIC = [(0, .3), (18, .5), (34, .4), (47, .4), (58, .15), (61, .4), (70, .3)]
BALL = np.random.default_rng(5).permutation(9); PX = [-5.6 + 1.4 * i for i in range(9)]
def crowd(m, c, v):
    t = m.time; shape(c, [(-.35, 4.2), (.35, 4.2), (7.4, -4), (-7.4, -4)], "#FFF1C2", .05)
    for i in range(9):
        s = i in (2, 5, 7) or (v["hard"] > .5 and i == 4); person(c, PX[i], -3.3, 1.75, "#AEB6C8", 1.); f = float(np.clip(v["vote"] * 5 - .4 * i, 0, 1)); g = V2(3.4 if s else -3.4, .15) + V2(((i * 37) % 5 - 2) * .42, -.35 * ((i * 13) % 2))
        u = float(np.clip(v["up"] * 5 - .4 * i, 0, 1))
        if u > .01 and f <= 0: light(c, PX[i], -1.3 + .06 * np.sin(2.5 * t + i), .17 * u, REDDISH if s else INK, u)
        if f > 0: q = mixed(V2(PX[i], -1.3), g, ease(0, 1, f)) + V2(0, 1.1 * np.sin(np.pi * f)); light(c, *q, .17, REDDISH if s else INK, 1.)
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)


DAYS = {24: "Thu", 25: "Fri", 26: "Sat", 27: "Sun", 28: "Mon"}
def calendar(m, c, v):
    for i in range(5):
        x = -5.4 + 2.7 * i; on = v["d25"] if i == 1 else v["d28"] if i == 4 else 0.; glow(c, x, .35, 1.9, GOLD if i == 1 else WRONG, .45 * on); box(c, x, .35, 2.3, 2.6, .16, mixed(rgb("#D8D1C0"), rgb("#FFF6DC"), on), .55 + .45 * on); box(c, x, 1.36, 2.3, .58, .14, WRONG if i == 4 and on > .5 else "#6B7488", 1.)
    if v["arc"] > .01: X = [V2(-2.7 + 8.1 * u, 1.85 + 1.0 * np.sin(np.pi * u)) for u in np.linspace(0, v["arc"], 50)]; stroke(c, X, .09, INK); v["arc"] > .98 and arrow(c, X[-6], X[-1], .09, INK, 1., .36)


def thumb(c, x, y, s, up=True, a=1., col=GOLD):
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(s, s if up else -s); box(c, -.52, -.18, .24, .72, .05, SOFT, a); box(c, .08, -.20, .84, .74, .16, col, a); c.move_to(-.22, .02); c.curve_to(-.10, .30, .02, .42, .02, .80); c.curve_to(.04, 1.02, .34, .98, .34, .70); c.curve_to(.34, .48, .30, .30, .26, .10); c.close_path(); ink(c, col, a); c.fill(); [stroke(c, [(.18, -.06 - .18 * k), (.46, -.06 - .18 * k)], .025, "#8A7530", a) for k in range(3)]; c.restore()
def scales(m, c, v):
    t = m.time; tilt = .20 - .42 * v["tip"] + .012 * np.sin(2 * t); P = V2(0, 1.5); L = 3.9; ends = [P + V2(s * L * np.cos(tilt), -s * L * np.sin(tilt) * -1) for s in (-1, 1)]; ends = [P + V2(-L * np.cos(tilt), -L * np.sin(tilt)), P + V2(L * np.cos(tilt), L * np.sin(tilt))]
    stroke(c, [(0, -3.0), P], .16, SOFT); stroke(c, [(-1.5, -3.0), (1.5, -3.0)], .16, SOFT); stroke(c, ends, .15, INK); disc(c, *P, .2, INK)
    for e in ends: b = e - V2(0, 2.5); [stroke(c, [e, b + V2(s * 1.5, 0)], .035, SOFT) for s in (-1, 1)]; c.save(); c.translate(*b); c.scale(1.65, .30); ink(c, "#8A90A0"); c.arc(0, 0, 1, np.pi, 0); c.fill(); c.restore()
    b = ends[0] - V2(0, 2.5); shape(c, [b + V2(-1.05, 0), b + V2(1.05, 0), b + V2(.78, 1.28), b + V2(-.78, 1.28)], INK, 1.); box(c, b[0], b[1] + 1.42, .5, .34, .08, INK)
    b = ends[1] - V2(0, 2.5)
    for i in range(12):
        f = float(np.clip(v["thumbs"] * 7 - .5 * i, 0, 1))
        if f > .01: q = b + V2(-1.05 + .42 * (i % 6), .30 + .60 * (i // 6)); thumb(c, q[0] + 5 * (1 - f) ** 2, q[1] + 3.5 * (1 - f) ** 1.5, .48, i % 4 != 2, f, GOLD if i % 4 != 2 else "#C9A24A")
    for i in range(3):
        f = float(np.clip(v["others"] * 2.2 - .6 * i, 0, 1))
        if f > .01: q = b + V2(-.9 + .9 * i, 1.62); box(c, q[0], q[1] + 3.6 * (1 - f) ** 2, .78, .50, .08, "#C39B4A", f, GOLD, .03)
def panel(m, c, v):
    for i, y in enumerate((1.75, .10, -1.55)):
        o = v[f"p{i}"]; box(c, 0, y, 12.6, 1.42, .16, PANEL, max(.3, o), EDGE, .035); k = o if i < 2 else o * (.55 + .45 * np.sin(5 * m.time) * np.sin(3.1 * m.time)); glow(c, -5.4, y, 1.0, INK if i < 2 else WRONG, .55 * k); disc(c, -5.4, y, .32, INK if i < 2 else WRONG, .25 * o + .75 * k); i < 2 and tick(c, -5.4, y, .16, o, .075, PENCIL)
F = Frame()
def story(m, c, v):
    axes(c, F); two(c, F, "3M", v["g"], 0., 1., 0., m.time, .13); W_ = curve(F, "3M true", 1.); n = max(2, int(len(W_) * v["w"])); v["w"] > .01 and dashed(c, W_[:n], .09, SOFT, .45 + .22 * np.sin(2.3 * m.time), (.03, .24))


class April(VoiceScene):
    T, sid = T, "s07_april"
    def construct(self):
        C = Painted(crowd, vote=0., hard=0., up=0.); tg = tag(); q1, q2 = [sheet(5.4, 2.0).move_to([x, 1.95, 0]).set_z_index(8) for x in (-3.4, 3.4)]; w1, w2 = [label(w, x, 1.72, 64, PENCIL, "BOLD").set_z_index(9) for w, x in (("corrects", -3.4), ("agrees", 3.4))]; c1, c2 = Group(q1, w1), Group(q2, w2); src = source("Sharma et al. 2024"); self.play(FadeIn(C), FadeIn(tg), FadeIn(src), run_time=.4)
        self.on("a1", "votes", d=-.1); self.play(C.to("up", 1., rate_func=linear), run_time=1.6); self.on("a1", "pairs", d=-.4); self.go(FadeIn(q1, shift=DOWN * .2), FadeIn(q2, shift=DOWN * .2), t=.5); self.on("a1", "corrected", d=-.2); self.go(FadeIn(w1), t=.4); self.on("a1", "agreed", d=-.2); self.go(FadeIn(w2), t=.4); self.on("a1", "mostly", d=-.3); self.play(C.to("vote", 1., rate_func=linear), run_time=2.4); self.on("a1", "hard", d=-.2); self.play(C.to("vote", 0., rate_func=linear), run_time=.6); C.set(hard=1.); self.play(C.to("vote", 1., rate_func=linear), run_time=1.8); self.on("b1", d=-.3)
        # ---- three days
        K = Painted(calendar, d25=0., d28=0., arc=0.); nb = VGroup(*[VGroup(label(str(d), -5.4 + 2.7 * i, -.45, 96, PENCIL, "BOLD"), label(w, -5.4 + 2.7 * i, 1.24, 32, INK, "BOLD")) for i, (d, w) in enumerate(DAYS.items())]).set_z_index(3); hd = label("April 2025", 0, 3.25, 50, SOFT); s2 = source("OpenAI, 2 May 2025"); self.play(*[FadeOut(m) for m in (C, c1, c2, tg, src)], FadeIn(K), FadeIn(nb), FadeIn(hd), FadeIn(s2), run_time=.45); self.remove(C)
        self.on("b1", "update", d=-.3); u1 = label("GPT-4o update", -2.7, -1.9, 44, GOLD, "BOLD"); self.play(K.to("d25", 1.), FadeIn(u1), run_time=.5); self.on("b1", "three", d=-.2); self.play(K.to("arc", 1.), FadeOut(hd), run_time=1.); u2 = label("taken back", 4.95, -1.9, 44, REDDISH, "BOLD"); self.play(K.to("d28", 1.), FadeIn(u2), run_time=.4); self.on("b1", "noticeably", d=-.2); qt = label("“noticeably more sycophantic”", 0, -3.05, 58, INK, "BOLD"); self.go(FadeIn(qt), t=.4); self.on("c1", d=-.25)
        # ---- the scales
        S = Painted(scales, tip=0., thumbs=0., others=0.); S.set(tip=0.); self.play(*[FadeOut(m) for m in (K, nb, u1, u2, qt)], FadeIn(S), run_time=.45); self.remove(K); ml = label("main reward", -3.95, 3.15, 46, INK, "BOLD"); tl = label("thumbs up, thumbs down", 3.3, 3.15, 40, GOLD, "BOLD"); self.go(FadeIn(ml), t=.3); self.on("c1", "thumbs", d=-.4); self.play(S.to("thumbs", 1., rate_func=linear), S.to("tip", .35), FadeIn(tl), run_time=2.2); self.on("c1", "several", d=-.1); ol = label("and other changes", 3.45, 2.5, 38, SOFT); self.play(S.to("others", 1.), S.to("tip", .62), FadeIn(ol), run_time=1.6); self.on("c1", "weakened", d=-.2); self.play(S.to("tip", 1.), run_time=1.6); self.on("d1", d=-.25)
        # ---- before the launch
        N = Painted(panel, p0=0., p1=0., p2=0.); hb = label("before the launch", 0, 3.05, 54, INK, "BOLD"); self.play(*[FadeOut(m) for m in (S, ml, tl, ol)], FadeIn(N), FadeIn(hb), run_time=.45); self.remove(S); tx = [VGroup(typed([a], -4.6, y - .17, 50, 0, INK, "BOLD"), label(b, 0, y - .17, 46, k).move_to([5.9, y, 0], aligned_edge=RIGHT)) for a, b, y, k in (("tests", "looked good", 1.75, SOFT), ("a small trial", "users liked it", .10, SOFT), ("expert testers", "“slightly off”", -1.55, REDDISH))]; tx = [t.set_z_index(3) for t in tx]
        for i, w in enumerate(("tests", "few", "some")): self.on("d1", w, d=-.2); self.play(N.to(f"p{i}", 1.), FadeIn(tx[i]), run_time=.4)
        self.on("d1", "wrong", d=-.3); wc = label("later: “the wrong call”", 0, -3.2, 58, GOLD, "BOLD"); self.go(FadeIn(wc, scale=1.1), t=.4); self.on("e1", d=-.25)
        # ---- one line you can measure
        Z = Painted(story, g=.02, w=0.); ot = tag("our comparison, not OpenAI’s"); self.play(*[FadeOut(m) for m in (N, hb, *tx, wc, s2)], FadeIn(Z), FadeIn(ot), run_time=.45); self.remove(N); self.play(Z.to("g", .949, rate_func=linear), run_time=self.left("e1", "measure", d=.1, least=1.5)); g1 = label("you can measure this", .3, 2.75, 48, GOLD, "BOLD"); g1.move_to([-.9, 2.6, 0]); self.go(FadeIn(g1), t=.35); self.on("e1", "other", d=-.2); self.play(Z.to("w", 1., rate_func=linear), run_time=1.8); g2 = label("an uneasy feeling", 0, 0, 48, INK, "BOLD").move_to([-1.1, -1.75, 0]); self.go(FadeIn(g2), t=.4); self.finish(END)
