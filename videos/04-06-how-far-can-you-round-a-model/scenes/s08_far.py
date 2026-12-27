"""4.6, scene 8: back to the ruler, the moving limit, and the emptying tank."""
from kit import *

T = dict(a1=0.5, b1=10.9, c1=28.2)
END = 41.7
MUSIC = [(0, .55), (12, .5), (30, .6), (45, .5)]

R = np.random.default_rng(5); PX = np.linspace(-6.0, 6.0, 40) + R.uniform(-.1, .1, 40)
def both(m, c, v):          # one long ruler with the giant breaks into eight; then the slivers run from light to light
    k = v["cut"]; y = -1.7
    if k < .5: ruler(c, -6.3, 6.3, y, [-6.3 + 12.6 * i / 15 for i in range(16)], .75, 1 - 2 * k, w=.07)
    else:
        for i in range(8): x = -6.35 + i * 1.62; ruler(c, x + .05, x + mix(1.2, 1.28, np.sin(i * 5) ** 2), y - .12 * (1 - ease(.5, 1, k)), [x + .05 + 1.2 * q / 15 for q in range(16)], .6, ease(.5, .8, k), w=.022)
    for i, x in enumerate(PX):
        near = -6.3 + .84 * 5; xx = mix(near + (i % 8) * .02, -6.3 + (i // 5) * 1.62 + .08 + (i % 5) * .27, ease(.3, 1, k)); yy = y + .16 + mix((i % 20) * .055, 0, ease(.3, 1, k)); light(c, xx, yy, .085, WARM)
    light(c, mix(6.3, 5.6, k), y + .25 + 1.0 * np.sin(np.pi * k), mix(.26, .15, k), GOLD)
    if v["hand"] > .01:
        for i in range(39):
            if i % 5 == 4: continue
            u = (m.time * .9 + i * .21) % 1; a = -6.3 + (i // 5) * 1.62 + .08 + (i % 5) * .27; px = a + .27 * u; rect(c, px - .075, y + .42 + .22 * np.sin(np.pi * u), .15, .07, WRONG, v["hand"] * np.sin(np.pi * u))


def towers(m, c, v):          # two models of one size; the right one reads far more. Both are rounded. Invented
    t = m.time
    for s, x, n in ((0, -3.4, 3), (1, 3.4, 13)):
        for i in range(n): u = (t * .34 + i / n) % 1; side = -1 if (i % 2) else 1; px = x + side * mix(3.0, 1.2, u); py = mix(3.4 - (i * 5 % 7) * .55, -2.2 + (i * 3 % 7) * .6, u); c.save(); c.translate(px, py); page(c, 0, 0, .62, .5, v["read"] * np.sin(np.pi * u) ** .5); c.restore()
        for f in range(8):
            y = -2.55 + f * .68; e = v["round"] * (.16 if s == 0 else .85); rounded(c, x - 1.1, y, 2.2, .56, .08); ink(c, "#2B3142"); c.fill_preserve(); ink(c, "#C9D1E4", .9); c.set_line_width(.03); c.stroke()
            for q in range(14):
                a = .35 + .5 * abs(np.sin(q * 3.3 + f * 7.1 + s)); rect(c, x - 1.0 + q * .144, y + .08, .115, .40, mix(rgb(WARM) * a, rgb(WRONG), e * (abs(np.sin(q * 12.9 + f * 4.1)) ** .6)))
        v["round"] > .01 and glow(c, x, 0, 3.4, WRONG, v["round"] * (.05 if s == 0 else .30) * (1 + .15 * np.sin(t * 3)))


def many(m, c, v):          # the 465 small models, each a little tower; then all of them are rounded
    n = v["n"] * 480; order = np.random.default_rng(6).permutation(465)
    for k in range(465):
        a = float(np.clip((n - order[k]) / 14, 0, 1)); i, j = k % 31, k // 31
        if a < .01: continue
        x, y = -6.72 + i * .448, -2.62 + j * .425; r = float(np.clip(v["r"] * 38 - i, 0, 1)); p = np.sin(np.pi * r); s = .17 + .05 * p + .08 * (1 - a); rounded(c, x - s, y - s, 2 * s, 2 * s, .05); ink(c, "#3A4258", a); c.fill()
        for q in range(4): z = .35 + .6 * abs(np.sin(k * 3.7 + q * 2.1)); z = mix(z, .4 + .5 * round(z), r); rect(c, x - s * .75 + q * s * .40, y - s * .7, s * .30, s * 1.4, mix(rgb(WARM) * z, rgb(HOT), .8 * p), a)


def carry(m, c, v):          # five numbers of each model, with the text they hold piled on top. Invented
    for s, x0, n in ((0, -3.4, 1), (1, 3.4, 9)):
        for q in range(5):
            x = x0 + (q - 2) * 1.2; t = [float(np.clip(v["d"] * 12 - k - .35 * abs(q - 2), 0, 1)) for k in range(n)]; load = sum(t) / 9; y = -1.95 - .30 * load + .015 * load * np.sin(m.time * 21 + q); load > .5 and glow(c, x, y - .1, 1.5, WRONG, .35 * load)
            rounded(c, x - .52, y - .42, 1.04, .84, .12); ink(c, mix(rgb(WARM) * (.55 + .4 * abs(np.sin(q * 2.3 + s))), rgb(WRONG), .85 * load)); c.fill()
            for k, u in enumerate(t):
                if u > .01: page(c, x + .05 * np.sin(k * 5.1 + q), y + .68 + k * .47 + 3.2 * (1 - u) ** 2, .98, .40, min(1, 2 * u)); [stroke(c, [(x - .36, z), (x + .36 - .2 * e, z)], .03, "#9A9484", min(1, 2 * u)) for e, z in enumerate((y + .75 + k * .47 + 3.2 * (1 - u) ** 2, y + .62 + k * .47 + 3.2 * (1 - u) ** 2))]


def curves(m, c, v):          # surprise against text read, with and without rounding. A sketch after Fig. 2
    x0, y0, x1, y1 = -5.6, -2.5, 6.4, 3.0; stroke(c, [(x0, y1), (x0, y0), (x1, y0)], .05, "#C9D1E4"); u = np.linspace(0, 1, 90); f = u[u <= max(v["d"], .02)]; X = lambda q: x0 + .3 + q * 11.2; a = lambda q: -1.75 + 3.6 * np.exp(-3.1 * q); b = lambda q: a(q) + .35 + 2.6 * q ** 2.1
    P = [(X(q), a(q)) for q in f]; Q = [(X(q), b(q)) for q in f]
    if len(f) > 1: ink(c, WRONG, .20); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; [c.line_to(*p) for p in Q[::-1]]; c.close_path(); c.fill(); stroke(c, P, .09, WARM); stroke(c, Q, .11, WRONG); light(c, *P[-1], .12, WARM); light(c, *Q[-1], .14, WRONG)


def tank_(m, c, v):          # the pages run out
    t = m.time; lv = v["lv"]; x, y0, w, h = 0, -3.4, 12.6, 6.6; glass(c, x, y0, w, h, 1, lit=.2); top = y0 + h * lv; g = cairo.LinearGradient(0, top, 0, y0); g.add_color_stop_rgba(0, *rgb(PAPER), .75); g.add_color_stop_rgba(1, *(rgb(PAPER) * .35), .75); c.set_source(g); c.move_to(x - w / 2 + .08, y0 + .08); u = np.linspace(-w / 2 + .08, w / 2 - .08, 80); [c.line_to(q, top + .09 * np.sin(q * 1.6 + t * 2.2)) for q in u]; c.line_to(w / 2 - .08, y0 + .08); c.close_path(); c.fill()
    for i in range(46):
        px = -5.9 + (i * 3.7) % 11.8; py = y0 + .4 + (i * 1.93) % 6.0
        if py < top - .35: c.save(); c.translate(px, py + .05 * np.sin(t * 1.5 + i)); c.rotate(.4 * np.sin(i * 2.1 + t * .3)); rect(c, -.3, -.2, .6, .4, "#FFFFFF", .30); c.restore()
    pane(c, x, y0, w, h); v["card"] > .01 and shade(c, v["card"], 0, .3, 14, 5)


class Far(VoiceScene):
    T, sid = T, "s08_far"
    def heard(self, line, *options, n=0, d=-.15):
        have = [clean(w) for w, _ in HEARD[self.sid][line]]; w = next(o for o in options if o in have); self.on(line, w, n, d)
    def construct(self):
        S = Shot(both, a=1., cut=0., hand=0.); S.say("until the cup was", 0, 2.95, 56, SOFT); S.say("Cameron Cameron Cameron", 0, 1.35, 66, INK, lambda: 1 - ease(.1, .5, S["cut"]), weight="BOLD"); S.say("full.", 0, 1.35, 104, INK, lambda: ease(.55, 1, S["cut"]), weight="BOLD"); S.say("\"I was like, 'I don", 0, .35, 52, INK, lambda: ease(.7, 1, S["cut"]), weight="BOLD"); self.show(S); self.wait(.1)
        self.heard("a1", "one", d=-.6); self.go(S, 1.9, cut=1.); self.heard("a1", "wrong", "when", d=-.2); self.go(S, .6, hand=1.)
        self.until(self.T["b1"] - .2); G = Shot(many, n=.08, r=0.); G.say("465 small models", 0, -3.6, 50, INK, lambda: ease(.8, 1, G["n"]), weight="BOLD"); G.tag(); G.cite("Kumar et al. 2024"); self.swap(S, G, .5); self.go(G, self.left("b1", "models", 0, -.2), n=1., rate=LIN); self.heard("b1", "rounded", d=-.2); self.go(G, 1.0, r=1., rate=LIN)
        W = Shot(towers, read=1., round=0.); W.say("little text", -3.4, -3.35, 44, INK); W.say("a lot of text", 3.4, -3.35, 44, INK); W.tag(); W.cite("after Kumar et al. 2024"); self.swap(G, W, .4); self.heard("b1", "suffered", d=-.4); self.go(W, 1.5, round=1.); self.heard("b1", "guess", d=-.3); Q = Shot(carry, d=0.); Q.say("little text", -3.4, -3.35, 44, INK); Q.say("a lot of text", 3.4, -3.35, 44, INK); Q.tag(); Q.cite("after Kumar et al. 2024"); self.swap(W, Q, .4); self.go(Q, 2.3, d=1., rate=LIN)
        self.until(self.T["c1"] - .4); C = Shot(curves, d=0.); C.say("text read", 5.6, -3.05, 36, INK); C.say("surprise", -5.6, 3.25, 36, INK); C.say("rounded", 3.0, 1.25, 44, WRONG, lambda: ease(.8, 1, C["d"]), weight="BOLD"); C.say("not rounded", 4.6, -2.25, 36, WARM, lambda: ease(.8, 1, C["d"])); C.tag(); C.cite("after Kumar et al. 2024, Fig. 2"); self.swap(Q, C, .4); self.go(C, 2.5, d=1., rate=LIN)
        self.heard("c1", "but", "for", d=-.3); K = Shot(tank_, lv=.92, card=0.); K.tag(); self.swap(C, K, .5); self.go(K, self.T["c1"] + 9.6 - self.renderer.time, lv=.16, rate=rate_functions.ease_in_out_sine)
        K.say("Next", 0, 1.35, 44, SOFT, "card"); K.say("Running Out of Internet", 0, .1, 76, INK, "card", weight="BOLD"); self.go(K, .5, card=1.); self.finish(END, K, t=.5)
