"""13.2, scene 5: three booths, and what gets lost between them."""
from kit import *

T = dict(a1=0.4, b1=12.5, c1=22.4, d1=36.8, e1=53.9, f1=70.1)
END = 87.1
MUSIC = [(0, .5), (13, .35), (16.5, .05), (19, .05), (22, .35), (36, .4), (39, .6), (54, .45), (69, .4), (86, .5)]
import kit
BX = (-4.4, 0, 4.4); TEAM3 = (SCRIBE, THINKER, READER)


def _booths(c):
    fade(c, 0, 0, 17, 10, [(0, "#5A2E44", 1), (1, "#452338", 1)])
    for x, col in zip(BX, ("#8A5A62", "#9A6A4E", "#7A5A7E")):
        fade(c, x, .7, 4.1, 5.0, [(0, mix(col, "#2A1420", .25), 1), (1, col, 1)]); [rect(c, x - 1.8 + .6 * i, .7, .035, 5.0, mix(col, "#2A1420", .3), .6) for i in range(7)]; line(c, [(x, 3.2), (x, 2.55)], .05, "#2A1420"); poly(c, [(x - .55, 2.2), (x + .55, 2.2), (x + .25, 2.6), (x - .25, 2.6)], "#4F8A62"); glow(c, x, 2.1, 2.6, LAMP, .75)
    rect(c, 0, 3.45, 17, .5, "#7C4C38"); rect(c, 0, 3.18, 17, .08, "#D9A878")
def desk(c):
    fade(c, 0, -3.0, 17, 2.6, [(0, "#B9794E", 1), (.08, "#8A5438", 1), (1, "#4A2824", 1)]); rect(c, 0, -1.72, 17, .10, "#E9B983")
def walls(c, up=0.):
    for x in (-6.75, -2.2, 2.2, 6.75): y = 7.5 * up; rect(c, x, .75 + y, .34, 5.1, "#6B3E2C"); rect(c, x - .11, .75 + y, .05, 5.1, "#B07C58"); box(c, x, -.95 + y, .36, .62, .05, "#1E1018"); box(c, x, -.95 + y, .42, .08, .02, "#E3B45E")


class Booths(S):
    T, sid = T, "s05_booths"
    def construct(self):
        LB = [Word(s, 50, CREAM) for s in ("writes it down", "answers", "reads it out")]; CG = Word("ChatGPT's first voice mode", 54, CREAM); MH = Word("mm-hm", 50, PENCIL); WT = Word("waits", 50, CREAM)
        def booths(m, c, v):
            t = m.time; lay(m, c, still(m, "booths", _booths)); o, w = v["open"], v["wait"]
            for i, (x, who) in enumerate(zip(BX, TEAM3)):
                busy = (1 - w) * clip(1 - abs(v["on"] - i - 1) * .9); hh = .18 * np.sin(9 * t) * busy; person(c, x, -.05, .95, who, t, hands=((-.6, -1.45), (.62 + hh, -1.42 + .06 * np.cos(9 * t) * busy)) if i < 2 else ((-.7, -1.35), (.55, -.95 + .1 * busy)), smile=.6 - .5 * w, look=-1 if w > .5 else 0, a=1 - o); w > .01 and i > 0 and rect(c, x, .7, 4.1, 5.0, "#24142A", .20 * w * (1 - o))
            desk(c); walls(c, o); a = 1 - o
            xs = np.linspace(-7.6, -5.6, 70); q = v["on"]; busy = max(clip(1.6 - abs(q - 1)), w); rope(c, xs, .85 + .62 * person_wave(4, xs + 2.2 * t) * (.15 + .85 * busy), .18, CORDS[3], a); f = clip(q * 1.4 - 3.2 * 1.4 + .8); xs = np.linspace(5.6, 7.6, 70); f > .01 and rope(c, xs, .85 + .62 * person_wave(6, xs - 2.2 * t), .18, "#EDB765", f * (1 - w) * a)
            for i, n0 in enumerate((1.7, 2.7)):
                u = clip((q - n0) / .6); X = lerp(BX[i] + .6, BX[i + 1] - .7, ease(0, 1, u)); Y = -1.35 + .45 * np.sin(PI * u); q > n0 - .5 and w < .5 and (paper(c, X, Y, .95, .70, a, .1 * np.sin(PI * u)), [line(c, [(X - .33, Y + .17 - .16 * j), (X + (.33 if j < 2 else .1), Y + .17 - .16 * j)], .05, PENCIL, a) for j in range(3)])
            for i, x in enumerate(BX): k = clip(q - i) * (1 - w) * a; sign(c, LB[i], x, -2.75, k, .84); i and sign(c, WT, x, -2.75, w * a, .9)
            g = v["cg"]; sign(c, CG, 0, 3.35, g * (1 - w) * a, .9); h = v["mh"]; h > .01 and (bubble(c, 4.4, 2.45, 2.5, 1.05, [MH], h * a), line(c, [(3.3, 1.95), (5.5, 2.95)], .14, WRONG, clip(h * 2 - 1) * a))
        P = Painted(booths, on=0., cg=0., open=0., wait=0., mh=0.); self.add(P)
        for i, w in enumerate(("first", "second", "third")): self.on("a1", w, d=-.3); self.play(P.to("on", 1 + i), run_time=.9)
        self.play(P.to("on", 4), run_time=1.0); s0 = src("OpenAI, 2024"); self.on("a1", "chatgpts", d=-.15); self.play(P.to("cg", 1), FadeIn(s0), run_time=.4)
        # ---- "I'm fine."
        HOW, FINE = Word("How are you?", 56, PENCIL), Word("I'm fine.", 44, "#6B3E63")
        def fine(m, c, v):
            t = m.time; z = v["z"]; pane(m, c, .2, 1.04 + .05 * z, dim=.15); person(c, 2.6, -1.0, 1.55, CALLER, t, hands=((-.7, -1.5), (.46, .55)), smile=1 - .95 * v["s"], look=-1, nod=v["s"]); box(c, 3.42, .15, .28, 1.15, .12, "#2C2026"); bubble(c, -3.6, 2.25, 5.0, 1.35, [HOW], v["h"] * (1 - .55 * v["s"]))
            p = v["p"]
            if p > .01: xs = np.linspace(-6.9, -6.9 + 8.3 * p, 200); q = v["f"]; y = -1.0 + .30 * person_wave(4, xs * 1.3) * np.clip((xs + .2) * 1.6, 0, 1); rope(c, xs, y + .02 * np.sin(4 * t + xs), .17, CORDS[3]); disc(c, xs[-1], y[-1], .14, "#FFFFFF"); q > .01 and bubble(c, -3.2, .15, 3.0, 1.0, [FINE], q, tail=1)
            rect(c, 0, -3.55, 17, 1.4, "#7C4C38"); rect(c, 0, -2.85, 17, .1, "#D9A878")
        F = Painted(fine, h=0., s=0., p=0., f=0., z=0.); self.until(self.T["b1"] - .1); self.swap([P, s0], [F]); self.on("b1", "how", d=-.2); self.play(F.to("h", 1), run_time=.4); self.on("b1", "you", 2, d=-.1); self.play(F.to("s", 1), F.to("p", .79, rate_func=linear), F.to("z", .6), run_time=self.left("b1", "im", d=-.05)); self.play(F.to("p", 1, rate_func=linear), F.to("f", 1), run_time=.75)
        # ---- the note
        NF, Q_ = Word("I'm fine.", 104, PENCIL), Word("?", 170, "#9A6A50"); L1, L2 = Word("the pause", 48, "#FF8A92"), Word("how quiet it was", 48, "#FF8A92")
        def note(m, c, v):
            t = m.time; board(m, c, 0, 1); u = v["t"]; k = abs(np.cos(PI * u)); c.save(); c.translate(3.5, .45 + .05 * np.sin(1.3 * t)); c.rotate(.03 * np.sin(t)); c.scale(max(k, .02) * 1.0, 1); paper(c, 0, 0, 5.4, 3.5); (NF if u > .5 else Q_).draw(c, 0, 0, a=1, room=4.5); c.restore()
            r = v["r"]; xs = np.linspace(-7.4, -.55, 220); y = .55 + (.42 * person_wave(4, xs * 1.7) * np.clip((xs + 3.1) * 1.4, 0, 1)); rope(c, xs, y + .02 * np.sin(4 * t + xs), .18, CORDS[3])
            if r > .01:
                for i in range(46): x = -7.0 + .14 * i; f = clip(r * 2 - i / 46); yy = float(np.interp(x, xs, y)); line(c, [(x, yy + .16), (x, yy + .16 + f * (.45 + .3 * np.sin(1.7 * i + 2 * t)))], .06, "#FF5A68", f); 
                for i in range(26): q = U[i]; f = clip(r * 2 - 1); X, Y = -.62 - .75 * q[0] ** 2, -2.9 + 1.7 * q[1] ** 2; line(c, [(X - .22, Y - .05), (X + .1 * q[2], Y + .16 * q[3]), (X + .22, Y - .02)], .06, "#FF5A68", f)
                sign(c, L2, -3.4, 2.75, clip(r * 2), .9); sign(c, L1, -4.4, -1.4, clip(v["r2"]), .9)
            rect(c, -.1, .4, .6, 9, "#6B3E2C"); rect(c, -.32, .4, .06, 9, "#B07C58"); box(c, -.1, .45, .64, .9, .06, "#1E1018"); box(c, -.1, .02, .74, .1, .02, "#E3B45E")
        pass
        N = Painted(note, t=0., r=0., r2=0.); self.on("b1", "what", d=-.35); self.swap([F], [N]); self.on("c1", "it", d=-.1); self.play(N.to("t", 1), run_time=.55); self.on("c1", "how", d=0); self.play(N.to("r", 1), run_time=1.6); self.on("c1", "pause", d=-.2); self.play(N.to("r2", 1), run_time=.4)
        # ---- and everybody waits
        W = Painted(booths, on=1., cg=0., open=0., wait=1., mh=0.); self.on("c1", "usually", d=-.2); self.swap([N], [W]); self.on("c1", "nobody", d=.1); self.play(W.to("mh", 1), run_time=.6)
        # ---- take out the walls
        YOU, MO = Word("you", 54, CREAM), Word("Moshi", 54, "#EDB765"); FI = Word("about a fifth of a second", 52, CREAM); IV, AM = ["#F6E6C2"] * 4, ["#EDB765"] * 4
        TX = [Word(s, 44, "#F5F5F5") for s in ("oh", "you", "don't", "sound", "it", "tell", "me", "more")]
        def two(m, c, v):
            t = m.time; board(m, c, 0, 2); box(c, 0, .33, 13.6, 7.0, .3, NIGHT, .50); sp = 1.15; s = t * sp; cell = .56; o = int(s / cell); z = s - o * cell; X1 = 5.0; xs = np.linspace(-7.6, X1, 330); u = xs + s; ta = clip(v["talk"])
            both = v["both"]; T1 = np.clip(np.sin(.75 * u + .4) * 3 + .4, .05, 1); T1 = np.maximum(T1, both * .9); T2 = np.clip(-np.sin(.75 * (u - .23) + .4) * 3 - .3, .05, 1); T2 = np.maximum(T2, .9 * both)
            for y, col, amp, sd, w, cc in ((1.95, CORDS[3], T1, 31, YOU, IV), (-.62, "#EDB765", T2, 37, MO, AM)):
                box(c, -1.2, y - .98, 17 - 4.0, .62, .06, NIGHT, .7); c.save(); c.rectangle(-8, y - 1.4, 8 + X1, 1); c.clip(); c.translate(-z, 0); codes(c, X1 - 23 * cell, y - .98, 24, cell, 1, o + int(sd), 1, cc, gap=.06); c.restore(); rope(c, xs, y + .82 * person_wave(sd, u) * amp, .17, col); w.draw(c, 6.08, y, .70)
            line(c, [(X1, -2.6), (X1, 3.0)], .07, "#FFFFFF"); glow(c, X1, .4, 2.4, "#FFF3D8", .4)
            q = v["tx"]
            if q > .01:
                for i in range(8):
                    x = X1 + .75 - ((s * 1.0 + 2.1 * i) % 16.8) + 0.; y = -2.52 - 2.5 * ease(0, 1, v["off"]); -8 < x and tile(c, TX[-i % 8], x, y, .88, q * (1 - v["off"]), .8 if x > X1 - .8 else 0, 2.0, 1.0)
            f = v["fi"]; f > .01 and sign(c, FI, -.6, 3.36, f, .9, pad=.7)
        D = Painted(two, talk=1., both=0., tx=0., off=0., fi=0.); s1 = src("D\u00e9fossez et al. 2024, Moshi"); self.until(self.T["d1"] - .1); V = Painted(booths, on=1., cg=0., open=0., wait=0., mh=0.); self.swap([W], [V]); self.on("d1", "take", d=-.2); self.play(V.to("open", 1), run_time=1.0); self.swap([V], [D, s1]); self.on("d1", "listening", d=-.3); self.play(D.to("both", 1), run_time=.6); self.on("d1", "it", 2, d=.3); self.play(D.to("both", 0), run_time=.5); self.on("d1", "fifth", d=-.3); self.play(D.to("fi", 1), run_time=.4)
        self.on("e1", "text", d=-.3); self.play(D.to("fi", 0), run_time=.2); self.on("e1", "writes", d=-.2); self.play(D.to("tx", 1), FadeOut(s1), run_time=.5); self.on("e1", "took", d=-.2); self.play(D.to("off", 1), run_time=.6)
        # ---- one of three
        QR = Word("questions answered right", 56, CREAM); W1, W2 = Word("with its own words", 46, CREAM), Word("without", 46, CREAM)
        def lamps(m, c, v):
            t = m.time; board(m, c, .12, 0); q = v["q"]; sign(c, QR, 0, 3.2, 1)
            for i in range(3): on = 1 if i == 0 else 1 - ease(0, 1, clip(q * 1.5 - .4 * (i - 1))); lampshade(c, -4.4 + 4.2 * i, -.10, 1.75, on * (1 + .03 * np.sin(5 * t + i)))
        L = Painted(lamps, q=0.); s3 = src("D\u00e9fossez et al. 2024, Moshi"); self.on("e1", "got", d=-.35); self.swap([D], [L, s3]); self.on("e1", "third", d=-.35); self.play(L.to("q", 1), run_time=.9)
        def through(m, c, v):
            t = m.time; board(m, c, 0, 1); xs = np.linspace(-7.6, 7.6, 380); y = 1.45 + .85 * person_wave(4, xs - 1.5 * t); g = v["g"]
            for i in range(0, 380, 7): line(c, [(xs[i], y[i]), (xs[i], y[i] + .5 + .3 * np.sin(i + 2 * t))], .06, "#FF5A68", .9 * g * (1 if xs[i] < 0 else clip(v["h"])))
            n = int(380 * (.49 + .51 * v["h"])); rope(c, xs[:n], y[:n], .20, CORDS[3])
            for i in range(6): x = -9 + (1.5 * t + 3.0 * i) % 18; tile(c, TX[i], x, -1.35, .95, 1, 0, 2.2, 1.1)
            for Y, H in ((3.6, 1.5), (.05, .95), (-3.2, 2.0)): rect(c, 0, Y, .7, H, "#6B3E2C"); rect(c, -.25, Y, .07, H, "#B07C58")
            for Y in (2.85, .52, -.42, -2.2): box(c, 0, Y, .84, .12, .02, "#E3B45E")
        H_ = Painted(through, g=1., h=0.); self.on("e1", "so", 2, d=-.15); self.swap([L, s3], [H_]); self.on("e1", "only", 2, d=-.4); self.play(H_.to("h", 1, rate_func=linear), run_time=1.0)
        # ---- so is it always a chatbot between a microphone and a loudspeaker?
        CB, SG = Word("chatbot", 60, "#F5F5F5"), Word("a single model", 56, CREAM); LI = Word("listens while it talks", 56, CREAM); NM = [Word(s, 50, CREAM) for s in ("microphone", "loudspeaker")]
        def chain(m, c, v):
            t = m.time; board(m, c, 0, 0); xs = np.linspace(-7.6, -5.6, 60); rope(c, xs, .5 + .55 * person_wave(4, xs - 2 * t), .17, CORDS[3]); box(c, -4.6, -.9, .22, 2.4, .1, "#D9A448"); box(c, -4.6, -2.1, 1.7, .25, .1, "#2C2026"); box(c, -4.6, .7, 1.25, 1.9, .6, "#2C2026", 1, "#D9A448", .09); [line(c, [(-5.05, .2 + .3 * i), (-4.15, .2 + .3 * i)], .05, "#D9A448") for i in range(4)]
            with at(c, 4.75, .5, .74): c.scale(-1, 1); horn(c, -.4, 0, 1, t)
            xs = np.linspace(6.6, 7.6, 40); rope(c, xs, .5 + .55 * person_wave(6, xs - 2 * t), .17, "#EDB765"); tile(c, CB, -.35, .5, 1.1, 1, 0, 3.5, 1.9)
            for a, b in ((-3.8, -2.4), (1.7, 2.75)):
                arrow(c, a, .5, b, .5, .10, "#E3B45E")
            for i in range(2): u = (t * .45 + .5 * i) % 1; X = lerp(-3.7, -2.6, u); paper(c, X, .98, .55, .42, np.sin(PI * u))
            sign(c, NM[0], -4.6, -2.72, 1, .9, pad=.6); sign(c, NM[1], 4.5, -2.72, 1, .9, pad=.6)
        def single(m, c, v):
            t = m.time; pane(m, c, .3, 1.04); b = v["b"]; xs = np.linspace(-7.6, -2.2, 160); rope(c, xs, .55 + 1.1 * person_wave(4, xs - 2 * t), .20, CORDS[3]); xs = np.linspace(2.2, 7.6, 160); rope(c, xs, .55 + 1.1 * person_wave(6, xs - 2 * t) * (.95 * v["o"] + .05), .20, "#EDB765"); g = .5 + .5 * np.sin(2.4 * t); glow(c, 0, .55, 4.2, LAMP, .35 + .15 * g)
            box(c, .06, .45, 4.6, 3.3, .35, "#1E1018", .5); box(c, 0, .55, 4.6, 3.3, .35, "#5E3426", 1, "#E3B45E", .10); [disc(c, -1.75 + .5 * i, 1.55 - .5 * j, .13, mix("#8A6A50", "#FFE3A0", .5 + .5 * np.sin(3 * t + .9 * i + 1.7 * j))) for i in range(8) for j in range(5)]
            sign(c, SG, 0, -2.45, 1 - b, .95) if b < .5 else sign(c, LI, 0, -2.45, 2 * b - 1, .95)
        C = Painted(chain); self.on("f1", "so", d=-.1); self.swap([H_], [C]); X_ = Painted(single, b=0., o=0.); s4 = src("OpenAI, 2026; Google, 2026"); self.on("f1", "openai", d=-.15); self.swap([C], [X_, s4]); self.on("f1", "makes", d=-.2); self.play(X_.to("o", 1), run_time=.7); self.on("f1", "newest", d=-.1); self.play(X_.to("b", 1), run_time=.5); self.close(END)
