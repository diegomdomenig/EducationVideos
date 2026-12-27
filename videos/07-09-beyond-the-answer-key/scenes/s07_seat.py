"""7.9, scene 7: back in the car. One score for the whole page, and an empty seat beside the driver."""
from kit import *

T = dict(a1=0.4, b1=9.6, c1=20.8)
END = 34.3
MUSIC = [(0, .5), (10, .3), (20, .5), (24, .3), (30, .8), (45, .9)]
STUFFED = ["“What a wonderful question!", "The moon is very far away,", "about 384,000 kilometres.", "The trees are close, and so", "are the hedges, the lampposts", "and the cows. It's important", "to remember that the moon", "isn't following us, because", "the moon never moves.”"]


def ticks(m, c, v):
    """What we can say about the answer: three boxes ticked, and one still open."""
    a = v["a"]
    for k in range(4): y = 2.35 - 1.32 * k; q = clip01(v["n"] * 4 - k) * a; q > .01 and (box(c, -2.5, y, 7.6, 1.08, .16, "#141C2E", .9 * q, GOLD, .035) if k < 3 else frame_(c, -2.5, y, 7.6, 1.08, .16, GOLD, q, .05, True), tickbox(c, -5.7, y, .70, clip01(v["t"] - k) if k < 3 else 0., q, dash=k == 3))


def push(m, c, v):
    """One coin for the page, and the same arrow under every line of it."""
    a, t = v["a"], m.time
    if a < .01: return
    coin(c, -5.05, .0, 1.05, a * v["coin"]); i0, i1, i2 = (clip01(v["ic"] - k) * a for k in range(3)); calculator(c, -6.3, 2.5, 1.35, 1., i0); votejudge(c, -5.05, 2.5, 1.35, t, .7, i1); page(c, -3.8, 2.5, 1.0, 1.35, 0, i2); [(tickbox(c, -4.06, 2.92 - .42 * k, .28, 1., i2), stroke(c, [(-3.78, 2.92 - .42 * k), (-3.42, 2.92 - .42 * k)], .06, "#8F897A", i2)) for k in range(3)]
    for k in range(9):
        u = clip01(v["n"] * 9 - k); y = 3.0 - .765 * k; o = (1 if v["hot"] < .5 or k in (3, 8) else 1 - .65 * v["hot"]) * a; col = GOLD if v["hot"] < .5 else WRONG if k == 8 else GOLD
        if u > .01: arrow(c, (4.6, y), (4.6 + 1.9 * u + .06 * np.sin(4 * t), y), .17, col, o, .42)


def seat(m, c, v):
    """The view from the back seat: the road at night, the model at the wheel, and the seat beside it. flag: the one mark at the end of the trip. light, who: the passenger's seat. word: small marks at every stretch of road."""
    a, t = v["a"], m.time
    if a < .01: return
    g = cairo.LinearGradient(0, 4, 0, .3); g.add_color_stop_rgba(0, *rgb("#0D1226"), a); g.add_color_stop_rgba(1, *rgb("#2B3A58"), a); c.set_source(g); c.rectangle(-7.2, .2, 14.4, 4); c.fill(); rect(c, -7.2, -4.1, 14.4, 4.45, "#0F1622", a)
    for x, y, s, p in STARS[:110]: y > .7 and disc(c, x, y, s, INK, a * (.55 + .35 * np.sin(1.7 * t + p)))
    moon(c, 5.0, 2.6, .52, a, .45); ink(c, "#141E2E", a); c.move_to(-7.3, .2); [c.line_to(x, .52 + .16 * np.sin(1.1 * x) + .09 * np.sin(2.7 * x + 1)) for x in np.linspace(-7.3, 7.3, 50)]; c.line_to(7.3, .2); c.close_path(); c.fill()
    V_ = (0., .35); ink(c, "#232B3D", a); c.move_to(-.12, .35); c.line_to(.12, .35); c.line_to(6.6, -4.1); c.line_to(-6.6, -4.1); c.close_path(); c.fill(); [stroke(c, [(s * .12, .35), (s * 6.6, -4.1)], .05, SOFT, .8 * a) for s in (-1, 1)]
    for k in range(9):
        z0 = ((k - .9 * t) % 9) / 9; z1 = z0 + .045; d = lambda z: .35 / max(z, .03) * .22; y0, y1 = .35 - min(d(z0), 5), .35 - min(d(z1), 5); w = .03 + .05 * (.35 - y0); ink(c, GOLD, .75 * a); c.move_to(-w, y0); c.line_to(w, y0); c.line_to(w * .7, y1); c.line_to(-w * .7, y1); c.close_path(); c.fill()
        for s in (-1, 1): h = 3.4 * (.35 - y0) * .55; x = s * (.4 + 1.9 * (.35 - y0)); abs(x) < 9 and tree(c, x, y0 - .05, max(.12, h), .2 if (k + s) % 3 else .8, "#0B121C", a)
    if v["word"] > .01:
        for k in range(14): u = ((k + 1.6 * t) % 14) / 14; y = .33 - 1.75 * u ** 2; w = .12 + 1.46 * (.35 - y); r = .03 + .12 * u; o = v["word"] * a * min(1, 6 * u); [(glow(c, s * .55 * w, y, 3.2 * r, GOLD, .8 * o), disc(c, s * .55 * w, y, r, GOLD, o)) for s in (-1, 1)]
    if (q := v["flag"] * a) > .01: s = v["near"]; x, y = 1.0 + .5 * s, .35 - .25 * s; stroke(c, [(x, y), (x, y + 1.0 + 1.0 * s)], .07, SOFT, q); box(c, x + .55 + .35 * s, y + .9 + 1.0 * s, 1.1 + .7 * s, .62 + .38 * s, .06, WRONG, q, INK, .03)
    # the car: pillars, roof, dashboard, the two seats
    ink(c, "#07090E", a); c.move_to(-7.3, 4.1); c.line_to(-6.0, 4.1); c.line_to(-7.0, -1.5); c.line_to(-7.3, -1.5); c.close_path(); c.fill(); c.move_to(7.3, 4.1); c.line_to(6.0, 4.1); c.line_to(7.0, -1.5); c.line_to(7.3, -1.5); c.close_path(); c.fill(); rect(c, -7.3, 3.72, 14.6, .5, "#07090E", a)
    ink(c, "#0A0D14", a); c.move_to(-7.3, -1.35); c.curve_to(-3, -1.05, 3, -1.05, 7.3, -1.35); c.line_to(7.3, -4.2); c.line_to(-7.3, -4.2); c.close_path(); c.fill(); stroke(c, [(x, -1.35 + .22 * (1 - (x / 7.3) ** 2)) for x in np.linspace(-7.2, 7.2, 40)], .05, "#3A4254", a); box(c, 0, -2.05, 1.9, .95, .1, "#131B2A", a, "#3A4254", .04); stroke(c, [(-.6, -2.05), (.0, -1.9), (.55, -2.2)], .05, GOLD, .8 * a)
    q = v["light"] * a; q > .01 and glow(c, 3.55, -1.0, 4.2, GOLD, .55 * q)
    ink(c, "#0A0D14", 0); c.new_sub_path(); c.arc(-3.55, -1.75, 1.35, 0, 7); ink(c, "#4A5268", a); c.set_line_width(.2); c.stroke()
    tower(c, -3.55, -.75, 2.0, t, a, warm=.2); w_ = v["who"] * a; person(c, 3.55, -2.4, 3.3, "#E9D9A4", w_)
    for s in (-1, 1): lit = v["light"] if s > 0 else 0.; box(c, 3.55 * s, -3.15, 3.5, 2.5, .5, mixed(rgb("#1A2233"), rgb("#5A4A22"), lit), a, "#4A5268" if s < 0 or lit < .5 else GOLD, .05); box(c, 3.55 * s, -1.75 - .1, 1.35, .55, .2, mixed(rgb("#1A2233"), rgb("#5A4A22"), lit), a * (1 if s > 0 and w_ < .5 else .0), "#4A5268" if lit < .5 else GOLD, .05)


class Seat(VoiceScene):
    T, sid = T, "s07_seat"
    def construct(self):
        D = Drive(kid=1., mx=4.5, my=2.15, mr=.85, start=12.); self.add(D); an = left(ANSWER, -6.1, 2.6, 40, .66); tg = tag(); self.play(FadeIn(D), FadeIn(tg), run_time=.4); self.on("a1", "how", d=-.1); self.play(FadeIn(an), run_time=.4); self.on("a1", "8", d=-.4); e8 = big("8?", 2.1, -1.5, 130, BAD); self.play(FadeIn(e8), run_time=.35)
        K = Painted(ticks, z=3, a=1., n=0., t=0.); tx = [big(z, -5.05, 2.22 - 1.32 * k, 42, INK if k < 3 else GOLD) for k, z in enumerate(("the moon is far away", "something close by", "it isn't following us", "what's missing?"))]; [z.align_to(np.array([-4.95, 0, 0]), LEFT) for z in tx]
        self.on("a1", "can", d=-.2); self.play(FadeOut(an), FadeOut(e8), D.to("dim", .35), run_time=.35); self.add(K); self.play(K.to("n", .75), lines_in(VGroup(*tx[:3]), .2), run_time=.6); self.play(K.to("t", 3., rate_func=linear), run_time=1.0); self.on("a1", "whats", d=-.3); self.play(K.to("n", 1.), FadeIn(tx[3]), run_time=.45)
        self.until(self.T["b1"] - .15); G = Painted(push, z=4, a=1., coin=0., n=0., hot=0., ic=0.); P_ = slab(.67, -.05, 7.5, 7.3); S_ = left(STUFFED, -2.85, 3.0, 36, .765, PENCIL, "SEMIBOLD"); self.swap([D, K, tg, *tx], [P_, S_, G], .5, [tg]); [(self.on("b1", w, d=-.2), self.play(G.to("ic", k + 1.), run_time=.35)) for k, w in enumerate(("calculator", "judge", "list"))]; self.on("b1", "1", d=-.2); sc = big("3 / 3", -5.05, -1.8, 54, GOLD); self.play(G.to("coin", 1.), FadeIn(sc), run_time=.45); self.on("b1", "whole", d=-.3); self.play(G.to("n", 1., rate_func=linear), run_time=1.1)
        hl = lambda k, col: Rectangle(width=S_[k].width + .2, height=.66, stroke_width=0, fill_color=col, fill_opacity=.75).move_to(S_[k]).set_z_index(2.5); n_ = len("Thetreesareclose,"); a1 = Rectangle(width=S_[3][:n_].width + .2, height=.66, stroke_width=0, fill_color="#FFC93C", fill_opacity=.75).move_to(S_[3][:n_]).set_z_index(2.5); self.on("b1", "good", d=-.2); self.play(swipe(a1), run_time=.5); self.on("b1", "same", d=-.4); self.play(G.to("hot", 1.), run_time=.6); self.on("b1", "wrong", d=-.2); a3 = hl(8, "#FF8A93"); self.play(swipe(a3), run_time=.45)
        Z = Painted(seat, a=1., flag=0., near=0., light=0., who=0., word=0.); self.until(self.T["c1"] - .2); self.swap([P_, S_, G, tg, sc, a1, a3], [Z], .5); self.on("c1", "1", d=-.2); mk = big("8", 0, 0, 40, INK); fp = lambda s: np.array([1.0 + .5 * s + .55 + .35 * s, .35 - .25 * s + .9 + 1.0 * s, 0]); mk.move_to(fp(1)).scale(1.1); self.play(Z.to("flag", 1.), Z.to("near", 1.), run_time=.9); self.play(FadeIn(mk), run_time=.3)
        self.on("c1", "somebody", d=-.3); self.play(FadeOut(mk), Z.to("flag", 0.), Z.to("light", 1.), run_time=.6); self.play(Z.to("who", 1.), run_time=.6); self.on("c1", "say", d=-.2); self.play(Z.to("word", 1.), run_time=.8)
        self.until(self.T["c1"] + 9.3); n1, n2 = big("Next", -.4, 3.2, 38, GOLD), VGroup(big("A Teacher in the", -.4, 2.35, 66), big("Passenger Seat", -.4, 1.45, 66)); self.play(FadeIn(n1), FadeIn(n2), run_time=.6); self.finish(END)
