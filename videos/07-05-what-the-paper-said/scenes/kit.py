"""Pieces shared by the scenes of 7.5. Painted with cairo on the Painted picture of 5.4; only words are Manim text. The helpers up to `person` are those of 6.4.

    Deck      the 22 pages of the preprint as a lit floor, seen by a real camera (View); page n is at spot(n)
    card      a headline as a plain card, drawn by us
    thread    the cord from a card to the page it leads to
    pipes     the average length of the answers as organ pipes, one per stretch of training, from data/length.csv; beads: the exam scores from data/aime.csv
    crate     the base model as a closed box
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
SLATE, ROPE, RED_INK = "#5A6273", "#D9B676", "#C4202F"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
sm = lambda t: (lambda x: x * x * (3 - 2 * x))(float(np.clip(t, 0, 1)))


def _show(self):
    if self.k > .999: self.pixel_array = self.base; return self
    self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
_fresh = Painted.fresh
def _again(self, dt=0.):
    before = self.last; _fresh(self, dt)
    if self.live or before is None or self.last != before: self.base = self.pixel_array; _show(self)
    return self
def _op(self, alpha, family=True): self.k = float(alpha); return _show(self)
def _mix(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return _show(self)
Painted.k, Painted.fresh, Painted.show, Painted.set_opacity, Painted.fade, Painted.interpolate_color = 1., _again, _show, _op, (lambda self, darkness=.5, family=True: _op(self, 1 - darkness)), _mix
class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.4): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0158 + .20, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def _points(s, x, y, size, color, weight, left=False): p = np.concatenate([g.points for g in label(s, x, y, size, color, weight).family_members_with_points()]); return p - [p[:, 0].min(), 0, 0] if left else p
def live(fn, x, y, size=30, color=INK, weight="SEMIBOLD", all=(), left=False):
    """A label with a baseline at y whose text is fn(); x and y may be functions too. All its letters are one shape. `all`: every text it may show, prepared beforehand, so that no machine meets one it doesn't know."""
    at = lambda q: q() if callable(q) else q; store = {s: _points(s, 0, 0, size, color, weight, left) for s in dict.fromkeys([*all, fn()])}; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        new = (fn(), at(x), at(y))
        if new == q.now: return
        if new[0] not in store: store[new[0]] = _points(new[0], 0, 0, size, color, weight, left)
        q.points = store[new[0]] + np.array([new[1], new[2], 0]); q.now = new
    step(m); m.add_updater(step); return m
PCT = [f"{n}%" for n in range(101)]
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def coin(c, x, y, r=.34, a=1., bad=0.):
    if a < .01: return
    glow(c, x, y, r * 2.3, WRONG if bad > .5 else GOLD, .32 * a); disc(c, x, y, r, "#B98F38", a); disc(c, x, y + r * .06, r * .93, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y + r * .06, r * .68, 0, 7); c.stroke()
    if bad > .01: ink(c, WRONG, bad * a); c.set_line_width(r * .20); c.new_sub_path(); c.arc(x, y, r * 1.02, 0, 7); c.stroke()
def cord(c, p, q, slack=.3, a=1., w=.11, t=0., shake=0.):
    """The leash. slack is how far it hangs through; 0 is taut."""
    if a < .01: return
    s = np.linspace(0, 1, 44); p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9); X = p + np.outer(s, d); X[:, 1] -= slack * 4 * s * (1 - s); X += np.outer(shake * np.sin(np.pi * s) * np.sin(38 * t), n)
    stroke(c, X, w * 2.4, ROPE, .16 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .70, ROPE, a); L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]
    for z in np.arange(.12, L[-1], .19):
        x, y = np.interp(z, L, X[:, 0]), np.interp(z, L, X[:, 1]); i = min(int(np.searchsorted(L, z)), 43); u = X[i] - X[i - 1]; u /= np.hypot(*u) + 1e-9; v = np.array([-u[1], u[0]]) * w * .36; stroke(c, [(x - u[0] * .05 - v[0], y - u[1] * .05 - v[1]), (x + u[0] * .05 + v[0], y + u[1] * .05 + v[1])], .025, "#8D6E3A", a)
_net = [(4, 0), (5, 1), (4, 2), (1, 3)]
def judge(c, x, y, h, t=0., act=0., a=1.):
    """The calculator, opened: a display on top, and a small network behind glass. Its display's centre is judge_screen(x, y, h)."""
    if a < .01: return
    w = h * .80; glow(c, x, y, h * .95, GOLD, (.06 + .20 * act) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .014 * h + .015); box(c, x, y + .29 * h, w * .84, .29 * h, .03 * h, "#0B0D13", a); box(c, x, y - .17 * h, w * .84, .50 * h, .03 * h, "#161A25", a, EDGE, .02)
    P_ = [[(x + (l - 1.5) * w * .24, y - .17 * h + (i - (n - 1) / 2) * .098 * h) for i in range(n)] for n, l in _net]
    for l in range(3):
        for i, p in enumerate(P_[l]):
            for j, q in enumerate(P_[l + 1]):
                stroke(c, [p, q], .006 * h, SOFT, .35 * a); f = (t * 1.1 + .37 * i + .21 * j - .3 * l) % 1
                if act > .01 and (i + j + int(t * 1.1 + .37 * i + .21 * j - .3 * l)) % 3 == 0: disc(c, *mixed(p, q, f), .012 * h, GOLD, act * a)
    for l in range(4):
        for i, p in enumerate(P_[l]): b = .5 + .5 * np.sin(2.4 * t - 1.2 * l + 1.7 * i); disc(c, *p, .026 * h, INK, a); disc(c, *p, .026 * h, GOLD, act * b * a)
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
class View:
    """turn 0: at EYE, looking at `aim`. turn 1: at the side, from +x, `far` units away, looking at `aim2`. A point nearer to the first eye is further left from the side."""
    def __init__(self, turn=0., aim=(0, 0, 0), eye=(0, 8, 8), aim2=(0, 1.5, 4.7), far=15.5, side=88., rise=9., f=15.5, at=(0, 0), zoom=1.):
        aim, eye, aim2 = (np.array(q, float) for q in (aim, eye, aim2)); d = eye - aim; D = np.linalg.norm(d); el0 = np.arcsin(d[1] / D); th0 = np.arctan2(d[0], d[2]); s = turn; th = th0 + (np.radians(side) - th0) * s; el = el0 + (np.radians(rise) - el0) * s; D = D + (far - D) * s; self.aim = aim + (aim2 - aim) * s
        self.eye = self.aim + D * np.array([np.sin(th) * np.cos(el), np.sin(el), np.cos(th) * np.cos(el)]); w = self.aim - self.eye; self.w = w / np.linalg.norm(w); u = np.cross(self.w, [0, 1, 0]); self.u = u / np.linalg.norm(u); self.v = np.cross(self.u, self.w); self.f, self.at, self.zoom = f * zoom, np.array(at, float), zoom
    def __call__(self, p):
        """Screen x, y, and the size of one unit there."""
        q = np.array(p, float) - self.eye; z = max(q @ self.w, .3); k = self.f / z; return self.at[0] + k * (q @ self.u), self.at[1] + k * (q @ self.v), k
    def far(self, p): return float((np.array(p, float) - self.eye) @ self.w)


def bars_page(c, x, y, w, h, rows, a=1., paper=PAPER, bar_="#8D8675", seed=1, cols=None, shown=1.):
    """A lit page with grey bars for text. cols: colour of a row, by number."""
    if a < .01: return
    box(c, x + .07, y - .07, w, h, .05, "#000000", .35 * a); box(c, x, y, w, h, .05, paper, a); g = np.random.default_rng(seed).uniform(.78, 1, rows); pitch = h * .86 / rows
    for k in range(rows):
        f = float(np.clip(shown * rows - k, 0, 1))
        if f > 0: X0 = x - w * .43; Y = y + h * .43 - pitch * (k + .5); L = w * .86 * g[k] * (.55 if k == rows - 1 else 1) * f; stroke(c, [(X0, Y), (X0 + L, Y)], pitch * .46, (cols or {}).get(k, bar_), a)
def bubble(c, x, y, w, h, left=True, color="#39435C", a=1., rows=2, bars_=INK):
    if a < .01: return
    box(c, x, y, w, h, .2, color, a); s = -1 if left else 1; ink(c, color, a); c.move_to(x + s * (w / 2 - .35), y - h / 2 + .02); c.line_to(x + s * (w / 2 + .12), y - h / 2 - .28); c.line_to(x + s * (w / 2 - .75), y - h / 2 + .02); c.close_path(); c.fill()
    for k in range(rows): Y = y + h * .5 - h * (k + .5) / rows; q = w * (.78 if k < rows - 1 else .5); stroke(c, [(x - w * .39, Y), (x - w * .39 + q, Y)], h / rows * .26, bars_, .85 * a)
def person(c, x, y, s=1., color="#8792AB", a=1.):
    if a < .01: return
    disc(c, x, y + .98 * s, .31 * s, color, a); ink(c, color, a); c.move_to(x - .62 * s, y); c.curve_to(x - .62 * s, y + .85 * s, x + .62 * s, y + .85 * s, x + .62 * s, y); c.close_path(); c.fill()


class Story(VoiceScene):
    """The scenes of this video. self.w("a1", 3.4) waits until 3.4 seconds into that line."""
    def w(self, line, s=0.): self.until(self.T[line] + s)
    def rest(self, line, s=0., least=.3): return max(least, self.T[line] + s - self.renderer.time)

# ---------------------------------------------------------------- data
_csv = lambda f: np.array([[float(q) for q in r.split(",")[:2]] for r in (DATA / f).read_text().split()[1:]])
LEN, AIME, WAIT = _csv("length.csv"), _csv("aime.csv"), _csv("wait.csv"); LEN = LEN[LEN[:, 0].argsort()]
length = lambda s: float(np.interp(s, *LEN.T)); score = lambda s: float(np.interp(s, *AIME.T))

# ---------------------------------------------------------------- the floor of 22 pages
PW, PD, DX, DZ = 1.10, 1.52, 1.27, 1.74
def spot(n): return np.array([(((n - 1) % 11) - 5) * DX, 0., ((n - 1) // 11 - .5) * DZ])
def deck_view(at=(0, -1.62), f=11., eye=(0, 10., 6.2), aim=(0, 0, 0)): return View(0., aim=aim, eye=eye, f=f, at=at)
_ROWS = [np.random.default_rng(40 + n).uniform(.72, 1, 11) for n in range(23)]
def page3(c, V, p, n, lit=1., a=1., hot=0., rows=True, w=PW, d=PD):
    """One page lying at p. hot turns it gold."""
    if a < .01: return
    P = lambda x, z, y=0.: V((p[0] + x, p[1] + y, p[2] + z))[:2]; q = [P(-w / 2, -d / 2), P(w / 2, -d / 2), P(w / 2, d / 2), P(-w / 2, d / 2)]; k = V(p)[2]
    base = mixed(rgb("#4B4A4C"), rgb(PAPER), lit); base = mixed(base, rgb("#FFF0B0"), .8 * hot); low = [P(x, d / 2, y) for x, y in ((-w / 2, 0), (w / 2, 0), (w / 2, -.07), (-w / 2, -.07))]
    if hot > .01: x, y = P(0, 0); before_glow(c, x, y, 1.9 * k * w, hot * a)
    def fill(pts, col, al): c.move_to(*pts[0]); [c.line_to(*r) for r in pts[1:]]; c.close_path(); ink(c, col, al); c.fill()
    fill(low, base * .45, a); fill(q, base, a)
    if rows:
        for r in range(11): z = -d * .40 + d * .80 * r / 10; stroke(c, [P(-w * .40, z), P(-w * .40 + w * .80 * _ROWS[n][r] * (1 if r % 5 != 4 else .5), z)], .034 * k * w / PW, mixed(rgb("#2E2F35"), rgb("#8D8675"), lit), a)
def before_glow(c, x, y, r, a): glow(c, x, y, r, "#E9BE52", .5 * a)
class Deck(Painted):
    """The pages, and what a scene paints on top of them. hot: {page: name of the dial}. up: how many pages lie there yet (0 to 22), lit: their light, px, py: the camera's shift."""
    def __init__(self, more=None, hot=None, at=(0, -1.62), **v):
        self.more, self.hot, self.at = more, hot or {}, at; super().__init__(Deck.paint, z=-4, **(dict(a=0., up=22., lit=1., px=0., py=0., wave=0.) | v))
    @property
    def view(self): return deck_view((self.at[0] + self["px"], self.at[1] + self["py"]))
    def at_page(self, n, dx=0., dz=0.): p = spot(n) + [dx, 0, dz]; return A(*self.view(p)[:2])
    def paint(self, c, v):
        V, a, t = self.view, v["a"], self.time
        if a < .005: return
        x, y, k = V((0, 0, 0)); c.save(); c.translate(x, y - .2); c.scale(1, .28); glow(c, 0, 0, 8.6, "#59617A", .34 * a); c.restore()
        for n in range(1, 23):
            f = sm(v["up"] - n + 1)
            if f < .01: continue
            p = spot(n) + [0, 2.6 * (1 - f), 0]; w = .10 * np.sin(1.1 * t - .55 * ((n - 1) % 11) + 1.4 * ((n - 1) // 11)); h = v[self.hot[n]] if n in self.hot else 0.; scan = v["wave"] * np.exp(-(((n - 1) % 11 - (5 + 5.6 * np.sin(1.15 * t))) / 1.2) ** 2)
            page3(c, V, p, n, float(np.clip(v["lit"] * (.82 + w) + .5 * scan * v["lit"] + h, 0, 1.12)), a * f, h)
        if self.more: self.more(self, c, v)


# ---------------------------------------------------------------- the headlines, as plain cards drawn by us
CARDS = {1: ("DeepSeek “said it spent only", "$5.6 million", "developing its model”", "AFP, in Fortune · 27 January 2025"), 2: ("“having an", "‘aha moment’", "on its own during training”", "BGR · 27 January 2025"), 3: ("“cost just", "$294,000", "to train”", "Reuters · 18 September 2025")}
CX = {1: -4.55, 2: 0., 3: 4.55}; CW, CH = 4.25, 2.12
def card(k, x=None, y=2.3, z=1.):
    s0, s1, s2, src = CARDS[k]; g = VGroup(RoundedRectangle(width=CW, height=CH, corner_radius=.09, stroke_width=0, fill_color="#000000", fill_opacity=.4).shift([.07, -.08, 0]), RoundedRectangle(width=CW, height=CH, corner_radius=.09, stroke_width=0, fill_color="#EFEBE0", fill_opacity=1), label(s0, 0, .62, 20.5, PENCIL), label(s1, 0, -.02, 43, PENCIL, "BOLD"), label(s2, 0, -.42, 20.5, PENCIL), Line([-1.9, -.62, 0], [1.9, -.62, 0], stroke_width=1.5, color="#8D8675"), label(src, 0, -.89, 17.5, "#4B4A4C"))
    return g.scale(z).move_to([CX[k] if x is None else x, y, 0]).set_z_index(10)
def foot(m): return m[1].get_bottom() + [0, .03, 0]                 # where the thread is tied on
def thread(c, p, q, a=1., t=0., slack=.25, w=.085): cord(c, p, q, slack + .05 * np.sin(1.7 * t + p[0]), a, w, t); disc(c, p[0], p[1], .11 * min(1, a * 2), "#8D6E3A", a)
def reach(p, q, f): p, q = np.array(p[:2], float), np.array(q[:2], float); return p + (q - p) * sm(f)        # the loose end on its way from p to q


# ---------------------------------------------------------------- a thread that runs off the last page, t from 0 to 3, to another paper lying at x = FAR
FAR = 14.6
def run_off(m, c, v):
    V, t = m.view, m.time; p = foot(m.card)
    if v["old"] > .01:           # the older paper: one big page further to the right
        q = V((FAR, 0, 0)); page3(c, V, np.array([FAR, 0, 0]), 7, 1., v["old"], .75 * v["hit"], w=3.1, d=4.2)
    if v["t"] < .01: return
    f = v["t"]                    # 0 to 1: down to the pages. 1 to 2: across them and off the edge. 2 to 3: to the older paper
    way = [(-2 * DX, .05, 0), (0, .05, .5), (3.6 * DX, .05, .4), (5.9 * DX, .05, .75), (FAR - 2.4, -.9, 1.1), (FAR - .5, .05, .1)]; at = np.interp(f, (0, 1, 1.5, 2, 2.5, 3), range(6)); w0 = np.array([np.interp(at, range(6), [q[i] for q in way]) for i in range(3)]); tip = V(w0)[:2]
    if f <= 1: thread(c, p, reach(p, V(way[0]), f), 1., t, .45); return
    n = 60; s = np.linspace(0, at, n); P = [V([np.interp(z, range(6), [q[i] for q in way]) for i in range(3)])[:2] for z in s]; k = 0; cord(c, p, P[0], .35 + .04 * np.sin(1.5 * t), 1., .085, t)
    stroke(c, P, .20, ROPE, .16); stroke(c, P, .085, "#8D6E3A", 1.); stroke(c, P, .06, ROPE, 1.); light(c, *tip, .09, GOLD, .9)


# ---------------------------------------------------------------- the pipes
def pipe(c, x, y0, w, h, a=1., lit=0., cut=0.):
    """One organ pipe: a lit cylinder with a mouth near its foot."""
    if a < .01 or h < .01: return
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); hi = mixed(rgb("#DCE4F4"), rgb("#FFF3C4"), lit); lo = mixed(rgb("#3B4356"), rgb("#7A6330"), lit)
    for s, m in ((0, .1), (.28, 1.), (.55, .45), (1, 0.)): g.add_color_stop_rgba(s, *mixed(lo, hi, m), a)
    c.set_source(g); c.rectangle(x - w / 2, y0, w, h); c.fill(); c.save(); c.translate(x, y0 + h); c.scale(w / 2, w * .16); disc(c, 0, 0, 1, mixed(lo, hi, .25), a); c.restore()
    if h > .30: m = min(.18, .3 * h); ink(c, "#12141C", .9 * a); c.move_to(x - w * .32, y0 + m); c.line_to(x + w * .32, y0 + m); c.line_to(x, y0 + m + w * .55); c.close_path(); c.fill()
class Organ:
    """Where things are: step s0 to s1 between x0 and x1, floor at y0, `unit` = height of 10,000 tokens."""
    def __init__(self, s1=8400., x0=-6.2, x1=6.2, y0=-2.75, unit=4.4, n=56, s0=0.): self.s0, self.s1, self.x0, self.x1, self.y0, self.unit, self.n = s0, s1, x0, x1, y0, unit, n
    def x(self, s): return self.x0 + (self.x1 - self.x0) * (s - self.s0) / (self.s1 - self.s0)
    def y(self, tok): return self.y0 + self.unit * tok / 1e4
    def steps(self): d = (self.s1 - self.s0) / self.n; return self.s0 + d * (np.arange(self.n) + .5)
    def paint(self, c, a=1., upto=1e9, t=0., wave=0., dim=None, first=False):
        d = (self.x1 - self.x0) / self.n
        for i, s in enumerate(self.steps()):
            f = sm((upto - s) / 500 + .5) if not (first and i == 0) else 1.
            if f < .01: continue
            lit = wave * np.exp(-(((i / self.n - (t * .23) % 1.3) / .06) ** 2)); al = a * (1 if dim is None else dim(s)); pipe(c, self.x(s), self.y0, d * .90, max(.02, (self.y(length(s)) - self.y0) * f), al, lit)
        box(c, (self.x0 + self.x1) / 2, self.y0 - .09, self.x1 - self.x0 + .3, .18, .05, "#4B5162", a)
def beads(c, x, y, upto=1e9, a=1., r=.075, color=INK, lo=0., glow_=.5):
    """The exam scores as beads on a wire. x(step), y(share)."""
    P = [(x(s), y(v)) for s, v in AIME if lo <= s <= upto]
    if a < .01 or not P: return
    if len(P) > 1: stroke(c, P, .075, BG, .8 * a); stroke(c, P, .035, color, .8 * a)
    for p in P: disc(c, *p, r * 1.4, BG, a); disc(c, *p, r, color, a)
    glow(c, *P[-1], r * 5, color, glow_ * a); disc(c, *P[-1], r * 1.25, color, a)


# ---------------------------------------------------------------- the base model, closed
def poly(c, pts, col, a=1.): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); ink(c, col, a); c.fill()
def crate(c, x, y, s=1., a=1., t=0., glow_=.5):
    """A riveted steel box, 2 s wide and 2 s high, without a window. A little light comes through the seams."""
    if a < .01: return
    d = .42 * s; w = h = s; glow(c, x + .1 * s, y, 2.6 * s, "#8792AB", .30 * a); c.save(); c.translate(x + .15 * s, y - h); c.scale(1, .12); disc(c, 0, 0, 1.35 * s, "#05060A", .8 * a); c.restore()
    poly(c, [(x - w, y + h), (x - w + d, y + h + d * .62), (x + w + d, y + h + d * .62), (x + w, y + h)], "#6B7690", a); poly(c, [(x + w, y + h), (x + w + d, y + h + d * .62), (x + w + d, y - h + d * .62), (x + w, y - h)], "#262C3B", a)
    g = cairo.LinearGradient(0, y - h, 0, y + h); g.add_color_stop_rgba(0, *rgb("#363E52"), a); g.add_color_stop_rgba(1, *rgb("#515C76"), a); c.set_source(g); c.rectangle(x - w, y - h, 2 * w, 2 * h); c.fill()
    b = .16 * s
    for X, Y, W_, H_ in ((x, y + h - b / 2, 2 * w, b), (x, y - h + b / 2, 2 * w, b), (x - w + b / 2, y, b, 2 * h), (x + w - b / 2, y, b, 2 * h)): rect(c, X - W_ / 2, Y - H_ / 2, W_, H_, "#7E8AA6", a)
    q = glow_ * (.75 + .25 * np.sin(1.6 * t)); stroke(c, [(x - w + b, y + h - b), (x + w - b, y + h - b), (x + w - b, y - h + b), (x - w + b, y - h + b), (x - w + b, y + h - b)], .035 * s, "#FFFBEA", q * a)
    for i in (-1, 1):
        for j in (-1, 0, 1): disc(c, x + i * (w - b / 2), y + j * (h - b / 2), .045 * s, "#D3DBEA", a)


def score_y(p, y0=-2.75, h=6.1): return y0 + h * p
def next_card(s, size=72): return VGroup(label("Next", 0, .95, 36, SOFT), label(s, 0, -.35, size, INK, "BOLD")).set_z_index(26)
def quote(rows, x, y, size=40, gap=.72, color=INK, weight="SEMIBOLD"): t = typed(rows, 0, y, size, gap, color, weight); return t.shift([x - t.get_center()[0], 0, 0]).set_z_index(12)
