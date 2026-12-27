"""4.2, scene 9: how far the advice carries, and one thing that isn't a line."""
from kit import *

T = dict(a1=0.5, b1=11.2, c1=23.0, d1=37.6, e1=48.3)
END = 63.6
MUSIC = [(0, .5), (11, .35), (29.6, .55), (37.4, .4), (43, .6), (48.3, .35), (58.5, .7)]
M = Map(); W2 = Map((-4.75, -2.85, 6.2, 3.0)); WIDE = dict(x0=15.85, x1=24.05, y0=5.75, y1=12.95)
def rules(m, c, v):
    a = v["a"]; M.grid(c, v, a); M.rule(c, v, lambda l: KAPLAN(l), 15.9, 19.6, OA, a * mix(1, .3, v["lit"]), .05); M.rule(c, v, CHIN, 15.9, 19.6, DM, a * (1 - v["lit"]), .05); M.rule(c, v, CHIN, 15.9, 19.6, GOLD, a * v["lit"], .07)
    if v["s"] > 0: w = mix(.7, 2.1, v["g"]); slab(c, 3.0, -2.55, w, w, m.time, DM, a * v["s"]); stroke(c, [(3.0, -1.85), (3.7, -1.85), (3.7, -2.55)], .03, INK, .7 * a * v["s"] * ease(.1, .3, v["g"]), [.08, .08])


def ratio(m, c, v):
    """Tokens for every parameter, by powers of ten: 1 at the left, 10^dec at the right."""
    X = lambda t: -5.6 + 11.2 * np.log10(t) / v["dec"]; y = -1.2; stroke(c, [(-5.6, y), (5.9, y)], .05, SOFT)
    for d in range(5):
        for k in range(1, 10):
            x = X(k * 10. ** d)
            if x < 5.75: stroke(c, [(x, y), (x, y - (.26 if k == 1 else .13))], .035 if k == 1 else .02, SOFT)
    for t, h, col, g in ((20, .75, DM, v["dm"]), (41.2, 2.35, INK, v["ll"])):
        if g > 0: stroke(c, [(X(t), y), (X(t), y + h * g)], .05, col, min(1, g * 2)); gdot(c, X(t), y + h * g, .13, col, min(1, g * 2))
    if v["ep"] > 0: r = 10 ** mix(np.log10(4), np.log10(40), v["ep"]); a = v["ea"]; rect(c, X(4), -2.75, X(r) - X(4), .45, GOLD, .75 * a); [stroke(c, [(q, -2.3), (q, y)], .025, GOLD, .7 * a, [.08, .09]) for q in (X(4), X(r))]
    if v["wa"] > 0:
        for j in range(9): q = max(0, v["go"] - .03 * j); t = 10 ** mix(np.log10(20), np.log10(1875), q); gdot(c, X(t), y + .28 + .55 * abs(np.sin(9 * np.pi * q)) * (q < 1), .18, GOLD, v["wa"] * (1 - j / 9) ** 2)
        stroke(c, [(X(20), y), (X(20), y + 1.7)], .04, DM, v["wa"])


TH = np.random.default_rng(6).uniform(.3, .85, (40, 3))
def stream(m, c, v):
    """A small model, used over and over: every tile is an answer."""
    t = m.time * .9
    for row in range(5):
        for j in range(12):
            q = (j + .37 * row + t) % 12; x = -3.4 + q * .92; y = -2.45 + 1.02 * row; o = min(1, q * 1.6) * min(1, (12 - q) * .8); k = (j * 5 + row * 7) % 40; rect(c, x, y, .72, .72, PANEL, o); ink(c, SOFT, .8 * o); c.set_line_width(.025); c.rectangle(x, y, .72, .72); c.stroke(); [stroke(c, [(x + .1, y + .55 - .18 * i), (x + .1 + .6 * TH[k, i], y + .55 - .18 * i)], .04, INK, .75 * o) for i in range(3)]
    slab(c, -5.7, -1.2, 1.7, 1.7, m.time, OA)


def ribbon(m, c, v):
    """To scale: 70 billion by 1.4 trillion, and 8 billion by 15 trillion."""
    u, z = .8, .038; slab(c, -6.1, -.95, 1.4 * u, 70 * z, m.time, DM, v["p"], .5); slab(c, -6.1, -2.5, max(.05, 15 * u * v["q"]), 8 * z, m.time, GOLD, min(1, 5 * v["q"]))


def far(m, c, v):
    a = v["a"]; W2.grid(c, v, a); z = np.clip((v["x1"] - 19.75) / 4.3, 0, 1); r = mix(.12, .06, z); W2.rule(c, v, lambda l: line_at("a", l), 15.95, TARGET, OA, a, .055); W2.rule(c, v, lambda l: line_at("e", l), 15.95, TARGET, DM, a, .055)
    for i in range(12):
        x = W2.X(BUD[i], v)
        if x < 6.25: gdot(c, *W2.at(BUD[i], DOTS["a"][i], v), r, OA, a * SEEN["a"][i]); gdot(c, *W2.at(BUD[i], DOTS["e"][i], v), r, DM, a)
    if z > .4: k = a * ease(.4, .8, z); beam(c, (W2.X(TARGET, v), W2.box[1]), (W2.X(TARGET, v), 3.1), INK, k, .05) if W2.X(TARGET, v) < 6.4 else None; [gdot(c, *W2.at(TARGET, line_at(q, TARGET), v), .15, col, k) for q, col in (("a", OA), ("e", DM)) if W2.X(TARGET, v) < 6.4]
    if v["ring"] > 0: p, q = W2.at(BUD[0], DOTS["a"][0], v), W2.at(BUD[2], DOTS["a"][2], v); c.save(); c.translate((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); c.rotate(np.arctan2(q[1] - p[1], q[0] - p[0])); c.scale(1.35 + .06 * np.sin(4 * m.time), .42); c.set_line_width(.06); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink(c, GOLD, v["ring"]); c.set_line_width(.06); c.stroke()


def fall(m, c, v):
    a = v["a"]; stroke(c, [(-5.2, 2.7), (-5.2, -2.5), (5.6, -2.5)], .035, EDGE, a); [stroke(c, [(x, -2.5), (x, 2.7)], .018, "#394052", a) for x in np.linspace(-5.2, 5.6, 7)[1:]]; f = lambda x: 2.2 - .36 * (x + 5.2); x = mix(-5.0, 5.3, v["p"]); beam(c, (-5.0, f(-5.0)), (x, f(x)), GOLD, a, .07); gdot(c, x, f(x), .17, GOLD, a)
    for i in range(11): q = -4.7 + .95 * i; disc(c, q, f(q) + .10 * np.sin(5.1 * i), .08, INK, a * float(q < x))
def mirage(m, c, v):
    """Right answers against size. The first dots lie along the bottom; the rest is the next video."""
    a = v["a"]; stroke(c, [(-5.2, 2.7), (-5.2, -2.3), (5.6, -2.3)], .04, EDGE, a); [stroke(c, [(x, -2.3), (x, 2.7)], .018, "#394052", a) for x in np.linspace(-5.2, 5.6, 7)[1:]]; n = v["n"]
    for i in range(6): o = float(np.clip(n - i, 0, 1)); gdot(c, -4.6 + 1.05 * i, -2.12 + .03 * (i % 2) + .5 * (1 - o), .16, GOLD, a * o)
    if v["lamp"] > 0: x = 3.6; g = cairo.RadialGradient(x, .2, 0, x, .2, 3.2); g.add_color_stop_rgba(0, *rgb(GOLD), .20 * a * v["lamp"] * (.8 + .2 * np.sin(2.6 * m.time))); g.add_color_stop_rgba(1, *rgb(GOLD), 0); c.set_source(g); c.rectangle(-.5, -2.28, 7.5, 6.2); c.fill()


class Past(Clocked):
    T = T
    def construct(self):
        A_ = Painted(rules, a=1., lit=0., s=0., g=0., **VIEW); fr, nx = M.frame(), M.names(A_); n = VGroup(label("OpenAI 0.73", 4.9, 1.05, 28, OA), label("DeepMind 0.50", -3.3, .75, 28, DM)); s = source("Kaplan et al. 2020; Hoffmann et al. 2022"); self.add(A_); self.play(*[FadeIn(x) for x in (A_, fr, nx, n, s)], run_time=.4); self.at("a1", 2.0); self.go(A_.to("lit", 1.), n[1].animate.set_color(GOLD), n[0].animate.set_opacity(.4), t=.7); self.at("a1", 3.6); self.go(A_.to("s", 1.), t=.4); self.go(A_.to("g", 1.), t=2.2); ml = VGroup(label("model", 2.35, -1.6, 26), label("text", 5.65, -2.45, 26)); self.go(FadeIn(ml), t=.3)
        law = plate("20 tokens for every parameter?", -1.2, 2.35, 32, INK, SOFT); self.at("a1", 7.6); self.go(FadeIn(law, shift=.15 * DOWN), t=.4)
        # ---- it depends
        self.at("b1", -.2); B = Painted(ratio, dec=2., dm=0., ll=0., ep=0., ea=1., wa=0., go=0.); X = lambda t, d=2.: -5.6 + 11.2 * np.log10(t) / d; tk = VGroup(*[label(str(t), X(t), -1.88, 28, SOFT) for t in (1, 10, 100)]); h = label("tokens for every parameter, at the best size", 0, 3.2, 34); s2 = source("Llama 3 paper 2024, p. 8; Besiroglu et al. 2024, p. 6"); self.play(*[FadeOut(x) for x in (A_, fr, nx, n, s, ml, law)], *[FadeIn(x) for x in (B, tk, h, s2)], run_time=.45); self.remove(A_, nx); d = label("DeepMind: 20", X(20) - 1.75, -.55, 32, DM); self.at("b1", .6); self.go(B.to("dm", 1.), FadeIn(d), t=.6); l = label("Llama 3: 41", X(41.2) - 1.75, 1.02, 36, INK, "BOLD"); self.at("b1", 4.9); self.go(B.to("ll", 1.), t=.8); self.go(FadeIn(l), t=.3)
        e = label("Epoch, for the largest budgets: 4 to 40", X(12.6), -3.3, 30, GOLD); self.at("b1", 7.4); self.go(FadeIn(e), t=.4); self.at("b1", 8.7); self.go(B.to("ep", 1.), t=1.5)
        # ---- past the best point, on purpose
        self.at("c1", -.2); self.play(*[FadeOut(x) for x in (l, e, d, s2, h, tk)], B.to("ll", 0.), B.to("ea", 0.), run_time=.3); tk = VGroup(*[label(t, X(q, 4.), -1.88, 28, SOFT) for q, t in ((1, "1"), (10, "10"), (100, "100"), (1000, "1,000"), (10000, "10,000"))]); self.play(B.to("dec", 4.), B.to("dm", 0.), B.to("wa", 1.), run_time=.6); w = label("the best point", X(20, 4.), .75, 34, DM); h = label("tokens for every parameter", 0, -2.7, 28, SOFT); self.go(FadeIn(tk), FadeIn(w), FadeIn(h), t=.3); self.at("c1", 1.3); self.go(B.to("go", 1.), t=2.0, rate_func=linear)
        self.at("c1", 3.75); Q = Painted(stream); il = tag(); k = VGroup(label("small and cheap", -4.85, 1.0, 30, OA), label("every tile is an answer", 1.9, 3.15, 32)); self.play(*[FadeOut(x) for x in (B, tk, w, h)], FadeIn(Q), FadeIn(k), FadeIn(il), run_time=.4); self.remove(B)
        self.at("c1", 6.5); K = Painted(ribbon, p=0., q=0.); s3 = source("Llama 3 paper and model card, 2024"); sc = tag("to scale"); self.play(*[FadeOut(x) for x in (Q, k, il)], FadeIn(K), K.to("p", 1.), FadeIn(sc), FadeIn(s3), run_time=.4); self.remove(Q); ch = typed(["Chinchilla", "70 billion parameters", "1.4 trillion tokens"], -4.7, 1.0, 30, .5, DM); self.go(FadeIn(ch), t=.3); la = label("small Llama 3: 8 billion parameters", -2.0, -1.75, 30, GOLD); self.at("c1", 8.4); self.go(FadeIn(la), t=.3); self.go(K.to("q", 1., rate_func=linear), t=1.9); lb = label("15 trillion tokens", 4.2, -1.75, 30, GOLD); self.go(FadeIn(lb), t=.3); big = VGroup(label("nearly 2,000", 3.9, 1.0, 64, GOLD, "BOLD"), label("tokens for each parameter", 3.9, .35, 30)); self.at("c1", 12.1); self.go(FadeIn(big, scale=1.12), t=.4)
        # ---- back to the first dots
        self.at("d1", -.2); F = Painted(far, a=1., ring=0., **WIDE); fr, nx = W2.frame(), W2.names(F, 6, 13); s4 = source("Porian et al. 2024, Figure 1"); n = VGroup(label("OpenAI's choices: mostly the model", .15, 2.35, 28, OA), label("all four changed: both alike", 2.6, -1.0, 28, DM)); self.play(*[FadeOut(x) for x in (K, ch, la, lb, big, s3, sc)], *[FadeIn(x) for x in (F, fr, nx, s4)], run_time=.45); self.remove(K); self.at("d1", 1.6); self.go(FadeIn(n), t=.4); self.at("d1", 5.0); self.go(FadeOut(n), t=.3); self.play(*[F.to(q, z) for q, z in VIEW.items()], run_time=2.5, rate_func=rate_functions.ease_in_out_cubic); self.go(F.to("ring", 1.), t=.4); p = plate("what was counted?", 1.7, -1.75, 36, GOLD, GOLD); self.at("d1", 8.9); self.go(FadeIn(p), t=.35)
        # ---- two numbers
        self.at("e1", -.2); L = Painted(fall, a=1., p=0.); il = tag(); ax = VGroup(label("average surprise", 2.6, 2.2, 38, GOLD), label("model size", .2, -3.05, 28, SOFT)); self.play(*[FadeOut(x) for x in (F, fr, nx, s4, p)], *[FadeIn(x) for x in (L, il, ax)], run_time=.45); self.remove(F, nx); self.at("e1", .8); self.go(L.to("p", 1., rate_func=linear), t=4.0)
        cd = label("47 + 38 = ?", 0, .2, 120, INK, "BOLD"); self.at("e1", 5.5); self.play(FadeOut(L), FadeOut(ax), FadeIn(cd, scale=1.15), run_time=.4); self.remove(L); Z = Painted(mirage, a=1., n=0., lamp=0.); ax = VGroup(label("right answers", -3.75, 2.95, 28, SOFT), label("model size", .2, -2.85, 28, SOFT)); self.at("e1", 7.6); self.play(cd.animate.scale(.42).move_to([-2.4, 1.5, 0]), FadeIn(Z), FadeIn(ax), run_time=.6); self.go(Z.to("n", 6., rate_func=linear), t=1.9); self.at("e1", 10.4); self.go(Z.to("lamp", 1.), t=1.0)
        self.at("e1", 12.4); nxt = plate("Next: The Mirage", 0, .25, 52, GOLD, GOLD); self.go(FadeIn(nxt), cd.animate.set_opacity(0), t=.5); self.finish(END)
