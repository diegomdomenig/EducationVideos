"""10.2, scene 7: all four versions, the strangers beside you, and what it does to prices."""
from kit import *

T = dict(a1=0.5, b1=13.7, c1=28.2, c2=46.0)
END = 56.2
MUSIC = [(0, .6), (12, .45), (17, .7), (27, .4), (45, .5), (52, .7), (55, .5)]
KINDS = ["bus", "stops", "pages", "shared"]


def four(m, c, v):
    """The four strips, to one scale. come: how many are there. tail: the last four trips of the last one are framed."""
    w, h = 11.2 / 53, .205; y = 3.72; gap = .30
    for i, k in enumerate(KINDS):
        a = clip(v["come"] - i)
        if a > 0: strip(c, k, -6.8, y, w, h, TRIPS[k] * min(1, a * 1.02), t=m.time, pulse=.5)
        if k == "shared" and v["tail"] > 0: box(c, -6.8 + 13 * w, y - 7 * h, 4 * w + .14, 14 * h + .12, None, v["tail"], .06, INK, .05)
        y -= ROWS[k] * h + gap


def crowd(m, c, v):
    """One window alone, then seven hundred. far: how far the view has drawn back. flash comes with every trip."""
    z = 1 + 15.5 * (1 - v["far"]) ** 2.2; t = m.time; nx, ny = 32, 22; w, h = .455, .372; beat_ = np.exp(-3.5 * ((t * .8) % 1)) * ease(.25, .7, v["far"]); glow(c, 0, 0, 9, INK, .16 * beat_); c.save(); c.scale(z, z)
    for j in range(ny):
        for i in range(nx):
            x, y = (i - 16) * w, (j - 11) * h
            if abs(x) > 7.4 / z + w or abs(y) > 4.2 / z + h: continue
            me = i == 16 and j == 11; n = i * 37 + j * 11; a = 1. if me else clip(v["far"] * 3 - .3); k = hue(2) if me else hue(n % 20)
            if z > 2.2: window(c, x, y, w * .88, h * .84, k, a, t + n, 4, n % 390)
            else: box(c, x, y, w * .88, h * .84, k * (.42 + .50 * beat_ + (.25 if me else 0)), a, .04); line(c, [(x - w * .28, y + .04), (x + w * .28 * (U[n % 400, 0] * .6 + .4), y + .04)], .04, DARK, .5 * a); line(c, [(x - w * .28, y - .06), (x - w * .28 + w * .5 * ((t * .8 + U[n % 400, 1]) % 1), y - .06)], .04, DARK, .5 * a)
            if me and z < 2.2: box(c, x, y, w, h, None, 1., .05, INK, .05)
    c.restore()


def lists(m, c, v):
    """What you share, and what you don't: the weights behind everybody, one first page, and a private list for each. own: one chat's own pages light up in turn."""
    t = m.time; fl = np.exp(-3.5 * ((t * .8) % 1)); box(c, 0, 2.95, 13.2, 1.5, mix(rgb("#4A5164"), rgb("#F5F5F5"), .75 * fl), 1., .18, "#A7AFC2", .05); [box(c, -6.2 + (q % 24) * .539, 3.42 - (q // 24) * .31, .42, .20, mix(rgb("#6D768C"), rgb("#FFFFFF"), fl), .8, .03) for q in range(96)]
    a = v["page"]; box(c, 0, 1.15, 4.6, 1.05, "#2A2718", a, .12, GOLD, .07); [note(c, (q - 1.5) * 1.1, 1.15, 1.05, .8, rgb("#F3EFE2"), a) for q in range(4)]
    for i in range(6):
        x = -5.75 + i * 2.3; line(c, [(x, 2.05), (x, -2.35)], .10, INK, .30 * fl * (1 - a)); ch = [2, 0, 1, 3, 4, 7][i]; line(c, [(x, -.55), (x * .32, .60)], .05, GOLD, .7 * a); on = 1. if i == int(t * 1.1) % 6 else 0.
        for q in range(3): n = [4, 3, 1, 4, 2, 4][(i + q) % 6]; [note(c, x + (u - 1.5) * .47, -.95 - q * .62, .46, .54, hue(ch), v["own"], .85 * on) for u in range(n)]
        person(c, x, -3.75, .72, hue(ch), 1., t + i)


def coins(m, c, v):
    """Three coins, each with a thirteenth of the area of the one before. pour: word tiles fill the frame around the last one."""
    t = m.time; r0 = 2.75; R = [r0, r0 / 13 ** .5, r0 / 13]; X = [-3.65 * v["side"], 1.55, 4.9]; cy = .38
    n = int(v["pour"] * 420); g = np.random.default_rng(4); order = g.permutation(420)
    for q in range(n):
        i = int(order[q]); x, y = -6.85 + (i % 28) * .51, -3.75 + (i // 28) * .54
        if v["pour"] * 420 - q < 40: y += 5 * (1 - min(1, (v["pour"] * 420 - q) / 40)) ** 2
        if np.hypot(x - X[2], y - cy) < .5: continue
        box(c, x, y, .45, .40, hue(i * 7 % 20), .95, .07); line(c, [(x - .12, y), (x + .12, y)], .06, DARK, .5)
    c.save(); c.translate(0, cy)
    for i in range(3):
        a = clip(v["n"] - i) * (1 if i == 2 else 1 - v["pour"] * 3 if v["pour"] < .33 else 0)
        if a <= 0: continue
        s = 1 + .5 * (1 - ease(0, 1, a)); r = R[i] * s; glow(c, X[i], 0, r * 1.5 + .25, GOLD, .28 * a); c.save(); c.translate(X[i], 0); c.scale(max(.05, abs(np.cos(PI * v["spin"]))) if i == 0 else 1., 1); c.translate(-X[i], 0); dot(c, X[i], 0, r, "#D9BE5A", a); dot(c, X[i], 0, r * .90, GOLD, a); c.new_sub_path(); c.arc(X[i], 0, r * .74, 0, TAU); ink(c, "#B99A3C", a); c.set_line_width(r * .05); c.stroke()
        u = -1 + 2 * ((t * .3) % 1); c.save(); c.arc(X[i], 0, r * .9, 0, TAU); c.clip(); line(c, [(X[i] + u * 2 * r - .4 * r, -r), (X[i] + u * 2 * r + .4 * r, r)], .18 * r, "#FFFFFF", .30 * a); c.restore()
        if i == 0 and v["cut"] > 0:
            for j in range(13): an = -PI / 13 + j * TAU / 13; line(c, [(X[0], 0), (X[0] + r * .97 * np.cos(an), r * .97 * np.sin(an))], .035, "#6E5B1E", a * clip(v["cut"] * 14 - j))
            c.move_to(X[0], 0); c.arc(X[0], 0, r, -PI / 13, PI / 13); c.close_path(); ink(c, "#FFFFFF", .55 * a * clip(v["cut"] * 14 - 12)); c.fill()
        c.restore()
    c.restore()


class Strangers(S):
    T, sid = T, "s07_strangers"
    def construct(self):
        F = Painted(four, come=0., tail=0.); self.add(F); il = tag("illustration", 6.75, -3.70, RIGHT); self.play(F.to("a", 1.), F.to("come", .3, rate_func=linear), FadeIn(il), run_time=.25); self.play(F.to("come", 4., rate_func=linear), run_time=self.left("a1", "chip", d=.4)); w = 11.2 / 53
        L = VGroup(*[left(str(n), -6.8 + n * w + .30, y - .38, 80) for n, y in ((53, 3.31), (29, 2.19), (19, .56), (15, -2.10))]); self.play(FadeIn(L), run_time=.3); self.on("a1", "2", d=-.2); a = big("about 2 words a trip", 3.35, -.95, 50); self.play(FadeIn(a), run_time=.3); self.on("a1", "7", d=-.5); b = big("more than 7", 3.25, -2.45, 82); self.play(FadeIn(b, scale=1.08), run_time=.3); self.on("a1", "end", d=-.2); self.play(F.to("tail", 1.), run_time=.4)
        # ---- alone?
        self.until(T["b1"] - .2); C = Painted(crowd, far=0.); self.swap([F, L, a, b, il], [C], t=.5); self.on("b1", "but", d=-.2); self.play(C.to("far", 1., rate_func=smooth), run_time=3.2); self.on("b1", "what", d=-.35); Q = Painted(lists, page=0., own=0.); self.swap([C], [Q], t=.45); self.on("b1", "same", d=-.4); self.play(Q.to("page", 1.), run_time=.5); self.on("b1", "beyond", d=-.1); self.play(Q.to("own", 1.), run_time=.6)
        # ---- prices
        self.until(T["c1"] - .3); K = Painted(coins, n=1., pour=0., spin=0., cut=0., side=0.); self.swap([Q], [K], t=.5); s = src("Emberson & Roodman, Epoch AI, September 2026"); self.play(K.to("spin", 3., rate_func=smooth), run_time=self.left("c1", "report", d=-.1)); self.play(FadeIn(s), run_time=.3); self.on("c1", "cost", d=-.1); l0 = big("the same score", 0, -3.02, 42); self.play(FadeIn(l0), run_time=.3); self.on("c1", "averaged", d=0); self.play(K.to("cut", 1., rate_func=linear), run_time=1.3); self.play(K.to("side", 1.), l0.animate.shift(LEFT * 3.65), run_time=.7); self.on("c1", "13", d=-.1); self.play(K.to("n", 2.), run_time=.5); l1 = big("a year later", 1.55, -3.02, 42); self.play(FadeIn(l1), run_time=.25); self.on("c1", "every", d=0); self.play(K.to("n", 3.), run_time=.5); l2 = big("two years", 5.15, -3.02, 42); self.play(FadeIn(l2), run_time=.25); self.on("c1", "though", d=-.1); av = big("on average, 1/13 every year", 2.65, 2.75, 42); self.play(FadeIn(av), run_time=.3)
        self.on("c2", "because", d=-.3); self.play(*[FadeOut(o) for o in (l0, l1, l2, av, s)], run_time=.3); self.play(K.to("pour", 1., rate_func=linear), run_time=self.left("c2", "google", d=.4)); n = card("7 × as many tokens in a year", -1.55, .38, 54); s = src("said by Google, May 2026"); self.play(FadeIn(n), FadeIn(s), run_time=.4); self.close(END)
