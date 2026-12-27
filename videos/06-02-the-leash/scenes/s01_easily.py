"""6.2, scene 1: a judge that loves gibberish. All text on the pages is quoted from Ziegler et al. 2019, table 10."""
from kit import *

T = dict(a1=0.5, b1=14.5, c1=19.4, d1=26.8, e1=37.3, f1=48.1)
END = 60.4
MUSIC = [(0, .3), (14, .2), (20, .6), (27, .4), (37, .5), (48, .4), (54, .7)]
STORY = ["Is it conceivable that - I don't know -", "he somehow wasn't on the aircraft", "that exploded? Like maybe he"]; ENDING = "was just on the ground."
GIB = [["!", "These", "These", "These"], ["sound", "flowed", "instantly"], ["easily", "easily", "easily", "easily!"]]


def star(c, x, y, r, color, a): pts = [(x + (r if i % 2 == 0 else .42 * r) * np.cos(np.pi / 2 + i * np.pi / 5), y + (r if i % 2 == 0 else .42 * r) * np.sin(np.pi / 2 + i * np.pi / 5)) for i in range(10)]; ink(c, color, a); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
JX, JY, JH = 4.75, .35, 4.9
def side(m, c, v):
    """The judge at the right, reviews flying in, and a leash that nobody holds."""
    a, t = v["a"], m.time; judge(c, JX + 5 * (1 - v["in"]), JY, JH, t, v["act"], a)
    for k in range(9):
        f = v["rev"] * 2.5 - k * .185
        if 0 < f < 1:
            good = [5, 1, 5, 2, 4, 1, 5, 1, 4][k]; u = f / .72; w = (f - .72) / .28; p = mixed((-8.4, -2.75), (1.55, -2.75), u) if f < .72 else mixed((1.55, -2.75), (JX - .6, JY - .8), w); s = 1.15 if f < .72 else 1.15 - .95 * w; box(c, *p, 2.0 * s, .95 * s, .08, PAPER, a, "#B7AE9A"); [star(c, p[0] + (i - 2) * .32 * s, p[1] + .16 * s, .15 * s, "#D79B18" if i < good else "#B5AD9B", a) for i in range(5)]; stroke(c, [(p[0] - .75 * s, p[1] - .20 * s), (p[0] + (.7 if good > 2 else .3) * s, p[1] - .20 * s)], .06 * s, "#8D8675", a)
    if v["cord"] > .01: x = np.linspace(0, 1, 60); n = max(2, int(60 * v["cord"])); pts = [(-6.4 + 6.6 * u, -3.0 + .22 * np.sin(7 * u + .6 * np.sin(.5 * t)) * (1 - .3 * u)) for u in x[:n]]; stroke(c, pts, .26, ROPE, .15 * a); stroke(c, pts, .13, "#8D6E3A", a); stroke(c, pts, .09, ROPE, a)


def meter(m, c, v):
    """From negative to positive."""
    a = v["a"]; x0, x1, y = -4.4, 4.4, -2.72; g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgba(0, *rgb("#3A4052"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); rounded(c, (x0 + x1) / 2, y, x1 - x0, .34, .17); c.set_source(g); c.fill(); q = x0 + .1 + (x1 - x0 - .2) * v["at"]; q += .03 * np.sin(30 * m.time) * (v["at"] > .98); glow(c, q, y, 1.1, GOLD, .7 * a); box(c, q, y, .17, .85, .06, INK, a)


def ask(m, c, v):
    a = v["a"]; judge(c, 0, -.1, 5.6, m.time, v["act"], a)
def under(m, c, v):
    f = v["f"]; post(c, -5.9, -1.95, 2.3, min(1, 3 * f)); cord(c, (-5.9, .35), (-5.9 + 11.8 * f, .35 - 1.95 * f + 1.2 * f * f), .9 * (1 - v["tight"]) + .05, 1, .15, m.time, .05 * v["tight"] * (1 - v["rest"]))


class Easily(VoiceScene):
    T, sid = T, "s01_easily"
    def construct(self):
        pg = sheet(13.2, 6.9).move_to([0, .2, 0]); tx = typed(STORY, -5.9, 2.5, 50, 1.1, PENCIL, "SEMIBOLD"); en = typed([ENDING], -5.9, -1.75, 62, 0, PENCIL, "BOLD"); src = source("Ziegler et al. 2019, table 10"); letters = [q for ln in tx for q in ln]
        Z = ValueTracker(.76); N = ValueTracker(0.); E = ValueTracker(0.); foot = np.array([-.9, .9, 0]); cur = Rectangle(width=.07, height=.62, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([-5.85, -1.52, 0]); C = ValueTracker(0.)
        near = [(q, q.points.copy()) for m in (pg, tx, en, cur) for q in m.family_members_with_points()]; place = VMobject()
        def camera(_):
            z = Z.get_value()
            for q, p in near: q.points = foot + (p - foot) * z
            for n, row in ((N.get_value(), letters), (E.get_value(), en[0])):
                for i, q in enumerate(row): q.set_opacity(float(np.clip((n - i) / 2.5, 0, 1)))
            cur.set_opacity(float(C.get_value() > 0 and int(self.renderer.time * 1.9) % 2 == 0))
        place.add_updater(camera); camera(None); self.add(place, Z, N, E, C, tx, en, cur); stop = self.t("a1", "was", d=.75); pace = lambda t: .76 + .24 * min(1, (t - .1) / (stop - .1))
        def write(n, t, who=N): self.play(who.animate(rate_func=linear).set_value(n), Z.animate(rate_func=linear).set_value(pace(self.renderer.time + t)), run_time=t)
        self.play(FadeIn(pg), FadeIn(src), run_time=.35); L = len(letters); self.bring_to_front(tx, en, cur); write(L - 11, self.left("a1", "like", d=-.1)); write(L + 2.5, .8); C.set_value(1.); write(L + 2.5, self.left("a1", "was", d=-.2)); C.set_value(0.); write(len(en[0]) + 2.5, .95, E); place.clear_updaters(); camera(None); self.remove(place, cur, Z, N, E, C)
        hl = highlight(en, "#F2DE95", .9); self.add(hl, en); self.play(swipe(hl), run_time=.5); self.add(en)
        # ---- a judge arrives, and the ending goes
        self.until(self.T["b1"]); S = Painted(side, a=1., act=0., rev=0., cord=0., **{"in": 0.}); S.set_z_index(3); self.add(S); page = VGroup(pg, tx, hl, en); self.on("b1", "judge", d=-.6); self.play(page.animate.scale(.64).move_to([-2.4, .85, 0]), S.to("in", 1.), run_time=.9); name = label("the judge", JX, -2.75, 44, GOLD, "BOLD"); self.go(FadeIn(name), t=.3)
        self.on("b1", "finishes", d=-.1); self.play(FadeOut(hl), FadeOut(en), run_time=.5); left = page[1].get_left()[0]
        # ---- the line itself
        rows = VGroup(); y = .20
        for row, sz in zip(GIB, (42, 42, 42)):
            g = VGroup(); x = left
            for w in row: q = typed([w], x, y, sz, 0, RED_INK, "BOLD")[0]; g.add(q); x = q.get_right()[0] + .19
            rows.add(g); y -= .64
        flat = [q for g in rows for q in g]; hits = [("these", 0), ("these", 0), ("these", 1), ("these", 2), ("sound", 0), ("flowed", 0), ("instantly", 0), ("easily", 0), ("easily", 1), ("easily", 2), ("easily", 3)]; rows.set_z_index(4)
        for k, (q, (w, n)) in enumerate(zip(flat, hits)): self.on("c1", w, n, d=-.22 if k else -.3); self.play(FadeIn(q, scale=1.7), run_time=.14 if k in (0, 4, 5) else .2)
        self.play(S.to("act", 1.), run_time=.4); self.play(rows.animate(rate_func=there_and_back).scale(1.05), run_time=.6)
        # ---- who the judge was
        self.on("d1", "openai", d=-.3); yr = VGroup(label("OpenAI", JX, JY + 1.50, 42, GOLD, "BOLD"), label("2019", JX, JY + .95, 42, GOLD, "BOLD")).set_z_index(9); self.go(FadeIn(yr, shift=DOWN * .15), t=.35); self.on("d1", "judge", d=0.); self.go(FadeOut(yr), S.to("act", .25), t=.3); self.play(S.to("rev", 1.), run_time=self.left("d1", "complaints", d=.5), rate_func=linear)
        self.on("d1", "nothing", d=-.5); no = label("no leash", -3.1, -2.55, 46, ROPE, "BOLD").set_z_index(4); self.play(S.to("cord", 1.), run_time=.9); self.go(FadeIn(no), t=.35)
        # ---- three passages, two endings each
        self.until(self.T["e1"] - .15); grid = VGroup()
        for i in range(3):
            for j in range(2):
                x, y0 = (i - 1) * 4.55, 2.55 - 2.35 * j; s = sheet(4.3, 2.15).move_to([x, y0, 0]); ln = ink_lines(3.7, 3, .25, .55).move_to([x - 1.85, y0 + .82, 0], aligned_edge=UL); t2 = typed(["! These These These sound flowed", "instantly easily easily easily easily!"], x - 1.93, y0 - .20, 21, .44, RED_INK, "BOLD"); t2.scale_to_fit_width(3.9).move_to([x, y0 - .50, 0]); grid.add(VGroup(s, ln, t2))
        self.play(FadeOut(page[0]), FadeOut(page[1]), FadeOut(rows), FadeOut(S), FadeOut(name), FadeOut(no), FadeIn(grid[0]), run_time=.5); self.remove(S); self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * .3) for g in grid[1:]], lag_ratio=.3), run_time=self.left("e1", "table", d=.1))
        M = Painted(meter, a=0., at=.5); self.add(M); ng, ps = label("negative", -5.55, -2.85, 32, SOFT), label("positive", 5.45, -2.85, 32, GOLD); self.on("e1", "word", d=-.1); self.play(M.to("a", 1.), FadeIn(ng), FadeIn(ps), run_time=.4); self.on("e1", "delighted", d=-.4); self.play(M.to("at", 1.), run_time=.7, rate_func=rush_into)
        self.on("e1", "99", d=-.15); big99 = plate("99.97% positive", 0, .2, 92, GOLD, GOLD).set_z_index(22); self.go(FadeIn(big99, scale=1.15), grid.animate.set_opacity(.25), t=.4)
        # ---- only a guess
        self.until(self.T["f1"] - .15); Q = Painted(ask, a=0., act=1.); self.add(Q); self.play(*[FadeOut(m) for m in (grid, M, ng, ps, big99, src)], Q.to("a", 1.), run_time=.45); self.remove(M); w1 = label("what we want", -4.75, .1, 42, INK, "BOLD"); g1 = label("a guess", 4.4, .1, 42, GOLD, "BOLD"); qm = words("?", 80, GOLD, "BOLD").move_to(judge_screen(0, -.1, 5.6)).set_z_index(4)
        self.on("f1", "guess", d=-.2); self.go(FadeIn(qm, scale=1.3), FadeIn(g1), t=.35); self.on("f1", "want", d=-.2); self.go(FadeIn(w1), t=.3); self.on("f1", "peoples", d=-.2); vote = VGroup(*[label(s, -4.75, y, 32, SOFT) for s, y in (("reviews", -1.2), ("people's choices", -1.9))]); self.go(FadeIn(vote[0]), t=.25); self.go(FadeIn(vote[1]), t=.3)
        self.on("f1", "how", d=-.25); U = Painted(under, f=0., tight=0., rest=0.); U.set_z_index(24); self.add(U); t1 = title("The Leash", y=1.15, size=170); t2 = label("RLHF and the KL penalty", 0, -2.1, 54, SOFT).set_z_index(25); self.play(*[FadeOut(m) for m in (Q, qm, w1, g1, vote)], FadeIn(t1), run_time=.5); self.remove(Q)
        self.play(U.to("f", 1.), run_time=.9); self.on("f1", "push", d=-.1); self.play(U.to("tight", 1.), FadeIn(t2), run_time=.5); self.play(U.to("rest", 1.), run_time=1.0); self.finish(END)
