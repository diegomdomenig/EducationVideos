"""13.2, scene 6: the same bad line again."""
from kit import *

T = dict(a1=0.4, x1=6.5, b1=9.4, c1=11.8, d1=25.4)
END = 39.9
MUSIC = [(0, .2), (4.8, .15), (5.4, 0), (9.2, 0), (12, .3), (25, .5), (36.5, .8)]
import kit


class Again(S):
    T, sid = T, "s06_again"
    def construct(self):
        # ---- exactly the first shot of the film
        tg = tag("illustration: our own rounding, not a real codec")
        def line_(m, c, v): t = m.time; pane(m, c, .12, 1.02); voice(c, 1, play(v), 140 * t, .75, 1.9 * v["h"], red=0, true=0); band(c, 1, play(v), -1.0, w=8.6); phone(c, 5.55, -3.55, .95, t, 1. if v["p"] >= 0 else 0.)
        P = Painted(line_, h=1., p=-1.); self.add(P, tg); reel(self, P, "x1")
        # ---- the cat
        def dark(m, c, v): z = v["z"]; room(m, c, v["l"], 1, v["e"], .6, 1.10 + .10 * z, .3 * z, .35)
        D = Painted(dark, l=0., e=0., z=0.); self.until(self.T["b1"] - .15); self.swap([P, tg], [D], t=.35); self.on("b1", "cat", d=-.15); self.play(D.to("e", 1), run_time=.3); self.play(D.to("z", 1), D.to("l", .55), run_time=self.left("c1", "if", d=-.15))
        # ---- the sound is the same; what you expect is not
        SEN = [Word(w, 60, "#F5F5F5") for w in ("There's", "a", "cat", "asleep", "on", "the", "switchboard")]; wd = [w.w + .6 for w in SEN]; ROW = [(0, 4), (4, 7)]; PX = []
        for a_, b_ in ROW:
            q = -(sum(wd[a_:b_]) + .16 * (b_ - a_ - 1)) / 2
            for i in range(a_, b_): PX.append(q + wd[i] / 2); q += wd[i] + .16
        TH, NO = Word("the same sound", 54, CREAM), Word("what you expected", 54, GOLD)
        def expect(m, c, v):
            t = m.time; pane(m, c, .2, 1.04); voice(c, 1, None, 140 * t, -.72, .85, red=0, true=0); s = v["s"]
            for i, w in enumerate(SEN): u = clip(v["w"] - .6 * i); u > .01 and tile(c, w, PX[i], (2.12 if i < 4 else .88) + .04 * np.sin(1.7 * t + i), 1, u, clip(v["g"]), wd[i], 1.08)
            sign(c, TH, 0, -2.45, s, .92); sign(c, NO, 0, 3.32, v["g"], .86, pad=.62)
        QM = Word("?", 100, "#9A6A50")
        def ears(m, c, v):
            t = m.time; pane(m, c, .3, 1.04, dim=.10)
            for x, who, k in ((-3.6, THINKER, "y"), (3.0, READER, "q")):
                person(c, x, -1.0, 1.35, who, t, hands=((-.7, -1.5), (.50, .52)), smile=1 if k == "y" else .4, look=1 if k == "y" else -1, nod=.6 * v[k]); box(c, x + .76, -.03, .24, 1.0, .1, "#2C2026"); u = ease(0, 1, v[k])
                if u > .01:
                    with at(c, x + 1.9, 2.35 + .06 * np.sin(1.5 * t + x), u): [disc(c, -1.0 - .32 * j, -1.05 - .28 * j, .17 - .05 * j, CREAM) for j in range(2)]; box(c, 0, 0, 3.0, 1.9, .7, CREAM); cat(c, 0, -.42, .54, t, 0, .6) if k == "y" else QM.draw(c, 0, 0)
            rect(c, 0, -3.55, 17, 1.4, "#7C4C38"); rect(c, 0, -2.85, 17, .1, "#D9A878")
        A_ = Painted(ears, y=0., q=0.); self.on("c1", "if", d=-.1); self.swap([D], [A_]); self.play(A_.to("y", 1), run_time=.5); self.on("c1", "still", d=-.2); self.play(A_.to("q", 1), run_time=.5)
        E_ = Painted(expect, w=0., s=0., g=0.); self.on("c1", "but", d=-.45); self.swap([A_], [E_]); self.on("c1", "but", d=-.1); self.play(E_.to("s", 1), run_time=.4); self.on("c1", "whats", d=-.1); self.play(E_.to("w", 4.8), run_time=1.1); self.on("c1", "coming", d=-.2); self.play(E_.to("g", 1), run_time=.5)
        # ---- pictures as tiles, a voice as codes
        def tiles(m, c, v):
            t = m.time; board(m, c, 0, 0, puss=1); a = v["b"]
            for i in range(4):
                for j in range(3): k = i + 4 * j; u = ease(0, 1, clip(v["a"] * 2 - .08 * k)); c.save(); x, y = -5.6 + 3.62 * (1 - ease(0, 1, a)) + 1.32 * i, 1.75 - 1.32 * j + .05 * np.sin(1.6 * t + k); u > .01 and (c.translate(x, y), c.scale(u, u), c.rectangle(-.61, -.61, 1.22, 1.22), c.clip(), c.translate(-(i - 1.5) * 1.32, (j - 1) * 1.32), c.scale(.62, .62), c.translate(.2, .6), kit._outside(c)); c.restore(); u > .9 and box(c, x, y, 1.24, 1.24, .05, None, 1, "#E9C99A", .06)
            s = 1.2 * t; o = int(s / .66); z = s - o * .66; a > .01 and box(c, 3.65, .42, 6.4, 4.2, .12, NIGHT, .82 * a); c.save(); c.rectangle(.55, -3, 6.2, 7); c.clip(); a > .01 and (codes(c, .75 - z, .42, 11, .66, 6, o, a, gap=.07)); c.restore()
        G = Painted(tiles, a=0., b=0.); self.until(self.T["d1"] - .1); self.swap([E_], [G]); self.play(G.to("a", 1), run_time=1.0); self.on("d1", "voice", d=-.2); self.play(G.to("b", 1), run_time=.6)
        # ---- nothing but noise
        rg = np.random.default_rng(3); COARSE = [gaussian_filter(rg.normal(size=(180, 320)), 1.4) for _ in range(5)]; COARSE = [q / q.std() for q in COARSE]; yy, xx = np.mgrid[0:180, 0:320]; SHAPE = np.zeros((180, 320)); tmp = cairo.ImageSurface(cairo.FORMAT_A8, 320, 180); cc = cairo.Context(tmp); cc.translate(170, 128); cc.scale(27, -27); cat(cc, 0, 0, 1.25, 0.); tmp.flush(); SHAPE = np.ndarray((180, 320), np.uint8, tmp.get_data(), strides=(180, 1) and (tmp.get_stride(), 1)).astype(float).copy() / 255; SHAPE = gaussian_filter(SHAPE, 5); a_, b_, d_ = [rgb(k) * 255 for k in ("#8D7BAA", "#E3C3CF", "#E9A56A")]
        def noise(m, c, v):
            t = m.time; pane(m, c, .1, 1.04); u = v["n"]; c.save(); c.rectangle(-8, -4.5, 16, 9); c.clip(); flakes(c, t, int(60 + 340 * u), .9, -4.4); c.restore()
            if u > .3:
                k = t * .8; i = int(k); f = k - i; q = COARSE[i % 5] * np.cos(f * PI / 2) + COARSE[(i + 1) % 5] * np.sin(f * PI / 2); h = .5 + .20 * q; im = a_ + (b_ - a_) * np.clip(h, 0, 1)[..., None]; s = (SHAPE * v["k"] * .42)[..., None]; im = im * (1 - s) + d_ * s; buf = np.zeros((180, 320, 4), np.uint8); buf[..., :3] = np.clip(im[..., ::-1], 0, 255); buf[..., 3] = 255; sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, 320, 180, 1280)
                c.save(); c.translate(-7.2, 4.05); c.scale(14.4 / 320, -8.1 / 180); c.set_source_surface(sf, 0, 0); c.paint_with_alpha(clip((u - .3) * 1.5)); c.restore()
        N = Painted(noise, n=0., k=0.); self.on("d1", "paint", d=-.2); self.swap([G], [N]); self.play(N.to("n", 1, rate_func=linear), run_time=self.left("d1", "noise", d=0)); nx = VGroup(Rectangle(width=15, height=5.3, stroke_width=0, fill_color=NIGHT, fill_opacity=.72).move_to([0, .6, 0]).set_z_index(20), next_card("From Noise", "to Pictures")); self.play(N.to("k", 1), run_time=.7); self.play(FadeIn(nx), run_time=.4); self.close(END)
