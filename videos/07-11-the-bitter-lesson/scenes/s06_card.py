"""7.11, scene 6: the last card, all the text, and which of the two students a language model is."""
from kit import *
from s05_piles import pools

T = dict(a1=0.5, b1=8.8, c1=17.3, d1=23.7, e1=31.5, f1=47.6)
END = 56.8
MUSIC = [(0, .5), (7, .3), (9, .6), (15, .75), (21, .5), (25, .25), (28.5, .85), (36, .5), (55, .7)]
B = Box(-6.4, 3.3, -2.92, 1.4)
def pages(c, x, y, s, a, k=7):
    for i in range(k): o = (k - 1 - i) / 2 - (k - 1) / 4; bars_page(c, x + .30 * s * (i - (k - 1) / 2), y + .16 * s * ((k - 1) / 2 - i), 2.9 * s, 3.8 * s, 11, a, seed=i)
def heap(m, c, v):
    a, t = v["a"], m.time
    if a < .01: return
    pools(c, a, 0., t); x = v["x"] + .10 * np.sin(2.1 * t) * v["sway"]; c.save(); c.translate(x, -.25); c.rotate(.045 * np.sin(2.1 * t + .6) * v["sway"]); pages(c, 0, 0, 1.12 * v["s"], a, 9); c.restore()
ROWS = ["She poured water from the bottle", "into the cup, and then she sat", "down by the window to read the", "letter once more. It had rained", "all morning. Outside, somebody", "was calling a dog that wouldn't", "come, and the kettle had begun", "to hum in the kitchen downstairs"]
LETTERS = [q for k, r in enumerate(ROWS) for q in outline(label(r, 0, 2.55 - .72 * k, 40, INK, "SEMIBOLD"))]; MID = [(q.min((0, 1)) + q.max((0, 1))) / 2 for q in LETTERS]
AIM = min(range(len(LETTERS)), key=lambda i: np.hypot(MID[i][0] - .9, MID[i][1] - .35)); C0 = MID[AIM]
def flight(m, c, v):
    """Down into one letter. z 0: the whole page. z 1: a single letter fills the frame, and it's made of fingerprints."""
    a, z = v["a"], v["deep"]
    if a < .01: return
    k = np.exp(np.log(26.) * z) * (.98 + .02 * z); u = sm(z * 1.6); cx, cy = C0 * u; c.save(); c.scale(k, k); c.translate(-cx, -cy); d = sm((z - .16) / .17); paper = mixed(rgb(PAPER), rgb("#12141C"), d); box(c, 0, .05, 11.6 + 1.4, 7.4, .06, paper, a); w, h = 7.4 / k, 4.3 / k
    for q, (x, y) in zip(LETTERS, MID):
        if abs(x - cx) > w + .3 or abs(y - cy) > h + .3: continue
        if d < .99: trace(c, q); ink(c, "#2B2D36", a * (1 - d)); c.fill()
        if d > .01: trace(c, q); ink(c, "#39435C", a * d); c.fill(); trace(c, q); whorls(c, "#FFFFFF", a * d, .046)
    c.restore()
def wall(m, c, v):
    """Pages upon pages: everything it has read."""
    a, z = v["a"], v["deep"]
    if a < .01: return
    st = np.exp(np.log(5.) * (1 - z) + np.log(.42) * z); nx, ny = int(7.6 / st) + 1, int(4.4 / st) + 1
    for i in range(-nx, nx + 1):
        for j in range(-ny, ny + 1):
            x, y = i * st, j * st * 1.25
            if abs(y) > 4.2 + st * .6: continue
            if st > 1.1: bars_page(c, x, y, st * .84, st * 1.10, 9, a, seed=(i * 31 + j * 7) % 97)
            else: rect(c, x - st * .42, y - st * .55, st * .84, st * 1.1, PAPER, a * (.62 + .38 * ((i * 37 + j * 61) % 10) / 10)); [stroke(c, [(x - st * .32, y + st * (.36 - .18 * r)), (x + st * (.30 - .1 * (r % 2)), y + st * (.36 - .18 * r))], st * .06, "#8D8675", a) for r in range(5)]
def race(m, c, v):
    a, t = v["a"], m.time
    if a < .01: return
    axes(c, B, a); hills(c, B, 72, a, t, gold=1 - .75 * v["dim"], wide=1.05); h = 62.; Y = B.y(white_at(h)); x, y = mixed((5.35, -2.92), (B.x(h), Y + .04), sm(v["on"])); y += 1.2 * np.sin(np.pi * sm(v["on"])); 
    if v["d"] > .01: f = v["d"]; s = np.linspace(0, f, 40); P = [(3.3 + 3.35 * u, B.y(gold_at(72)) + 1.75 * u ** 1.4) for u in s]; dashed(c, P, .10, GOLD, a, (.24, .20)); light(c, *P[-1], .14, GOLD, a); dashed(c, [(3.3 + 3.35 * u, B.y(white_at(72)) + .05 * u) for u in s], .08, INK, a, (.24, .20))
    tower_at(c, m, x, y, v["h"], a * v["tw"])


class Card(Story):
    T, sid = T, "s06_card"
    def construct(self):
        H = Painted(heap, a=0., x=0., s=1., sway=1.); self.add(H); sl, sr = label("what people found out", -4.0, 3.25, 34, INK, "BOLD"), label("a way of finding out", 4.0, 3.25, 34, GOLD, "BOLD"); self.play(H.to("a", 1.), FadeIn(sl), FadeIn(sr), run_time=.5); self.on("a1", "text", d=-.2); cp = plate("all that text", 0, -3.4, 50); self.go(FadeIn(cp)); self.on("a1", "which", d=-.2); q1, q2 = label("?", -5.2, -.3, 190, INK, "BOLD"), label("?", 5.2, -.3, 190, GOLD, "BOLD"); self.play(FadeIn(q1), FadeIn(q2), run_time=.4)
        self.play(H.to("x", -1.1), run_time=1.0); self.play(H.to("x", 1.1), run_time=1.5); self.w("b1", .1); self.play(H.to("x", 0.), run_time=.5); self.on("b1", "right", d=-.6); self.play(H.to("x", 3.7), H.to("sway", 0.), FadeOut(q1), FadeOut(q2), FadeOut(cp), run_time=.6)
        # ---- look closely
        self.on("b1", "but", d=-.1); F = Painted(flight, a=0., deep=0.); self.add(F); self.play(H.to("s", 2.6), H.to("x", 0.), H.to("a", 0.), F.to("a", 1.), FadeOut(sl), FadeOut(sr), run_time=.6); self.remove(H); self.play(F.to("deep", 1.), run_time=2.9, rate_func=rate_functions.ease_in_out_sine); self.w("c1", -1.6); W_ = Painted(wall, a=0., deep=0.); self.add(W_); self.play(F.to("a", 0.), W_.to("a", 1.), W_.to("deep", .25), run_time=.4, rate_func=linear); self.remove(F); self.play(W_.to("deep", 1.), run_time=1.2)
        # ---- which of the two
        R = Painted(race, a=0., tw=1., on=0., h=3.3, dim=0., d=0.); self.add(R); src = corner(); ax = days(B, 26, -.42); self.play(W_.to("a", 0.), R.to("a", 1.), FadeIn(src), FadeIn(ax), run_time=.6); self.remove(W_); hd = label("Which one is a language model?", -1.35, 3.1, 50, INK, "BOLD"); self.on("c1", "which", d=-.3); self.go(FadeIn(hd)); a1, a2 = plate("human games?", -1.2, -1.75, 44), plate("only the rules?", -1.3, 1.95, 44, GOLD); self.play(FadeIn(a1), FadeIn(a2), run_time=.4)
        self.on("d1", "human", d=-.3); self.play(FadeOut(a2), FadeOut(hd), FadeOut(a1), R.to("on", 1.), R.to("dim", 1.), run_time=1.0); g = slab(["guesses what a person", "would write next"], -3.1, 2.35, 44, weight="BOLD"); self.on("d1", "guess", d=-.2); self.go(FadeIn(g)); self.on("d1", "good", d=-.6); g2 = slab(["guesses what a person", "would play next"], -3.1, .75 + 1.6, 44, weight="BOLD"); self.play(FadeOut(g), FadeIn(g2), run_time=.35)
        # ---- his own words
        self.w("e1", .3); nm = label("Rich Sutton, 2025", -3.15, 3.25, 50, INK, "BOLD"); s2 = small("Sutton with Dwarkesh Patel, 26 Sept 2025", -6.75, -3.74); self.play(FadeOut(g2), FadeIn(nm), run_time=.4); self.on("e1", "language", d=-.3); wq = slab(["language models:", "a case of his lesson?"], -3.15, 2.0, 44); self.go(FadeIn(wq)); self.on("e1", "massive", d=-.8); w1 = slab(["“a way of using", "massive computation”"], -3.15, 2.0, 44, color=GOLD); self.go(FadeOut(wq), FadeIn(w1), FadeIn(s2)); self.on("e1", "putting", d=-.5); w2 = slab(["“a way of putting in", "lots of human knowledge”"], -3.0, -1.75, 40); self.go(FadeIn(w2)); self.on("e1", "better", d=-.3); self.play(R.to("h", 3.0), run_time=.5); self.play(R.to("h", 3.3), run_time=.6)
        self.w("f1", .3); self.play(FadeOut(w1), FadeOut(w2), run_time=.35); w3 = slab(["“a classic case of", "the bitter lesson”"], -3.15, 2.0, 46, weight="BOLD"); self.on("f1", "classic", d=-.3); self.go(FadeIn(w3)); self.on("f1", "expects", d=-.2); self.play(R.to("dim", 0.), R.to("d", 1.), run_time=1.6, rate_func=linear); ex = plate("his expectation", 4.95, 3.5, 34, GOLD); self.go(FadeIn(ex), t=.3); self.on("f1", "learn", d=-.2); w4 = slab(["learning from", "their own experience"], -3.15, -1.75, 44, color=GOLD); self.go(FadeIn(w4)); self.finish(END)
