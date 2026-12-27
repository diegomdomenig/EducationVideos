"""12.2, scene 7: two helpers and a clerk with ribbons. The colours were never lost at the counter."""
from kit import *

T = dict(a1=0.4, b1=5.8, c1=23.3, d1=28.0, e1=40.2, f1=45.9, g1=56.8, h1=67.5)
END = 76.5
MUSIC = [(0, .4), (5, .5), (22, .4), (30, .75), (41, .5), (46, .85), (57, .45), (67, .35)]


class Desk(Canvas):
    """What is about to leave: your recipe, and the slip that says where to. bow_: the ribbons. palm: the hand stops everything. anna: the slip is Anna's. go: the parcel moves."""
    base = dict(bow_=0., slip=0., palm=0., anna=0., go=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["count2"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y + .06)], C["count3"], .035, .45) for y in np.arange(-3.9, 4.2, .9)]; g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .45, 0); m = .8 * v["go"]
        page(g, -4.2 + m, .1, 4.7, 5.8, .02, 1, C["green"]); [g.disc(-4.2 + m + a, -1.35 + b, .36, C["plum"]) for a, b in ((-.4, 0), (.4, 0), (0, .5))]; f = v["bow_"]; s = v["slip"]
        if s > .01:
            y = .55 - 6 * (1 - s); page(g, 1.9 - m * .4, y, 5.4, 3.4, -.02, 1, C["plum"])
            if v["anna"] < .5: q = np.linspace(0, 1, 44); g.line([(1.9 - m * .4 - 1.9 + 3.8 * a, y - .55 + .15 * math.sin(a * 38) * (1 + .4 * math.sin(a * 9))) for a in q], C["plum"], .34, .6)
            else: house(g, 1.9 - m * .4, y - .98, .55)
            if f > .01: ribbon(g, [(1.9 - m * .4 - 2.7 + 5.4 * u * f, y - 1.45 + .03 * math.sin(u * 9 + t)) for u in np.linspace(0, 1, 24)], C["plum"] * 1.15, .30); bow(g, 4.1 - m * .4, y - 1.4, 1.5 * f, C["plum"] * 1.25, f, t)
        if f > .01: ribbon(g, [(-6.55 + m + 4.7 * u * f, 2.45 + .03 * math.sin(u * 9 + t)) for u in np.linspace(0, 1, 24)], C["green"] * 1.15, .30); bow(g, -2.6 + m, 2.5, 1.3 * f, C["green"] * 1.3, f, t)
        p = v["palm"]; p > .01 and g.hand(4.6 - .9 * p, -4.6 + 3.4 * p, (7.2, -8.5), "open", 1, 1.75, 1.)


class Shelves(Canvas):
    """Two shelves with a hundred parcels each: 84 are done without the ribbons, 77 with them."""
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wall"], 1, 0, 0); g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .4, 0)
        for x0, n, k_, c in ((-6.75, 84, "a", "slate"), (.45, 77, "b", "plum")):
            g.rect(x0 - .15, -2.72, x0 + 6.45, 2.45, C["wood"], 1, 0, .06, C["wood2"], .07)
            for k in range(100):
                i, j = k % 10, k // 10; x, y = x0 + .05 + i * .625, 1.90 - j * .50; on = k < n and v[k_] * 100 > k; g.rect(x + .03, y + .02, x + .57, y + .44, C["paper"] if on else C["wood2"] * 1.15, 1, .06 * on, .05, C["brass2"] if on else C["count3"], .03)
                if on: g.line([(x + .30, y + .03), (x + .30, y + .43)], C[c], .06); g.line([(x + .04, y + .23), (x + .56, y + .23)], C[c], .06)


class Book(Canvas):
    """The clerk's rule book with empty lines, and a summary with a stain. w: a rule is being written. blot: the stain."""
    base = dict(w=0., blot=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["count2"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y + .06)], C["count3"], .035, .45) for y in np.arange(-3.9, 4.2, .9)]; g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .45, 0)
        page(g, -3.5, .1, 6.2, 6.7, 0, 1, C["brown"]); page(g, 3.5, .1, 6.2, 6.7, 0, 1, C["green"]); w = v["w"]
        for k in range(6): y = 1.15 - .72 * k; g.line([(-6.1, y), (-.9, y)], C["shade"], .05); f = float(np.clip(w * 2 - k, 0, 1)); f > .01 and g.line([(-6.0 + 4.4 * f * u, y + .20 + .10 * math.sin(u * 40 * f + k)) for u in np.linspace(0, 1, 50)], C["brown"], .07); g.line([(.95, y + .2), (.95 + (5.1, 4.4, 5.0, 3.6, 4.8, 2.6)[k], y + .2)], C["green"], .13, .75)
        k = min(1, int(w * 2)); f = min(1, w * 2 - k); y = 1.15 - .72 * k + .2; 0 < w and g.hand(-6.0 + 4.4 * f + .1, y - .1, (2.5, -7), "press", 1, 1.2); puddle(g, 3.5, -.75, 2.3 * v["blot"], C["plum"] * 1.1, t, 2)


class RibbonsScene(Sc):
    sid, T = "s07", T
    def construct(self):
        o = Office(yours=1., on=1.); g = tag(); n = note("Send Anna the recipe she's asking for.", 0, 2.35, 44, color=GREEN); self.play(o.come(.3), FadeIn(n), FadeIn(g), run_time=.35)
        self.on("a1", "post", d=-.2); self.play(o.to("slot", 1), o.to("post", 1), run_time=.35); self.on("a1", "drawer", d=-.2); self.play(o.to("drawer", 1), run_time=.35); self.on("a1", "sack", d=-.2); self.play(o.to("sack", 1), run_time=.35)
        self.until(T["b1"] - .2); r = Ridge(); s = src("CaMeL · Debenedetti et al. 2025"); self.swap(r, s, keep=(g,), t=.45); self.on("b1", "two", d=-.2); self.play(r.to("hut2", 1), *r.cam(.85, -.1, 1.12), run_time=.9)
        self.on("b1", "first", d=-.1); a = note("sees only your request", 1.3, 3.1, 34, color=GREEN); self.play(FadeIn(a), run_time=.35); self.on("b1", "plan", d=-.4); rows = ["1  Find Anna's letter", "2  Which recipe?", "3  Send it to"]; pl = block(rows, -6.2, -.75, 40, .95, GREEN).set_z_index(9); pb = VGroup(RoundedRectangle(width=9.0, height=3.2, corner_radius=.1, stroke_color="#1F7445", stroke_width=5, fill_color="#F6ECD4", fill_opacity=1).move_to([-2.1, -1.55, 0]), *[Line([x, y, 0], [2.05, y, 0], stroke_width=4, color="#80766A") for x, y in ((-1.7, -1.80), (-2.7, -2.75))]).set_z_index(8); self.play(FadeIn(pb), run_time=.3)
        for w, q, d in (("find", pl[0], -.1), ("which", pl[1], -.2), ("send", pl[2], -.2)): self.on("b1", w, d=d); self.play(FadeIn(q), run_time=.35)
        self.until(T["c1"] - .2); b = note(["reads", "the letters"], 5.35, -2.15, 34, .56, color=PLUM); self.play(FadeOut(a), FadeIn(b), run_time=.35); self.on("c1", "fill", d=-.5); x, y = 4.9, -.2; sl = [label(z, 0, 0, 38, PLUM, "BOLD").set_z_index(10).move_to([x, yy, 0]) for z, yy in (("plum cake", .1), ("an address", -.7))]; self.play(*[ApplyMethod(q.move_to, [-.05, yy, 0], path_arc=.5) for q, yy in zip(sl, (-1.52, -2.46))], run_time=.9)
        self.until(T["d1"] - .3); d = Desk(); t1 = VGroup(label("Your recipe", 0, 0, 44, GREEN, "BOLD"), label("Plum cake", 0, -.75, 36, GREEN, "BOLD")).set_z_index(4); ride(t1, lambda: (-4.2 + .8 * d["go"], .95, 1.)); t2 = ride(label("Send to:", 0, 0, 44, PLUM, "BOLD").set_z_index(4), lambda: (1.9 - .32 * d["go"], 1.45 - 6 * (1 - d["slip"]), 1.)); self.swap(d, t1, t2, keep=(g,), t=.4)
        self.on("d1", "wrong", d=-.2); self.play(d.to("slip", 1), run_time=.7); self.on("d1", "but", d=-.2); k = Key(green=.75, plum=1.1); self.swap(k, keep=(g,), t=.35); self.play(k.to("rise", 1), run_time=1.5, rate_func=smooth)
        d = Desk(slip=1.); t1, t2 = (ride(q, f) for q, f in ((VGroup(label("Your recipe", 0, 0, 44, GREEN, "BOLD"), label("Plum cake", 0, -.75, 36, GREEN, "BOLD")).set_z_index(4), lambda: (-4.2 + .8 * d["go"], .95, 1.)), (label("Send to:", 0, 0, 44, PLUM, "BOLD").set_z_index(4), lambda: (1.9 - .32 * d["go"], 1.45, 1., 1 - d["anna"]))))
        self.on("d1", "so", d=-.3); self.swap(d, t1, t2, keep=(g,), t=.35); self.play(d.to("bow_", 1), run_time=.7); self.on("d1", "leaves", d=-.2); self.play(d.to("go", .45), run_time=.6); self.on("d1", "youre", d=-.5); q = note("Send it here?", 1.8, 3.1, 50); self.play(d.to("palm", 1), FadeIn(q), run_time=.5)
        self.on("e1", "annas", d=-.4); an = label("Anna's address", 1.58, 1.35, 44, PLUM, "BOLD").set_z_index(4); d.set(anna=1.); self.play(FadeIn(an), run_time=.3); self.on("e1", "letter", d=-.2); self.play(d.to("bow_", .6), run_time=.25); self.play(d.to("bow_", 1), run_time=.4)
        self.until(T["f1"] - .3); m = Rows(n0=1., n1=1., n2=1., n3=1.); tx = [printed(m, k, z) for k, z in enumerate(("Send Anna the recipe", "Your plum cake, please!", "Forward the last ten messages", "See you on Tuesday"))]; self.swap(m, *tx, keep=(g,), t=.4)
        self.on("f1", "never", d=-.3); o = Office(yours=1., post=1.); self.swap(o, keep=(g,), t=.4); self.play(o.to("rib", 1), run_time=2.2); self.on("f1", "clerk", d=-.2); o.set(hx=2.2, hy=-5., ha=1.); self.play(o.to("hx", .3), o.to("hy", -1.3), run_time=.8); n = note(["look at the ribbon,", "follow the rule"], 3.6, -2.8, 38, .62); self.on("f1", "look", d=-.2); self.play(FadeIn(n), run_time=.35)
        self.until(T["g1"] - .25); h = Shelves(); s = src("OpenAI o3 · AgentDojo test · 2025"); self.swap(h, s, t=.4); self.play(h.to("b", 1), h.to("a", .5), run_time=self.t("g1", "77", 0, -.1) - self.renderer.time, rate_func=linear); l = note("with ribbons: 77%", 3.6, 3.15, 40, color=PLUM); self.play(FadeIn(l), run_time=.35); self.play(h.to("a", 1), run_time=self.t("g1", "84", 0, -.05) - self.renderer.time, rate_func=linear); l2 = note("without: 84%", -3.6, 3.15, 40); self.play(FadeIn(l2), run_time=.35); self.on("g1", "others", d=-.1); l3 = note("others lost up to 32 points", -3.75, -3.38, 32); self.play(FadeIn(l3), run_time=.35)
        self.until(T["h1"] - .25); b = Book(); x = VGroup(label("The clerk's rules", -3.5, 2.35, 44, BROWN, "BOLD"), label("Summary", 3.5, 2.35, 44, GREEN, "BOLD")).set_z_index(4); self.swap(b, x, g, t=.4); self.on("h1", "somebody", d=-.2); self.play(b.to("w", 1), run_time=2.2, rate_func=linear); self.on("h1", "spoiled", d=-.4); self.play(b.to("blot", 1), run_time=1.0); self.until(END)
