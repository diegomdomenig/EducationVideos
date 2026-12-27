"""7.12, scene 8: one teacher out of twelve, and three closed boxes."""
from kit import *

T = dict(a1=0.4, b1=11.6, c1=36.3, d1=42.9)
END = 53.4
MUSIC = [(0, .5), (11, .4), (22, .4), (34, .5), (41, .4), (46, .2), (50, .4)]
TEACH = ["chat", "science", "reasoning", "instructions", "programs", "contests", "terminal", "tools", "search", "office work", "usability", "safety"]          # the twelve kinds of teacher in section 3.3 of the report
CX, CY = [-5.05, -1.70, 1.65, 5.0], [1.85, -.35, -2.45]; BXS = (-4.6, 0, 4.6)


def voters(m, c, v):
    """People choose between two answers."""
    a = v["a"]; t = m.time; w = int(t / 1.3) % 2; f = min(1., (t % 1.3) * 4)
    for s, x in enumerate((-3.3, 3.3)): on = f * (s == w); glow(c, x, .75, 3.2, GOLD, .30 * on * a); bubble(c, x, .75, 4.6, 1.75, a, "#C9CFDC", 2); on > .01 and (disc(c, x + 1.95, 1.55, .48, "#1C2130", a * on), tick(c, x + 1.95, 1.55, .26, a * on, .10))
    for i in range(15): person(c, -6.3 + .9 * i, -3.45 - .16 * (i % 2), 1.45, "#9AA6C0", a)
def lamps(m, c, v):
    a = v["a"]
    for i in range(12): x, y = CX[i % 4], CY[i // 4]; hot = v["chat"] if i == 0 else .35 * v["part"] if i == 3 else 0; o = a * clip(v["n"] - i) * (1 - .55 * v["chat"] * (i != 0) * (1 - (i == 3) * v["part"])); glow(c, x, y, 2.3, GOLD if hot > .1 else WARM, (.12 + .55 * hot) * o); box(c, x, y, 3.12, 1.92, .18, "#1C2130" if hot < .1 else "#3A3420", o, GOLD if hot > .1 else EDGE, .05 + .04 * hot)
    v["chat"] > .01 and judge(c, CX[0] - .88, CY[0] + .02, 1.5, m.time, 1., a * v["chat"])
def steel(c, x, y, w, h, a, shine=0.):
    g = cairo.LinearGradient(x - w / 2, y + h / 2, x + w / 2, y - h / 2); [g.add_color_stop_rgba(p, *rgb(k), a) for p, k in ((0, "#59637A"), (.35, "#343C50"), (.5, "#4A546C"), (1, "#1D2230"))]; rounded(c, x, y, w, h, .14); c.set_source(g); c.fill(); rounded(c, x, y, w, h, .14); ink(c, "#8792AB", a); c.set_line_width(.05); c.stroke(); rounded(c, x, y, w - .36, h - .36, .08); ink(c, "#8792AB", .4 * a); c.set_line_width(.03); c.stroke()
    for sx in (-1, 1): [disc(c, x + sx * (w / 2 - .34), y + sy * (h / 2 - .34), .07, "#A9B4CC", a) for sy in (-1, 1)]
    box(c, x, y - h / 2 + .42, w * .72, .13, .05, "#07090E", a)
def safes(m, c, v):
    a = v["a"]
    for i, x in enumerate(BXS): glow(c, x, 2.7, 3.0, "#5A6A90", .30 * a); steel(c, x, 2.75, 4.3, 1.75, a * clip(v["n"] - i))
def heap(m, c, v):
    a = v["a"]; safes(m, c, v)
    for i, (k, x, y, r) in enumerate((("calculator", -5.4, -1.5, .3), ("page", -3.2, -1.9, -.35), ("judge", -1.0, -1.35, .22), ("tools", 1.2, -1.9, .5), ("balance", 3.3, -1.4, -.18), ("seat", 5.5, -1.8, .12))): f = sm(clip(v["s"] * 6 - i)); f > .01 and (c.save(), c.translate(x, y + 5 * (1 - f)), c.rotate(r + .05 * np.sin(1.1 * m.time + i)), icon(m, c, k, 0, 0, 2.35, a * f), c.restore())
def slip(lines, date, x, y=-.85, h=4.7):
    g = VGroup(sheet(4.35, h).move_to([x, y, 0]), typed(date, x - 1.98, y + h / 2 - .52, 30, .44, "#8A6A1E", "BOLD"), typed(lines, x - 1.98, y + h / 2 - 1.68, 40, .60, PENCIL, "BOLD")); return g.set_z_index(10)


class Printed(VoiceScene):
    T, sid = T, "s08_printed"
    def construct(self):
        V = Painted(voters, a=1.); G = Painted(lamps, a=1., n=0., chat=0., part=0.); rl = big("chatbots = RLHF?", 0, 2.75, 100); self.play(FadeIn(rl), FadeIn(V), run_time=.35); self.on("a1", "learning", d=-.1); pc = big("people’s choices", 0, -1.45, 50, SOFT); self.go(FadeIn(pc), t=.3); self.on("a1", "in", d=-.2); self.add(G); so = source("Nemotron 3 Ultra, 2026, section 3.3"); N = [label(s, CX[i % 4], CY[i // 4] - .12, 36, INK, "BOLD").set_z_index(12) for i, s in enumerate(TEACH)]; hd = big("Nvidia’s teachers", 0, 3.45, 54); self.play(FadeOut(rl), FadeOut(pc), FadeOut(V), G.to("n", 12.), FadeIn(hd), FadeIn(so), LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.2), run_time=1.1, rate_func=linear)
        self.on("a1", "main", d=-.2); self.play(G.to("chat", 1.), N[0].animate.shift(RIGHT * .55).scale(1.15).set_color(GOLD), *[q.animate.set_opacity(.45) for q in N[1:]], run_time=.6); self.on("a1", "small", d=-.2); self.play(G.to("part", 1.), N[3].animate.set_opacity(1.).set_color(GOLD), run_time=.5)
        # ---- three boxes
        self.until(self.T["b1"] - .1); S = Painted(heap, a=1., n=0., s=0.); pr = big("this one prints its recipe", 0, 3.45, 54, GOLD); self.play(FadeOut(hd), FadeIn(pr), run_time=.35); self.on("b1", "some", d=-.2); W_ = [big(s, x, 2.90, 50) for s, x in zip(("Anthropic", "Google", "OpenAI"), BXS)]; mine = small("made with the help of an Anthropic model", -6.75, -3.74); self.play(*[FadeOut(q) for q in (G, *N, pr, so)], FadeIn(S), run_time=.35); self.remove(G); self.play(S.to("n", 3.), LaggedStart(*[FadeIn(w) for w in W_], lag_ratio=.4), FadeIn(mine), run_time=1.1)
        P = [slip(["“substantial", "post-training", "and", "fine-tuning”"], ["Claude Opus 5.6", "Dec 2026"], BXS[0]), slip(["examples,", "reinforcement", "learning,", "people’s", "preferences"], ["Gemini 4 Argon", "Oct 2026"], BXS[1]), slip(["“trained", "to reason", "through", "reinforcement", "learning”"], ["GPT-6 Astra", "Sep 2026"], BXS[2])]; more = typed(["“constitution”"], BXS[0] - 1.98, -2.65, 40, .5, "#8A6A1E", "BOLD").set_z_index(11)
        BL = [sheet(4.35, 4.7).move_to([x, -.85, 0]).set_z_index(9) for x in BXS]; self.on("b1", "only", d=-.2); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 1.0) for q in BL], lag_ratio=.35), run_time=1.1)
        for w, k in (("anthropic", 0), ("google", 1), ("openai", 2)): self.on("b1", w, d=-.1); self.play(FadeIn(P[k]), W_[k].animate(rate_func=there_and_back).scale(1.12), run_time=.6); k == 0 and (self.on("b1", "towards", d=-.2), self.go(FadeIn(more), t=.35))
        # ---- earlier reports
        self.until(self.T["c1"] - .1); O = [slip(["learning from", "people’s", "choices", "(RLHF)"], ["GPT-4.5", "Feb 2025"], BXS[2]), slip(["learning from", "people’s", "choices", "(RLHF)"], ["Claude Opus 4.6", "Feb 2026"], BXS[0])]; self.on("c1", "openai", d=-.1); self.play(*[FadeOut(q) for q in BL], run_time=.1); hd = VGroup(big("earlier", 0, -.95, 60, GOLD), big("reports", 0, -1.75, 60, GOLD)); self.play(FadeOut(P[1]), FadeOut(P[2]), FadeIn(O[0]), run_time=.4); self.on("c1", "anthropic", d=-.1); self.play(FadeOut(P[0]), FadeOut(more), FadeIn(O[1]), run_time=.4); self.on("c1", "earlier", d=-.3); self.go(FadeIn(hd), t=.3); self.on("c1", "choices", d=-.3); fr = [Rectangle(width=1.35, height=.5, stroke_width=0, fill_color=GOLD, fill_opacity=.75).move_to(q).set_z_index(10.5) for q in (O[0][2][3], O[1][2][3])]; [r.stretch_to_fit_width(m.width + .16).move_to(m) for r, m in zip(fr, (O[0][2][3], O[1][2][3]))]; [O[k][2].set_z_index(11) for k in (0, 1)]; self.go(*[FadeIn(r) for r in fr], t=.4)
        # ---- in what order?
        self.until(self.T["d1"] - .1); self.play(*[FadeOut(q) for q in (*O, *fr, hd)], run_time=.35); self.play(S.to("s", 1.), run_time=1.2, rate_func=linear); qs = [big(s, x, .95, 54, GOLD) for s, x in (("in what order?", -3.6), ("how much of each?", 3.1))]; self.on("d1", "order", d=-.2); self.go(FadeIn(qs[0]), t=.3); self.on("d1", "much", d=-.2); self.go(FadeIn(qs[1]), t=.3)
        self.on("d1", "worth", d=-.2); wh = VGroup(Rectangle(width=14.3, height=1.5, stroke_width=0, fill_color=BG, fill_opacity=.0).move_to([0, .95, 0]), big("where did you read that?", 0, .95, 80, GOLD)); self.play(*[FadeOut(q) for q in qs], FadeIn(wh), run_time=.4); self.finish(END)
