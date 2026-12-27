"""Pieces shared by the scenes of 3.5, on top of 3.1's page wall and small models (videos/03-01-what-the-internet-looks-like, which uses videos/02-01-the-whole-machine).

    Cells      the 4,096 numbers of the 2017 network as one painted field; one of them is gold
    Chart      the reading test: size of the model to the right, score upwards
    Lamps      a hundred questions as lamps
    asked      the gold question mark the viewer places before a reveal
GPT-2's dots are pale, GPT-3's gold. The two families are never joined. Red is only for the pen and for overlaps.
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

web = types.ModuleType("web"); web.__file__ = __file__; sys.modules["web"] = web
exec(compile((HERE.parents[1] / "03-01-what-the-internet-looks-like" / "scenes" / "kit.py").read_text(), "web", "exec"), web.__dict__)
from web import Painted, Wall, twin, ink, stroke, rect, SOFT, NODE, EDGE, SLATE, PANEL, A, rgb, ease, cover, plate, small, tag, source as cite_

P = json.loads((DATA / "papers.json").read_text()); C2, C3 = P["coqa_zero_shot_f1"]["gpt2"], P["coqa_zero_shot_f1"]["gpt3"]; PALE = "#D3D9E6"
mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
left = lambda t, x: t.shift(RIGHT * (x - t.get_left()[0]))


def redraw(make):
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


class S(TimedScene):
    """self.on("c1", "minus") waits for a word; self.left(...) is the time until a word; self.out(...) fades things."""
    T, sid = {}, ""
    def setup(self): super().setup(); self.heard = json.loads((DATA / "word_times.json").read_text())[self.sid]
    def w(self, k, word=None, nth=1, d=0.):
        if word is None: return self.T[k] + d
        norm = lambda s: "".join(c for c in s.lower() if c.isalnum()); hits = [t for s, t in self.heard[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {k}: '{word}' not among {[s for s, _ in self.heard[k]]}")
        return self.T[k] + hits[nth - 1] + d
    def on(self, k, word=None, nth=1, d=-.15): self.until(self.w(k, word, nth, d))
    def left(self, k, word=None, nth=1, d=-.15, least=.4): return max(least, self.w(k, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def clear_all(self, *keep, t=.35):
        """Fade everything but `keep`. Painted pictures fade through their own opacity."""
        k = set(keep); ims = [m for m in self.mobjects if isinstance(m, ImageMobject) and m not in k]; rest = [m for m in self.mobjects if m not in k and m not in ims and len(m.get_family()) > 0]
        self.play(*[m.to("_o", 0.) if "_o" in m.v else m.to("level", 0.) for m in ims], *[FadeOut(m) for m in rest], run_time=t); self.remove(*ims)
    def close(self, end, t=.4): self.until(end - t - .05); self.play(FadeIn(cover(60)), run_time=t); print("animations:", self.renderer.num_plays)


def paper(lines, x, y, w, size=27, gap=.5, pad=.45, weight="MEDIUM", h=None):
    """A lit sheet with text; [0] the sheet, [1] the lines."""
    h = h or gap * (len(lines) - 1) + .35 + 2 * pad; s = sheet(w, h).move_to([x, y, 0]); t = typed(lines, x - w / 2 + pad, y + gap * (len(lines) - 1) / 2 - .0034 * size, size, gap, PENCIL, weight); return VGroup(s, t)


def tile(s, x, y, color=INK, size=30, h=.66, w=None, fill=NODE):
    t = label(s, x, y - .0034 * size, size, color) if s else VGroup(); w = w or t.width + .44
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=2.4, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def blank(x, y, w=1.5, h=.66):
    r = RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=GOLD, stroke_width=4.5, fill_color="#2A2618", fill_opacity=1); return VGroup(r, words("?", 30, GOLD, "BOLD")).move_to([x, y, 0])


def faded(m, a):
    """A copy of m with every opacity multiplied by a. (set_opacity would also fill open lines and light up halos.)"""
    c = m.copy()
    for q in c.get_family():
        if isinstance(q, VMobject): q.set_stroke(opacity=q.get_stroke_opacity() * a, family=False).set_fill(opacity=q.get_fill_opacity() * a, family=False)
    return c


def follow(d, line, **k):
    """d stays at the growing end of a line that is being drawn in the same play()."""
    return UpdateFromAlphaFunc(d, lambda m, a: m.move_to(line.get_end()), **k)


def flip(scene, a, b, t=.45, *also):
    b0 = b.copy(); b.stretch(.02, 0); scene.play(a.animate(rate_func=rate_functions.ease_in_quad).stretch(.02, 0), *also, run_time=t / 2); scene.remove(a); scene.add(b); scene.play(Transform(b, b0, rate_func=rate_functions.ease_out_quad), run_time=t / 2); return b


def asked(x, y, size=92, amp=.42, speed=1.7):
    """The question mark that drifts up and down where the answer will be."""
    m = words("?", size, GOLD, "BOLD").move_to([x, y, 0]); halo = VGroup(*[Circle(r, stroke_width=0, fill_color=GOLD, fill_opacity=.028) for r in (1.15, .95, .75, .55)]).move_to([x, y, 0]); g = VGroup(halo, m); g.t = 0.
    def go(q, dt): q.t += dt; q.move_to([x, y + amp * np.sin(q.t * speed), 0])
    g.add_updater(go); return g


# ---------------------------------------------------------------- the 4,096 numbers
NX, NY, STEP = 128, 32, .102; HOT = (81, 15)


class Cells(Painted):
    """zoom, cx, cy: the camera (cy moves the field on the frame). gold: how far the one cell is lit. dim: how far the others are. value: the gold one's number, 0 to 1. case: the suitcase around them."""
    def __init__(self, **v):
        r = np.random.default_rng(4); self.ph, self.sp = r.uniform(0, 6.28, (NY, NX)), r.uniform(1.6, 5.2, (NY, NX)); super().__init__(self.paint, **(dict(zoom=1., cx=0., cy=0., y=0., gold=0., dim=0., value=.5, case=1.) | v))
    def paint(self, m, c, v):
        z = v["zoom"]; c.save(); c.translate(0, v["y"]); c.scale(z, z); c.translate(-v["cx"], -v["cy"]); w, h = NX * STEP, NY * STEP
        if v["case"] > .01:
            a = v["case"]
            def rr(x0, y0, x1, y1, r): c.new_path(); c.arc(x1 - r, y1 - r, r, 0, np.pi / 2); c.arc(x0 + r, y1 - r, r, np.pi / 2, np.pi); c.arc(x0 + r, y0 + r, r, np.pi, 1.5 * np.pi); c.arc(x1 - r, y0 + r, r, 1.5 * np.pi, 2 * np.pi); c.close_path()
            rr(-.95, h / 2 + .05, .95, h / 2 + .62, .22); ink(c, INK, a); c.set_line_width(.09); c.stroke()
            rr(-w / 2 - .22, -h / 2 - .22, w / 2 + .22, h / 2 + .22, .26); ink(c, "#1E2333", a); c.fill_preserve(); ink(c, INK, a); c.set_line_width(.05); c.stroke()
            for q in (-3.6, 3.6): rect(c, q - .22, h / 2 + .10, .44, .24, "#B4BDD2", a)
        b = (.5 + .5 * np.sin(self.ph + self.sp * m.time)) ** 1.6; e = STEP * .84; dark, lite = rgb("#232838"), rgb("#E6EBF7"); lv = np.clip((b * 7).astype(int), 0, 6); px = np.arange(NX) * STEP - w / 2; py = np.arange(NY) * STEP - h / 2
        X, Y = abs((px + STEP / 2 - v["cx"]) * z) < 7.4 + z * STEP, abs((py + STEP / 2 - v["cy"]) * z + v["y"]) < 4.2 + z * STEP
        for k in range(7):
            c.new_path()
            for j, i in zip(*np.nonzero((lv == k) & Y[:, None] & X[None, :])): c.rectangle(px[i], py[j], e, e)
            ink(c, dark + (lite - dark) * (k / 6) * .9, 1 - .82 * v["dim"]); c.fill()
        if v["gold"] > .01:
            x, y = px[HOT[0]], py[HOT[1]]
            for k in range(20): r = STEP * (.5 + .13 * (k + 1)); c.new_path(); c.arc(x + e / 2, y + e / 2, r, 0, 7); ink(c, GOLD, .022 * v["gold"]); c.fill()
            rect(c, x, y, e, e, rgb("#6B5A20") + (rgb(GOLD) - rgb("#6B5A20")) * v["value"], v["gold"])
        c.restore()


HX, HY = (HOT[0] + .42) * STEP - NX * STEP / 2, (HOT[1] + .42) * STEP - NY * STEP / 2


# ---------------------------------------------------------------- the reading test
class Chart:
    """at(millions, score). The axes come in parts, so that each can be drawn as it's named."""
    def __init__(self, box=(-5.55, -2.75, 6.15, 2.72), y0=20, y1=100, x0=75., x1=300000., people=True, yt=(20, 40, 60, 80, 100), sizes=True):
        X0, Y0, X1, Y1 = self.box = box; lx = lambda s: X0 + (X1 - X0) * (np.log10(s) - np.log10(x0)) / (np.log10(x1) - np.log10(x0)); self.at = lambda s, v: A(lx(s), Y0 + (Y1 - Y0) * (v - y0) / (y1 - y0))
        self.ax = VGroup(Line(A(X0, Y0), A(X1, Y0), color=EDGE, stroke_width=3.5), Line(A(X0, Y0), A(X0, Y1), color=EDGE, stroke_width=3.5))
        self.yt = VGroup(*[VGroup(Line(A(X0, self.at(100, t)[1]), A(X1, self.at(100, t)[1]), color="#262B39", stroke_width=2), label(str(t), X0 - .42, self.at(100, t)[1] - .09, 25, SOFT)) for t in yt])
        self.xt = VGroup(*[VGroup(Line(A(lx(s), Y0), A(lx(s), Y1), color="#2F3547", stroke_width=2.4), label(n, lx(s), Y0 - .42, 25, SOFT)) for s, n in ((100, "100 million"), (1000, "1 billion"), (10000, "10 billion"), (100000, "100 billion")) if x0 <= s <= x1])
        self.yl = left(label("score", 0, Y1 + .38, 25, SOFT), X0 - .62); self.xl = label("size of the model", X0 + .30 * (X1 - X0), Y0 - .86, 25, SOFT)
        yp = self.at(100, 89)[1]; self.people = VGroup(DashedLine(A(X0, yp), A(X1, yp), color=INK, stroke_width=3, dash_length=.13), left(label("people", 0, yp + .13, 26, INK), X0 + .18))
        self.all = VGroup(self.yt, self.xt, self.ax, self.yl, self.xl, *([self.people] if people else []))
    def dot(self, s, v, color, open_=False, r=.125):
        p = self.at(s, v); g = VGroup(*[Circle(r * k, stroke_width=0, fill_color=color, fill_opacity=.05).move_to(p) for k in (2.6, 2.1, 1.6)]); core = Circle(r, stroke_color=color, stroke_width=5, fill_color=BG if open_ else color, fill_opacity=1).move_to(p); return VGroup(g, core).set_z_index(5)
    def line(self, xs, ys, color, width=6): return polyline([self.at(x, y) for x, y in zip(xs, ys)], color, width)
    def num(self, s, v, txt, color, dx=0., dy=.27, size=30): p = self.at(s, v); return label(txt, p[0] + dx, p[1] + dy, size, color, "BOLD").set_z_index(6)
    def gpt2(self): return VGroup(*[self.dot(s, v, PALE, o) for s, v, o in zip(C2["params_millions"], C2["f1"], C2["read_off"])]), self.line(C2["params_millions"], C2["f1"], PALE)
    def gpt3(self, n=8): return VGroup(*[self.dot(s, v, GOLD) for s, v in zip(C3["params_millions"][:n], C3["f1"][:n])]), self.line(C3["params_millions"][:n], C3["f1"][:n], GOLD)


def drop(d, t=.45, h=1.6): return FadeIn(d, shift=DOWN * h, rate_func=rate_functions.ease_out_bounce, run_time=t)


class Lamps(VGroup):
    """n lamps in rows of `across`; light(k, color) lights the first k in a scattered order."""
    def __init__(self, x, y, n=100, across=10, step=.36, r=.125, seed=2):
        rows = -(-n // across); super().__init__(*[Circle(r, stroke_color=EDGE, stroke_width=2, fill_color="#1D2230", fill_opacity=1).move_to([x + (k % across - (across - 1) / 2) * step, y + ((rows - 1) / 2 - k // across) * step, 0]) for k in range(n)]); self.order = np.random.default_rng(seed).permutation(n)
    def light(self, k, color=INK, start=0, lag=.05, **a): return LaggedStart(*[self[int(i)].animate.set_fill(color).set_stroke(color) for i in self.order[start:k]], lag_ratio=lag, **a)


def tower(x, y, h=3.2, color=INK, name=None): g = twin(x, y, h, color); return VGroup(g, label(name, x, y - h / 2 - .48, 28, color)) if name else VGroup(g)


def pulse(t, color=GOLD, run_time=.8):
    """A band of light runs up through a tower."""
    b = t[0][0]; w, h = b.width, b.height; q = Rectangle(width=w * .92, height=h * .16, stroke_width=0, fill_color=color, fill_opacity=.45).move_to(b.get_bottom() + UP * h * .1); return Succession(FadeIn(q, run_time=.08), q.animate(run_time=run_time - .16, rate_func=linear).move_to(b.get_top() + DOWN * h * .1), FadeOut(q, run_time=.08))


def quote(s, y, size=30, cut=None, x=0.):
    """A strip of lit paper with one line of print, and a marker for part of it: [0] paper, [1] marker, [2] print."""
    t = label(s, x, y - .10, size, PENCIL, "MEDIUM"); p = sheet(t.width + .9, .95).move_to([x, y, 0]); a = s.replace(" ", ""); k = a.index(cut.replace(" ", "")) if cut else 0; part = t[k:k + len(cut.replace(" ", ""))] if cut else t
    m = Rectangle(width=part.width + .14, height=.50, stroke_width=0, fill_color="#F2C230", fill_opacity=.8).move_to([part.get_center()[0], y, 0]); return VGroup(p, m, t)


def mark(scene, q, *also, t=.45):
    """The marker of a quote() strip, hidden until now, runs over its words."""
    q[1].set_opacity(.8); scene.add(q[1], q[2]); scene.play(swipe(q[1]), *also, run_time=t)


def under(m, dy=-.05): b = m.get_bottom()[1] + dy; return pen([(x, b + .02 * np.sin(5 * x)) for x in np.linspace(m.get_left()[0], m.get_right()[0], 9)], 5)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 54, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45); scene.until(end); print("animations:", scene.renderer.num_plays)
