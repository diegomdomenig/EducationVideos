"""7.10, scene 7: does it pay? Qwen, more than ten experts, Cambridge's four ways, and what isn't settled."""
from kit import *

T = dict(a1=0.5, a2=9.5, b1=18.5, b2=24.6, c1=34.4, c2=41.0, d1=49.4, d2=57.0, e1=66.4, e2=75.4)
END = 84.9
MUSIC = [(0, .5), (18, .4), (34, .3), (52, .4), (64, .3)]


def columns(m, c, v):
    """A row of columns on one line. m.cols: (x, width, colour). h0, h1, ...: their heights in frame units; d..: an open part on top, whose height nobody knows, so it fades away upwards. near: the first two are still one."""
    a = v["a"]
    if a < .01: return
    S_, O_ = v.get("dx", 0.), v.get("second", 1.)
    for k, (x0, x1) in enumerate(m.lines): d = S_ if k == 0 else 0.; stroke(c, [(x0 + d, m.foot), (x1 + d, m.foot)], .05, SOFT, a * (1 if k == 0 else O_))
    for i, (x, w, col) in enumerate(m.cols):
        h, d = v[f"h{i}"], v.get(f"d{i}", 0.); j = v.get("near", 0.) if i < 2 else 0.; x += S_ if i < 2 else 0.; x += j * (1.3 - 2.6 * i); col = mixed(rgb(col), rgb(SOFT), j) if j > 0 else col
        if h > .01: bar(c, x, m.foot, w, h, col, a)
        if d > .01: y = m.foot + h; c.push_group(); rect(c, x - w / 2, y, w, d, col, .22 * a); [dashed(c, [(u, y), (u, y + d)], .07, col, a, (.2, .15)) for u in (x - w / 2, x + w / 2)]; c.pop_group_to_source(); g = cairo.LinearGradient(0, y, 0, y + d); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(.35, 0, 0, 0, .8); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.mask(g)
class Columns(Painted):
    def __init__(self, cols, lines, foot=-2.3, **v):
        self.cols, self.lines, self.foot = cols, lines, foot; super().__init__(columns, live=False, **(dict(a=1.) | {f"h{i}": 0. for i in range(len(cols))} | v))


def experts(m, c, v):
    """Twelve experts, each practising its own subject for a score, and then all of them teaching one student. up: how many are there. score: coins drop. join: their light reaches the student."""
    a = v["a"]
    if a < .01: return
    t = m.time; sx, sy = 0., -2.0; pos = []
    for k in range(12): z = np.pi * (1.02 - 1.04 * k / 11); pos.append((6.1 * np.cos(z), -1.75 + 4.35 * np.sin(z) ** .8 if np.sin(z) > 0 else -1.75))
    for k, (x, y) in enumerate(pos):
        q = clip01(v["up"] - k)
        if q < .01: continue
        j = clip01(v["join"] * 2.4 - .11 * k)
        if j > .01:
            p, e = np.array([x, y]), np.array([sx, sy]); s = np.linspace(.13, .13 + .67 * j, 24); mid = mixed(p, e, .5) + np.array([0, .5]); P = [(1 - u) ** 2 * p + 2 * u * (1 - u) * mid + u * u * e for u in s]; stroke(c, P, .20, GOLD, .13 * a); stroke(c, P, .06, GOLD, .65 * a)
            for h in range(3): u = .13 + .67 * ((t * .35 + h / 3 + .07 * k) % 1); u < s[-1] and disc(c, *((1 - u) ** 2 * p + 2 * u * (1 - u) * mid + u * u * e), .075, "#FFF6D0", a)
        tower(c, x, y, .95, t + k, a * q, 3, .30); f = (t * .55 + .31 * k) % 1
        if v["score"] > .01 and x < 9: coin(c, x + .62, y + .75 - .5 * f, .15, a * q * v["score"] * np.sin(np.pi * f))
    if v["join"] > .01: glow(c, sx, sy, 2.6 * v["join"], GOLD, .5 * v["join"] * a)
    tower(c, sx, sy, 2.1, t, a * v["student"], 3)


def four(m, c, v):
    """The four combinations: who writes the page, and which way round it is measured. n: how many are lit."""
    a = v["a"]
    if a < .01: return
    for i, (x, y) in enumerate(((-1.95, 1.15), (4.05, 1.15), (-1.95, -2.0), (4.05, -2.0))):
        q = clip01(v["n"] - i); box(c, x, y, 5.7, 2.9, .18, mixed(rgb("#10131C"), rgb("#1E2536"), q), a, mixed(rgb(EDGE), rgb(INK), q), .045); col = INK if x < 0 else GOLD
        person(c, x - 1.7, y - 1.05, 1.9 if x < 0 else 2.3, col, a * (.25 + .75 * q)); page(c, x + .9, y - .02, 1.75, 2.25, 6, a * (.25 + .75 * q), i, 0.)


COUNT = [("3", -4.7), ("5", -2.9), ("7", -1.1)]
def puzzle(m, c, v):
    """Countdown with three numbers, then a fourth."""
    a = v["a"]
    if a < .01: return
    for k, x in enumerate((-6.05, -4.45, -2.85, -1.25)):
        q = 1. if k < 3 else v["fourth"]; y = .15 + (1 - q) * 4
        if q > .01: box(c, x, y, 1.45, 1.9, .16, NODE, a, GOLD if k == 3 else INK, .07)
def lanes_(m, c, v):
    """A short stretch of road, and a long one that runs off into the dark."""
    a = v["a"]
    if a < .01: return
    space(c, m.time, a); t = m.time
    for y, x1, o in ((1.35, -2.4, v["short"]), (-2.0, 7.4, v["long"])):
        o *= a
        if o < .01: continue
        X = np.linspace(-6.4, x1, 90); Y = y + (.32 * np.sin(.9 * (X + 6.4)) if x1 > 0 else 0 * X); rect_ = lambda dy: list(zip(X, Y + dy)); c.push_group(); ink(c, "#55486B", 1); c.move_to(X[0], Y[0] - .55); [c.line_to(*p) for p in rect_(-.55)]; [c.line_to(*p) for p in rect_(-.78)[::-1]]; c.close_path(); c.fill()
        ink(c, "#2A3145", 1); c.move_to(X[0], Y[0] + .55); [c.line_to(*p) for p in rect_(.55)]; [c.line_to(*p) for p in rect_(-.55)[::-1]]; c.close_path(); c.fill(); stroke(c, rect_(.55), .06, INK, 1); stroke(c, rect_(-.55), .06, INK, 1)
        if x1 < 0:
            for i in range(4):
                for j in range(2): rect(c, x1 - .3 + .15 * j, y - .55 + .275 * i, .15, .275, INK if (i + j) % 2 else "#12141C", 1)
            u = -5.9 + 2.6 * v["drive1"]; kart_top(c, u, y, 0, 1.0)
        else:
            u = -5.9 + 7.6 * v["drive2"]; w = v["drive2"]; f = lambda s: np.interp(s, X, Y) + .33 * np.sin(2.1 * (s + 5.9)) * np.clip((s + 5.9) / 5, 0, 1); S = np.linspace(-5.9, u, 60); w > .02 and stroke(c, [(s, f(s)) for s in S], .06, ORANGE, .8); kart_top(c, u, float(f(u)), float(np.arctan2(f(u + .05) - f(u - .05), .1)), 1.0)
        c.pop_group_to_source()
        if x1 > 0: g = cairo.LinearGradient(1.2, 0, 6.6, 0); g.add_color_stop_rgba(0, 0, 0, 0, o); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.mask(g)
        else: c.paint_with_alpha(o)


class Ten(VoiceScene):
    T, sid = T, "s07_ten"
    def construct(self):
        K, FT = .055, -2.2; C = Columns([(-5.3, 1.7, SOFT), (-2.7, 1.7, GOLD), (2.2, 1.7, SOFT), (5.4, 1.7, GOLD)], [(-6.6, -1.4), (.9, 6.7)], FT, dx=4., second=0., near=1.); src = source("Qwen3 report 2025, Table 21 · AIME 2024"); top = lambda x, h, s, col, size=54: big(s, x, FT + h + .2, size, col)
        val = lambda P, k: P.v[k].get_value(); num_ = lambda P, i, k, x, f, size, col, sign="": live(lambda: f"{val(P, f'h{i}') / k:.0f}{sign}", x, lambda: f + val(P, f"h{i}") + .2, size, col, "BOLD", all=[f"{n}{sign}" for n in range(77)])
        ha, hb = big("maths contest, % right", -4.0, 3.3, 36), big("computing, GPU-hours", 3.8, 3.3, 36); n1 = VGroup(big("with a", -5.3, FT - .55, 28, SOFT), big("score", -5.3, FT - .95, 28, SOFT)); n2 = VGroup(big("with a", -2.7, FT - .55, 28, GOLD), big("teacher", -2.7, FT - .95, 28, GOLD)); n3, n4 = n1.copy().shift(RIGHT * 7.5), n2.copy().shift(RIGHT * 8.1); VGroup(ha, n1, n2).shift(RIGHT * 4)
        O = Cabin(teacher=1., lamp=1., talk=1.); self.add(O); self.play(FadeIn(O), run_time=.35); self.on("a1", "took", d=-.35); v0 = num_(C, 0, K, lambda: -5.3 + val(C, "dx") + 1.3 * val(C, "near"), FT, 54, INK); v1 = num_(C, 1, K, lambda: -2.7 + val(C, "dx") - 1.3 * val(C, "near"), FT, 54, GOLD); self.swap([O], [C], .4, [ha, src]); self.add(v0); n0 = big("after a teacher’s pages", 0, FT - .6, 32, SOFT); up = self.left("a1", "pages", d=.2); self.play(C.to("h0", 55 * K, rate_func=smooth), C.to("h1", 55 * K, rate_func=smooth), Succession(Wait(self.left("a1", "studied")), FadeIn(n0, run_time=.4)), run_time=up)
        self.on("a1", "further", d=-.1); self.play(FadeOut(n0), run_time=.2); self.play(C.to("near", 0.), FadeIn(n1), FadeIn(n2), run_time=.6); self.play(FadeIn(v1), run_time=.25)
        self.on("a2", "took", d=-.1); self.play(C.to("h0", 67.6 * K), run_time=self.left("a2", "68", d=.15)); self.on("a2", "teacher", d=0.); self.play(C.to("h1", 74.4 * K), run_time=self.left("a2", "74", d=.15))
        self.play(C.to("dx", 0.), *[x.animate.shift(LEFT * 4) for x in (ha, n1, n2)], run_time=.5); H = 3.6; self.play(FadeIn(hb), FadeIn(n3), FadeIn(n4), C.to("second", 1.), C.to("h2", H), C.to("h3", H * 1800 / 17920), run_time=.7); u2, u3 = top(2.2, H, "17,920", INK, 44), top(5.4, H / 10, "1,800", GOLD, 44); self.play(FadeIn(u2), FadeIn(u3), run_time=.3)
        self.on("b1", "somebody", d=-.2); C.v["d3"] = ValueTracker(0.); self.play(C.to("d3", 4.1), FadeOut(u3), run_time=.9); qq = VGroup(big("the teacher’s", 5.4, 2.35, 29, GOLD), big("own training?", 5.4, 1.92, 29, GOLD)); u4 = big("1,800", 5.4, FT + .08, 25, PENCIL); self.play(FadeIn(qq), FadeIn(u4), run_time=.35)
        E_ = Painted(experts, a=1., up=0., score=0., join=0., student=0.); s2 = source("DeepSeek-V4 2026. Kimi K3 and Nemotron 3 Ultra do much the same"); tg = tag("drawing: illustration"); self.until(self.T["b2"] - .15); self.swap([C, ha, hb, n1, n2, n3, n4, v0, v1, u2, qq, u4, src], [E_], .5, [s2, tg])
        e1 = big("more than ten experts", 0, .25, 48); self.play(E_.to("up", 12., rate_func=linear), run_time=1.7); self.play(FadeIn(e1), run_time=.4); self.on("b2", "practicing", d=-.2); self.play(E_.to("score", 1.), run_time=.4); self.on("b2", "all", d=-.3); self.play(E_.to("student", 1.), E_.to("score", 0.), FadeOut(e1), run_time=.4); self.play(E_.to("join", 1.), run_time=1.4)
        F = Painted(four, live=False, a=1., n=0.); f1, f2 = big("the student’s page", -1.95, 2.95, 38), big("the teacher’s page", 4.05, 2.95, 38, GOLD); f3 = VGroup(left(["a mark", "like ours"], -6.9, 1.2, 28, .48, INK, "BOLD"), left(["the other", "way round"], -6.9, -1.95, 28, .48, INK, "BOLD")); s3 = source("Piskorz et al. 2026, Figure 1"); self.until(self.T["c1"] - .1); self.swap([E_, s2, tg], [F], .5, [f1, f2, f3, s3]); self.on("c1", "tried", d=-.2); self.play(F.to("n", 4., rate_func=linear), run_time=1.8)
        K2, F2 = .057, -2.15; G = Columns([(-5.35, 2.3, INK), (-2.55, 2.3, GOLD), (2.55, 2.3, INK), (5.35, 2.3, GOLD)], [(-6.8, -1.1), (1.1, 6.8)], F2, dx=3.95, second=0.); nm = lambda i, x, col: num_(G, i, K2, (lambda: x + val(G, "dx")) if i < 2 else x, F2, 64, col, "%")
        g1 = VGroup(big("own", -5.35, F2 - .58, 42), big("teacher’s", -2.55, F2 - .58, 42, GOLD)); g2 = g1.copy().shift(RIGHT * 7.9); r1, r2 = big("a mark like ours", -3.95, 3.35, 40), big("ready for everything", 3.95, 3.35, 40); j1, j2 = big("reverse KL", -3.95, F2 - 1.12, 30, SOFT), big("forward KL", 3.95, F2 - 1.12, 30, SOFT); VGroup(g1, r1, j1).shift(RIGHT * 3.95)
        self.until(self.T["c2"] - .1); self.swap([F, f1, f2, f3], [G], .45, [g1, r1, j1]); a1 = nm(0, -5.35, INK); self.on("c2", "mark", d=0.); self.add(a1); self.play(G.to("h0", 72 * K2), run_time=self.left("c2", "72", d=.2)); a2 = nm(1, -2.55, GOLD); self.on("c2", "pages", d=0.); self.add(a2); self.play(G.to("h1", 49 * K2), run_time=self.left("c2", "49", d=.2))
        self.until(self.T["d1"] - .1); self.play(G.to("dx", 0.), *[x.animate.shift(LEFT * 3.95) for x in (g1, r1, j1)], run_time=.7); self.play(G.to("second", 1.), FadeIn(g2), FadeIn(r2), FadeIn(j2), run_time=.4); a3 = nm(2, 2.55, INK); self.on("d1", "so", d=-.2); self.add(a3); self.play(G.to("h2", 72 * K2), run_time=1.6); a4 = nm(3, 5.35, GOLD); self.on("d1", "teacher", d=0.); self.add(a4); self.play(G.to("h3", 73 * K2), run_time=self.left("d1", "did", d=.1)); self.on("d1", "well", d=-.3); self.play(Swell(a3), Swell(a4), run_time=.7)
        X_ = Columns([(-5.3, 2.0, INK), (-2.7, 2.0, GOLD), (2.5, 2.0, INK), (5.1, 2.0, GOLD)], [(-6.6, -1.4), (1.2, 6.4)], FT); s4 = source("Xie et al. 2026"); x1, x2 = big("result", -4.0, 3.3, 40), big("computing", 3.8, 3.3, 40); two = lambda a, x, col: VGroup(big(a, x, FT - .55, 36, col), big("pages", x, FT - 1.02, 36, col)); y1 = VGroup(two("own", -5.3, INK), two("teachers’", -2.7, GOLD)); y2 = y1.copy().shift(RIGHT * 7.8); tg2 = tag("columns: illustration")
        self.until(self.T["d2"] - .1); self.swap([G, g1, g2, r1, r2, j1, j2, a1, a2, a3, a4, s3], [X_], .5, [x1, x2, y1, y2, s4, tg2]); self.play(X_.to("h0", 4.0), run_time=self.left("d2", "merged")); self.on("d2", "nothing", d=-.1); self.play(X_.to("h1", 4.0), run_time=self.left("d2", "just", d=-.1)); eq = big("nearly the same", -4.0, FT + 4.3, 38); self.play(FadeIn(eq), run_time=.3); self.on("d2", "for", d=-.1); self.play(X_.to("h2", 4.1), X_.to("h3", 4.1 / 14.8), run_time=.8); z1, z2 = big("15", 2.5, FT + 4.3, 60), big("1", 5.1, FT + .48, 60, GOLD); self.play(FadeIn(z1), FadeIn(z2), run_time=.25)
        U_ = Painted(puzzle, live=False, a=1., fourth=0., z=-4); Y_ = Columns([(2.5, 2.3, INK), (5.4, 2.3, GOLD)], [(1.1, 6.8)], FT); Y_.set(h0=2.9, h1=2.9); num = VGroup(*[big(s, x, -.18, 80) for s, x in zip("257", (-6.05, -4.45, -2.85))]); s5 = source("Piskorz et al. 2026, Figure 5"); y3 = VGroup(big("own pages", 2.45, FT - .62, 36), big("teacher’s", 5.4, FT - .62, 36, GOLD)); p0 = big("Countdown", -3.65, 1.95, 50)
        self.until(self.T["e1"] - .1); self.swap([X_, x1, x2, y1, y2, eq, z1, z2, s4], [U_, Y_], .5, [num, s5, y3, p0]); self.on("e1", "harder", d=-.2); n9 = big("9", -1.25, -.18, 80, GOLD); self.play(U_.to("fourth", 1.), run_time=.5); self.play(FadeIn(n9), Y_.to("h0", 4.5), Y_.to("h1", 2.5), run_time=.8); pl = VGroup(big("10 to 15 points", 3.4, 3.1, 44, GOLD), big("more", 3.4, 2.57, 44, GOLD)); self.play(FadeIn(pl), run_time=.3)
        Z = Painted(lanes_, a=1., short=1., long=0., drive1=0., drive2=0.); tg = tag(); s6 = source("Piskorz et al. 2026, p. 9"); self.until(self.T["e2"] - .1); self.swap([U_, Y_, num, n9, pl, s5, y3, p0, tg2], [Z], .5, [tg, s6]); l1 = left(["94 to 135 tokens", "on average"], -1.7, 1.45, 42, .62, INK, "BOLD"); self.on("e2", "short", d=-.4); self.play(FadeIn(l1), Z.to("drive1", 1.), run_time=1.6)
        self.on("e2", "longer", d=-.5); self.play(Z.to("long", 1.), run_time=.4); self.play(Z.to("drive2", 1., rate_func=linear), run_time=3.); qe = big("?", 5.4, -2.45, 150, GOLD); self.play(FadeIn(qe, scale=1.3), run_time=.4); self.finish(END)
