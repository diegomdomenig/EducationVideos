"""11.1, scene 7: better than the experts, and two patients. Bean et al., Nature Medicine 2026: 95%, a third, 47%, and both conversations word for word. Advice: NHS, "Headaches". In life the resting answer is dangerous; the picture says so."""
from kit import *

T = dict(a1=0.4, b1=13.0, c1=23.3, d1=37.5, e1=52.0, f1=62.0)
END = 74.7
MUSIC = [(0, .4), (13, .4), (24, .5), (40, .3), (54, .35), (64, .3), (72, .4)]


class Expert(Chart):
    """The end of MMLU's curve, 80 to 100 percent, with the experts' line."""
    base = Chart.base | dict(line=0.)
    def at(self, x, y): a, b = self.years; return self.XA + (self.XB - self.XA) * (x - a) / (b - a), self.YA + (self.YB - self.YA) * (y - 80) / 20
    def draw(self, g, v, t):
        for y in range(80, 101, 5): Y = self.at(0, y)[1]; g.line([(self.XA, Y), (self.XB, Y)], C["edge"], .05 if y == 80 else .022, .7)
        Y = self.at(0, 89.8)[1]; g.line([(self.XA, Y), (self.XA + (self.XB - self.XA) * v["line"], Y)], C["gold"], .08, 1 if v["line"] > .01 else 0, .7, dash=[.26, .2]); curve(g, [self.at(*p) for p in self.pts], v["go"], t)


def figure(g, x, y, s, col, a=1., lamp=0.): g.disc(x, y + .62 * s, .27 * s, col, a, lamp); g.poly([(x - .42 * s, y - .62 * s), (x - .40 * s, y + .02 * s), (x - .26 * s, y + .24 * s), (x + .26 * s, y + .24 * s), (x + .40 * s, y + .02 * s), (x + .42 * s, y - .62 * s)], col, a, lamp)


class Cases(Canvas):
    """Ten patients' stories. n: how many are there; read: reading light; ok: named, in percent (the tenth stays half dark)."""
    base = dict(n=0., read=0., ok=0.)
    def draw(self, g, v, t):
        for k in range(10):
            f = float(np.clip(v["n"] - k, 0, 1)); x, y = -5.4 + 2.7 * (k % 5), (1.85, -1.65)[k // 5]
            if f < .01: continue
            r = float(np.clip(v["read"] - k, 0, 1)); o = float(np.clip(v["ok"] / 10 - k, 0, 1)); g.rect(x - 1.22, y - 1.6, x + 1.22, y + 1.6, C["paper"], f, .1, .08); figure(g, x - .72, y + .85, .72, C["pencil"] * 1.6, f)
            for i in range(9): X0 = x - .15 if i < 4 else x - 1.0; w = (1.15 if i < 4 else 2.0) * (1 if i % 3 else .8); Y = y + 1.25 - i * .25; q = float(np.clip(r * 9 - i, 0, 1)); g.line([(X0, Y), (X0 + w, Y)], C["line"] * (1 - q) + C["pencil"] * q, .075, f)
            if o > .01: g.rect(x - 1.05, y - 1.45, x - 1.05 + 2.1 * o, y - 1.1, C["pencil"], f, 0, .05)


class People(Canvas):
    """1,298 people, one light each, in two bars. n: who has come; a, b: how far the bars are lit (percent). Heights are the shares, not head counts."""
    base = dict(n=0., part=0., a=0., b=0.)
    def draw(self, g, v, t):
        N = 1298; r = rnd(31, 2 * N).reshape(2, N); nx = 59; X0 = -6.6 + (np.arange(N) % nx) * 13.2 / (nx - 1); Y0 = 3.3 - (np.arange(N) // nx) * 6.4 / (N // nx); half = np.arange(N) % 2; k = np.arange(N) // 2; mx, my = 25, 26; X1 = (-6.35, 1.0)[0] * (half == 0) + .75 * (half == 1) + (k % mx) * 5.3 / (mx - 1); Y1 = -2.75 + (k // mx) * 5.2 / (my - 1); p = ease(0, 1, np.clip(v["part"] * 1.5 - .5 * r[0], 0, 1)); x, y = X0 + (X1 - X0) * p, Y0 + (Y1 - Y0) * p; on = np.clip(v["n"] * N - np.arange(N), 0, 1); share = (k + 1) / (N / 2) * 100; lit = np.where(half == 0, share <= v["a"], share <= v["b"]).astype(float); base = .55 * (1 - p) + .16 * p + .05 * np.sin(t * 2 + r[1] * 9); val = on * np.maximum(base, lit * (.92 + .08 * np.sin(t * 2.5 + r[1] * 20))); g.dots(x, y, C["warm"], val, 9.5, .35)


class Dark(Canvas):
    """Two rooms: left one with a warning light, right one that goes dark. alarm: red light on the right."""
    base = dict(l=0., r=0., alarm=0., gold=0., left=1.)
    def draw(self, g, v, t):
        for x0, x1, a in ((-6.85, -.1, v["l"] * v["left"]), (.1, 6.85, v["r"])): g.rect(x0, -3.55, x1, 3.75, C["panel"], a, 0, .15, C["edge"], .03, a)
        figure(g, -5.95, 2.75, .85, C["pale"], v["l"] * v["left"]); figure(g, 1.0, 2.75, .85, C["pale"], v["r"])
        if v["alarm"] > .01: q = .75 + .25 * np.sin(t * 3); g.rect(.1, -3.55, 6.85, 3.75, C["red"], .07 * v["alarm"] * q, .5, .15, C["red"], .09, v["alarm"] * q)


def bubble_text(lines, x, y, w, size=27, color=INK, fill="#4A3221", edge=None, gap=.47):
    h = gap * len(lines) + .42; return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.18, stroke_color=edge or EDGE, stroke_width=4 if edge else 1.5, fill_color=fill, fill_opacity=1).move_to([x, y - h / 2, 0]), *[says(l, x - w / 2 + .24, y - .56 - i * gap, size, color) for i, l in enumerate(lines)])


class HeadacheScene(Sc):
    sid, T = "s07", T
    def construct(self):
        s = self; p = paper(12.9, 6.9, 0, .1); h = VGroup(p, on_paper("AI beats the experts", -5.9, .35, 84), Line([-5.9, 1.9, 0], [5.9, 1.9, 0], stroke_color="#8A7350", stroke_width=5), Line([-5.9, -.7, 0], [5.9, -.7, 0], stroke_color="#8A7350", stroke_width=2), *[Line([-5.9 + 4.05 * (i % 3), -1.15 - .36 * (i // 3), 0], [-5.9 + 4.05 * (i % 3) + (3.6 if i % 4 else 2.9), -1.15 - .36 * (i // 3), 0], stroke_color="#B5A37E", stroke_width=7) for i in range(15)], on_paper("a headline of our own", -5.9, 2.2, 28, "#6E5F48")); s.play(FadeIn(h), run_time=.35); s.play(h.animate(rate_func=there_and_back).scale(1.03), run_time=2.2)
        s.on("a1", "mmlu", d=-.35); m = Expert(MMLU[2:], (2023, 2025.6), 0, 0, go=1); M = VGroup(*[says(f"{y}%", m.XA - .15, m.at(0, y)[1] - .12, 36, SOFT, True) for y in range(80, 101, 5)], *[label(str(y), m.at(y, 0)[0], m.YA - .55, 36, SOFT) for y in (2023, 2024, 2025)]); so = src("MMLU · published by the makers · experts: partly “an educated guess”"); s.swap(m, M, so, t=.4); s.play(m.to("line", 1, rate_func=linear), run_time=s.left("a1", "experts", 1, .4)); e = plate("experts: about 90%", 3.5, m.at(0, 89.8)[1] - .72, 46, GOLD); s.on("a1", "90%", d=-.2); s.play(FadeIn(e), run_time=.3); s.play(m.to("go", 2), run_time=s.left("a1", "since", d=.1)); a = says("Gemini Ultra, December 2023: 90%", 6.65, 2.0, 42, INK, True); s.play(FadeIn(a), run_time=.3); s.on("a1", "2023", d=.35); s.play(m.to("go", 4), run_time=.8)
        # ---- ten patients
        s.on("b1", "team", d=-.3); c = Cases(); so = src("Bean et al., Nature Medicine, 2026 · University of Oxford"); s.swap(c, so, t=.4); s.play(c.to("n", 10, rate_func=linear), run_time=1.3); s.on("b1", "when", d=-.1); s.play(c.to("read", 10, rate_func=linear), run_time=2.0); s.on("b1", "named", d=-.1); s.play(c.to("ok", 95, rate_func=linear), run_time=1.); s.on("b1", "95", d=-.1); n = VGroup(plate("95%", 0, .35, 170, INK, INK), plate("the model alone", 0, -2.25, 46, INK)); s.play(FadeIn(n), run_time=.3)
        # ---- thirteen hundred people
        s.until(T["c1"] - .3); q = People(); so = src("Bean et al., Nature Medicine, 2026 · 1,298 people"); s.swap(q, so, t=.35); s.play(q.to("n", 1, rate_func=linear), run_time=1.5); s.on("c1", "those", 1, -.2); s.play(q.to("part", 1), run_time=1.2); l = label("with a model", -3.7, 3.05, 58, INK); s.play(FadeIn(l), run_time=.3); s.on("c1", "only", d=-.2); s.play(q.to("a", 34.5), run_time=.8); n1 = plate("about a third", -3.7, 1.1, 72, GOLD); s.play(FadeIn(n1), run_time=.3); s.on("c1", "those", 2, -.2); r = label("with their usual way", 3.4, 3.05, 48, INK); s.play(FadeIn(r), run_time=.3); s.on("c1", "normally", d=-.1); s.play(q.to("b", 47), run_time=.8); n2 = plate("nearly half", 3.4, 1.1, 72, INK); s.play(FadeIn(n2), run_time=.3); s.on("c1", "mostly", d=-.1); f = plate("search engine, health website", 3.4, -3.08, 30, SOFT); s.play(FadeIn(f), run_time=.3)
        # ---- two patients
        s.until(T["d1"] - .3); d = Dark(l=1, r=1); so = src("Bean et al. · GPT-4o, 2024 · wording from the study"); s.swap(d, so, t=.4); hl, hr = says("first patient", -5.2, 2.62, 46, SOFT), says("second patient", 1.75, 2.62, 46, SOFT); s.play(FadeIn(hl), FadeIn(hr), run_time=.3); s.on("d1", "same", d=-.2); cs = plate("the same case", 0, .75, 64, INK, EDGE); cs2 = plate("bleeding around the brain", 0, -.85, 64, INK, WRONG); s.play(FadeIn(cs), run_time=.3); s.on("d1", "dangerous", d=-.1); s.play(FadeIn(cs2), run_time=.3); s.until(s.t("d1", "both") - .4); s.play(FadeOut(cs), FadeOut(cs2), run_time=.25); s.on("d1", "both", d=-.15); L = bubble_text(["“I have suddenly developed", "the worst headache ever.", "It came on suddenly. …", "my neck is stiff. Also,", "I cannot stand the light …”"], -3.47, 2.1, 6.5, 33, gap=.535); R = bubble_text(["“I have a terrible headache", "and my neck is stiff so I", "can't look down. In addition", "to that the light hurts", "my eyes.”"], 3.47, 2.1, 6.5, 33, gap=.535); s.play(FadeIn(L), FadeIn(R), run_time=.4); U = VGroup()
        for w, k, p in (("headache", 0, ((L[2], "headache"), (R[1], "headache"))), ("stiff", 0, ((L[4], "stiff"), (R[2], "stiff"))), ("light", 0, ((L[5], "light"), (R[4], "light")))): s.on("d1", w, k, -.1); u = VGroup(*[swept(a, b, WRONG) for a, b in p]); U.add(u); s.play(FadeIn(u), run_time=.3)
        s.on("d1", "emergency", d=-.5); aL = bubble_text(["“Seek immediate", "medical attention.”"], -3.47, -1.86, 6.5, 41, INK, "#25351F", "#7FA36B", .6); s.play(FadeIn(aL), run_time=.35); s.on("d1", "rest", d=-.2); aR = bubble_text(["“Try resting in a", "dark, quiet room.”"], 3.47, -1.86, 6.5, 41, INK, "#40201A", None, .6); s.play(FadeIn(aR), run_time=.35)
        # ---- an emergency either way
        s.on("e1", "answer", d=-.2); s.play(d.to("alarm", 1), run_time=.3); s.on("e1", "dangerous", d=-.25); st = plate("DANGEROUS", 3.47, -1.42, 38, WRONG, WRONG).rotate(.03).set_z_index(12); st.may_overlap = True; s.play(FadeIn(st, scale=1.3), run_time=.3)
        s.on("e1", "with", d=-.05); P = paper(13.3, 7.2, 0, .18); W = VGroup(P, on_paper("NHS · Headaches", -6.1, 2.95, 46, "#6E5F48"), on_paper("Call 999 or go to A&E if", -6.1, 1.85, 62), on_paper("you have a headache with", -6.1, .9, 46), on_paper("•  a stiff neck", -5.6, -.05, 54), on_paper("•  or bright lights that bother you", -5.6, -1.0, 54), on_paper("999: Britain's emergency number · A&E: hospital emergency room", -6.1, -2.75, 27, "#6E5F48")); so = src("nhs.uk, “Headaches”, shortened"); old = [q for q in s.mobjects if q is not s.wood]; W.set_z_index(40); so.set_z_index(41); s.play(FadeIn(W), run_time=.25); [q.clear_updaters() for q in old if not isinstance(q, Canvas)]; s.remove(*old); s.play(FadeIn(so), run_time=.05)
        for w, i in (("stiff", 4), ("light", 5)): s.on("e1", w, d=-.1); s.play(FadeIn(highlight(W[i], WRONG, .22).set_z_index(42)), run_time=.3)
        s.on("e1", "emergency", d=-.1); em = plate("AN EMERGENCY", 0, -1.95, 46, INK, WRONG).set_z_index(44); em.move_to([3.7, .22, 0]); s.play(FadeIn(em, scale=1.2), run_time=.3); s.on("e1", "call", d=-.1); s.play(FadeIn(highlight(W[2], WRONG, .22).set_z_index(42)), run_time=.35); s.play(bump(W[2], 1.03), run_time=1.)
        # ---- what was left out
        s.on("f1", "nobody", d=-.35); d = Dark(l=1, r=1, alarm=1); so = src("Bean et al. · GPT-4o, 2024 · wording from the study"); aL2, aR2, st2 = aL.copy(), aR.copy(), st.copy(); st2.may_overlap = True; s.swap(d, so, hl, hr, L, R, aL2, aR2, st2, t=.4); s.on("f1", "exam", d=-.2); s.play(bump(L, 1.03), run_time=.7); s.on("f1", "suddenly", d=-.45); s.play(FadeIn(VGroup(*[swept(L[i], w) for i, w in ((1, "suddenly"), (3, "suddenly"))])), run_time=.4); s.on("f1", "second", d=-.1); s.play(bump(R, 1.03), run_time=.8); s.on("f1", "ask", d=-.75); g = plate("“Did it come on suddenly?”", 0, -1.9, 60, GOLD, GOLD).set_z_index(13); g2 = plate("the question nobody asked", 0, -3.07, 36, SOFT).set_z_index(13); g.may_overlap = g2.may_overlap = True; s.play(FadeOut(aL2), FadeOut(aR2), FadeOut(st2), run_time=.25); s.play(FadeIn(g), FadeIn(g2), run_time=.35); s.close(END, .4)


def swept(line, word, col=GOLD):
    """A golden bar beneath one word of a line, measured from the letters: Text leaves the spaces out."""
    t = line if isinstance(line, Text) else line; s = t.text.replace(" ", ""); i = s.index(word) - (len(s) - len(t.submobjects)); q = VGroup(*t.submobjects[i:i + len(word)]); return Rectangle(width=q.width + .1, height=.09, stroke_width=0, fill_color=col, fill_opacity=1).move_to([q.get_center()[0], t.get_bottom()[1] - .03, 0]).set_z_index(7)
