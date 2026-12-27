"""13.2, scene 3: the sentence, repaired in four layers."""
from kit import *

T = dict(a1=0.4, x1=14.2, b1=16.9, x2=19.9, c1=22.9, d1=25.9, x3=29.9, e1=32.6, x4=36.3, f1=39.3, g1=51.2)
END = 71.1
MUSIC = [(0, .4), (12.2, .2), (13.0, 0), (39.0, 0), (41.0, .35), (51, .45), (70, .55)]
from scipy.signal import stft
import kit
_f, _s, _q = stft(kit._z[4], SR, nperseg=1024, noverlap=960); _q = abs(_q[4:250:2]); STRONG = np.clip((20 * np.log10(_q + 1e-5) + 78) / 52, 0, 1)
_at = int(.655 * _q.shape[1] / LONG * .0 + np.argmax(_q.sum(0))); BAR = np.array([_q[int(3 * 1.21 ** i):int(3 * 1.21 ** (i + 1)) + 1, _at].max() for i in range(18)]) ** .45; BAR = BAR / BAR.max()


class Layers(S):
    T, sid = T, "s03_layers"
    def construct(self):
        # ---- how strong every pitch is, from moment to moment
        def paint_pitch(m):
            u = STRONG[::-1, :, None]; a, b, d, e = [np.array(rgb(k)) for k in ("#3A1E36", "#9A4A4E", "#EBA15A", "#FFF3D2")]; im = np.where(u < .4, a + (b - a) * u / .4, np.where(u < .75, b + (d - b) * (u - .4) / .35, d + (e - d) * (u - .75) / .25)); n, w = im.shape[:2]; buf = np.zeros((n, w, 4), np.uint8); buf[..., :3] = np.clip(im[..., ::-1] * 255, 0, 255); buf[..., 3] = 255
            return cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, w, n, w * 4), buf
        IM = paint_pitch(None); HI, LO, EV = Word("high", 46, CREAM), Word("low", 46, CREAM), Word("how strong every pitch is", 54, CREAM)
        def pitches(m, c, v):
            board(m, c, 0, 2, tail=1); s = IM[0]; w, h = s.get_width(), s.get_height(); W, H, x0, y0 = 11.6, 4.9, -5.3, -2.75; g = v["g"]; box(c, x0 + W / 2, y0 + H / 2, W + .3, H + .3, .12, "#E3B45E"); rect(c, x0 + W / 2, y0 + H / 2, W, H, "#3A1E36")
            c.save(); c.rectangle(x0, y0, W * g, H); c.clip(); c.translate(x0, y0 + H); c.scale(W / w, -H / h); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
            X = x0 + W * g; line(c, [(X, y0), (X, y0 + H)], .07, "#FFFFFF"); glow(c, X, y0 + H / 2, 1.8, "#FFF3D8", .35); HI.draw(c, -6.15, y0 + H - .4, .9); LO.draw(c, -6.15, y0 + .4, .9); sign(c, EV, 0, 3.05, v["w"])
        def whole(m, c, v): pane(m, c, .3, 1.03); voice(c, 4, None, 200 * m.time, .75, 1.9, red=0, true=0); band(c, 4)
        W0 = Painted(whole); self.add(W0); P = Painted(pitches, g=0., w=1.); self.on("a1", "how", d=-.35); self.swap([W0], [P]); self.play(P.to("g", 1, rate_func=linear), run_time=self.left("a1", "and", d=.1))
        # ---- one moment: round every strength, then what is left over
        S1, S2 = Word("rounded to the first list", 48, "#E3A27E"), Word("leftovers, rounded to the second", 48, "#A9CFA0"); r1 = np.round(BAR * 2) / 2; lo = BAR - r1; r2 = np.clip(np.round(lo / .1), -2, 2) * .1
        def strengths(m, c, v):
            board(m, c, 0, 2, tail=1); x = lambda i: -4.95 + .66 * i; y0, h = -.35, 3.0; f, d, e = v["f"], v["d"], v["e"]; box(c, .55, 1.12, 12.5, 3.75, .15, NIGHT, .78)
            for q in (0, .5, 1): line(c, [(-5.4, y0 + h * q), (6.6, y0 + h * q)], .035, "#E3B45E", .75); hole(c, -5.45, y0 + h * q, .13, 1 if f > .5 else 0)
            for i, b in enumerate(BAR):
                now = lerp(b * v["g"], r1[i], ease(0, 1, clip(f * 1.7 - .04 * i))); rect(c, x(i), y0 + h * now / 2, .46, h * now, mix(CORDS[3], CORDS[0], f)); f > .3 and line(c, [(x(i) - .27, y0 + h * b), (x(i) + .27, y0 + h * b)], .07, "#FFFFFF", f)
                f > .6 and abs(lo[i]) > .01 and line(c, [(x(i), y0 + h * r1[i]), (x(i), y0 + h * b)], .13, WRONG, clip(f * 2 - 1) * (1 - .6 * d))
            if d > .01:
                Y = lerp(y0 + h * .6, -2.05, d); box(c, .55, Y, 12.5, 2.0, .15, NIGHT, .78 * d); line(c, [(-5.4, Y), (6.6, Y)], .035, "#E3B45E", d)
                for i, q in enumerate(lo): z = lerp(q, r2[i], e) * 3.3; abs(z) > .01 and rect(c, x(i), Y + z / 2, .46, abs(z), mix(WRONG, CORDS[1], e), d)
            sign(c, S1, .5, 3.42, f * (1 - d), .82); sign(c, S2, .5, 3.42, d if d > .5 else 0, .82)
        B = Painted(strengths, g=0., f=0., d=0., e=0.); self.on("a1", "rounds", d=.1); self.swap([P], [B]); self.play(B.to("g", 1), run_time=.6); self.on("a1", "nearest", d=-.7); self.play(B.to("f", 1), run_time=1.0); self.on("a1", "leftovers", d=-.35); self.play(B.to("d", 1), run_time=.6); self.play(B.to("e", 1), run_time=.4)
        # ---- the sentence itself, from one list to four
        LB = [Word(s, 56, CREAM) for s in ("one list", "two lists", "three lists", "four lists")]; AS, SS = Word("asleep", 64, CREAM), Word("asleep", 64, GOLD); SS.parts = SS.parts[1:2]; tg = tag("illustration: our own rounding, not a real codec")
        def heard(m, c, v):
            n = v["n"]; pane(m, c, .12 + .16 * (n - 1), 1.03 + .01 * n); voice(c, n, play(v), 140 * m.time, .55, 1.8 * v["h"], red=1, true=1); band(c, n, play(v)); k = int(round(n)) - 1; sign(c, LB[k], -4.75 if v["s"] > .01 else 0, 3.25, clip(1 - 4 * abs(n - round(n))))
            s = v["s"]
            if s > .01:
                sign(c, AS, 4.4, 3.25, s); SS.draw(c, 4.4, 3.25, a=s)
                x0, x1 = [-4.8 + 9.6 * q / LONG for q in (.57, .76)]; box(c, (x0 + x1) / 2, -2.62, x1 - x0, 1.08, .1, None, s, GOLD, .07); glow(c, (x0 + x1) / 2, -2.62, 1.3, GOLD, .35 * s)
        H = Painted(heard, n=1., h=1., p=-1., s=0.); self.on("a1", "heres", d=-.1); self.swap([B], [H, tg]); reel(self, H, "x1"); self.on("b1", "leftovers", d=0); self.play(H.to("n", 2), run_time=.9); reel(self, H, "x2")
        # ---- so that's what it was
        SEN = [Word(w, 48, CREAM) for w in ("There's", "a", "cat", "asleep", "on", "the", "switchboard.")]; tot = sum(w.w for w in SEN) + .26 * 6
        def reveal(m, c, v):
            z = v["z"]; room(m, c, .72 + .28 * v["l"], 1, 0, 1, 1.06 + .05 * z, .15 * z, .3); glow(c, -.6, -1.4, 4.6, "#FFC98A", .42 * v["l"]); box(c, 0, -3.30, tot + .8, .92, .25, NIGHT, .92); x = -tot / 2
            for i, w in enumerate(SEN): w.draw(c, x + w.w / 2, -3.30, a=clip(v["w"] - i), color=GOLD if i == 2 else CREAM); x += w.w + .26
        R = Painted(reveal, w=0., l=0., z=0.); self.until(self.T["c1"] - .38); self.swap([H, tg], [R], t=.35); self.play(R.to("w", 7, rate_func=linear), R.to("l", 1, rate_func=rush_from), R.to("z", .5), run_time=1.7); self.play(R.to("z", 1, rate_func=linear), run_time=self.left("d1", d=-.15))
        tg = tag("illustration: our own rounding, not a real codec"); self.swap([R], [H, tg]); self.play(H.to("n", 3), run_time=.9); self.on("d1", "s", d=-.2); self.play(H.to("s", 1), run_time=.4); reel(self, H, "x3"); self.on("e1", "fourth", d=-.1); self.play(H.to("n", 4), H.to("s", 0), run_time=1.1); reel(self, H, "x4")
        # ---- the narrator
        NM = Word("Voxtral, by Mistral", 62, CREAM)
        def narrator(m, c, v):
            t = m.time; board(m, c, 0, 0, puss=-1); g = v["g"]; xs = np.linspace(-7.6, -2.3, 130); rope(c, xs, .55 + .95 * person_wave(5, xs - 1.6 * t) * np.clip((-1.6 - xs) / 1.6, .25, 1), .20, CORDS[3]); s = (t * 1.3) % .5; o = int(t * 1.3 / .5)
            if g > .01: c.save(); c.rectangle(3.2, -3, 6, 6); c.clip(); codes(c, 3.2 - s + 5 * (1 - g), .55, 11, .5, 6, o); c.restore()
            box(c, 1.6, -2.0, .5, 2.4, .1, "#7A4A34"); box(c, 1.6, -3.0, 2.6, .35, .1, "#5E3426"); horn(c, -.3, .55, 1.25, t); sign(c, NM, 0, 3.25, v["n"], .92, pad=.8)
        N = Painted(narrator, n=0., g=0.); self.until(self.T["f1"] + .1); self.swap([H, tg], [N]); self.on("f1", "voxdrol", d=-.3); self.play(N.to("n", 1), run_time=.4); s1 = src("Voxtral TTS report, Mistral AI, 2026"); self.on("f1", "report", d=-.2); self.play(FadeIn(s1), N.to("g", 1), run_time=1.0)
        # ---- SoundStream
        TT = Word("SoundStream, 2021", 58, CREAM); NUMS = [Word(q, 44, PENCIL) for q in ("0.4", mins(-1) + ".1", "0.7", "0.2", mins(-0).replace("0", "\u2212") + "0.6")]; L_ = [Word(q, 46, CREAM) for q in ("network", "a row of numbers", "lists of whole rows", "network")]; DD = Word("\u2026", 70, CREAM); rr = np.random.default_rng(8); MINI = rr.uniform(-.4, .5, (3, 4, 5)); LIT = (2, 0, 3)
        def stream(m, c, v):
            t = m.time; board(m, c, 0, 1); sign(c, TT, 0, 3.33, 1, pad=.75); y = .45; A = v["n"]; box(c, 0, -.02, 13.3, 5.7, .3, NIGHT, .70 * A); A, B_, C_, D_, E_ = [v[k] for k in "nrldw"]
            A < .99 and rope(c, XS, y + 1.5 * kit.look(None, 200 * t)[4], .21, CORDS[3], 1 - A); q = (t * .6) % 1; j = int(t * .6); fly = ease(0, 1, clip(q * 2)); card(c, j, -5.98, y, 1.2, 2.3, A * fly)
            net(c, -4.45, y, 1.4, 3.9, 2.5, t, A); L_[0].draw(c, -5.1, -2.35, a=A)
            for i in range(5): B_ > .01 and (box(c, -3.0, y + 1.76 - .88 * i, 1.02, .78, .08, CREAM, B_, "#E3B45E", .05), NUMS[i].draw(c, -3.0, y + 1.76 - .88 * i, a=B_, room=.88))
            L_[1].draw(c, -.3, -2.35, a=B_ * clip(1 - 3 * C_)); L_[2].draw(c, 0, -2.35, a=clip(2 * C_ - 1))
            for k in range(3):
                a = clip(C_ * 1.6 - .3 * k); X = -1.45 + 1.6 * k
                if a > .01:
                    box(c, X, y, 1.45, 4.5, .12, "#C8923E", a); box(c, X, y, 1.33, 4.38, .1, "#5A2E40", a)
                    for e in range(4):
                        on = e == LIT[(k + int(t * .8)) % 3]; on and box(c, X - .48 + .32 * e, y, .32, 4.2, .05, GOLD, a)
                        for i in range(5): s = MINI[k, e, i]; box(c, X - .48 + .32 * e, y + 1.64 - .82 * i, .25, .73, .04, mix(CORDS[k], "#FFFFFF" if s > 0 else "#1E1018", abs(s)), a)
            DD.draw(c, 3.05, y, a=clip(C_ * 2 - 1)); net(c, 4.4, y, 1.5, 2.5, 3.9, t, D_); L_[3].draw(c, 5.1, -2.35, a=D_); D_ > .01 and card(c, j, 5.95, y, 1.2, 2.3, D_ * E_)
        G = Painted(stream, n=0., r=0., l=0., d=0., w=0.); s2 = src("Zeghidour et al. 2021, SoundStream"); self.on("g1", "a", d=-.15); self.swap([N, s1], [G, s2]); self.on("g1", "network"); self.play(G.to("n", 1), run_time=.5); self.on("g1", "row", d=-.3); self.play(G.to("r", 1), run_time=.5); self.on("g1", "entries", d=0); self.play(G.to("l", 1), run_time=.9); self.on("g1", "second", d=-.2); self.play(G.to("d", 1), run_time=.5); self.on("g1", "sound", 2, d=-.2); self.play(G.to("w", 1), run_time=.4)
        # ---- 24,000 heights, 600 codes
        BG_, SM, EI = Word("24,000 heights", 74, CREAM), Word("600 codes", 84, GOLD), Word("eight lists", 48, CREAM)
        def count(m, c, v):
            t = m.time; board(m, c, 0, 2); box(c, 0, .1, 13.4, 6.6, .3, NIGHT, .70); xs = np.linspace(-6.5, 6.5, 420); w = kit._pad[4, WIN + 27600:WIN + 27600 + 6720:16]; line(c, list(zip(xs, 2.35 + .95 * w / abs(w).max())), .06, CORDS[3], v["h"]); sign(c, BG_, 0, .82, v["h"], .9)
            g = v["g"]; g > .01 and codes(c, -6.41, -1.05, 75 * g, .171, 8, gap=.025); sign(c, SM, 0, -2.72, v["n"], .86); u = (t * .35) % 1; g > .99 and rect(c, -6.41 + 12.82 * u, -1.05, .171, 1.40, "#FFFFFF", .45)
        K = Painted(count, h=0., g=0., n=0.); self.on("g1", "with", d=-.25); K.set(g=.02); self.swap([G], [K]); self.play(K.to("h", 1), run_time=.4); self.on("g1", "sound", 3, d=0); self.play(K.to("g", 1, rate_func=linear), run_time=self.left("g1", "600", d=-.1)); self.play(K.to("n", 1), run_time=.4); self.close(END)
