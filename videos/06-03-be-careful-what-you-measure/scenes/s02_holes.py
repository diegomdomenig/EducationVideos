"""6.3, scene 2: a riddle, ten answers, a hundred answers."""
from kit import *

T = dict(a1=0.4, b1=6.2, c1=16.9, d1=30.0)
END = 36.6
MUSIC = [(0, .3), (5, .2), (8, .5), (30, .4), (39, .3)]
R_ = np.random.default_rng(12); HOLES = [(R_.uniform(-7, 7), R_.uniform(-4, 4), R_.uniform(.18, .75), R_.uniform(0, 6.28)) for _ in range(46)]
def holes(m, c, v):
    for x, y, r, p in HOLES:
        x = (x + .10 * m.time * (1 + r) + 7.8) % 15.6 - 7.8; y += .12 * np.sin(.7 * m.time + p); g = cairo.RadialGradient(x - .2 * r, y - .25 * r, .1 * r, x, y, r); g.add_color_stop_rgba(0, .02, .025, .04, .95 * v["a"]); g.add_color_stop_rgba(.8, .05, .06, .09, .9 * v["a"]); g.add_color_stop_rgba(1, .55, .60, .70, .55 * v["a"]); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


def slip(c, x, y, ang, w, lit=0., a=1., k=0):
    """One answer: a strip of paper with its lines of writing."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(ang); lit > .02 and glow(c, 0, 0, w * .8, GOLD, .6 * lit * a); h = w * .56; rect(c, -w / 2, -h / 2, w, h, mixed(rgb("#8E8A80"), rgb("#F3ECDB"), .35 + .65 * lit), a)
    for i in range(3): l = w * (.80 if i < 2 else .3 + .35 * ((k * 37) % 10) / 10); rect(c, -w * .40, h * (.22 - .24 * i) - .02 * w, l, .055 * w, "#5B5A58", .85 * a)
    c.restore()
TEN = [V2(-1.05 + 2.03 * (i % 4) + (1.0 if i > 7 else 0) * 1.05, 1.65 - 1.45 * (i // 4)) for i in range(10)]
J0 = V2(-4.75, -.75); PICK10 = 6; ANG = np.random.default_rng(7).uniform(0, 6.28, 100)
def machine(m, c, v):
    t = m.time; judge(c, *J0, 4.7, t, v["act"], 1.); h = v["hundred"]
    for i in range(10):
        q = TEN[i] + V2(0, .06 * np.sin(1.6 * t + i)); lit = max(0, 1 - abs(v["scan"] * 12 - 1 - i) / 1.1) if i != PICK10 else max(max(0, 1 - abs(v["scan"] * 12 - 1 - i) / 1.1), v["pick"]); f = float(np.clip(v["ten"] * 13 - i, 0, 1.)); d = float(np.clip(v["scan"] * 12 - 2.2 - i, 0, 1)); g = float(np.clip(v["lose"] * 5.2 - .5 * (i - (i > PICK10)), 0, 1)); a = f * (1 - h) * ((1 - .62 * d) * (1 - g) if i != PICK10 else 1 - v["pick"]); q = q - V2(0, 1.6 * g * g); o = mixed(V2(0, -5.5), q, sm(0, 1, f)); slip(c, *o, .06 * np.sin(i * 2.4), 1.72, lit, a, i)
        if lit > .05 and .03 < v["scan"] < .99 and h < .01: stroke(c, [J0 + V2(1.9, 0), q], .05, GOLD, .6 * lit)
    if h > .01:
        for i in range(100):                                     # a funnel of slips
            y = -3.6 + 7.2 * ((i * .618) % 1); w = t * (1.1 + .5 * (3.6 - y) / 7.2) + ANG[i]; r = (.55 + 2.35 * ((y + 3.6) / 7.2) ** 1.2) * (.55 + .45 * h); x = 2.1 + r * np.cos(w) + .25 * np.sin(1.3 * t + y); d = .5 + .5 * np.sin(w); f = float(np.clip(h * 3 - 2 * ((i * .37) % 1), 0, 1)); lit = max(0, 1 - abs((t * 23) % 100 - i) / 3) * v["race"]; slip(c, x, y, .5 * np.cos(w), .50 + .34 * d, lit, f * (.35 + .65 * d) * (1 - .72 * v["back"]), i)
def bars(m, c, v):
    for x, h, q in ((-3.2, .2336, "g1"), (3.2, .8968, "g2")): glow(c, x, -1.75 + 4.1 * h * v[q], 1.9, GOLD, .2 * v[q]); g = cairo.LinearGradient(0, -1.75, 0, 2.3); g.add_color_stop_rgb(0, *rgb("#B98F38")); g.add_color_stop_rgb(1, *rgb(GOLD)); c.set_source(g); c.rectangle(x - 1.3, -1.75, 2.6, 4.1 * h * v[q] + .001); c.fill()
    stroke(c, [(-6, -1.75), (6, -1.75)], .05, SOFT)
def threads(m, c, v):
    """Many questions, one thin line each, and the average that comes out of them."""
    r = np.random.default_rng(4); xs = np.linspace(-5.2, 6, 60); u = v["u"]
    for i in range(70):
        ys = -2.3 + 2.6 * np.sqrt(np.linspace(0, 1, 60)) * (1 - .55 * np.linspace(0, 1, 60)) + r.normal(0, .95) * np.linspace(.1, 1, 60) + gaussian_filter(r.normal(0, 3.4, 60), 4); n = max(2, int(60 * u)); stroke(c, list(zip(xs[:n], (ys * (1 - v["join"]) + -2.6 * v["join"])[:n])), .03, INK, .30 * v["a"] * (1 - .9 * v["join"]))


class Holes(VoiceScene):
    T, sid = T, "s02_holes"
    def construct(self):
        H = Painted(holes, a=0.); q1, q2 = label("What is full of holes,", 0, .55, 88, INK, "BOLD"), label("but still holds water?", 0, -.85, 88, INK, "BOLD"); self.add(H); self.play(H.to("a", 1.), run_time=.5); self.on("a1", "what", d=-.15); self.go(FadeIn(q1, shift=UP * .15), t=.45); self.on("a1", "but", d=-.1); self.go(FadeIn(q2, shift=UP * .15), t=.45); self.on("b1", d=-.3)
        M = Painted(machine, ten=0., act=.3, scan=0., pick=0., lose=0., hundred=0., race=0., back=0.); top = label("full of holes, but still holds water?", 0, 3.15, 48, SOFT); src = source("Gao, Schulman, Hilton 2022, Table 2"); self.play(FadeOut(H), FadeOut(q1), FadeOut(q2), FadeIn(M), FadeIn(top), FadeIn(src), run_time=.55); self.remove(H)
        self.on("b1", "gave", d=-.1); n10 = label("10 answers", 2.05, -3.0, 50, INK, "BOLD"); self.play(M.to("ten", 1.), run_time=2.0); self.on("b1", "10", d=-.2); self.go(FadeIn(n10), t=.35); self.on("b1", "judge", d=-.3); self.play(M.to("scan", 1., rate_func=linear), M.to("act", 1.), run_time=self.left("b1", "sponge", d=-.45, least=1.)); a1 = paper(["A sponge"], 2.05, .1, 84); self.play(FadeIn(a1, scale=.5), M.to("pick", 1.), run_time=.45)
        # ---- a hundred
        self.on("c1", d=-.3); self.play(M.to("lose", 1., rate_func=linear), run_time=2.4); self.on("c1", "nothing", d=-.2); note = label("no training, only choosing", 2.05, -3.0, 44, SOFT); self.play(FadeOut(n10), FadeIn(note), run_time=.35); self.on("c1", "then", d=-.1); self.play(FadeOut(a1), FadeOut(note), FadeOut(top), M.to("hundred", 1.), M.to("race", 1.), run_time=1.1); n100 = label("100 answers", -4.75, 2.05, 50, INK, "BOLD"); self.on("c1", "100" if any(clean(w) == "100" for w, _ in HEARD["s02_holes"]["c1"]) else "hundred", d=-.2); self.go(FadeIn(n100), t=.35)
        self.on("c1", "tornado", d=-.35); a2 = paper(["A tornado is usually a swirling", "cloud of swirling air with a", "spinning jet which stirs up", "winds full of sharp debris."], 2.15, -.25, 43, h=3.6); self.play(M.to("back", 1.), M.to("race", 0.), FadeIn(a2, scale=.6), run_time=.5)
        self.on("c1", "even", d=-.1); B = Painted(bars, g1=0., g2=0.); hd = label("the judge’s score", 0, 3.1, 54, GOLD, "BOLD"); lb = VGroup(label("a sponge", -3.2, -2.45, 54, INK, "BOLD"), label("a tornado", 3.2, -2.45, 54, INK, "BOLD")); self.play(*[FadeOut(m) for m in (M, a2, n100)], FadeIn(B), FadeIn(hd), FadeIn(lb), run_time=.45); self.remove(M); self.play(B.to("g1", 1.), B.to("g2", 1.), run_time=.8); nu = VGroup(label("0.23", -3.2, -1.75 + 4.1 * .2336 + .2, 62, GOLD, "BOLD"), label("0.90", 3.2, -1.75 + 4.1 * .8968 + .2, 62, GOLD, "BOLD")); self.go(FadeIn(nu), t=.3)
        self.on("d1", "more", d=-.3); ns = VGroup(label("best of 10", -3.2, -3.15, 44, SOFT), label("best of 100", 3.2, -3.15, 44, SOFT)); self.go(FadeIn(ns), t=.4)
        self.on("d1", "lets", d=-.15); L = Painted(threads, u=.03, a=1., join=0.); ti = label("many questions", 0, 3.1, 50, INK); self.play(*[FadeOut(m) for m in (B, hd, lb, nu, ns, src)], FadeIn(L), FadeIn(ti), run_time=.4); self.remove(B); self.play(L.to("u", 1.), run_time=1.3); self.play(L.to("join", 1.), run_time=.5); self.finish(END)
