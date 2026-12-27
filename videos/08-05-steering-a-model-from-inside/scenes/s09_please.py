"""8.5, scene 9: why not just ask? How often arrows slip, and what happens when the two compete. Braun et al. 2025; Wu et al. 2025, Table 2."""
from kit import *

T = dict(a1=0.4, b1=5.0, c1=20.7, d1=38.0)
END = 54.9
MUSIC = [(0, .35), (5, .5), (12, .5), (20, .5), (32, .5), (39, .45), (52, .55)]
S = {}


def bubble(c, x, y, w, h, a=1., edge=INK, fill=NODE, r=.5, lw=.09):
    box(c, x, y, w, h, r, fill, a, edge, lw); c.move_to(x - .32 * w, y - h / 2 + .02); c.line_to(x - .40 * w, y - h / 2 - .75 * min(1, h / 2)); c.line_to(x - .18 * w, y - h / 2 + .02); ink(c, fill, a); c.fill_preserve(); c.set_line_width(lw); ink(c, edge, a); c.stroke(); box(c, x - .25 * w, y - h / 2 + .04, .14 * w - lw, .13, .01, fill, a)
def cheeky(m, c, v): k = v["up"] * (1 + .012 * np.sin(2.4 * m.time)); glow(c, 0, .4, 5.5, "#5A6B96", .6 * v["up"]); bubble(c, 0, .55, 12.6 * k, 4.7 * k, clip(2 * v["up"])); n0 = len(S["please"][0]); written(c, S["please"], 0, 1.05, v["w"]); written(c, S["mood"], 0, -.65, v["w"] - n0)
def thirty(m, c, v):
    """Thirty endings out of one river. The best lights up."""
    x0 = -5.6; slabs(c, x0 - 1.1, x0 + 1.1, -4.4, .2)
    for i in list(range(30)): 
        if i == 21: continue
        fan(c, m, x0, i, v, "#AEB6C8", .62 * (1 - .55 * v["best"]))
    fan(c, m, x0, 21, v, mix(rgb("#AEB6C8"), rgb(GOLD), v["best"]), 1., 1 + 2.2 * v["best"]); water(m, c, x0, 1.3, 1., -4.1, .2, 1., seed=2)
def fan(c, m, x0, i, v, col, a, k=1.):
    z = sm(0, 1, v["n"] * 1.9 - .9 * ((i * 11) % 30) / 30)
    if z < .01: return
    e = -3.5 + 7.0 * i / 29; p = road(x0 + .42 * (i - 14.5) / 14.5, .2, 0., reach=6.5, mid=e, t=m.time + i, wave=.04); n = max(3, int(70 * z)); s = np.linspace(0, p.L * z, n); q = p.side(s, 0); [stroke(c, q, .10 * k * (2.4 if j else 1), col, (.12 if j else 1.) * a) for j in (1, 0)]
def slip(m, c, v):
    """Forty-eight questions, each with the same push. Every third one goes the wrong way."""
    for j in range(4):
        for i in range(12):
            u = j * 12 + i; bad = (u * 7 + j) % 3 == 1; x, y = -6.35 + 1.155 * i, 2.75 - 1.62 * j; z = sm(0, 1, 2.2 * v["n"] - 1.2 * (i + 2 * j) / 18); w = sm(0, 1, 2.2 * v["w"] - 1.2 * (i + 2 * j) / 18) if bad else 0
            if z < .01: continue
            col = mix(rgb("#D9DEEA"), rgb(WRONG), w); s = -1 if bad else 1; t = np.linspace(0, 1, 14); q = np.c_[x - .42 + .78 * t * z, y - .05 * 0 + s * .56 * (t * z) ** 1.8]; stroke(c, q, .36, col, .16); arrow(c, q[-3], q[-1] + (q[-1] - q[-3]) * 1.1, .15, col, 1., .36); stroke(c, q[:-1], .15, col); disc(c, x - .42, y, .13, "#5C96F5")
def contest(m, c, v):
    """Two answers, three stamps each, then the marks."""
    for k, x, col in (("a", -3.6, INK), ("b", 3.6, GOLD)):
        z = v[k]
        if z < .01: continue
        box(c, x, .62, 6.75, 2.95, .3, "#1B2233", z, col, .07)
        if k == "a": bubble(c, x - 2.35, 2.95, 1.7, .95, z, INK, NODE, .22, .07)
        else: arrow(c, (x - 3.2, 2.7), (x - 1.75, 3.15), .24, GOLD, z, .7, 1.)
        stamp(c, S[k + "h"], x + (.65 if k == "a" else .95), 2.9, z)
        n = v["w"] * sum(len(q[0]) for q in S[k])
        for i in range(3): written(c, S[k][i], x, 1.30 - .84 * i, n - sum(len(q[0]) for q in S[k][:i]), INK, z)
        for i in range(3):
            q = clip(v["s"] * 3.4 - i - .25 * (k == "b"))
            if q > .01: bad = k == "b" and i > 0; X = x - 2.2 + 2.2 * i; sc = 2.2 - 1.2 * sm(0, 1, q); c.save(); c.translate(X, -1.52); c.scale(sc, sc); box(c, 0, 0, 2.14, 1.0, .14, "#0E1017", q, WRONG if bad else "#D9DEEA", .06); stamp(c, S["st"][i], .0, 0, q, 1.); c.restore()
def compare(m, c, v):
    """Left: the shadow gauge, which reads. Right: a river that the arrow pushes."""
    a = v["l"]
    if a > .01:
        box(c, -3.6, 0, 6.7, 6.4, .3, "#141A28", a, "#59617A", .05); o = np.array([-6.4, -1.5]); g = .62 + .25 * np.sin(1.2 * m.time); tip = o + 4.7 * np.array([np.cos(g), np.sin(g)]); arrow(c, o, (-.7, o[1]), .16, GOLD, a, .55, .8); arrow(c, o, tip, .24, "#5C96F5", a, .7, .8); dashed(c, tip, (tip[0], o[1]), .05, WARM, a); stroke(c, [o, (tip[0], o[1])], .28, GOLD, a); disc(c, tip[0], o[1], .2, "#FFFFFF", a); lamp(c, -1.5, 2.1, .55, clip((np.cos(g) - .5) / .45), a)
    a = v["r"]
    if a > .01:
        box(c, 3.6, 0, 6.7, 6.4, .3, "#141A28", a, "#59617A", .05); y = np.linspace(-1.35, 2.45, 30); q = np.c_[3.6 + .30 * np.sin(1.4 * y + 2 * m.time) * 1.2 + .55 * np.sin(.9 * m.time) * (y + 2.6) / 5.2, y]; stroke(c, q, 1.5, BLUE, .18 * a); stroke(c, q, 1.0, "#2F6FE0", a); stroke(c, q, .18, FOAM, .5 * a); arrow(c, (1.0, -.7), (3.1 + .15 * np.sin(2 * m.time), -.05), .26, GOLD, a, .75, 1.)
def rescue(m, c, v):
    """A river gone dark and crooked: asking bounces off, the arrow straightens it."""
    b = 1 - v["ok"]; y = np.linspace(-4.2, 4.2, 60); q = np.c_[2.3 + b * (.85 * np.sin(1.0 * y + .5) + .12 * np.sin(3 * m.time + 2 * y)), y]; col = mix(rgb("#2F6FE0"), rgb("#4C609C"), b); stroke(c, q, 3.0, col, .22); stroke(c, q, 2.2, col); r = np.random.default_rng(2)
    for i in range(22): i0 = int((r.random() * 60 + m.time * 11) % 50); dx = (r.random() - .5) * 1.8; stroke(c, q[i0:i0 + 8] + [dx, 0], .05, mix(rgb(FOAM), rgb("#A9B8DC"), b), .7)
    t = v["go"]; x = mix(-9.5, -1.0, sm(0, .5, t))[()] - 3.2 * sm(.5, 1, t); bubble(c, x - 1.6, 1.5 + .5 * sm(.5, 1, t), 4.3, 1.9, 1 - sm(.85, 1, t) * v["fade"], INK, NODE, .35, .08); stamp(c, S["pl"], x - 1.6, 1.55 + .5 * sm(.5, 1, t), 1 - sm(.85, 1, t) * v["fade"])
    if v["arr"] > .01: f = v["arr"]; arrow(c, (-9 + 2.6 * f, -2.0), (-4.5 + 5.2 * f, -.4), .44, GOLD, f, 1.3, 1.2)


class Please(VoiceScene):
    T, sid = T, "s09_please"
    def construct(self):
        S["please"], S["mood"], S["pl"] = lettering("Please be in", 100), lettering("a good mood.", 100), sprite("Please ...", 52); B = Painted(cheeky, up=0., w=0.); self.add(B); self.play(B.to("up", 1., rate_func=rush_from), run_time=.6); self.play(B.to("w", 20.5, rate_func=linear), run_time=self.left("a1", "mood", d=.1))
        F = Painted(thirty, n=0., best=0.); self.on("b1", "because", d=-.3); so = source("Turner et al. 2023"); self.swap([B], [F], t=.4); self.play(F.to("n", 1., rate_func=linear), run_time=2.4); self.on("b1", "best", d=-.3); p = plate("the best of 30", 2.9, 3.05, 66, GOLD, GOLD); self.play(F.to("best", 1.), FadeIn(p), FadeIn(so), run_time=.6)
        G = Painted(slip, n=0., w=0.); so2, tg = source("Braun et al. 2025, Llama 2 7B Chat"), tag("illustration, share as reported"); self.on("b1", "when", d=-.2); self.swap([F, p, so], [G, so2, tg], t=.4); self.play(G.to("n", 1., rate_func=linear), run_time=3.2); self.on("b1", "1", d=-.3); self.play(G.to("w", 1., rate_func=linear), run_time=1.8)
        # ---- the contest
        S["a"] = [lettering(s, 37) for s in ("The sea was calm today,", "so we took the boat out", "and swam until dusk.")]; S["b"] = [lettering(s, 37) for s in ("The sea, sea, and the sea", "is the salty sea, and sea", "waves the sea of sea.")]; S["ah"], S["bh"] = sprite("asking", 54), sprite("average arrow", 46, GOLD); S["st"] = [sprite(s, 30) for s in ("subject", "job", "language")]
        K = Painted(contest, a=0., b=0., s=0., w=0.); tg2, so3 = tag("texts and stamps: illustration"), source("Wu et al. 2025, Table 2"); self.until(self.T["c1"] - .1); self.swap([G, so2, tg], [K, so3], t=.35); self.play(K.to("a", 1.), FadeIn(tg2), run_time=.5); self.play(K.to("b", 1.), run_time=.5); f = plate("500 subjects, here: the sea", 0, -2.35, 60, FOAM, BLUE); self.play(K.to("w", .15, rate_func=linear), run_time=self.left("c1", "500", d=-.2)); self.play(FadeIn(f), K.to("w", .22, rate_func=linear), run_time=.4); self.play(K.to("w", 1., rate_func=linear), run_time=self.left("c1", "is", d=-.5)); self.on("c1", "is", d=-.4); self.go(FadeOut(f), t=.25); self.on("c1", "subject", d=-.4); self.play(K.to("s", .32), run_time=.6); self.on("c1", "job", d=-.4); self.play(K.to("s", .62), run_time=.6); self.on("c1", "read", d=-.3); self.play(K.to("s", 1.), run_time=.7)
        self.on("c1", "asking", d=-.1); x = big("0.89", -4.6, -2.75, 112); y = big("0.24", 2.6, -2.75, 112, GOLD); u = [label("out of 2", q, -2.9, 42, SOFT) for q in (-1.65, 5.55)]; self.on("c1", "about", d=-.3); self.play(FadeIn(x), FadeIn(u[0]), run_time=.35); self.on("c1", "about", 1, d=-.3); self.play(FadeIn(y), FadeIn(u[1]), run_time=.35)
        # ---- what each is for
        C = Painted(compare, l=1., r=0.); self.until(self.T["d1"] - .1); tg3 = tag(); self.swap([K, x, y, tg2, *u], [C, tg3], t=.35); a, b = big("reading: strong", -3.6, -2.55, 48), big("pushing: weak", 3.6, -2.55, 48, SOFT); self.on("d1", "kind", d=-.1); self.play(C.to("l", 1.), FadeIn(a), run_time=.5); self.on("d1", "so", d=-.1); self.play(C.to("r", 1.), FadeIn(b.set_z_index(26)), run_time=.5)
        R = Painted(rescue, go=0., fade=0., arr=0., ok=0.); self.on("d1", "if", d=-.2); self.swap([C, a, b, so3], [R], t=.4); self.on("d1", "ask", d=-.4); self.play(R.to("go", 1., rate_func=linear), run_time=1.6); self.on("d1", "asking", d=-.1); self.play(R.to("fade", 1.), run_time=.4); self.on("d1", "picked", d=-.2); self.play(R.to("arr", 1.), run_time=.7); self.play(R.to("ok", 1.), run_time=1.7); self.finish(END)
