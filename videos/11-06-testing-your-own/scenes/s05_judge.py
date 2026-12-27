"""11.6, scene 5: who does the checking? A judge that agrees nine times in ten, and never catches anything."""
from kit import *

T = dict(a1=0.4, b1=5.9, c1=13.3, d1=24.5, e1=37.5, f1=44.0, g1=59.3)
END = 65.1
MUSIC = [(0, .4), (24, .2), (35, 0), (37.5, .4), (59, .5)]
def scanner(c, x, y0, y1, u, on, k=1.):
    """A brass reading bar that slides down a page, with a lamp that lights when it finds something."""
    y = lerp(y0, y1, u); box(c, x, y, 7.0 * k, .30, .12, "#E2B45E", 1, "#7A4E22", .05); [disc(c, x + 3.25 * k * q, y, .10, "#7A4E22") for q in (-1, 1)]; X = x + 3.5 * k + .10; disc(c, X, y + .32, .30, mix("#5A4634", "#FFF0A8", on)); glow(c, X, y + .32, 1.7, GOLD, .9 * on)


class Judge(S):
    T, sid = T, "s05_judge"
    def construct(self):
        def again(m, c, v): wood(m, c); h = v["h"]; wall(m, c, 50 * clip(abs(h - 1)), slips=0.); sign(c, FN, 0, 0, v["q"])
        FN = Word("fifty new answers", 90, CREAM); P = Painted(again, h=0., q=0.); tg = tag(); self.add(P, tg); self.on("a1", "change", d=-.2); self.play(P.to("h", 1, rate_func=linear), run_time=.6); self.play(P.to("h", 2, rate_func=linear), run_time=.6); self.on("a1", "50", d=-.2); self.play(P.to("q", 1), run_time=.35)
        # ---- a program
        A1, A2 = Letter(["Could you confirm", "our booking?"], ["Dear [guest name],", "it's confirmed."], 52, 6.4, .95), Letter(["Is the garden room", "free this Saturday?"], ["The garden room is", "yours for Saturday!"], 52, 6.4, .95)
        def code(m, c, v):
            wood(m, c, .3); A1.draw(c, -3.55, .55, 1, 1, -.01, 99, {2: v["h1"]}); A2.draw(c, 3.55, 1.05, .92, 1, .01, 99, {3: v["h2"]}); scanner(c, -3.55, 2.95, -.32, v["s1"], v["h1"], .98); scanner(c, 3.55, 3.2, -.72, v["s2"], v["h2"], .90); u = ease(0, 1, v["c"]); calendar(c, 4.6, -2.45 - 6 * (1 - u), .56, 1, v["h2"], v["h2"]); v["h2"] > .01 and line(c, [(2.75, -.9), (2.75, -2.29), (2.75 + 2.1 * v["h2"], -2.29)], .07, COL["F"], v["h2"])
            for i, (k, h) in enumerate((("G", v["h1"]), ("F", v["h2"]))): h > .01 and slip(c, k, (-3.0, .95)[i], (-2.65, -2.75)[i], (4.6, 3.0)[i], (1.5, 1.4)[i], ([CK1], [CK2])[i], a=clip(2 * h), pop=1.3 - .3 * h)
        CK1, CK2 = hand_("found: [ ]", 56), hand_("not free", 56); B = Painted(code, s1=0., s2=0., h1=0., h2=0., c=0.); self.until(self.T["b1"] - .3); self.swap([P], [B], slide=True); self.play(B.to("s1", 1, rate_func=linear), B.to("c", 1), run_time=self.left("b1", "square", d=0)); self.play(B.to("h1", 1), run_time=.35); self.play(B.to("s2", 1, rate_func=linear), run_time=self.left("b1", "with", d=0)); self.on("b1", "calendar"); self.play(B.to("h2", 1), run_time=.4)
        # ---- what a program can't see
        def cant(m, c, v):
            wood(m, c, .3); s = ease(0, 1, v["j"]); OURS.draw(c, lerp(-.4, -1.9, s), lerp(.45, .55, s), lerp(1.08, .94, s), 1, -.01, 99, {3: v["h"]}); scanner(c, -.4 - 14 * v["go"], 3.0, -2.6, v["s"], 0., 1.6); u = v["y"]; slip(c, "M", lerp(3.6, .2, s), -2.85, 5.8, 1.75, OUTSIDE, a=clip(3 * u), pop=1.4 - .4 * u); s > .01 and (judge(c, 5.35 + 6 * (1 - s), -.65, 1.02, m.time), glow(c, 2.4, 1.0, 4.5 * s, "#FFF1C8", .45 * s))
        C = Painted(cant, s=0., go=0., h=0., y=0., j=0.); self.until(self.T["c1"] - .3); self.swap([B], [C], slide=True); self.play(C.to("s", 1, rate_func=linear), run_time=self.left("c1", "you", d=-.4)); self.play(C.to("go", 1), run_time=.25); self.play(C.to("h", 1), C.to("y", 1), run_time=.4); self.on("c1", "another", d=-.2); self.play(C.to("j", 1), run_time=.6)
        # ---- the exam: fifty windows
        BQ = Word("Does it miss the guest's problem?", 54, CREAM); from kit import _night as nt
        def exam(m, c, v):
            t = m.time; lay(m, c, still(m, "night", nt)); D_ = {i: ease(0, 1, v["dk"]) for i in MISS}; D_ |= {i: v["nw"] for i in NEW}; fifty(c, D_, t, 0., HB_[0], HB_[1], said=v["said"], ring=v["r"], beam=v["bm"] if 0 < v["bm"] < 49.9 else None); BQ.draw(c, 0, 2.98, a=1 - v["sl"])
            w = v["two"]
            if w > .01: X, Y = spot50(MISS[2], 0., *HB_); rect(c, 0, 0, 15, 9, "#150C16", .35 * w); c.save(); c.rectangle(-8, -5, 16, 9); c.clip(); back(c, X - .75, -2.35 - 2 * (1 - w), .85, "#A6574F", "#3A2622", t); back(c, X + .75, -2.55 - 2 * (1 - w), .80, "#5E7A66", "#6B4A33", t + 2, 1., "#8A6A8E"); c.restore(); box(c, X, Y, 1.02, .88, .08, None, w, COL["M"], .12)
        HB_ = (-.86, .90); NEW = [3, 14, 33]; D = Painted(exam, dk=0., said=0., r=0., bm=0., nw=0., two=0., sl=0.); self.until(self.T["d1"] - .3); self.swap([C], [D], slide=True); self.on("d1", "five", d=-.3); self.play(D.to("dk", 1), D.to("r", 1), run_time=.5); self.on("d1", "judge", d=-.1); D.set(bm=.01); self.play(D.to("bm", 49.8, rate_func=linear), run_time=self.left("d1", "would", d=-.1)); p9 = plate("agrees with you: 90%", 0, -.55, 74, CREAM); self.play(FadeIn(p9), run_time=.35)
        self.on("e1", "it", d=-.25); self.play(FadeOut(p9), run_time=.15); self.play(D.to("said", 50, rate_func=linear), run_time=1.5); self.on("e1", "and", d=-.1); self.play(D.to("two", 1), run_time=.5)
        # ---- two numbers
        LB = [Word("caught", 44, CREAM), Word("false alarms", 44, CREAM)]; VA = [[Word("0 of 5", 52, CREAM), Word("0 of 45", 52, CREAM)], [Word("4 of 5", 52, GOLD), Word("3 of 45", 52, "#FF8E96")]]; AG = [Word("agrees: 90%", 54, CREAM), Word("agrees: 92%", 54, CREAM)]
        def two(m, c, v):
            t = m.time; lay(m, c, still(m, "night", nt)); Z = {i: 1. for i in MISS}
            for j in range(2):
                q = 1. if j == 0 else ease(0, 1, v["b"]); b = ease(0, 1, v["b"]); x = lerp(0, -3.58, b) if j == 0 else 3.58; K = lerp(.80, .515, b) if j == 0 else .515; HY = lerp(1.22, 2.0, b) if j == 0 else 2.0; top = lerp(-1.45, -.12, b) if j == 0 else -.12; PH = lerp(2.0, 3.25, b) if j == 0 else 3.25
                if q < .01: continue
                c.save(); c.translate(9 * (1 - q), 0); fifty(c, Z, t, x, HY, K, 50. if j == 0 else v["sb"], () if j == 0 else MISS[:4] + FALSE, 1.); box(c, x, top - PH / 2, 6.9, PH, .25, NIGHT, .86)
                for i in range(2): a = clip(v[f"n{i}"] if j == 0 else v[f"m{i}"]); Y = top - .52 - .88 * i; LB[i].draw(c, x - 3.24, Y, 1, max(a, clip(v[f"n{i}"])), left=True); VA[j][i].draw(c, x + 3.24 - VA[j][i].w / 2, Y, .75 + .25 * a, a)
                AG[j].draw(c, x, -2.72, a=v["ag"]); v["ag"] > .01 and box(c, x, -2.72, 5.2, .90, .2, None, v["ag"], LAMP, .05); c.restore()
        E = Painted(two, b=0., sb=0., n0=0., n1=0., m0=0., m1=0., ag=0.); self.until(self.T["f1"] - .3); self.swap([D], [E]); self.on("f1", "how", d=0); self.play(E.to("n0", 1), run_time=.4); self.on("f1", "others", d=-.2); self.play(E.to("n1", 1), run_time=.4); self.on("f1", "heres", d=-.2); self.play(E.to("b", 1), run_time=.5); self.play(E.to("sb", 50, rate_func=linear), run_time=.9); self.on("f1", "four", d=-.1); self.play(E.to("m0", 1), run_time=.35); self.on("f1", "three", d=-.1); self.play(E.to("m1", 1), run_time=.35); self.on("f1", "agrees", d=-.2); self.play(E.to("ag", 1), run_time=.5)
        # ---- check it again
        NS = [hand_("one more sentence", 60)]
        def fresh(m, c, v): exam(m, c, v); u = v["sl"]; u > .01 and slip(c, "F", 0, 3.00 + 3 * (1 - u), 8.6, 1.15, NS, turn=.01)
        F = Painted(fresh, dk=1., said=0., r=0., bm=0., nw=0., two=0., sl=0.); self.until(self.T["g1"] - .3); self.swap([E], [F], slide=True); self.on("g1", "change", d=-.2); self.play(F.to("sl", 1), run_time=.4); self.play(F.to("nw", 1), run_time=.4); self.on("g1", "check", d=0); F.set(bm=.01); self.play(F.to("bm", 49.8, rate_func=linear), run_time=max(1., END - self.renderer.time - .8)); self.close(END)
