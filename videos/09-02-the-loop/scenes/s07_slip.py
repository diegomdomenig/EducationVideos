"""9.2, scene 7: the slip came back as text. Then real agents."""
from kit import *
from kit import _rain

T = dict(a1=0.4, b1=8.6, c1=17.5, c2=24.5, d1=29.2, d2=34.0, d3=38.8, e1=46.2)
END = 53.4
MUSIC = [(0, .3), (8, .9), (17, .4), (28, .4), (38, .7), (44, .4)]
def single(m, c, v):
    """One strand beside the eight rounds. n: rounds reached; dead: it goes out at the slip; heal: it burns up again."""
    a, x, n = v["a"], 5.55, v["n"]; y = lambda r: 3.12 - .83 * (r - 1); f = lambda r: (x + .05 * np.sin(1.3 * m.time + 1.7 * r), y(r)); P = lambda p, q: [f(r) for r in np.linspace(p, q, 30)]
    def line(p, q, col, o):
        if q > p + .01: stroke(c, P(p, q), .75, col, .12 * o * a); stroke(c, P(p, q), .26, col, o * a)
    line(.4, min(n, 3), "#FFF6E0", 1.)
    if n > 3:
        h = v["heal"]; dead = v["dead"]; line(3, 3.0 + 1.0 * min(1, n - 3), RED, .85 * (1 - .75 * dead)); h > .01 and line(4., 4 + 4.5 * h, GOLD, 1.); X, Y = f(3.); glow(c, X, Y, 1.3, RED, .7 * a * (1 - .5 * dead)); h > .01 and (glow(c, *f(4.), 1.4, GOLD, .8 * h * a), stroke(c, [(f(4.)[0] - .42, f(4.)[1] + .28), (f(4.)[0] + .42, f(4.)[1] - .28)], .16, "#FFF6D0", a), glow(c, *f(4 + 4.5 * h), 1.0, WARM, .9 * a))
    else: glow(c, *f(n), 1.0, WARM, .9 * a)
def step(c, x, y, on, red, a, i):
    """One line of thought, 4.6 wide. It lights up as `on` goes to 1."""
    box(c, x, y, 4.6, .62, .10, "#1A1F2C", a, "#4A5268", .03)
    if on > .01: k = RED if red else WARM; [glow(c, x + d, y, 1.1, k, .22 * on * a) for d in (-1.5, 0, 1.5)]; box(c, x, y, 4.6, .62, .10, k, on * a); i != 1 and rect(c, x - 2.0, y - .06, (1.8 + 2.0 * _rain[i + 7, 2]) * on, .12, "#4A0D15" if red else "#6F6857", .8 * on * a)
def chains(m, c, v):
    """Left, thinking on paper: the red of an early slip is carried all the way up. Right, the loop: a stamped tile comes in from outside."""
    a = v["a"]
    for i in range(7):
        y = -2.85 + .84 * i; on = clip01(v["up"] * 7 - i); step(c, v["lx"], y, on, i >= 1, a, i)
        r = clip01(v["up2"] * 7 - i); red = 1. if i in (1,) or i == 2 and v["in_"] < .5 else 0.
        i != 2 and step(c, 3.4, y, r, red > .5, a * v["r"], i)
    if v["in_"] > .01 or v["r"] > .5: q = sm(0, 1, v["in_"]); box(c, mix(9.8, 3.4, q), -1.17, 5.0, .70, .02, "#6B2F38", a * v["r"], DULL); write(c, "26:10", mix(9.8, 3.4, q), -1.17, .38, "#FFE3E3", a * v["r"])
RED3 = set(np.random.default_rng(2).permutation(286)[:98])
def field(m, c, v):
    a = v["a"]
    for i in range(286):
        x, y = -6.24 + (i % 26) * .50, 2.05 - (i // 26) * .50; o = a * clip01(v["in_"] * 1.6 - .6 * (i % 26) / 26); s = i in RED3; u = clip01(v["red"] * 1.7 - .7 * (i % 26) / 26) if s else 0.; g = clip01(v["gold"] * 1.7 - .7 * (i % 26) / 26) if s else 0.; dim = 1 - .55 * v["red"] * (not s)
        u > .1 and glow(c, x, y, .36, GOLD if g > .5 else RED, .4 * u * o); rect(c, x - .18, y - .20, .36, .40, blend("#E9E4D6", blend_hex(RED, GOLD, g), u), o * dim); [rect(c, x - .12, y + .09 - .10 * j, .16 + .07 * ((i + j) % 2), .035, "#6F6857" if u < .5 else "#3A1116" if g < .5 else "#6E5117", o * dim) for j in range(3)]
def blend_hex(a, b, t): return "#%02x%02x%02x" % tuple(int(255 * z + .5) for z in blend(a, b, t))
def share(m, c, v):
    a = v["a"]; x0, w = -6.3, 12.6; ink(c, SOFT, .8 * a); c.set_line_width(.04); c.set_dash([.16, .13]); c.rectangle(x0, -1.6, w, 3.2); c.stroke(); c.set_dash([]); q = w * .572 * v["up"]; glow(c, x0 + q, 0, 2.2, INK, .30 * a); rect(c, x0, -1.6, max(.02, q), 3.2, INK, a)


class Slip(VoiceScene):
    T, sid = T, "s07_slip"
    def construct(self):
        G = rounds(x=-1.15, w=10.9, size=33); L = Painted(single, a=1., n=.5, dead=0., heal=0.); self.add(L); tg = tag("our example, written by hand"); self.play(FadeIn(L), FadeIn(G), FadeIn(tg), run_time=.4); self.play(L.to("n", 2.6, rate_func=linear), run_time=1.3); self.on("a1", "mistake", d=-.3); self.play(L.to("n", 3.9), G[2].animate(rate_func=there_and_back).scale(1.05), run_time=.8); self.on("a1", "run", d=-.2); self.play(L.to("dead", 1.), *[q.animate.set_opacity(.13) for r in G[3:] for q in r], run_time=.8)
        # ---- it came back as text
        self.on("b1", "came", d=-.2); self.play(G[3].animate.set_opacity(1.), run_time=.5); self.on("b1", "2610", d=-.3); hi = SurroundingRectangle(G[3][2], color=GOLD, stroke_width=7, buff=.06, corner_radius=.1).set_z_index(12); self.play(Create(hi), L.to("dead", 0.), run_time=.6); self.on("b1", "next", d=-.2); self.play(L.to("heal", 1., rate_func=linear), LaggedStart(*[r.animate.set_opacity(1.) for r in G[4:]], lag_ratio=.3), run_time=2.0)
        # ---- on paper, and in the loop
        self.on("c1", d=-.25); self.play(*[FadeOut(q) for q in (G, L, hi, tg)], run_time=.25); self.remove(L); K = Painted(chains, a=1., lx=0., r=0., up=0., up2=0., in_=0.); self.add(K); h1 = big("on paper", 0, 3.2, 50, SOFT); il = tag(); self.play(FadeIn(K), FadeIn(h1), FadeIn(il), K.to("up", .29), run_time=.5); self.on("c1", "slip", d=-.2); sl = big("a slip", 0, -2.01, 34, "#FFFFFF"); self.go(FadeIn(sl)); self.play(K.to("up", 1., rate_func=linear), run_time=self.left("c1", "up", d=.5))
        self.on("c2", d=-.2); h2 = big("in the loop", 3.4, 3.2, 50, GOLD); self.play(K.to("lx", -3.4), h1.animate.shift(LEFT * 3.4), sl.animate.shift(LEFT * 3.4), run_time=.5); self.play(FadeIn(h2), K.to("r", 1.), K.to("up2", .29), run_time=.5); self.on("c2", "computer", d=-.5); self.play(K.to("in_", 1.), run_time=.7); self.play(K.to("up2", 1., rate_func=linear), run_time=1.0)
        # ---- real agents
        self.on("d1", d=-.25); self.play(*[FadeOut(q) for q in (K, h1, h2, il, sl)], run_time=.25); self.remove(K); G = rounds(top=2.35, pitch=.78, size=33); wb = big("written by hand", 0, 3.4, 52, GOLD); self.play(FadeIn(G), FadeIn(wb), run_time=.35); self.on("d1", "real", d=-.4); self.play(G.animate.set_opacity(.05), FadeOut(wb), run_time=.4); q = big("Do real agents do this?", 0, .1, 78, GOLD); self.go(FadeIn(q))
        self.on("d2", d=-.15); self.play(FadeOut(G), FadeOut(q), run_time=.25); F = Painted(field, a=1., in_=0., red=0., gold=0.); self.add(F); hd = big("bugs their agent had fixed", 0, 3.2, 54); src = source("Yang et al. 2024, SWE-agent with GPT-4 Turbo, p. 31"); self.play(F.to("in_", 1., rate_func=linear), FadeIn(hd), FadeIn(src), run_time=1.6); self.on("d3", "run", d=-.4); h3 = big("about 1 in 3: a bad edit on the way", 0, 3.2, 54, "#FFB3BB"); self.go(FadeOut(hd), t=.2); self.play(F.to("red", 1., rate_func=linear), FadeIn(h3), run_time=1.1); self.on("d3", "told", d=-.2); h4 = big("told so, and still got there", 0, 3.2, 54, GOLD); self.go(FadeOut(h3), t=.2); self.play(FadeIn(h4), F.to("gold", 1., rate_func=linear), run_time=1.2)
        self.on("e1", d=-.2); self.play(FadeOut(F), FadeOut(h4), run_time=.25); self.remove(F); B = Painted(share, a=1., up=0.); hd = big("after a failed edit", 0, 2.65, 80, SOFT); self.add(B); self.play(FadeIn(B), FadeIn(hd), run_time=.35); self.on("e1", "right", d=-.3); self.play(B.to("up", 1.), run_time=.9); n = big("57%", -2.7, 0, 190, PENCIL); self.on("e1", "57", d=-.2); self.go(FadeIn(n)); ok = big("right in the end", -2.7, -2.5, 62); no = big("never", 3.6, 0, 70, SOFT); self.go(FadeIn(ok), FadeIn(no)); self.finish(END)
