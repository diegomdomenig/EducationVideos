"""8.6, scene 7: does it hold in other models? Ma & Rui 2026; Engels et al. 2024 (8.1); Yang et al. 2024; circuit-tracer's tutorial."""
from kit import *

T = dict(a1=0.5, b1=11.2, c1=25.3, d1=36.9, e1=52.4)
END = 68.0
MUSIC = [(0, .4), (24, .4), (36, .4), (52, .8), (66, .5)]
N = 14; ONE = 9; X14 = np.linspace(-6.45, 6.45, N); H14 = np.array([1.6, 1.9, 2.2, 2.6, 3.0, 3.6, 1.6, 2.1, 2.6, 3.3, 1.6, 2.0, 2.5, 3.9]) * 1.0 + .15; READ = {5, 6, 7, 8, 9, 13}
DAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def case(m, c, v):
    """A tower behind glass, and later small ones that anybody can open."""
    k = v["k"]; X = mix(0, -4.6, k)[()]; s = mix(1, .62, k)[()]; c.save(); c.translate(X, 0); c.scale(s, s); stand_in(m, c, 0, -2.7, 5.5, 4.6, 0, 6, 1., .24)
    g = v["glass"]; box(c, 0, .05, 6.1, 6.7, .2, "#DDE8F5", .10 * g, None); [stroke(c, P, .09, "#DDE8F5", .85 * g) for P in ([(-3.05, -3.3), (3.05, -3.3), (3.05, 3.4), (-3.05, 3.4), (-3.05, -3.3)],)]; stroke(c, [(-2.5, 1.2), (-1.1, 2.9)], .10, "#FFFFFF", .5 * g); stroke(c, [(-2.5, .4), (-.5, 2.9)], .05, "#FFFFFF", .4 * g)
    if g > .3: box(c, 0, -3.25, 1.25, .95, .14, GOLD, g); ink(c, GOLD, g); c.set_line_width(.16); c.arc(0, -2.78, .38, 0, np.pi); c.stroke(); disc(c, 0, -3.2, .15, BG, g); rect(c, -.05, -3.5, .1, .3, BG, g)
    c.restore()
    for i, x in enumerate((-.4, 2.5, 5.4)):
        z = clip(k * 2.4 - .5 * i); z > .01 and (stand_in(m, c, x, -2.2, 3.0 + .7 * i, 2.1, 0, 4 + i, z, .26, i), lit_up(c, x, -2.2, 3.0 + .7 * i, 2.1, 4 + i, z, i, 9, m.time))
def many(m, c, v):
    """Fourteen open models: rhyme readable (lamp), and what happens after a change at the line break."""
    glow(c, 0, -.4, 8, "#3E5380", .55); stroke(c, [(-7.0, -2.40), (7.0, -2.40)], .05, SOFT)
    for i, x in enumerate(X14):
        z = clip(v["n"] * 18 - i); one = i == ONE; f = 1 - .50 * v["only"] * (not one); box(c, x, -2.35 + H14[i] / 2, .98, H14[i] + .16, .10, "#33405E", z * f, "#B9C6E4", .035); stand_in(m, c, x, -2.35, H14[i], .88, 0, 5, z * f, .40, i)
        r = v["read"] * (i in READ); lamp(c, x, -2.35 + H14[i] + .60, .34, r, z * f, GOLD); p = v["push"]
        if p > .01: arrow(c, (x, mix(-3.6, -3.12, p)[()]), (x, -2.48), .13, WARM, p * f, .28)
        if one and v["only"] > .01: glow(c, x, -.4, 2.6, GOLD, .5 * v["only"])
def ring(m, c, v):
    x0 = -3.35 * v["side"]; R = 2.55 - .2 * v["side"]; ink(c, "#59617A", 1.); c.set_line_width(.04); c.new_sub_path(); c.arc(x0, 0, R, 0, 7); c.stroke(); glow(c, x0, 0, R * 1.5, "#33456B", .5)
    for i, d in enumerate(DAY): g = np.pi / 2 - 2 * np.pi * i / 7; x, y = x0 + R * np.cos(g), R * np.sin(g); on = v["read"]; glow(c, x, y, 1.2, WARM, .4 * on); box(c, x, y, 1.5, .95, .18, NODE, 1., GOLD if i == 0 else INK, .05); stamp(c, T_(d, 44), x, y)
    z = v["side"]
    if z > .01:
        for y, t, ok, a in ((1.35, "you can read it", True, clip(z * 2 - 1)), (-1.35, "GPT-2 uses it?", False, v["no"])):
            s = T_(t, 58); stamp(c, s, 3.75, y, a); y -= .95; (tick(c, 3.75, y, .30, a, .11) if ok else dashed(c, (3.0, y), (4.5, y), .10, GREY, a))
BASE, FULL = -2.35, 4.8
COUPLET = ("He saw a carrot and had to grab it,", "His hunger was like a starving rabbit")
def couplet(m, c, v):
    """The two lines from the scene before, with the line break glowing."""
    sea(c, .30); glow(c, 0, 1.6, 7, "#33456B", .5); p = .5 + .5 * np.sin(2.6 * m.time)
    for y, s in ((2.65, COUPLET[0]), (.95, COUPLET[1])): q = T_(s, 48); box(c, 0, y, 13.3, 1.35, .18, "#171D2B", .97, "#59617A", .035); stamp(c, q, -6.4 + q[1] / 2, y)
    glow(c, 6.0, 2.65, 1.7, GOLD, .4 + .3 * p); box(c, 6.0, 2.65, .95, 1.0, .18, "#241F10", 1., GOLD, .07); stroke(c, [(6.2, 2.9), (6.2, 2.55), (5.8, 2.55)], .07, GOLD); poly(c, [(5.67, 2.55), (5.88, 2.72), (5.88, 2.38)], GOLD)
def halves(m, c, v):
    stroke(c, [(-6.75, BASE), (6.75, BASE)], .04, EDGE)
    for x, k, p in ((-3.4, "a", .80), (3.4, "b", .05)): box(c, x, BASE + FULL / 2, 4.6, FULL, .03, "#171C28", 1., "#3A4358", .03); column(c, x, BASE, 4.6, FULL * p * v[k], INK)
def chain(m, c, v):
    glow(c, 0, 0, 6, "#33456B", .4)
    for i, (w, x) in enumerate((("fact 1", -4.6), ("silent step", 0), ("fact 2", 4.6))):
        z = clip(v["k"] * 3 - i); capsule(c, w, x, .3, z, GOLD if i == 1 else WARM, 56, clip(v["k"] * 4), 1., 1.4)
        if i < 2: thread(c, np.c_[np.linspace(x + (1.5 if i == 0 else 2.5), x + (2.2 if i == 0 else 3.15), 20), np.full(20, .3)], clip(v["k"] * 3 - i - .5), 1., .18, WARM, 1., m.time)
    if v["cut"] > .01: P = curve_((-4.6, -.6), (4.6, -.6)); P[:, 1] = -.6 - 1.9 * np.sin(np.pi * np.linspace(0, 1, len(P))); [stroke(c, P[i:i + 2], .07, GREY, v["cut"]) for i in range(0, len(P) - 1, 3)]; box(c, 0, -2.5, 6.4, .95, .15, NODE, v["cut"], GREY, .04); stamp(c, T_("shortcut ruled out", 46, SOFT), 0, -2.5, v["cut"])


class Others(VoiceScene):
    T, sid = T, "s07_others"
    def construct(self):
        [T_(d, 44) for d in DAY]; [T_(t, 58) for t in ("you can read it", "GPT-2 uses it?")]; [T_(t, 56) for t in ("fact 1", "silent step", "fact 2")]; T_("shortcut ruled out", 46, SOFT); [T_(s, 48) for s in COUPLET]
        C = Painted(case, k=0., glass=0.); nm = plate("Claude 3.5 Haiku", -5.05, 3.3, 32); self.go(FadeIn(C), FadeIn(nm), t=.35); self.on("a1", "nobody", d=-.4); self.play(C.to("glass", 1.), run_time=.9); self.on("a1", "others", d=-.2); self.play(FadeOut(nm), C.to("k", 1.), run_time=1.2); self.on("a1", "anyone", d=-.4); o = plate("open to anyone", 2.6, 3.3, 52, GOLD, GOLD); self.go(FadeIn(o)); self.until(self.T["b1"] - .1)
        # ---- fourteen open models
        M = Painted(many, n=0., read=0., push=0., only=0.); so = source("Ma & Rui 2026; five pairs of lines"); self.swap([C, o], [M, so], t=.4); self.play(M.to("n", 1.), run_time=2.2, rate_func=linear); self.on("b1", "larger", d=-.2); h1 = big("the coming rhyme can be read", 0, 3.4, 54, SOFT); self.go(FadeIn(h1), M.to("read", 1.), t=.6); self.on("b1", "changed", d=-.3); h2 = big("changed at the line break", 0, 3.4, 54, SOFT); self.go(FadeOut(h1), t=.2); self.play(FadeIn(h2), M.to("push", 1.), run_time=.5); self.on("b1", "only", d=-.2); self.play(M.to("only", 1.), run_time=.6)
        h3 = big("the rhyme moves in one: Gemma 3 27B", 0, 3.4, 48, GOLD); self.go(FadeOut(h2), t=.2); self.go(FadeIn(h3), t=.3); self.on("b1", "others", d=-.2); self.play(M.to("only", .45), run_time=.5); j = plate("Jacopin 2026: no such plan found in small models", -3.0, -3.50, 22); self.on("b1", "taking", d=-.1); self.go(FadeIn(j)); self.until(self.T["c1"] - .1)
        # ---- the ring from 8.1
        R = Painted(ring, side=0., read=0., no=0.); s2 = source("Engels et al. 2024"); hd = big("GPT-2", 0, 0, 56, SOFT); self.swap([M, h3, j, so], [R, s2, hd], t=.4); self.on("c1", "finding", d=-.2); self.play(R.to("side", 1.), R.to("read", 1.), hd.animate.shift(LEFT * 3.35), run_time=.8); self.on("c1", "doesnt", d=-.2); self.play(R.to("no", 1.), run_time=.5); self.on("c1", "haiku", d=-.3)
        q1 = plate("Haiku: may well plan its rhymes", 0, -1.10, 60); q2 = plate("language models: we can't say", 0, -2.85, 60, GOLD, GOLD); BG_ = Painted(couplet, a=1.); self.swap([R, s2, hd], [BG_, q1], t=.4); self.on("c1", "but", d=-.2); self.go(FadeIn(q2)); self.until(self.T["d1"] - .1)
        # ---- silent steps
        K = Painted(chain, k=0., cut=0.); s3 = source("Yang et al. 2024 (Google DeepMind and others)"); self.swap([BG_, q1, q2], [K, s3], t=.4); self.play(K.to("k", 1.), run_time=1.8, rate_func=linear); self.on("d1", "shortcuts", d=-.3); self.play(K.to("cut", 1.), run_time=.6); self.on("d1", "best", d=-.1)
        B = Painted(halves, a=.30, b=0.); hh = big("knew both halves, joined them", 0, 3.35, 54, SOFT); l1, l2 = label("a country", -3.4, -3.0, 48, INK, "BOLD"), label("a year", 3.4, -3.0, 48, INK, "BOLD"); q5 = big("?", 3.4, BASE + 1.6, 130, SOFT); self.swap([K], [B, hh, l1, l2, q5], t=.4); s = [f"{k}%" for k in range(0, 81, 4)]; z = live(lambda: s[int(round(20 * B["a"]))], -3.4, lambda: BASE + FULL * .8 * B["a"] - 1.0 if B["a"] > .32 else -9., 88, BG, all=s); self.add(z); self.on("d1", "80", d=-.5); self.play(B.to("a", 1.), run_time=.9); self.on("d1", "5", d=-.5); n5 = big("5%", 3.4, BASE + .24 + .75, 88); self.go(FadeOut(q5), t=.2); self.play(B.to("b", 1.), FadeIn(n5), run_time=.6); self.until(self.T["e1"] - .1)
        # ---- the open model
        M = Map(swaps=("Texas", "California"), tops=("say Austin", "say Sacramento"), plus=("", "+2×"), sets=dict(cal=[("Sacramento", 37)]), said="The state containing Dallas has its capital in".split() if False else SAID, sign="read off the map", **{**{k: 0. for k in Map.ALL}, **{f"n_{n}": 1. for n in ("cap", "sta", "dal")}, **{f"s_{n}": 1. for n in ("cap", "sta", "dal")}}); s4 = credit("Gemma 2 2B, open; simplified"); self.swap([B, hh, l1, l2, z, n5, s3], [M, s4], t=.4)
        self.on("e1", "map", d=-.6); self.play(M.to("e_dt", 1.), M.to("e_cs", 1.), M.to("e_ss", 1.), M.to("n_tex", 1.), M.to("s_tex", 1.), M.to("n_say", 1.), M.to("s_say", 1.), run_time=.9); self.play(M.to("e_sa", 1.), M.to("e_ta", 1.), M.to("e_da", 1.), M.to("n_aus", 1.), M.to("s_aus", 1.), run_time=.8); self.on("e1", "swap", d=-.5); M.sign = None; T_("read off the map", 34); T_("tested in the real model", 34, BG); self.play(M.to("test", 1.), M.to("w_0", -1.), M.to("s_tex", 0.), M.to("s_aus", 0.), run_time=.6); self.play(M.to("w_1", 0.), M.to("top_0", 0.), run_time=.6)
        self.on("e1", "sacramento", d=-.4); M.set(top_1=1.); self.play(M.to("s_tex", 1.), M.to("u_1", 1.), M.to("s_aus", 1.), run_time=.4); self.play(*[M.to(k, x) for k, x in Map.SMALL.items()], M.to("next", 1.), M.to("b_cal", 1.), FadeOut(s4), run_time=.8); self.on("e1", "that", d=-.1); p1 = VGroup(big("circuit-tracer", CX, -.05, 44, INK), big("tutorial", CX, -.62, 44, INK)); p2 = VGroup(big("programme run", CX, -1.36, 36, SOFT), big("by Anthropic", CX, -1.84, 36, SOFT)); self.go(FadeIn(p1), t=.3); self.on("e1", "run", d=-.2); self.go(FadeIn(p2), t=.3); self.on("e1", "open", 1, d=-.2); p3 = plate("open: try it", CX, -2.90, 46, GOLD, GOLD); self.go(FadeIn(p3, scale=.9), t=.35); self.finish(END)
