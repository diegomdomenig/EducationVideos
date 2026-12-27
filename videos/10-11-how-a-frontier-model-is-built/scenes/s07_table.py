"""10.11, scene 7: other builders, and a table of phrases. Orders of floors: NVIDIA's and DeepSeek's configuration files. 196 billion against GPT-3's 175, areas to scale. Test: Cheng et al. 2026, MMLU 57.4 and 60.4.
Shades of the sentence: read off their Figure 7, where the authors chose which gates to show."""
from kit import *

T = dict(a1=0.4, b1=13.7, c1=27.0, d1=36.8, e1=48.4, f1=68.7)
END = 79.3
MUSIC = [(0, .5), (23, .15), (26, .7), (37, .4), (47, .5), (66, .5)]
SENT = "Only Alexander the Great could tame the horse".split(); SHADE = (.95, .25, .85, 1., .08, .10, .85, .06)


class Three(Canvas):
    base = dict(a0=1., a1=0., a2=0., clock=0.); XS = (-4.62, 0., 4.62)
    def draw(self, g, v, t):
        for k, (n, x) in enumerate(zip((KI, NV, DS), self.XS)):
            a = v[f"a{k}"]; a > .01 and wall(g, (x - 2.1, -2.55, x + 2.1, 2.75), n, t + k, a, 1., 1., .55 if k < 2 else .75, clip(a * 1.02), channels=4 if k == 2 else 0)
        for i in range(3): clock_(g, self.XS[2] - 1.28, 1.75 - 1.7 * i, .48 * v["clock"], t + i, v["clock"])


class Slab(Canvas):
    """A table beside DeepSeek's tower. tall 1: it runs out of the frame; 0: all of it is in view, and GPT-3's city map can stand beside it, to scale."""
    base = dict(tall=1., slab=0., gpt=0., hot=0.)
    def draw(self, g, v, t):
        wall(g, (-6.75, -3.6, -3.05, 3.6), DS, t, 1., 1., 1., .7, channels=4); a = v["slab"]; H = 7.2 * mix(1, 2.2, v["tall"])
        if a > .01:
            n, m = 60, 24; z = rnd(8, n * m).reshape(n, m); sh = np.exp(-(((np.arange(n) / n) - (t * .25) % 1.3) / .05) ** 2)[:, None]; col = C["warm"] * (.28 + .38 * z + .45 * sh)[..., None]; y1 = -3.6 + H * a; g.rect(-2.45, -3.65, 1.95, y1 + .05, C["tray"], 1, 0, .05, C["pale"], .05, 1); g.tiles(col, (-2.4, y1 - H, 1.9, y1), .16, 1, .12) if a > .99 else g.tiles(col, (-2.4, -3.6, 1.9, y1), .16, 1, .12)
        b = v["gpt"]
        if b > .01: X = mix(8, 2.45, b); wall(g, (X, -3.6, X + 4.3, -3.6 + 7.2 * 175 / 196), np.ones(96, bool), t, b, 0., 0., .5)


class Look_(Canvas):
    """The table lies under the strip. row: which row is lit; fly: its numbers go on to the right, through a gate (open) into the river."""
    base = dict(row=-1., glow=0., fly=0., open=0., pour=0., table=1.)
    def draw(self, g, v, t):
        a = v["table"]
        if a > .01:
            n, m = 9, 46; z = rnd(31, n * m).reshape(n, m); col = C["warm"] * (.20 + .30 * z)[..., None]; k = int(v["row"])
            if k >= 0: col[k] = col[k] * (1 - v["glow"]) + C["gold"] * (.55 + .45 * z[k])[:, None] * v["glow"]
            g.tiles(col, (-6.7, -3.6, 6.7, .55), .16, a, .10); g.rect(-6.75, -3.65, 6.75, .6, C["ink"], 0, 0, .05, C["pale"], .05, a)
        f = v["fly"]
        if f > .01:
            flow(g, 5.6, -4.2, 4.2, 1.7, t, f); z = rnd(31, 414).reshape(9, 46)[4, :16]; g.tiles((C["gold"] * (.55 + .45 * z)[:, None])[None], (-6.6, -.45, mix(-6.4, -1.2, f), .45), .14, 1, .35); o = v["open"]; x = 1.2; g.line([(-1.1, 0), (x - 1.25, 0)], C["gold"], .16, .35 + .65 * o, .8 * o); g.disc(x, 0, 1.2, C["dark"], f); g.disc(x, 0, 1.2, C["ink"], f, .3, .12); th = mix(np.pi / 2, 0., o); g.line([(x - .95 * np.cos(th), -.95 * np.sin(th)), (x + .95 * np.cos(th), .95 * np.sin(th))], C["gold"], .2, f, .9)
            if o > .02:
                q = (np.arange(16) / 16 + t * .6) % 1; g.dots(-1.1 + 6.4 * q, .28 * np.sin(np.arange(16) * 2.4), C["gold"], o, 6, 1.); g.line([(x + 1.25, 0), (4.8, 0)], C["gold"], .30 * o, 1, .9)


class Merge(Canvas):
    """Five floors: three words that are one man come together only slowly. u: how far they have climbed."""
    base = dict(u=0.)
    def draw(self, g, v, t):
        for i in range(5): y = -2.15 + 1.2 * i; g.rect(-6.7, y - .52, 6.7, y + .52, C["floor"], 1, 0, .1, C["edge"], .03, 1)
        u = np.linspace(0, v["u"], 60)
        for x0 in (-4.4, 0., 4.4): x = x0 * (1 - ease(.12, .85, u)); y = -3.3 + 6.0 * u; g.line(list(zip(x, y)), C["blue"], .22, 1, .6); g.line(list(zip(x, y)), C["foam"], .05, .8); g.disc(x[-1], y[-1], .2, C["hot"], 1, 1.)


class Bars_(Canvas):
    """Two models of the same size; the second gives 21 percent of its weights to a table (tab). Then their results."""
    base = dict(h0=0., h1=0., tow=1., tab=0.); U, Y = .083, -2.6
    def draw(self, g, v, t):
        a = v["tow"]
        if a > .01:
            q = 5.8 * 5.7 / 26.7 * v["tab"]; wall(g, (-6.2, -2.35, -.4, 3.4), np.ones(30, bool), t, a, 1., 1., .6); wall(g, (.4, -2.35, 6.2 - q, 3.4), np.ones(30, bool), t, a, 1., 1., .6)
            if q > .1: z = rnd(77, 200).reshape(25, 8); g.tiles(C["warm"] * (.35 + .5 * z)[..., None], (6.36 - q, -2.35, 6.27, 3.4), .16, a, .3)
        g.line([(-6.7, self.Y - .04), (6.7, self.Y - .04)], C["edge"], .06)
        for i, (x, p) in enumerate(((-3.3, 57.4), (3.3, 60.4))): h = p * self.U * v[f"h{i}"]; h > .02 and g.rect(x - 1.9, self.Y, x + 1.9, self.Y + h, C["ink"] * (.93 + .03 * np.sin(t * 2 + i)), 1, .3, .08)


class Sizes(Canvas):
    """Tables of phrases at three labs, heights to scale: 196, 20 and 63.5 billion numbers."""
    base = dict(b0=1., b1=0., b2=0.); XS, V, U = (-4.5, 0., 4.5), (196, 20, 63.5), 5.7 / 196
    def top(self, k): return -3.05 + self.V[k] * self.U
    def draw(self, g, v, t):
        g.line([(-6.8, -3.09), (6.8, -3.09)], C["edge"], .05)
        for k, x in enumerate(self.XS):
            a = v[f"b{k}"]; n = max(2, int(self.V[k] / 6)); z = rnd(90 + k, n * 14).reshape(n, 14); a > .01 and g.tiles(C["warm"] * (.32 + .42 * z + .08 * np.sin(t * 2 + z * 20))[..., None], (x - 1.9, -3.05, x + 1.9, -3.05 + self.V[k] * self.U * a), .16, 1, .15)


class Both(Canvas):
    """Table, gate and tower. known: the row lights up and the gate opens; new: a pale row, a shut gate, and the tower works."""
    base = dict(known=0., new=0.)
    def draw(self, g, v, t):
        k, n = v["known"], v["new"]; N, M = 11, 18; z = rnd(41, N * M).reshape(N, M); col = C["warm"] * (.20 + .28 * z)[..., None]; col[3] = col[3] * (1 - k) + C["gold"] * (.6 + .4 * z[3])[:, None] * k; col[8] = col[8] * (1 - .6 * n) + C["pale"] * .45 * n * .6; g.tiles(col, (-6.7, -3.55, -1.9, 1.75), .16, 1, .1); g.rect(-6.75, -3.6, -1.85, 1.8, C["ink"], 0, 0, .05, C["pale"], .05, 1)
        x, y = -.55, .1; g.line([(-1.8, y), (x - .75, y)], C["gold"], .14, .25 + .75 * k, .8 * k); g.disc(x, y, .72, C["dark"]); g.disc(x, y, .72, C["ink"], 1, .3, .09); th = mix(np.pi / 2, 0, k); g.line([(x - .55 * np.cos(th), y - .55 * np.sin(th)), (x + .55 * np.cos(th), y + .55 * np.sin(th))], C["gold"], .13, 1, .8)
        wall(g, (1.1, -3.55, 6.7, 1.75), DS, t * (1 + 2 * n), 1., 1., 1., .85, channels=4); g.rect(1.05, -3.6, 6.75, 1.8, C["warm"], .16 * n * (.8 + .2 * np.sin(t * 5)), .55 * n, .08, C["hot"], .06, n)
        if k > .02: q = (np.arange(9) / 9 + t * .8) % 1; g.dots(-1.8 + 5.2 * q, y + .1 * np.sin(np.arange(9) * 2.4), C["gold"], k, 6, 1.); g.line([(x + .75, y), (3.4, y)], C["gold"], .13, k, .9)


def row_(ws, y, size=46, h=1.0, gap=.13, x0=None):
    g = VGroup(); x = 0
    for w in ws: q = label(w, 0, y - size * .0040, size, INK) if w != " " else VGroup(); W = (q.width if len(q) else .25) + .42; b = RoundedRectangle(width=W, height=h, corner_radius=.13, stroke_color="#8B93A6", stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([x + W / 2, y, 0]); q.shift(RIGHT * (x + W / 2 - (q.get_center()[0] if len(q) else 0))); g.add(VGroup(b, q)); x += W + gap
    g.shift(RIGHT * (-(x - gap) / 2 if x0 is None else x0)).set_z_index(5); [z[1].set_z_index(6) for z in g]; return g
def frame_(ts): return SurroundingRectangle(ts, color=GOLD, buff=.09, corner_radius=.18, stroke_width=9).set_z_index(7)


class Table(S):
    sid, T = "s07", T
    def construct(self):
        c = Three(); N = [label(s, x, 3.15, 44, INK) for s, x in zip(("Kimi K3", "NVIDIA", "DeepSeek"), c.XS)]; so = src("model pages and configuration files, December 2026"); f0 = label("suitcases, notes", c.XS[0], -3.2, 36, SOFT); self.play(c.come(.18), FadeIn(N[0]), FadeIn(f0), run_time=.2); self.show(so); self.on("a1", "nvidias", d=-.2); self.play(c.to("a1", 1), FadeIn(N[1]), run_time=.9); self.on("a1", "four", d=-.3); self.show(label("Mamba on 4 of 5", 0, -3.2, 36, SOFT)); self.on("a1", "newest", d=-.1); self.play(c.to("a2", 1), FadeIn(N[2]), run_time=.9); self.on("a1", "clocks", d=-.4); f = label("clocks", c.XS[2], -3.2, 36, SOFT); self.play(c.to("clock", 1), FadeIn(f), run_time=.4); self.on("a1", "river", d=-.1); f2 = label("4 channels", c.XS[2], -3.2, 36, SOFT); self.trade(f, f2)
        # ---- the slab
        self.until(T["b1"] - .3); s = Slab(); self.swap(s, t=.45); self.play(s.to("slab", 1), run_time=1.6); self.on("b1", "196", d=-.1); n = plate("196 billion", -.25, 1.2, 54, GOLD); self.show(n); self.on("b1", "more", d=-.3); self.play(s.to("tall", 0), run_time=.7); self.play(s.to("gpt", 1), run_time=.6); self.on("b1", "gpt", d=-.2); m = VGroup(plate("175 billion", 4.6, 1.2, 50, INK), plate("GPT-3", 4.6, 2.25, 42, SOFT)).set_z_index(6); self.show(m); self.on("b1", "what", d=-.1); q = label("?", -.25, -2.2, 210, GOLD).set_z_index(7); pl = RoundedRectangle(width=2.6, height=3.4, corner_radius=.3, stroke_width=0, fill_color="#0E1017", fill_opacity=.9).move_to([-.25, -1.35, 0]).set_z_index(5); self.show(pl, q); self.until(T["b1"] + 11.6); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.1)
        # ---- two, three or four tokens
        self.until(T["c1"] - .3); L = Look_(); r = row_(SENT, 2.45, 35, 1.0, .09); self.swap(L, r, t=.45); f = frame_(r[0:2]); self.on("c1", "two", d=-.2); self.play(FadeIn(f), run_time=.25); L.set(row=2., glow=0.); self.play(L.to("glow", 1), run_time=.2); self.on("c1", "three", d=-.2); L.set(row=6., glow=.2); self.play(Transform(f, frame_(r[1:4])), L.to("glow", 1), run_time=.35); self.on("c1", "looks", d=-.2); L.set(row=4., glow=0.); self.play(L.to("glow", 1), run_time=.4); self.play(L.to("glow", .5), run_time=.4); self.play(L.to("glow", 1), run_time=.4)
        self.on("c1", "our", d=-.4); w = Sheet(rows=0.); bk = VGroup(label("The Moonstone", 0, .15, 84, PENCIL), label("Wilkie Collins, 1868", 0, -.75, 40, PENCIL)); lt = row_(list("THE BUT") + ["?"], 2.35, 62, 1.35, .14); self.swap(w, bk, t=.45); self.show(lt, t=.25); f = frame_(lt[0:3]); self.play(FadeIn(f), run_time=.2)
        for i in (1, 2, 3, 4): self.play(Transform(f, frame_(lt[i:i + 3])), run_time=.35)
        # ---- learned numbers and a gate
        self.until(T["d1"] - .3); L = Look_(table=0., fly=.5); self.swap(L, t=.45); self.play(L.to("fly", 1), run_time=.5); k = label("a row of learned numbers", -3.55, 1.0, 38, INK); self.on("d1", "learned", d=-.2); self.show(k); self.on("d1", "gate", d=-.2); k2 = label("gate", 1.2, 1.65, 48, INK); self.show(k2); self.on("d1", "much", d=-.2); self.play(L.to("open", 1), run_time=.8)
        self.on("d1", "in", 1, -.35); r1, r2 = row_(SENT[:4], 1.2, 66, 1.75, .2), row_(SENT[4:], -1.35, 66, 1.75, .2); so = src("Cheng et al., DeepSeek and Peking University, 2026, after Figure 7; gates chosen by the authors"); self.swap(r1, r2, so, t=.45); al = [*r1, *r2]; self.play(LaggedStart(*[q[0].animate.set_fill(interpolate_color(ManimColor("#1B1F2B"), ManimColor("#B8860B"), z)).set_stroke(interpolate_color(ManimColor("#59617A"), ManimColor(GOLD), z), 3 + 5 * z) for q, z in zip(al, SHADE)], lag_ratio=.3), run_time=1.6); self.on("d1", "alexander", d=-.2); f = frame_(VGroup(*r1[1:4])); self.play(Create(f), run_time=.5); h = label("gold: the gate is open", 0, 2.85, 42, GOLD); self.show(h)
        # ---- without the table
        self.until(T["e1"] - .3); g = Merge(u=.1); st = row_(["Alexander"], -3.3, 40, .75, x0=-5.45); s2, s3 = row_(["the"], -3.3, 40, .75), row_(["Great"], -3.3, 40, .75, x0=3.7); self.swap(g, st, s2, s3, t=.45); self.on("e1", "several", d=-.3); self.play(g.to("u", 1, rate_func=linear), run_time=2.0); k = plate("one man", 0, 3.45, 50, GOLD); self.on("e1", "one", d=-.2); self.show(k)
        self.on("e1", "they", d=-.35); b = Bars_(); so = src("Cheng et al. 2026, their own test: 27 billion weights, MMLU, 57.4 and 60.4"); self.swap(b, so, t=.45); n1 = label("without the table", -3.3, -3.25, 40, SOFT); self.show(n1); self.on("e1", "given", d=-.2); n2 = label("fewer experts, a table", 3.3, -3.25, 40, SOFT); self.play(FadeIn(n2), b.to("tab", 1), run_time=.8); self.on("e1", "and", d=0.); self.play(b.to("tow", 0), run_time=.3); self.on("e1", "exam", d=-.3); v1, v2 = label("57%", -3.3, 2.45, 84, INK), label("60%", 3.3, 2.7, 84, GOLD); self.play(b.to("h0", 1), FadeIn(v1), run_time=.6); self.on("e1", "60", d=-.4); self.play(b.to("h1", 1), FadeIn(v2), run_time=.6); self.on("e1", "57", d=-.2); self.play(v1.animate(rate_func=there_and_back).scale(1.15), run_time=.5); self.on("e1", "lab", d=-.2); o = plate("inventor and judge are the same", 0, -.4, 48, INK, GOLD); self.show(o); self.on("e1", "but", d=-.3); u = Sizes(); nm = [label(s, x, u.top(k) + .28, 46, INK) for k, (s, x) in enumerate(zip(("DeepSeek", "Alibaba", "Tencent"), u.XS))]; vl = [label(s, x, -3.62, 38, SOFT) for s, x in zip(("196 billion", "20 billion", "63.5 billion"), u.XS)]; self.swap(u, nm[0], vl[0], t=.4); self.on("e1", "alibaba", d=-.2); self.play(u.to("b1", 1), FadeIn(nm[1]), FadeIn(vl[1]), run_time=.35); self.on("e1", "tencent", d=-.2); self.play(u.to("b2", 1), FadeIn(nm[2]), FadeIn(vl[2]), run_time=.35)
        # ---- what the counting machine lacked
        self.until(T["f1"] - .3); lt = row_(list("THE BUT") + ["?"], 1.5, 80, 1.7, .16); self.swap(lt, t=.4); e = VGroup(*[Line([-6 + 12 * i / 26 - .15, -2.4, 0], [-6 + 12 * i / 26 + .15, -2.4, 0], color=DIM, stroke_width=6) for i in range(27)]); k = label("nothing to say", 0, -1.4, 60, RED); self.play(FadeIn(e), run_time=.3); self.on("f1", "nothing", d=-.2); self.show(k); self.on("f1", "but", d=-.3); d = Both(); self.swap(d, t=.45); a = row_(["Alexander", "the", "Great"], 2.75, 56, 1.15); self.on("f1", "table", d=-.4); self.play(FadeIn(a), d.to("known", 1), run_time=.5); self.on("f1", "while", d=.2); z = row_(["Alexander", "the", "plumber"], 2.75, 56, 1.15); self.play(FadeOut(a), d.to("known", 0), run_time=.25); self.play(FadeIn(z), d.to("new", 1), run_time=.4); self.close(END, .35)
