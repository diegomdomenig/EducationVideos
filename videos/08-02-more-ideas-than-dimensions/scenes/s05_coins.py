"""8.2, scene 5: arrows made by tossing a fair coin. All of it is our own calculation, experiments/room.py and room_pictures.py; nothing here is taken from GPT-2 but its two sizes."""
from kit import *

T = dict(a1=0.4, b1=12.4, c1=24.2, d1=40.3)
END = 54.9
MUSIC = [(0, .5), (12, .6), (24, .5), (38, .6), (52, .7), (54.8, .5)]
Z = np.load(DATA / "room_pictures.npz"); TWO = np.unpackbits(Z["two"], axis=1)[:, :768].reshape(2, 12, 64); WALKS = np.c_[np.zeros(600), Z["walks"]]; SAME = TWO[0] == TWO[1]; STEP = np.linspace(0, 768, 97)
_g = np.random.default_rng(2); BALL = _g.normal(size=(50257, 3)); BALL /= np.linalg.norm(BALL, axis=1)[:, None]


def silver(c, x, y, r, phase, a=1.):
    """The silver coin of 1.1, turning."""
    if a < .01: return
    q = np.cos(phase); k = max(abs(q), .05); up = q > 0; glow(c, x, y, 1.9 * r, INK, .22 * a); c.save(); c.translate(x, y); c.scale(1, k); g = cairo.LinearGradient(-r, r, r, -r); A_, B_ = (("#F2F4F9", "#7D8496") if up else ("#8D95A8", "#3C4354")); g.add_color_stop_rgba(0, *rgb(A_), a); g.add_color_stop_rgba(1, *rgb(B_), a); c.set_source(g); c.arc(0, 0, r, 0, 7); c.fill(); ink(c, INK, a); c.set_line_width(.06 * r); c.arc(0, 0, r, 0, 7); c.stroke(); ink(c, "#5B6274" if up else "#2C3140", a); c.set_line_width(.04 * r); c.new_sub_path(); c.arc(0, 0, .82 * r, 0, 7); c.stroke(); w = .11 * r; col = "#2C3140" if up else "#E3E6EE"
    if up: stroke(c, [(-.27 * r, -.38 * r), (-.27 * r, .38 * r)], w, col, a); stroke(c, [(.27 * r, -.38 * r), (.27 * r, .38 * r)], w, col, a); stroke(c, [(-.27 * r, 0), (.27 * r, 0)], w, col, a)
    else: stroke(c, [(0, -.38 * r), (0, .38 * r)], w, col, a); stroke(c, [(-.32 * r, .38 * r), (.32 * r, .38 * r)], w, col, a)
    c.restore()
def widen(m, c, v): water(m, c, float(mix(3.7, 0, v["k"])), float(mix(5.2, 15, v["k"])), bright=.75, seed=7); glow(c, 0, .3, 4.5, "#04050A", .7 * v["coin"]); silver(c, 0, float(mix(6, .35, v["coin"])), 2.1, 2 * np.pi * 2 * (1 - v["coin"]) + .25 * np.sin(1.2 * m.time), 1. if v["coin"] > 0 else 0.)
CELL = .195
def block(c, k, y, n, v, a=1.):
    """An arrow's 768 numbers. n: how many have been tossed. same: only where the two arrows agree is it gold."""
    d = np.arange(768).reshape(12, 64); im = np.zeros((12, 64, 4), np.uint8); on = TWO[k] > 0; f = np.where(on[..., None], rgb("#EDEFF5"), rgb("#39425A")); s = v["same"]; g = np.where(SAME[..., None], rgb(GOLD), rgb("#2A2F40")); f = f + (g - f) * np.clip(s * 1.4 - np.arange(64)[None, :, None] / 160, 0, 1); f = np.where((d < n)[..., None], f, rgb("#171C29")); im[..., :3] = f * 255; im[..., 3] = 255
    H = np.zeros((12 * 8, 64 * 8, 4), np.uint8); big_ = np.repeat(np.repeat(im, 8, 0), 8, 1); yy, xx = np.mgrid[:96, :512]; keep = (yy % 8 > 0) & (xx % 8 > 0); H[keep] = big_[keep]; box(c, 0, y, 64 * CELL + .2, 12 * CELL + .2, .1, "#0E1220", a, EDGE, .03); paste(c, H, 0, y, 64 * CELL, 12 * CELL, a)
def toss(m, c, v):
    q = v["up"]; block(c, 0, 2.32, v["n0"], v); busy = 0 < v["n0"] < 768 or 0 < v["n1"] < 768
    if q > .01: block(c, 1, -2.12, v["n1"], v, q)
    silver(c, 0, float(mix(-1.55, .1, q)), float(mix(1.75, .78, q)), (9 if busy else .5) * m.time, v["coin"])
X0, X1 = -6.6, 4.7
def walk(m, c, v):
    """Agreements minus disagreements, toss by toss. yr: how much of the full height is shown, n: how far the first pair is, more: 599 other pairs."""
    k = 3.45 / v["yr"]; X = lambda s: X0 + (X1 - X0) * s / 768; full = 768 * k; g = v["edge"]; poly(c, [(X0, 0), (X(768), full), (X(768), -full)], "#1B2438", g); stroke(c, [(X(768), full), (X0, 0), (X(768), -full)], .05, "#8A93A8", g)
    if v["more"] > 0:
        n = int(600 * v["more"]); xs = X(STEP)
        for q in range(12):          # in twelve lots, so that where many of them go it gets brighter
            ink(c, "#B9C2D6", .17); c.set_line_width(.024)
            for i in range(1 + q, n, 12): c.move_to(xs[0], 0); [c.line_to(x, y) for x, y in zip(xs[1:], WALKS[i, 1:] * k)]
            c.stroke()
    if v["band"] > .01: h = 28 * k; rect(c, X(768) + .12, -h, .30, 2 * h, GOLD, v["band"]); [stroke(c, [(X0, s * h), (X(768), s * h)], .02, GOLD, .5 * v["band"]) for s in (-1, 1)]
    stroke(c, [(X0, 0), (X(768), 0)], .035, "#8A93A8"); q = v["n"] / 8; i = int(min(q, 96)); P = [(X(8 * j), WALKS[0, j] * k) for j in range(i + 1)]
    if i < 96: f = q - i; P.append((X(8 * q), (WALKS[0, i] + (WALKS[0, i + 1] - WALKS[0, i]) * f) * k))
    if len(P) > 1: stroke(c, P, .16, GOLD, .20); stroke(c, P, .075, GOLD)
    glow(c, *P[-1], .8, GOLD, .8); disc(c, *P[-1], .12, "#FFFFFF")
def pair(m, c, v):
    """Two arrows with the angle between them, and a ball of all of them behind. deg: the angle."""
    a = v["ball"]
    if a > .01:
        t = .22 * m.time; P = BALL[:max(1, int(50257 * v["many"]))]; x = P[:, 0] * np.cos(t) + P[:, 2] * np.sin(t); z = -P[:, 0] * np.sin(t) + P[:, 2] * np.cos(t); y = P[:, 1] * .97 - z * .24; z = P[:, 1] * .24 + z * .97; H, W = m.H, m.W; px = m.px; ix = (W / 2 + x * 3.72 * px).astype(int); iy = (H / 2 - y * 3.72 * px).astype(int); w = (.30 + .70 * (z + 1) / 2) ** 2; r = max(1, round(px / 90)); L = np.zeros(H * W)
        for dx in range(r + 1):
            for dy in range(r + 1): L += np.bincount(np.clip(iy + dy, 0, H - 1) * W + np.clip(ix + dx, 0, W - 1), w, H * W)
        L = np.clip(L.reshape(H, W), 0, 1); im = np.empty((H, W, 4), np.uint8); im[..., :3] = L[..., None] * rgb("#C6CEDF") * 255 * a * .8; im[..., 3] = L * 255 * a * .8; glow(c, 0, 0, 4.3, "#5A6B96", .35 * a); paste(c, im, 0, 0, 14.222, 8)
    if v["two"] > .01:
        O = np.array([v["ox"], v["oy"]]); d = np.radians(v["deg"]); b = np.radians(90 - v["deg"] / 2); L = v["len"]; 
        for s, col in ((1, INK), (-1, INK)): g = np.pi / 2 + s * d / 2; arrow(c, O, O + L * np.array([np.cos(g), np.sin(g)]), .15, col, v["two"], .55, 1.2)
        ink(c, GOLD, v["two"]); c.set_line_width(.08); c.new_sub_path(); c.arc(*O, .30 * L, np.pi / 2 - d / 2, np.pi / 2 + d / 2); c.stroke(); disc(c, *O, .13, INK, v["two"])


class Coins(VoiceScene):
    T, sid = T, "s05_coins"
    def construct(self):
        W = Wheel(x=-3.6, y=-.35, R=2.25, ring=1., turn=72.); B = Painted(widen, z=-6, k=0., coin=0.); h1, h2 = big("5 ideas, 2 numbers", -3.6, 3.15, 46), plate("GPT-2: 768 numbers", 3.7, 3.35, 44, FOAM, WAVE); self.go(FadeIn(B), FadeIn(W), FadeIn(h1), FadeIn(h2), t=.35); self.on("a1", "half", d=-.2); self.play(W.to("turn", 0.), run_time=1.6); self.on("a1", "768", d=.4); a = big("2.5 × 768", 3.7, .65, 76); self.go(FadeIn(a))
        self.until(self.T["a1"] + 6.7); b = big("about 2,000?", 3.7, -.85, 54, GOLD); self.go(FadeIn(b, scale=1.2)); self.on("a1", "wide", d=-.2); self.play(*[FadeOut(q) for q in (W, h1, h2, a, b)], run_time=.3); self.play(B.to("k", 1.), run_time=1.3); self.on("a1", "fair", d=-.5); self.play(B.to("coin", 1.), run_time=.9); fc = plate("a fair coin", 0, -2.9, 58, INK); self.go(FadeIn(fc), t=.25); self.until(self.T["b1"] - .1)
        # ---- two arrows out of coin tosses
        K = Painted(toss, n0=0., n1=0., same=0., coin=1., up=0.); self.swap([B, fc], [K], t=.3); tg = tag(OUR); L = plate("arrow 1", -4.9, 0, 54); self.play(FadeIn(L), FadeIn(tg), K.to("n0", 60., rate_func=linear), run_time=1.); self.play(K.to("n0", 330., rate_func=rate_functions.ease_in_quad), run_time=self.left("b1", "heads", d=-.3)); hp, tp = plate("heads +1", 4.6, -1.0, 54), plate("tails −1", 4.6, -2.4, 54, "#9AA5BD"); self.play(FadeIn(hp), K.to("n0", 520., rate_func=linear), run_time=self.left("b1", "minus", d=-.2)); self.play(FadeIn(tp), K.to("n0", 768., rate_func=linear), run_time=self.left("b1", "tails", d=.3))
        self.on("b1", "do", d=-.2); L1, L2 = plate("arrow 1", -5.35, .1, 40), plate("arrow 2", -2.6, .1, 40); self.play(FadeOut(hp), FadeOut(tp), FadeOut(L), run_time=.2); self.play(K.to("up", 1.), FadeIn(L1), FadeIn(L2), run_time=.4); L = L1; self.play(K.to("n1", 768., rate_func=rate_functions.ease_in_out_quad), run_time=1.5);self.on("b1", "shadow", d=-.2); q = big("shadow?", 3.9, .1, 64, GOLD); self.go(FadeIn(q)); self.until(self.T["c1"] - .1)
        # ---- agree or disagree
        self.go(FadeOut(q), K.to("coin", 0.), t=.25); self.on("c1", "agree", d=-.2); a1 = plate("agree +1", 1.9, .1, 38, GOLD, GOLD); self.play(K.to("same", 1.), FadeIn(a1), run_time=.8); self.on("c1", "disagree", d=-.1); a2 = plate("disagree −1", 5.1, .1, 38, "#9AA5BD"); self.go(FadeIn(a2)); self.on("c1", "what", d=-.2)
        G = Painted(walk, n=0., yr=95., more=0., band=0., edge=0.); G.live = False; hd = big("agreements − disagreements", -1.6, 3.25, 48, SOFT); self.swap([K, L, L2, a1, a2], [G, hd], t=.45); self.play(G.to("n", 768., rate_func=linear), run_time=self.left("c1", "768", d=.6)); self.on("c1", "balance", d=-1.); self.play(G.to("more", 1.), run_time=1.5); self.on("c1", "off", d=-.2); m = big("28", 5.95, 0, 62, GOLD); self.play(G.to("band", 1.), FadeIn(m), run_time=.5)
        self.on("c1", "less", d=-.35); f1 = big("768", 5.75, 3.2, 50, SOFT); self.play(G.to("yr", 800.), G.to("edge", 1.), FadeOut(hd), run_time=1.4); p = plate("under 4% of the full length", -2.7, -2.7, 42, GOLD, GOLD); self.go(FadeIn(f1), FadeIn(p), t=.3); self.until(self.T["d1"] - .1)
        # ---- nearly at right angles, all of them
        P = Painted(pair, two=1., deg=30., ox=0., oy=-2.6, len=5.2, ball=0., many=.001); self.swap([G, m, f1, p], [P], t=.4); an = live(lambda: f"{P['deg']:.1f}°", 0, -.75, 62, GOLD, all=[f"{k / 10:.1f}°" for k in range(300, 874)]); self.go(FadeIn(an), t=.15); self.play(P.to("deg", 87.3), run_time=1.6); self.on("d1", "i", d=-.2); self.play(FadeOut(an), P.to("two", 0.), P.to("ball", 1.), run_time=.35); self.play(P.to("many", 1.), run_time=1.3); n = plate("50,257 arrows", 0, .75, 66); self.go(FadeIn(n)); self.on("d1", "compared", d=-.2); n2 = plate("1,262,857,896 pairs", 0, -.75, 66, GOLD, GOLD); self.go(FadeIn(n2)); self.on("d1", "even", d=-.2)
        self.play(FadeOut(n), FadeOut(n2), P.to("ball", .28), run_time=.35); P.set(deg=90., two=.001); self.play(P.to("two", 1.), run_time=.35); an = live(lambda: f"{P['deg']:.1f}°", 0, -.75, 66, GOLD, all=[f"{k / 10:.1f}°" for k in range(775, 901)]); self.go(FadeIn(an), t=.15); self.play(P.to("deg", 77.5), run_time=.9); h = plate("the closest pair", 0, 3.35, 54, GOLD, GOLD); self.go(FadeIn(h)); self.finish(END)
