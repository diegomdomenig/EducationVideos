"""12.1, scene 8: what to tell her, and a page that you never wrote."""
from kit import *
from s01_dog import *
from s03_country import Foyer, card

T = dict(a1=0.6, b1=8.6, c1=24.5)
END = 35.7
MUSIC = [(0, .35), (4, .5), (13, .4), (20, .6), (24.3, .35), (31.5, .5), (35, .6)]


class Page(Inside):
    """A web page comes in beside the assistant. page: it is there. glow: one line of small print is lit. thread: it reaches the assistant."""
    base = Inside.base | dict(page=0., glow=0., thread=0.)
    def over(self, e, v, t):
        if v["page"] <= .01: return
        x0 = 1.75 + 6 * (1 - v["page"]) ** 2; x1, y0, y1 = x0 + 5.1, -3.3, 3.55; e.rect(x0, y0, x1, y1, C["ink"] * .97, 1, .12, .10); e.rect(x0, y1 - .5, x1, y1, C["pale"] * .8, 1, 0, .10); [e.disc(x0 + .3 + .28 * k, y1 - .25, .08, C["slate"]) for k in range(3)]; e.rect(x0 + .3, y1 - 2.2, x1 - .3, y1 - .75, C["teal"], 1, 0, .05); dog(e, x0 + 2.4, y1 - 2.15, .62, t, wag=.6)
        r = np.random.default_rng(7)
        for k in range(17):
            y = y1 - 2.55 - .245 * k; hot = k == 11; x = x0 + .3
            if hot and v["glow"] > .01: e.rect(x0 + .16, y - .12, x1 - .16, y + .12, C["red"], .30 * v["glow"], .9 * v["glow"], .04)
            while x < x1 - .5: w = min(r.uniform(.12, .5), x1 - .3 - x); e.line([(x, y), (x + w, y)], mixc(C["slate"], C["red"], v["glow"] if hot else 0), .05 + .03 * v["glow"] * hot, .75); x += w + .12
        if v["thread"] > .01: y = y1 - 2.55 - .245 * 11; q = np.linspace(0, v["thread"], 30); X, Y = v["bx"] + .8, .35; e.line([(x0 + (X - x0) * f, y + (Y - y) * f + .5 * math.sin(math.pi * f) + .04 * math.sin(f * 14 - t * 6)) for f in q], C["red"], .07, 1, .9)


class AnswerScene(Sc):
    sid, T = "s08", T
    def construct(self):
        s = self; m = Front(mum=1., sad=1., cx=3.6, cy=-1.6, z=1.22); sign = name(m); ill = tag(); s.open(m, sign, ill); w = asking(m); s.cam(m, *ASKING, m.to("mq", 1), FadeIn(w), t=.7); s.on("a1", "what", d=-.2); s.cam(m, *WINDOW, t=.9); s.on("a1", "websites", d=-.6); r = in_bubble(m, ("Some websites", "list the sad", "scenes."), 5.43, (1.20, .70, .20), 33); s.play(m.to("ans", 1), m.to("talk", 1), FadeIn(r), run_time=.35)
        s.on("a1", "look", d=-.1); s.drop(r, w, t=.15); m.set(ans=0., mq=0.); s.cam(m, *FAMILY, m.to("talk", 0), t=.8); s.play(m.to("sad", -.6), run_time=.6); s.on("b1", "helps", d=.1); s.cam(m, *POSTER, m.to("joy", 1), t=.8)
        s.on("b1", "so", d=-.1); R = Roof(d1=-1., ang=1.6, shake=.8, z=1.6, cy=1.0, cx=.4); ill = tag(); s.show(R, ill, t=.25); s.play(R.to("d1", 1), R.to("ang", 0), R.to("shake", 0), R.to("z", 1.25), R.to("cy", .5), R.to("cx", 0), run_time=s.left("b1", "apart", d=.3))
        s.on("b1", "but", d=-.2); f = Foyer(card=1., roll=.12, look=-1., cx=-3.3, cy=.8, z=1.55); ill = tag(); K = card(f); s.show(f, ill, *K, t=.25); s.on("b1", "either", d=-.25); s.play(*[FadeOut(k) for k in K], f.to("card", 0), run_time=.3); s.cam(f, 1.2, .5, 1.6, f.to("look", 0), t=.55)
        s.on("b1", "understanding", d=-.3); L = Land(z=.95, cy=.2, cx=-1.2, tilt=1.0, grow=.05, amb=.82); ill = tag(); c = src("Wei et al. 2023"); s.show(L, ill, c, t=.25); s.play(L.to("grow", 1), L.to("cx", 1.0), L.to("cy", .9), L.to("z", 1.0), run_time=s.left("b1", "capable", d=-.4)); p = plate("safety that’s as capable as the model", 0, -2.7, 52, GOLD); s.play(FadeIn(p), run_time=.4); s.play(L.to("cx", 1.8), L.to("z", 1.06), run_time=s.left("c1", d=-.5))
        # the page
        s.until(T["c1"] - .3); n = Page(sad=-.2, bx=-.9, cx=-3.6, cy=.4, z=1.65); ill = tag(); s.show(n, ill, t=.25); s.on("c1", "but", d=-.2); s.cam(n, 1.55, .1, 1.05, n.to("page", 1), n.to("look", 1), t=1.1); s.on("c1", "pages", d=-.2); s.cam(n, 4.0, .55, 1.45, t=.9); s.on("c1", "one", d=-.3); s.cam(n, 3.1, -1.05, 1.75, n.to("glow", 1), t=.7); s.on("c1", "orders", d=-.7); s.play(n.to("thread", 1), run_time=.6)
        s.until(s.t("c1", "orders", d=.7)); L = Land(z=.62, cy=1.4, grow=1.); s.show(L, t=.25); e = VGroup(label("Next", 0, 1.35, 46, INK), label("Prompt Injection", 0, .05, 88, INK)).set_z_index(9); back = Rectangle(width=15, height=9, stroke_width=0, fill_color=BG, fill_opacity=.55).set_z_index(5); s.play(FadeIn(back), FadeIn(e), run_time=.4); s.play(L.to("z", .56), run_time=max(.5, END - .02 - s.renderer.time), rate_func=linear); s.until(END)
