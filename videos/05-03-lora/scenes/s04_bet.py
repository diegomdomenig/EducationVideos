"""5.3, scene 4: why should so small a change do? One signal through a pair, and the bet. Quote and score: Hu et al. 2021, page 4 and Table 6."""
from kit import *

T = dict(a1=0.5, b1=7.0, b2=17.1, c1=22.2, c2=30.9, d1=38.2, d2=45.5, e1=53.6, e2=60.9)
END = 72.0
MUSIC = [(0, .35), (7, .5), (22, .4), (30, .7), (38, .5), (53, .3), (60, .75)]
R = np.random.default_rng(6); NOISE = [np.sign(q) * np.abs(q) ** .6 for q in (gaussian_filter(R.normal(size=(16, 16)), .3) for _ in range(24))]; NOISE = [q / np.abs(q).max() for q in NOISE]; LOWR = [np.outer(gaussian_filter(R.normal(size=16), 1.), gaussian_filter(R.normal(size=16), 1.)) for _ in range(4)]; LOWR = [q / np.abs(q).max() for q in LOWR]; SPOT = {(1, 3): 0, (3, 9): 1, (2, 6): 2, (4, 1): 3}


def cloud(m, c, v):          # possible changes: nearly all noise
    dx, dy = 1.24, 1.24; off = (m.time * .12) % dx
    for i in range(6):
        for j in range(13):
            X, Y = -7.2 + (j + .5) * dx - off + .1, 3.1 - i * dy; k = SPOT.get((i, j)); M = NOISE[(i * 7 + j * 5) % 24] if k is None else LOWR[k]; o = np.empty((16, 16, 4)); 
            if k is None: o[..., :3] = rgb("#B9C2D8"); o[..., 3] = .10 + .62 * np.abs(M); image(c, o, X, Y, 1.08, 1.08, mix(.75, .28, v["pick"]))
            else: image(c, tint(M, 1.9), X, Y, 1.08, 1.08, 1.); ink(c, GOLD, v["pick"]); c.set_line_width(.07); c.rectangle(X - .57, Y - .57, 1.14, 1.14); c.stroke(); glow(c, X, Y, 1.3, GOLD, .35 * v["pick"])


r0, c0 = np.array([.9, -.5, .3, .8, -.9, .2, -.4, .7]), np.array([.5, 1., -.4, .8, -.9, .3, .6, -.7])
def signal(t): return .75 * np.sin(t * .75) * r0 / np.linalg.norm(r0) * 1.6 + .32 * np.sin(np.arange(8) * 2.1 + t * np.array([.5, .8, .6, .9, .7, .55, .85, .65]))
def through_pair(m, c, v):          # signal, row, one number, column, answer
    s = signal(m.time); n = float(s @ r0) / 2.0; h = .72; y = lambda i: 2.75 - i * h; bg = lambda x, i, a, w=1.05: rect(c, x - w / 2, y(i) - .31, w, .62, "#1B202D", a)
    def cellv(x, i, val, a, gold, w=1.05): bg(x, i, a, w); rect(c, x - w / 2, y(i) - .31, w, .62, GOLD if (gold and val > 0) else "#EDF1FA", a * min(1, abs(val)) * (1 if val > 0 else .55)); ink(c, GOLD if gold else SOFT, a); c.set_line_width(.03); c.rectangle(x - w / 2, y(i) - .31, w, .62); c.stroke()
    for i in range(8):
        cellv(-5.7, i, s[i], v["sig"], False); cellv(-3.9, i, r0[i], v["row"], True)
        k = s[i] * r0[i]
        if v["num"] > .01: stroke(c, [(-3.3, y(i)), (-.95, y(3.5))], .02 + .10 * abs(k), GOLD if k > 0 else "#EDF1FA", v["num"] * (.25 + .6 * min(1, abs(k))))
        if v["col"] > .01: stroke(c, [(.95, y(3.5)), (3.0, y(i))], .02 + .10 * abs(n * c0[i]), GOLD if n > 0 else "#EDF1FA", v["col"] * .6); cellv(3.6, i, c0[i], v["col"], True)
        if v["ans"] > .01: val = n * c0[i]; X = 5.35; stroke(c, [(X, y(i) - .3), (X, y(i) + .3)], .02, SOFT, v["ans"]); L = 1.35 * np.clip(val, -1, 1) * .8; rect(c, min(X, X + L), y(i) - .22, abs(L), .44, GOLD if val > 0 else "#EDF1FA", v["ans"])
    a = v["num"]
    if a > .01:
        glow(c, 0, y(3.5), 1.9, GOLD, .35 * a * min(1, abs(n) + .2)); disc(c, 0, y(3.5), 1.0, "#1B1F2B", a); ink(c, GOLD, a); c.set_line_width(.06); c.new_sub_path(); c.arc(0, y(3.5), 1.0, 0, 7); c.stroke(); num(c, ("-" if n < -.05 else "") + f"{abs(n):.1f}", 0, y(3.5) - .27, .52, INK, a, step=.62)


def plane(m, c, v):          # 3.3's circle. close: Adam's four ones; second: another pair
    x, y, s = 2.7, .45, 1.85
    for k in range(-9, 10): stroke(c, [(x + k * s / 2, -4), (x + k * s / 2, 4)], .012 if k else .025, "#3A4258", .9); stroke(c, [(-1.55, y + k * s / 2), (7.2, y + k * s / 2)], .012 if k else .025, "#3A4258", .9)
    rect(c, -7.2, -4, 5.6, 8, BG); M = np.eye(2) * (1 - v["close"]) + v["close"] * np.ones((2, 2)) + v["second"] * .55 * np.array([[1, -1], [-1, 1]]); a = np.linspace(0, 2 * np.pi, 121); P = (M @ np.stack([np.cos(a), np.sin(a)])) * s + np.array([[x], [y]])
    stroke(c, P.T, .22, GOLD, .10); stroke(c, P.T, .07, INK if v["second"] < .02 else GOLD, 1.)
    for k in range(0, 120, 5): u = (k + m.time * 6) % 120; q = (M @ np.array([np.cos(u * np.pi / 60), np.sin(u * np.pi / 60)])) * s + [x, y]; disc(c, *q, .075, HOT)
    d = 1.75; X0, Y0 = -4.3, .85
    for i in range(2):
        for j in range(2): X, Y = X0 + j * d, Y0 - i * d; rounded(c, X - .8, Y - .8, 1.6, 1.6, .13); ink(c, "#2A2E3C"); c.fill_preserve(); ink(c, SOFT); c.set_line_width(.04); c.stroke(); val = M[i, j] if v["second"] > .01 else 1.; num(c, f"{val:.0f}" if v["second"] < .01 else f"{'-' if val < -.05 else ''}{abs(val):.1f}", X, Y - (.37 if v["second"] < .01 else .28), .74 if v["second"] < .01 else .56, INK)
        for (X, Y) in ((X0 - d - .1, Y0 - i * d), (X0 + i * d, Y0 + d + .1)): rounded(c, X - .75, Y - .75, 1.5, 1.5, .13); ink(c, "#4A3F1C", v["ed"]); c.fill_preserve(); ink(c, GOLD, v["ed"]); c.set_line_width(.05); c.stroke(); num(c, "1", X, Y - .37, .74, GOLD, v["ed"])


ANG = np.random.default_rng(9).uniform(0, np.pi, 230); LEN = np.random.default_rng(10).uniform(.65, 1, 230); FEW = (0.32, 1.25, 2.35)
def fan(m, c, v):
    x, y, L = 0., .55, 3.2
    for k, (a, l) in enumerate(zip(ANG, LEN)):
        q = np.clip(v["all"] * 1.4 - .4 * k / 230, 0, 1) * L * l * 1.75; b = (1 - .86 * v["few"]) * (.45 + .3 * np.sin(m.time * 1.5 + k)); d = np.array([np.cos(a), np.sin(a) * .56]); stroke(c, [(x - d[0] * q, y - d[1] * q), (x + d[0] * q, y + d[1] * q)], .028, "#C9D1E4", b)
    for k, a in enumerate(FEW):
        q = np.clip(v["few"] * 1.6 - .3 * k, 0, 1) * 5.7; d = np.array([np.cos(a), np.sin(a) * .56]) * (1 + .03 * np.sin(m.time * 2 + k))
        if q > .05: stroke(c, [(x - d[0] * q, y - d[1] * q), (x + d[0] * q, y + d[1] * q)], .30, GOLD, .15); arrow(c, (x, y), (x + d[0] * q, y + d[1] * q), .10, GOLD, 1., .42); arrow(c, (x, y), (x - d[0] * q, y - d[1] * q), .10, GOLD, 1., .42)


def two(m, c, v):
    frozen(c, -3.45, .35, 5.4, 1., m.time, 1.); sheet(c, 3.45, .35, 5.4, change((1, 1, 1, 1)), v["r"], back=1.)


def quote(m, c, v):
    k = v["bars"]; a = 1 - k
    if a > .01:
        page(c, 0, .1, 12.2, 6.8, a); print_lines(c, -5.4, 2.85, 10.8, 5, a, .32, 4); print_lines(c, -5.4, -1.05, 10.8, 6, a, .32, 9); L = 6.05 * v["mark"]; rect(c, -5.4, .13, L, .92, "#FFD84A", .8 * a)
    if k > .01:
        for y, val, col, q in ((2.1, 73.8, SOFT, 1.), (0., 73.7, GOLD, v["b4"]), (-2.1, 73.4, GOLD, v["b1"])): rect(c, -2.6, y - .55, 9.2, 1.1, "#1B1F2B", k); bar(c, -2.6, y, 9.2 * val / 100 * min(q, k), 1.1, col, k)


class Bet(VoiceScene):
    T, sid = T, "s04_bet"
    def construct(self):
        S = Shot(cloud, a=0., pick=0.); S.tag(); self.show(S); self.go(S, .4, a=1.); self.at("a1", 2.6); self.go(S, .6, pick=1.)
        P = Shot(through_pair, sig=0., row=0., num=0., col=0., ans=0.); P.say("signal", -5.7, -3.2, 34, SOFT, "sig"); P.say("row", -3.9, -3.2, 34, GOLD, "row"); P.say("how much", 0, 2.55, 38, INK, "num", weight="BOLD"); P.say("of this pattern", 0, 2.0, 38, INK, "num", weight="BOLD"); P.say("column", 3.6, -3.2, 34, GOLD, "col"); P.say("added", 5.5, -3.2, 34, INK, "ans"); P.tag()
        self.at("b1", -.3); self.show(P); self.play(S.to("a", 0.), P.to("a", 1.), P.to("sig", 1.), run_time=.6); self.drop(S); self.at("b1", 2.3); self.go(P, .5, row=1.); self.at("b1", 4.2); self.go(P, .7, num=1.); self.at("b2", 0.); self.go(P, .5, col=1.); self.at("b2", 1.4); self.go(P, .6, ans=1.)
        Q = Shot(plane, close=0., second=0., ed=0., n1=0., n2=0.); Q.say("Adam's four ones", -4.0, -2.65, 42, SOFT, lambda: 1 - Q["n2"]); Q.say("one pair: a line", 2.7, -3.35, 44, GOLD, "n1", weight="BOLD"); Q.say("two pairs", 2.7, -3.35, 44, GOLD, "n2", weight="BOLD"); Q.tag()
        self.at("c1", -.35); self.swap(P, Q, .6); self.at("c1", 3.6); self.go(Q, .6, ed=1.); self.at("c1", 6.2); self.go(Q, 1.3, close=1.); self.at("c2", .6); self.go(Q, .4, n1=1.); self.at("c2", 4.3); self.go(Q, .3, n1=0., ed=0.); self.go(Q, 1.2, second=1.); self.go(Q, .3, n2=1.)
        F = Shot(fan, all=0., few=0., n1=0., n2=0.); F.say("learning from scratch", 0, -3.35, 44, INK, "n1", weight="BOLD"); F.say("bringing out a voice it already has?", 0, -3.35, 44, GOLD, "n2", weight="BOLD"); F.tag(); self.at("d1", -.35); self.swap(Q, F, .5); self.go(F, 2.2, all=1.); self.at("d1", 4.2); self.go(F, .4, n1=1.); self.at("d2", .4); self.go(F, .25, n1=0.); self.go(F, .3, n2=1.); self.at("d2", 5.2); self.go(F, 1.6, few=1.)
        W = Shot(two, r=0., b=0.); W.say("thousands of pairs", -3.45, -3.15, 46, SOFT, "b", weight="BOLD"); W.say("a few?", 3.45, -3.15, 46, GOLD, "r", weight="BOLD"); W.tag(); self.at("e1", -.35); self.swap(F, W, .5); self.at("e1", 1.0); self.go(W, .6, r=1.); self.at("e1", 4.0); self.go(W, .5, b=1.)
        Z = Shot(quote, mark=0., bars=0., b4=0., b1=0.); Z.say("we hypothesize", -5.25, .36, 66, "#22242C", lambda: 1 - Z["bars"], 1, "BOLD"); Z.cite("Hu et al. 2021, page 4 and Table 6"); [Z.say(s, -2.95, y - .18, 36, col, on, -1) for s, y, col, on in (("full training", 2.1, INK, "bars"), ("four pairs", 0., GOLD, "b4"), ("one pair", -2.1, GOLD, "b1"))]; [Z.say(s, 5.45, y - .19, 46, INK, on, 0, "BOLD") for s, y, on in (("73.8%", 2.1, "bars"), ("73.7%", 0., "b4"), ("73.4%", -2.1, "b1"))]
        self.at("e2", -.3); self.swap(W, Z, .5); self.at("e2", 2.8); self.go(Z, .8, mark=1.); self.at("e2", 5.0); self.go(Z, .7, bars=1.); self.go(Z, .6, b4=1.); self.at("e2", 8.0); self.go(Z, .8, b1=1.); self.finish(END, Z)
