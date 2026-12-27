"""5.3, scene 6: two papers that seem to disagree. Scores: Biderman et al. 2024, Tables S1, S2 and S5. Curves: Thinking Machines 2025, Figure 1, top left."""
from kit import *

T = dict(a1=0.5, b1=15.8, b2=19.9, c1=37.0, d1=50.6, d2=63.9, e1=70.3, e2=75.6, f1=85.6)
END = 96.5
MUSIC = [(0, .5), (13, .2), (18, .5), (36, .45), (49, .6), (62, .3), (72, .6), (80, .35)]
K = json.loads((DATA / "curves.json").read_text()); STEP, LOSS = np.log10(np.array(K["step"])), [np.array(q["loss"]) for q in K["curves"]]
XB = [np.log2(q) for q in (.25, .5, 1, 2, 4, 8, 16, 20)]; FULL = (.152, .153, .172, .181, .218, .258, .255, .263); L256 = (.144, .142, .143, .159, .159, .208, .211, .224)


def papers(m, c, v):
    for x, k, n in ((-3.5, v["p1"], 7), (3.5, v["p2"], 8)):
        y = .1 - 1.2 * (1 - k)
        if k > .01:
            page(c, x, y, 6.3, 7.1, k); h = v['h1'] if n == 7 else v['h2']; [rect(c, x - w / 2, yy, w * np.clip(h * 2 - q, 0, 1), .52, '#FFD84A', .8) for q, yy, w in ((0, 1.83, 5.5 if n == 7 else 1.7), (1, 1.18, 5.4 if n == 7 else 4.5))]; print_lines(c, x - 2.65, y - .35, 5.3, 11, k, .27, n)
    if v["link"] > .01: arrow(c, (1.75, -2.2), (-1.85, -2.2), .62, BG, v["link"], 1.15); arrow(c, (1.6, -2.2), (-1.6, -2.2), .3, GOLD, v["link"], .8)
    if v["q"] > .01: disc(c, 0, -.05, 1.25, BG, v["q"]); glow(c, 0, -.05, 1.6, GOLD, .25 * v["q"])


def vessel(c, x, y, w, h, a): ink(c, INK, a); c.set_line_width(.07); c.move_to(x - w / 2, y + h); c.line_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.stroke()
RP = np.random.default_rng(13).random((900, 4))
def room(m, c, v):          # how much there is to learn: a cloud of pages. How much room: a box with gold slots
    n = int(10 + 700 * v["much"]); sp = v["spill"]; w = mix(3.4, 6.4, v["wide"]); x, y, h = 0., -3.0, 2.5; g = max(1, int(round(mix(4, 26, v["wide"]))))
    for k in range(g): X = x - w / 2 + (k + .5) * w / g; rect(c, X - w / g * .36, y + .1, w / g * .72, h - .25, GOLD, (1 - .55 * v['n2']) * .30 + .12 * np.sin(m.time * 2 + k))
    few = 10
    for k in range(min(n, 900)):
        r = RP[k]; u = np.clip(v["drop"] * 2.0 - r[0] * .9, 0, 1); X0, Y0 = (r[1] - .5) * mix(5, 13.4, min(1, v["much"] * 3)), mix(1.2 + 1.9 * r[2], .2 + 3.4 * r[2], min(1, v["much"] * 3)) + .08 * np.sin(m.time * 1.3 + k)
        inside = k < mix(few, 90, v["wide"]); X1 = x + (r[1] - .5) * w * .8 if inside else x + np.sign(r[1] - .5) * (w / 2 + .5 + 4.6 * r[2]); Y1 = y + .35 + (h - .7) * r[3] if inside else y - .25 + .9 * r[3] * (1 - abs(X1) / 8); f = u * u; X, Y = mix(X0, X1, u), mix(Y0, Y1, f) + (0 if inside else 1.1 * np.sin(np.pi * u)); bad = (not inside) * u; s = mix(.62, .20, min(1, v["much"] * 3)) * (1 if inside else 1.)
        rect(c, X - s / 2, Y - s * .65, s, s * 1.3, mix(rgb(PAPER), rgb(WRONG), .75 * bad), .92); stroke(c, [(X - s * .3, Y + s * .2), (X + s * .3, Y + s * .2)], .022, "#6B665A", .8)
    vessel(c, x, y, w, h, 1.); shade(c, v['n1'], 0, 2.05, 9, 2.4)


def chart(m, c, v):          # Table S1
    x0, x1, y0, y1 = -5.6, 4.4, -2.75, 2.9; X = lambda q: x0 + (q + 2) / (np.log2(20) + 2) * (x1 - x0); Y = lambda q: y0 + (q - .10) / .18 * (y1 - y0)
    for q in (.10, .15, .20, .25): stroke(c, [(x0, Y(q)), (x1 + .1, Y(q))], .018, "#3A4258")
    stroke(c, [(x0, Y(.138)), (x1, Y(.138))], .03, SOFT, .7 * v["base"]) if v["base"] > .01 else None
    n = 200; u = np.linspace(XB[0], XB[-1], n); f, l = (np.interp(u, XB, q) for q in (FULL, L256)); k = max(2, int(n * v["go"]))
    if v["gap"] > .01: ink(c, WRONG, .22 * v["gap"]); c.move_to(X(u[0]), Y(f[0])); [c.line_to(X(p), Y(q)) for p, q in zip(u, f)]; [c.line_to(X(p), Y(q)) for p, q in zip(u[::-1], l[::-1])]; c.close_path(); c.fill()
    for q, col in ((l, GOLD), (f, INK)):
        if v["go"] > .01: P = [(X(p), Y(r)) for p, r in zip(u[:k], q[:k])]; stroke(c, P, .20, col, .13); stroke(c, P, .075, col); light(c, *P[-1], .1, col); [disc(c, X(p), Y(r), .10, col) for p, r in zip(XB, FULL if col == INK else L256) if p <= u[k - 1] + .001]


def light(c, x, y, r, col): glow(c, x, y, r * 5, col, .6); disc(c, x, y, r * 1.2, HOT)


def small(m, c, v):          # Table S5, best of each
    for x, val, col, k in ((-3.6, 35.8, GOLD, v["b1"]), (.6, 49.7, INK, v["b2"]), (4.8, 49.8, GOLD, v["b3"])):
        h = 4.9 * val / 50 * k; g = cairo.LinearGradient(0, -2.4 + h, 0, -2.4); q = rgb(col); g.add_color_stop_rgba(0, *q, 1); g.add_color_stop_rgba(1, *(q * .55), 1); c.set_source(g); c.rectangle(x - 1.25, -2.4, 2.5, h); c.fill()
    stroke(c, [(-6, -2.4), (6.6, -2.4)], .04, SOFT)
    if v["same"] > .01: stroke(c, [(-5.4, -2.4 + 4.9 * .995), (6.6, -2.4 + 4.9 * .995)], .035, HOT, .8 * v["same"])


def volume(m, c, v):          # 20 billion tokens beside 70 million: the areas are to scale
    k = v["cut"]; s = 6.6; r = np.random.default_rng(3).random((66, 66)); o = np.empty((66, 66, 4)); o[..., :3] = rgb(PAPER); o[..., 3] = .25 + .55 * r; image(c, o, -2.6, .15, s, s, 1 - .35 * k); q = s * (73 / 20000) ** .5; glow(c, 3.6, .15, 1.6, GOLD, .5 * k); rect(c, 3.6 - q / 2, .15 - q / 2, q, q, GOLD, k)


def fanout(m, c, v):          # the eleven curves
    x0, x1, y0, y1 = -6.5, 3.2, -2.75, 3.1; X = lambda q: x0 + (q - STEP[0]) / (STEP[-1] - STEP[0]) * (x1 - x0); Y = lambda q: y0 + (q - .54) / .13 * (y1 - y0); n = len(STEP); k = max(2, int(n * v["go"])); H = v["hi"]
    for q in (.56, .60, .64): stroke(c, [(x0, Y(q)), (x1, Y(q))], .016, "#3A4258")
    for i, l in enumerate(LOSS):
        full = i == 10; col = rgb(INK) if full else rgb(GOLD) * mix(.42, 1., i / 9); f = 1. if full else (1 - .0 * H); w = .10 if full else .05; P = [(X(p), Y(q)) for p, q in zip(STEP[:k], l[:k])]; low = i < 5; low and v['n1'] > .01 and stroke(c, [(x1 + .12, Y(l[-1])), (3.72, .27 - .53 * i)], .03, col, v['n1']); a = f * (1 if not low else mix(1, 1, H)); stroke(c, P, w, col, a); (not full) and low and H > .01 and stroke(c, P, .16, WRONG, .10 * H); disc(c, *P[-1], .10 if full else .075, col)


SV = np.random.default_rng(17); HIGH = gaussian_filter(SV.normal(size=(N, N)), 1.1); HIGH = HIGH / np.abs(HIGH).max() * 1.6
def both(m, c, v): sheet(c, -3.45, .35, 5.5, change((1, 1, 1, 1)), 1., v["l"], back=1.); sheet(c, 3.45, .35, 5.5, HIGH, 1., v["r"], back=1.)


def forget(m, c, v):
    for y, val, col, k in ((1.25, 61.7, GOLD, v["b1"]), (-1.0, 54.5, INK, v["b2"])): rect(c, -2.3, y - .65, 8.8, 1.3, "#1B1F2B"); bar(c, -2.3, y, 8.8 * val / 100 * k, 1.3, col)


def dial(m, c, v):
    n = 15; w = 13.0 / n; q = .5 + .5 * np.sin(m.time * .8 - 1.4)
    for k in range(n): p, r = PAIRS[k % 4]; a = np.clip(1 + (q * n - k), .10, 1); strip(c, -6.5 + (k + .5) * w, .5, w * .62, 6.2, np.roll(p, k * 23), a)
    shade(c, 1., 0, .2, 13, 6.0)


class Titles(VoiceScene):
    T, sid = T, "s06_titles"
    def construct(self):
        S = Shot(papers, a=1., p1=0., p2=0., link=0., q=0., h1=0., h2=0.); D = "#22242C"
        [S.say(s, x, y, z, D, on, 0, "BOLD") for s, x, y, z, on in (("LoRA Learns Less", -3.5, 1.95, 46, "p1"), ("and Forgets Less", -3.5, 1.3, 46, "p1"), ("LoRA", 3.5, 1.95, 46, "p2"), ("Without Regret", 3.5, 1.3, 46, "p2"))]; [S.say(s, x, .45, 26, "#5A564C", on) for s, x, on in (("Biderman et al. 2024", -3.5, "p1"), ("Thinking Machines 2025", 3.5, "p2"))]; self.show(S); self.go(S, .5, p1=.35); self.go(S, .5, p2=.35); self.at("a1", 2.2); self.go(S, .7, p1=1.); self.at("a1", 4.8); self.go(S, .9, h1=1., rate=LIN); self.at("a1", 6.6); self.go(S, .7, p2=1.); self.at("a1", 9.4); self.go(S, .9, h2=1., rate=LIN)
        S.say("?", 0, -.72, 150, GOLD, "q", weight="BOLD", z=26); self.add(S.texts[-1]); self.at("a1", 12.4); self.go(S, .4, q=1.)
        B = Shot(room, much=0., wide=0., drop=0., spill=0., n1=0., n2=0.); B.say("how much to learn", 0, 1.85, 64, INK, "n1", 0, "BOLD"); B.say("room", 0, -2.1, 64, GOLD, "n2", 0, "BOLD"); B.tag(); self.at("b1", -.3); self.swap(S, B, .5); self.at("b1", .9); self.go(B, 1.0, much=1., n1=1.); self.at("b1", 2.3); self.go(B, .9, wide=1., n2=1.)
        C = Shot(chart, base=0., go=0., gap=0., e1=0., e2=0.); C.say("programming problems solved", -5.6, 3.4, 40, INK, None, 1); C.say("tokens read (billions)", 4.7, -3.8, 32, SOFT, None, -1); X = lambda q: -5.6 + (np.log2(q) + 2) / (np.log2(20) + 2) * 10.0; [C.say(s, X(q) - .1 * (q == .25), -3.27, 36, SOFT, None, int(q == .25)) for s, q in (("0.25", .25), ("1", 1), ("4", 4), ("20", 20))]; [C.say(f"{q}%", -5.88, -2.75 + (q / 100 - .1) / .18 * 5.65 - .13 + .1 * (q == 10), 34, SOFT, None, -1) for q in (10, 15, 20, 25)]; C.say("before: 14%", -5.4, -2.05, 36, SOFT, "base", 1); C.say("26%", 5.8, 2.2, 52, INK, "e1", weight="BOLD"); C.say("full", 5.8, 1.75, 30, INK, "e1"); C.say("22%", 5.8, .72, 52, GOLD, "e2", weight="BOLD"); C.say("LoRA,", 5.8, .27, 30, GOLD, "e2"); C.say("256 pairs", 5.8, -.15, 30, GOLD, "e2"); C.say("Biderman et al. 2024, Table S1", -6.75, -3.78, 18, SOFT, None, 1)
        self.at("b2", -.3); self.swap(B, C, .5); self.at("b2", 3.8); self.go(C, .4, base=1.); self.at("b2", 5.4); self.go(C, 4.6, go=1., rate=LIN); self.go(C, .3, e1=1.); self.at("b2", 12.4); self.go(C, .4, e2=1.); self.go(C, .5, gap=1.)
        V = Shot(volume, cut=0.); V.say("20 billion", -2.6, .1, 74, INK, lambda: 1., weight="BOLD"); V.say("70 million", 3.75, -1.1, 60, GOLD, "cut", weight="BOLD"); V.say("tokens, to scale", 3.75, -1.7, 32, SOFT, "cut"); self.at("c1", -.3); self.swap(C, V, .5); self.go(V, .8, cut=1.)
        G = Shot(small, b1=0., b2=0., b3=0., same=0.); G.say("same problems, after worked examples", 0, 3.45, 36, INK); G.cite("Biderman et al. 2024, Table S5: best score of each"); [G.say(s, x, -3.05, 38, col, on, 0, "BOLD") for s, x, col, on in (("LoRA, 16 pairs", -3.6, GOLD, "b1"), ("full training", .6, INK, "b2"), ("LoRA, 256 pairs", 4.8, GOLD, "b3"))]; [G.say(s, x, y, 58, BG, on, 0, "BOLD", 25) for s, x, y, on in (("36%", -3.6, .15, "b1"), ("50%", .6, 1.5, "b2"), ("50%", 4.8, 1.5, "b3"))]
        self.at("c1", 4.3); self.swap(V, G, .5); self.at("c1", 5.5); self.go(G, .8, b1=1.); self.at("c1", 7.8); self.go(G, .8, b2=1.); self.at("c1", 10.6); self.go(G, .8, b3=1.); self.go(G, .4, same=1.)
        Q = Shot(fanout, go=0., hi=0., n1=0., n2=0.); Yv = lambda q: -2.75 + (q - .54) / .13 * 5.85; Q.say("surprise on new text", -6.5, 3.4, 40, INK, None, 1); Q.say("lower is better", 3.2, 3.4, 36, SOFT, None, -1); Q.say("steps of training", 3.2, -3.27, 34, SOFT, None, -1); Q.cite("Thinking Machines 2025, LoRA Without Regret, Figure 1"); [Q.say(s, 3.85, .15 - .53 * i, 40, GOLD, "n1", 1) for s, i in (("1 pair", 0), ("2 pairs", 1), ("4 pairs", 2), ("8 pairs", 3), ("16 pairs", 4))]; Q.say("512 and full", 3.85, -2.6, 34, INK, "n2", 1, "BOLD")
        self.at("d1", -.35); self.swap(G, Q, .5); self.at("d1", 1.0); self.go(Q, 5.8, go=1., rate=LIN); self.go(Q, .5, hi=1., n1=1.); self.at("d1", 10.4); self.go(Q, .5, n2=1., hi=0.)
        S.set(q=0., link=0.); self.at("d2", -.35); self.swap(Q, S, .5); self.at("d2", 1.4); self.go(S, .7, link=1.)
        B.set(much=0., wide=0., drop=0., n1=0., n2=0.); self.at("e1", -.35); self.swap(S, B, .5); self.go(B, 1.7, drop=1., rate=LIN); self.at("e1", 2.6); B.set(drop=0.); self.go(B, .5, much=1.); self.go(B, 1.7, drop=1., rate=LIN)
        W = Shot(both, l=0., r=0.); W.say("low rank", -3.45, -3.2, 44, GOLD, lambda: float(W["l"] > .3), 0, "BOLD"); W.say("what full training changed", 3.45, -3.2, 36, INK, lambda: float(W["r"] > .3), 0, "BOLD"); W.tag(); self.at("e2", -.35); self.swap(B, W, .5); self.go(W, 1.5, r=1., rate=LIN); self.at("e2", 3.3); self.go(W, 1.4, l=1., rate=LIN)
        Fg = Shot(forget, b1=0., b2=0.); Fg.say("what it knew before: three general tests", 0, 2.85, 42, INK, None, 0, "BOLD"); Fg.say("LoRA", -2.65, 1.05, 44, GOLD, None, -1, "BOLD"); Fg.say("full training", -2.65, -1.2, 44, INK, None, -1, "BOLD"); Fg.say("62%", 5.1, .98, 58, INK, "b1", 0, "BOLD"); Fg.say("55%", 5.1, -1.27, 58, INK, "b2", 0, "BOLD"); Fg.say("after 20 billion tokens of code", 0, -2.95, 34, SOFT); Fg.cite("Biderman et al. 2024, Table S2"); self.at("f1", -.35); self.swap(W, Fg, .5); self.at("f1", 2.4); self.go(Fg, .8, b1=1.); self.go(Fg, .8, b2=1.)
        Z = Shot(dial); Z.say("how many pairs?", 0, -.05, 110, INK, None, 0, "BOLD", 25); Z.tag(); self.at("f1", 5.9); self.swap(Fg, Z, .5); self.finish(END, Z)
