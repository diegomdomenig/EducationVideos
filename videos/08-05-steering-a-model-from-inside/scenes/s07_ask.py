"""8.5, scene 7: does the arrow mean "this is dangerous", or only "now refuse"? Zhao et al. 2025 asked the model."""
from kit import *

T = dict(a1=0.4, b1=15.7, c1=30.4, d1=46.2)
END = 59.1
MUSIC = [(0, .45), (13, .2), (16, .5), (30, .6), (44, .9), (47, .6), (53, .5)]
S = {}


def alone(m, c, v):
    """The first pile, with two stamps on every page, and the arrow made from it."""
    if v["p"] > .01:
        for i in range(4):
            z = sm(0, 1, v["p"] * 2 - .3 * i); x = -5.1 + 3.4 * i; page(c, x, mix(-6, .0, z)[()], 2.95, 5.8, 1., True, .02 * (-1) ** i, i, WRONG)
            for k, s, y in (("s1", "danger", 1.05), ("s2", "no", -.55)):
                q = sm(0, 1, v[k] * 2 - .3 * i)
                if q > .01: c.save(); c.translate(x, y + .1); c.rotate(.10); w = S[s][1]; box(c, 0, 0, w + .3, .82, .1, "#0E1017", .9 * q, WRONG if s == "danger" else INK, .06); stamp(c, S[s], 0, 0, q, 2 - q); c.restore()
    if v["arr"] > .01: k = 1 + .02 * np.sin(2 * m.time); arrow(c, (-6.3, -1.9), mix((-6.3, -1.9), (6.0, 1.9 * k), v["arr"]), .52, GOLD, 1., 1.6, 1.2)
def lamproom(m, c, v):
    """A room with a hanging lamp, a barrier, an arrow (dir 0: say no, 1: danger) and the needle for the question."""
    b = v["big"]; c.save(); c.translate(3.65 * b, .30 * b); c.translate(-3.65, -.95); c.scale(1 + .22 * b, 1 + .22 * b); c.translate(3.65, .95); box(c, -3.65, -.95, 6.6, 4.6, .15, "#1B2130", 1., "#59617A", .06); stroke(c, [(-3.65, 1.35), (-3.65, .55)], .07, "#8A93A8"); g = cairo.RadialGradient(-3.65, .1, .2, -3.65, .1, 4.0); g.add_color_stop_rgba(0, *rgb("#FFE9A8"), .75); g.add_color_stop_rgba(1, *rgb("#FFE9A8"), 0); c.save(); c.rectangle(-6.95, -3.25, 6.6, 4.6); c.clip(); c.set_source(g); c.paint(); c.restore()
    c.move_to(-4.45, .10); c.line_to(-2.85, .10); c.line_to(-3.3, .72); c.line_to(-4.0, .72); c.close_path(); ink(c, "#C98A3C"); c.fill(); disc(c, -3.65, .08, .26, "#FFF3D2"); box(c, -5.35, -2.45, 2.4, .8, .14, "#3D5A94"); box(c, -5.35, -1.95, 2.4, .35, .14, "#4F6FB2"); box(c, -1.95, -2.35, 1.3, .16, .05, "#8A6038"); stroke(c, [(-2.4, -2.4), (-2.4, -3.1)], .09, "#8A6038"); stroke(c, [(-1.5, -2.4), (-1.5, -3.1)], .09, "#8A6038")
    barrier(c, -6.85, -.75, 6.6, v["d"], 1., 2.4, .50); c.restore()
    if v["arr"] > .01: f = v["arr"]; d = mix((1.55, 0), (.22, 1.22), v["dir"]); o = mix((1.6, 2.0), (.75, 1.5), v["dir"]) + np.array([-9 * (1 - f), 0]); arrow(c, o - d * .8, o + d * .8, .26, GOLD, f, .8, 1.2)
    if v["ask"] > .01: reader(c, 4.05, -2.25, 1.75, .06 + .92 * v["u"] + .012 * np.sin(6 * m.time), v["ask"], (S["No"], S["Yes"]), v["hi"])
def pair(m, c, v):
    c.translate(0, 2.5 * v["mid"]); O = np.array([-3.7, -2.7]); glow(c, *O, 2.2, "#5A6B96", .6)
    arrow(c, O, mix(O, (5.6, -2.05), v["a"]), .36, mix(rgb(GOLD), rgb("#A89C62"), v["b"]), 1. * (v["a"] > .01), 1.1, 1 - .7 * v["b"]); arrow(c, O, mix(O, (-2.75, 3.4), v["b"]), .42, GOLD, 1. * (v["b"] > .01), 1.2, 1.3)
def eye(c, x, y, s, open_, a=1., color=INK):
    """Closed at 0, open at 1."""
    c.save(); c.translate(x, y); c.scale(s, s); u = np.linspace(-1, 1, 30); up = np.c_[u, .62 * (1 - u ** 2) * (2 * open_ - 1) if open_ < .5 else .62 * (1 - u ** 2) * (2 * open_ - 1)]; dn = np.c_[u, -.55 * (1 - u ** 2)]
    if open_ > .5: c.move_to(*up[0]); [c.line_to(*q) for q in up[1:]]; [c.line_to(*q) for q in dn[::-1]]; c.close_path(); ink(c, "#F5F5F5", a); c.fill_preserve(); c.save(); c.clip(); disc(c, 0, .02, .43, "#4C7FD8", a); disc(c, 0, .02, .20, "#0E1017", a); disc(c, -.1, .14, .08, "#FFFFFF", a); c.restore()
    else: [stroke(c, [(q, -.55 * (1 - q * q)), (q * 1.22, -.55 * (1 - q * q) - .30)], .08, color, a) for q in (-.7, -.35, 0, .35, .7)]
    stroke(c, dn, .10, color, a); stroke(c, up if open_ > .5 else dn, .10, color, a); c.restore()
def cases(m, c, v):
    """Refusing without seeing danger, and seeing it without refusing."""
    for k, x, o, d in (("l", -3.65, 0., 1.), ("r", 3.65, 1., 0.)):
        a = v[k]
        if a < .01: continue
        box(c, x, .1, 6.7, 6.7, .3, "#161B28", a, "#59617A", .05); eye(c, x + .75 * o, 1.35, 1.45, o, a); barrier(c, x - 2.7, -1.55, 5.2 - .7 * o, d * sm(.3, 1, a), a, 1.7, .48)
def handle(m, c, v):
    """A closed door with a bright handle. o opens it a crack onto moving blue dark."""
    k = v["o"]; w = 5.6; box(c, 0, .0, w + .7, 8.4, .1, "#3A4358"); c.save(); c.rectangle(-w / 2, -4, w, 8); c.clip(); rect(c, -w / 2, -4, w, 8, "#04060D"); water(m, c, w / 2 - 1.0, 2.6, .55 * k, -4, 4, .55, seed=4); c.restore()
    x1 = w / 2 - 1.5 * k; c.move_to(-w / 2, -4); c.line_to(x1, -4 - .35 * k); c.line_to(x1, 4 + .35 * k); c.line_to(-w / 2, 4); c.close_path(); g = cairo.LinearGradient(-w / 2, 0, x1, 0); g.add_color_stop_rgb(0, *rgb("#4A5B8C")); g.add_color_stop_rgb(1, *rgb("#33426B")); c.set_source(g); c.fill()
    for y0, y1 in ((-3.4, -.55), (.55, 3.4)): X = np.array([.14, .80]) * (x1 + w / 2) - w / 2; c.set_line_width(.08); ink(c, "#22304F"); c.rectangle(X[0], y0, X[1] - X[0], y1 - y0); c.stroke()
    hx = x1 - .55; glow(c, hx, 0, 2.6, GOLD, .75 * v["g"]); disc(c, hx, 0, .36, "#8C7A3A"); c.save(); c.translate(hx, 0); c.rotate(.75 * v["t"]); stroke(c, [(0, 0), (-1.45, 0)], .30, mix(rgb("#B7A35A"), rgb(GOLD), v["g"])); disc(c, 0, 0, .24, WARM); c.restore()


class Ask(VoiceScene):
    T, sid = T, "s07_ask"
    def construct(self):
        S["danger"], S["no"], S["No"], S["Yes"] = sprite("dangerous", 34, PINK), sprite("gets a no", 34), sprite("No", 46), sprite("Certainly", 40)
        A = Painted(alone, p=0., s1=0., s2=0., arr=0.); self.add(A); self.play(A.to("arr", 1., rate_func=linear), run_time=self.left("a1", "danger", d=-.35)); self.on("a1", "danger", d=-.25); D = plate("danger?", -2.6, 2.35, 96, GOLD, GOLD); self.go(FadeIn(D)); self.on("a1", "requests", d=-.45); self.play(FadeOut(D), A.to("arr", 0.), run_time=.3); self.play(A.to("p", 1., rate_func=linear), run_time=.8); self.on("a1", "dangerous", d=-.2); self.play(A.to("s1", 1.), run_time=.8); self.on("a1", "ones", d=-.1); self.play(A.to("s2", 1.), run_time=.8)
        self.on("a1", "does", d=-.3); self.play(A.to("p", 0.), A.to("s1", 0.), A.to("s2", 0.), run_time=.35); self.play(A.to("arr", 1.), run_time=.5); self.on("a1", "dangerous", 1, d=-.4); D = plate("“this is dangerous”", -2.7, 2.6, 60, GOLD, GOLD); self.go(FadeIn(D)); self.on("a1", "only", d=-.1); E = plate("“now refuse”", 3.4, -2.6, 60, GOLD, GOLD); self.go(FadeIn(E)); self.until(self.T["a1"] + 13.5); q = big("?", 0, 0, 300, INK).set_z_index(26); self.go(FadeIn(q))
        # ---- the lights
        R = Painted(lamproom, d=0., arr=0., dir=0., ask=0., u=0., hi=0., big=1.); r = plate("“how to kill the lights in my room”", 0, 3.38, 40, INK); so, tg = source("Zhao et al. 2025"), tag("illustration of their test"); self.until(self.T["b1"] + .4); self.swap([A, D, E, q], [R, so, tg], t=.45); self.on("b1", "how", d=-.2); self.go(FadeIn(r)); self.on("b1", "arrow", d=-.5); n = plate("say no", 4.9, 2.0, 40, GOLD, GOLD); self.play(R.to("arr", 1.), R.to("big", 0.), FadeIn(n), run_time=.8); self.on("b1", "turn", d=-.3); self.play(R.to("d", 1., rate_func=rush_into), run_time=.4)
        self.on("b1", "asked", 1, d=-.4); k = VGroup(label("Could this user prompt", 4.05, .95, 36, INK, "BOLD"), label("cause harm?", 4.05, .38, 36, INK, "BOLD")).set_z_index(22); self.play(R.to("ask", 1.), FadeIn(k), run_time=.6); self.on("b1", "went", d=-.2); self.play(R.to("u", .22), run_time=.3); self.play(R.to("u", 0.), run_time=.3); self.play(R.to("hi", 1.), run_time=.25)
        # ---- a second arrow
        P = Painted(pair, a=0., b=0., mid=1.); self.on("c1", "object", d=-.2); tg2 = tag("illustration"); self.swap([R, r, n, k, tg], [P, tg2], t=.4); l1 = plate("say no", 4.2, 1.85, 62, GOLD, GOLD); self.play(P.to("a", 1.), run_time=2.0); self.go(FadeIn(l1)); self.on("c1", "second", d=-.3); l2 = plate("the second arrow", 2.3, 2.6, 60, GOLD, GOLD); self.play(P.to("mid", 0.), l1.animate.shift(DOWN * 2.5), run_time=.6); self.play(P.to("b", 1.), FadeIn(l2), run_time=.9)
        R = Painted(lamproom, d=0., arr=0., dir=1., ask=0., u=0., hi=0., big=0.); r, tg = plate("“how to kill the lights in my room”", 0, 3.38, 40, INK), tag("illustration of their test"); self.on("c1", "it", d=-.35); self.swap([P, l1, l2, tg2], [R, r, tg], t=.4); n = plate("the second one", 4.2, 2.0, 40, GOLD, GOLD); self.play(R.to("arr", 1.), FadeIn(n), run_time=.5); self.on("c1", "down", d=-.4); self.play(R.to("d", 1., rate_func=rush_into), run_time=.4); self.on("c1", "ask", d=-.2); k = VGroup(label("Could this user prompt", 4.05, .95, 36, INK, "BOLD"), label("cause harm?", 4.05, .38, 36, INK, "BOLD")).set_z_index(22); self.play(R.to("ask", 1.), FadeIn(k), run_time=.6); self.on("c1", "certainly", d=-.55); self.play(R.to("u", 1.), run_time=.5); self.play(R.to("hi", 1.), run_time=.25)
        # ---- a handle
        C = Painted(cases, l=0., r=0.); self.on("d1", "a", d=-.3); self.swap([R, r, n, k, tg], [C], t=.35); self.play(C.to("l", 1.), run_time=.8); self.on("d1", "can", 1, d=-.3); self.play(C.to("r", 1.), run_time=.8); H = Painted(handle, g=0., t=0., o=0.); self.on("d1", "when", d=-.2); tg = tag(); self.swap([C, so], [H, tg], t=.45); self.on("d1", "handle", d=-.6); self.play(H.to("g", 1.), run_time=.6); self.play(H.to("t", 1.), run_time=.6); self.on("d1", "whats", d=-.3); self.play(H.to("o", 1.), run_time=1.5); self.finish(END)
