"""5.8, scene 7: a thousand tokens, each one percent likelier. 1.01 to the power 1,000 is 20,959."""
from kit import *

T = dict(a1=0.4, b1=16.2)
END = 30.5
MUSIC = [(0, .4), (12, .15), (15, .8), (22, .5), (30, .4)]
COUNT = [(0, "1.01")] + [(k, f"{1.01 ** k:,.1f}" if k < 300 else f"{1.01 ** k:,.0f}") for k in range(100, 1001, 100)]; GOLDEN = mix(rgb(COIN), rgb(BG), .38); _g = np.random.default_rng(2).uniform(.75, 1, 1000)


def page(m, c, v):
    """A thousand tokens, painted as one picture. up: every one a sliver brighter. k: how many have been multiplied."""
    a = v["a"]; t = m.time
    for i in range(1000):
        x, y = -6.63 + (i % 40) * .34, 3.55 - (i // 40) * .295; s = clip01(v["in"] * 40 - i / 26); on = i < v["k"]
        if s > 0: h = .055 * v["up"] * (.6 + .4 * np.sin(4 * t + x)); rect(c, x - .145, y - .115, .29, .22 + h, GOLDEN if on else mix(rgb("#4C556D") * (.8 + .25 * np.sin(2.4 * t - .25 * (i % 40) + .3 * (i // 40))), rgb("#8E97AE"), v["up"] * .8 * _g[i]), s * a)


def eight(m, c, v):
    """Eight tokens close up, each with its own bent line."""
    a = v["a"]; r = np.random.default_rng(6)
    for i in range(8):
        x, y = -5.1 + (i % 4) * 3.4, 2.0 - (i // 4) * 3.25; rounded(c, x, y, 3.0, 2.95, .2); ink(c, "#1C2130", a); c.fill_preserve(); ink(c, EDGE, a); c.set_line_width(.04); c.stroke(); q = r.uniform(.25, 1.1); X = lambda z: x - 1.2 + 2.4 * z; Y = lambda z: y - .55 + 1.5 * min(z, .55); stroke(c, [(X(0), Y(0)), (X(.55), Y(.55)), (X(1), Y(1))], .09, COIN, a); z = min(.98, .2 + v["go"] * q * .7); ball(c, X(z), Y(z), .15, "#FFFBEA", a)


class Tokens(VoiceScene):
    T, sid = T, "s07_tokens"
    def construct(self):
        P = Painted(page, a=1., up=0., k=0., **{"in": 0.}); self.add(P, il := tag()); self.play(P.to("in", 1.6, rate_func=linear), run_time=2.0); self.on("a1", "thousand", d=-.2); veil = lambda m: m; n = plate("1,000 tokens", 0, 1.3, 84); self.go(FadeIn(n, scale=.95), t=.35); self.on("a1", "every", d=-.3); one = plate("each  × 1.01", 0, -1.1, 84, COIN); self.play(P.to("up", 1.), FadeIn(one), run_time=.7)
        self.on("a1", "how", d=-.2); q = plate("the whole page  × ?", 0, -1.1, 84, COIN); self.play(FadeOut(one), FadeIn(q), run_time=.4); self.until(self.t("a1", "page", d=.75)); box = RoundedRectangle(width=11.4, height=2.5, corner_radius=.2, stroke_color=COIN, stroke_width=3, fill_color=PANEL, fill_opacity=.96).set_z_index(20); self.play(FadeOut(q), FadeOut(n), FadeIn(box), run_time=.3)
        D = Dialled(lambda: max(z for z in COUNT if z[0] <= P["k"] + .5)[1], lambda: 0, lambda: -.72, [(s, "× " + s, COIN) for _, s in COUNT], 170).set_z_index(22); self.add(D)
        for k, _ in COUNT[1:]: self.play(P.to("k", float(k), rate_func=linear), run_time=.35)
        D.clear_updaters(); self.on("b1", "all", d=-.2); self.play(P.to("up", 2.2, rate_func=there_and_back), run_time=1.8)
        # ---- one ratio for the page: it shoots past the bend
        self.on("b1", "with", d=-.35); B = Bent(1, bend=1., r=1., force=1.); L = VGroup(axes_labels(B), mark(B, 1.2)); one = plate("one ratio for the page", 0, 3.3, 54, INK); self.play(*[FadeOut(m) for m in (P, D, box)], FadeIn(B), FadeIn(L), FadeIn(one), run_time=.45); self.remove(P, D); self.on("b1", "shot", d=-.1); self.play(B.to("r", 2.12), run_time=.9)
        self.on("b1", "ppo", d=-.3); E_ = Painted(eight, a=1., go=0.); hd = label("one ratio for every token", 0, -3.55, 54, COIN); self.play(FadeOut(B), FadeOut(L), FadeOut(one), FadeIn(E_), run_time=.45); self.remove(B); self.on("b1", "every", d=-.1); self.go(FadeIn(hd), t=.3); self.on("b1", "own", d=-.2); self.play(E_.to("go", 1.), run_time=1.5); self.finish(END)
