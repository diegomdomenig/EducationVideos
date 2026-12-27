"""13.2, scene 4: guess the next code."""
from kit import *

T = dict(a1=0.4, b1=17.9, c1=31.0, d1=44.1, e1=61.5)
END = 67.8
MUSIC = [(0, .5), (12.6, .45), (13.6, .05), (17.4, .05), (19, .45), (43, .5), (60, .4), (61.5, .2), (67, .4)]
import kit


class Guess(S):
    T, sid = T, "s04_guess"
    def construct(self):
        # ---- a row of codes, and the machine that guesses the next
        r_ = np.random.default_rng(12); QS = [np.sort(r_.dirichlet([.5] * 9))[r_.permutation(9)] for _ in range(60)]; QS = [q / q.max() for q in QS]; HR = Word("thousands of hours", 60, CREAM); NW = Word("no written words", 60, CREAM); ABC = [Word(s, 54, PENCIL) for s in ("the", "cat", "is", "snow")]; EX = Word("?", 190, CREAM)
        def row(m, c, v):
            t = m.time; board(m, c, 0, 0); s = t * v["sp"]; o = int(s); f = s - o; g = v["g"]; y = -.85; cell = .74; X = 3.2; x0 = X - 13 * cell
            box(c, -1.8, y, 17 if g > .99 else 17, 4 * cell + .3, .1, NIGHT, .7); c.save(); c.translate(-f * cell, 0); codes(c, x0, y, 14, cell, 4, o, 1, gap=.08); c.restore()
            k = ease(0, 1, clip(f * 2)) if g > .5 else 0; q = QS[o % 60]; j = int(q.argmax())
            if g > .01:
                box(c, 5.35, y, 3.0, 4 * cell + .3, .1, "#4B2438", g, "#E3B45E", .06)
                for i, p in enumerate(q): h = 2.5 * p * k; rect(c, 4.15 + .30 * i, y - 1.3 + h / 2, .22, h, mix("#F5F5F5", GOLD, 1 if i == j and f > .6 else 0), g)
                f > .6 and glow(c, 4.15 + .30 * j, y + 1.2, .8, GOLD, .8 * g)
            z = v["vo"]; z > .01 and rope(c, XS, 2.45 + 1.05 * kit.look(None, 200 * t)[4] * z, .19, CORDS[3], z); sign(c, HR, 0, 2.5, v["h"]); w = v["w"]
            if w > .01:
                sign(c, NW, 0, 2.5, w)
                for i, a in enumerate(ABC): z = ease(0, 1, clip(v["x"] * 1.6 - .2 * i)); card_x = -4.8 + 3.2 * i; z < 1 and (paper(c, card_x, 1.15 + 4.5 * z + .0, 2.1, 1.0, w * (1 - z), .06 * (-1) ** i + z), a.draw(c, card_x, 1.15 + 4.5 * z, a=w * (1 - z)))
            e = v["e"]; e > .01 and EX.draw(c, 0, 2.35, 1 + .05 * np.sin(3 * t), e)
        P = Painted(row, sp=1.1, g=0., h=0., w=0., x=0., e=0., vo=1.); self.add(P); self.on("a1", "machine", d=-.2); self.play(P.to("g", 1), run_time=.5); self.on("a1", "thousands", d=-.5); self.play(P.to("vo", 0), run_time=.3); self.play(P.to("h", 1), run_time=.3); self.on("a1", "never", d=-.2); self.play(P.to("h", 0), run_time=.2); self.play(P.to("w", 1), run_time=.3); self.on("a1", "written", d=-.1); self.play(P.to("x", 1), run_time=1.0); self.on("a1", "expect", d=-.3); self.play(P.to("w", 0), run_time=.2); self.play(P.to("e", 1), run_time=.4)
        # ---- the voice is right, the words are not
        VR, EC = Word("the right voice", 54, CREAM), Word("even the echo of the room", 54, CREAM); BB = [Word(s, 56, "#F5F5F5") for s in ("the", "mor", "ow", "wen", "tha", "sil", "ber", "un", "ked", "ly")]
        def babble(m, c, v):
            t = m.time; pane(m, c, .3, 1.04); e = v["e"]
            if e > .01:
                for i in range(4): u = ((t * .35 + i / 4) % 1); c.new_path(); ink(c, "#FFE9C0", .8 * e * (1 - u)); c.set_line_width(.09); c.save(); c.translate(0, .9); c.scale(1.0 + 7.5 * u, .4 + 3.2 * u); c.arc(0, 0, 1, 0, 7); c.restore(); c.stroke()
            xs = np.linspace(-7.6, 7.6, 260); w = person_wave(9, xs + 2.4 * t); [rope(c, xs, .9 - .16 * j + 1.25 * np.roll(w, 14 * j) * .75 ** j, .14, CORDS[2], .28 * e / j) for j in (2, 1)]; rope(c, xs, .9 + 1.25 * w, .21, CORDS[2]); sign(c, VR, 0, 3.2, v["r"] * (1 - e), .92); e > .5 and sign(c, EC, 0, 3.2, 2 * e - 1, .92)
            b = v["b"]
            if b > .01:
                for i, q in enumerate(BB): x = -6.2 + 1.38 * i; u = clip(b * 1.7 - .07 * i); wob = v["q"]; u > .01 and tile(c, q, x, -2.35 - 3 * (1 - ease(0, 1, u)) + .16 * wob * np.sin(2.3 * t + 1.9 * i), .92, u, 0, 1.3, 1.1, .20 * wob * np.sin(1.7 * t + 2.3 * i))
        B = Painted(babble, r=0., e=0., b=0., q=.3); self.until(self.T["b1"] - .1); self.swap([P], [B]); self.on("b1", "voice", d=-.2); self.play(B.to("r", 1), run_time=.4); self.on("b1", "even", d=-.1); self.play(B.to("e", 1), run_time=.6); self.on("b1", "what", d=-.2); self.play(B.to("b", 1), run_time=1.0); self.play(B.to("q", 1), run_time=.6)
        # ---- too many codes say how, few say what
        H1, H2 = Word("how it sounds", 58, CREAM), Word("what's being said", 58, GOLD)
        def crowd(m, c, v):
            t = m.time; board(m, c, 0, 2, puss=1); f = v["f"]; s = 1.0 * t; o = int(s); z = s - o; box(c, 0, .3, 17, 4.55, .05, NIGHT, .82); c.save(); c.translate(-z * .62, 0); codes(c, -8, .3, 27, .62, 7, o, 1, gap=.07)
            for j in range(27):
                for r in range(7):
                    if U[(j + o) * 7 % 400, r % 6] > .93: X, Y = -8 + (j + .5) * .62, .3 + (3 - r) * .62; box(c, X, Y, .55, .55, .09, GOLD, f); glow(c, X, Y, .7, GOLD, .55 * f)
            c.restore(); f < .99 and sign(c, H1, 0, 3.2, clip(1 - 2 * f)); sign(c, H2, 0, 3.2, clip(2 * f - 1))
        C = Painted(crowd, f=0.); self.on("b1", "many", d=-.4); self.swap([B], [C]); self.on("b1", "hard", d=-.1); self.play(C.to("f", 1), run_time=.8)
        # ---- a second row
        GAPS = [Word(s, 52, CREAM) for s in ("what's being said", "how it sounds")]; NT = Word("learned by filling in gaps", 56, CREAM); IV = ["#F6E6C2"] * 4
        def two(m, c, v):
            t = m.time; board(m, c, 0, 1); s = v["st"]; n1, n2 = v["m"], v["n"]; cell = .92; o = 40
            box(c, 0, 0, 13.4, 6.9, .3, NIGHT, .55); box(c, 0, 1.62, 13.2, 1.25, .15, NIGHT, .75); box(c, 0, -1.40, 13.2, 3.0, .15, NIGHT, .75); codes(c, -6.44, 1.62, n1, cell, 1, o, 1, IV, gap=.09); codes(c, -6.44, -1.40, n2, .92, 3, o, 1, gap=.09); GAPS[0].draw(c, -6.3, 2.82, left=True, color=GOLD); GAPS[1].draw(c, -6.3, .54, left=True)
            for n, y, h in ((n1, 1.62, .95), (n2, -1.4, 2.85)): n < 13.99 and n > .05 and box(c, -6.44 + (int(n) + .5) * cell, y, cell, h, .1, None, .9, GOLD, .07)
        D = Painted(two, m=0., n=0., st=0.); self.until(self.T["c1"] - .1); D.set(n=14.); self.swap([C], [D]); self.on("c1", "second", d=-.3); self.play(D.to("m", 14, rate_func=linear), run_time=2.6)
        def gaps(m, c, v):
            t = m.time; pane(m, c, .3, 1.04); xs = np.linspace(-7.6, 7.6, 380); y = .7 + 1.5 * person_wave(17, xs * 1.0 + 1.2 * t); g = v["g"]; rope(c, xs, y, .20, CORDS[3]); f = (t * .42) % 1; j = int(t * .42)
            for i in range(3):
                x = -4.6 + 4.6 * i; a = g * (1 if i != j % 3 else 1 - ease(.35, .75, f)); box(c, x, .7, 1.9, 3.7, .15, "#5A2E40", a, "#E3B45E", .07); a > .01 and QM.draw(c, x, .7, 1, a); i == j % 3 and g > .9 and f > .6 and box(c, x, .7, 1.9, 3.7, .15, None, 1 - f, GOLD, .12)
            sign(c, NT, 0, -2.75, v["w"])
        QM = Word("?", 110, CREAM); E_ = Painted(gaps, g=0., w=0.); self.on("c1", "another", d=-.4); self.swap([D], [E_]); self.play(E_.to("g", 1), run_time=.6); self.on("c1", "filling", d=-.1); self.play(E_.to("w", 1), run_time=.4)
        self.on("c1", "model", d=-.55); self.play(E_.to("w", 0), run_time=.15); D.set(m=0., n=0.); self.swap([E_], [D]); self.on("c1", "that", 2, d=-.2); self.play(D.to("m", 14, rate_func=linear), run_time=1.1); self.play(D.to("n", 14, rate_func=linear), run_time=1.6)
        # ---- three seconds of a stranger
        ST, MO = Word("3 seconds", 52, CREAM), Word("the model", 52, GOLD); AL = Word("AudioLM", 72, CREAM)
        def go_on(m, c, v):
            t = m.time; pane(m, c, .3, 1.04); g = v["g"]; xs = np.linspace(-6.9, 6.9, 420); w = .75 + 1.45 * person_wave(23, xs + .0) * np.clip((6.9 - abs(xs)) / .5, 0, 1); u = v["u"]; cut = -2.6; X = -6.9 + 13.8 * u; A = xs <= min(cut, X); B = (xs >= cut) & (xs <= X)
            line(c, [(-6.9, .75), (6.9, .75)], .07, CREAM, .55); rect(c, -4.75, .75, 4.3, 4.2, "#FFF3D8", .16 * v["s"]); wob = .05 * np.sin(3 * t + 2 * xs); A.sum() > 2 and rope(c, xs[A], (w + wob)[A], .21, CORDS[3]); B.sum() > 2 and rope(c, xs[B], (w + wob)[B], .21, "#EDB765"); u > .02 and disc(c, X, float(np.interp(X, xs, w)), .16, "#FFFFFF")
            line(c, [(cut, -1.25), (cut, 2.9)], .07, CREAM, v["s"]); sign(c, AL, 0, 3.25, v["l"], .85); sign(c, ST, -4.75, -2.1, v["s"], .95); sign(c, MO, 2.3, -2.1, g, .95)
        K = Painted(go_on, u=0., g=0., s=0., l=0.); s1 = src("Borsos et al. 2022, AudioLM"); self.until(self.T["d1"] - .1); self.swap([D], [K, s1]); self.on("d1", "audio", d=-.1); self.play(K.to("l", 1), run_time=.4); self.on("d1", "stranger", d=-.3); self.play(K.to("s", 1), K.to("u", 4.3 / 13.8, rate_func=linear), run_time=1.5); self.on("d1", "goes", d=-.1); self.play(K.to("g", 1), K.to("u", 1, rate_func=linear), run_time=self.left("d1", "people", d=-.3))
        # ---- a coin
        PM = [Word(s, 58, CREAM) for s in ("person", "machine")]; NB = Word("no text anywhere", 58, CREAM)
        def coin(m, c, v):
            t = m.time; board(m, c, 0, 0, puss=-1); h = abs(np.sin(1.6 * t)); y = -2.0 + 3.9 * h; w = abs(np.cos(6.4 * t)); face = int(np.floor((6.4 * t) / PI + .5)) % 2; col = "#E3B45E" if face else "#C8923E"; n = v["n"]; c.save(); c.translate(0, -3.05); c.scale(1.5 - .6 * h, .12); disc(c, 0, 0, 1, "#1A0C14", .45); c.restore(); glow(c, 0, y, 2.6, LAMP, .35)
            for s in (-1, 1): X = 4.4 * s; box(c, X, .2, 4.0, 3.9, .3, "#4B2438", .92, "#E3B45E", .07); xs = np.linspace(X - 1.7, X + 1.7, 120); rope(c, xs, .75 + .75 * person_wave(23, (xs - X) * 1.6 + 1.6 * t + (5 if s > 0 else 0)), .13, CORDS[3] if s < 0 else "#EDB765"); PM[s > 0].draw(c, X, -1.15)
            c.save(); c.translate(0, y); c.scale(max(w, .08), 1); disc(c, .05, -.04, 1.02, "#5E3426"); disc(c, 0, 0, 1.0, col); disc(c, 0, 0, .80, mix(col, "#FFF2C8", .35)); disc(c, 0, 0, .70, col); rope(c, np.linspace(-.5, .5, 30), .3 * np.sin(np.linspace(-9, 9, 30)) * (1 if face else .3), .08, "#8A5A2A"); c.restore(); sign(c, NB, 0, 3.2, n)
        Q = Painted(coin, n=0.); s2 = src("Borsos et al. 2022, AudioLM"); self.on("d1", "people", d=-.15); self.swap([K, s1], [Q, s2]); self.on("d1", "nobody", d=-.1); self.play(Q.to("n", 1), run_time=.4)
        # ---- somebody else
        def mask(m, c, v):
            t = m.time; pane(m, c, .1 + .2 * v["b"], 1.04, dim=.18); x = 3.9; person(c, x, -.6, 1.15, CALLER, t, hands=((-.7, -1.5), (.45, .55)), smile=1 - .95 * v["b"], look=-1); box(c, x + .62, .28, .22, .85, .1, "#2C2026")
            b = v["b"]; person(c, -4.1, -.6, 1.15, dict(shirt="#6A5F90", apron=None, skin="#A9A0C8", hair="#5A5080", style="mop", glasses=False), t, hands=((-.7, -1.5), (.95, .10)), smile=0, look=1); X = np.linspace(-3.4, 3.0, 160); rope(c, X, 1.35 + .95 * person_wave(23, X * 1.4 - 2.4 * t) * np.clip((X + 3.5) / 1.2, .1, 1) * np.clip((3.2 - X) / 1.0, .2, 1), .18, CORDS[1])
            q = -2.75; box(c, q - .1, .45, .14, 1.6, .05, "#E3B45E"); c.save(); c.translate(q, 1.35); c.scale(.62, .78); disc(c, 0, 0, 1.0, "#E3B45E"); disc(c, 0, 0, .90, CORDS[1]); c.restore(); [disc(c, q + .22 * s, 1.5, .09, NAVY) for s in (-1, 1)]; line(c, [(q - .22, 1.02), (q, .92), (q + .22, 1.02)], .06, NAVY); rect(c, 0, -3.5, 17, 1.6, "#7C4C38"); rect(c, 0, -2.68, 17, .1, "#D9A878")
        M_ = Painted(mask, b=0.); t2 = tag(); self.until(self.T["e1"] - .1); self.swap([Q, s2], [M_, t2]); self.on("e1", "pretend", d=0); self.play(M_.to("b", 1), run_time=1.2); self.close(END)
