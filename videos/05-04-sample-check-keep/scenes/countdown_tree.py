"""The Countdown tree of 5.4 to 5.8: make 22 from 3, 5 and 7. 27 leaves, one golden, and the thickness of a branch is its probability.

    from countdown_tree import *                       # needs only tools/style.py. From another video: put this folder on sys.path first
    t = Tree(grow=2.); self.add(t, *t.labels())        # the whole tree, all 27 paths equally likely
    self.play(t.policy(tickets(5)))                    # any 27 numbers that add up to 1, or tickets(wins) from sample, check, keep
    self.play(t.to("gold", 1.))                        # see `Tree` for all the dials
    t.shoot(when, .8, leaf)                            # a ball climbs to that leaf; `when` on the picture's clock, t.time
    t.leaf(6), t.node(2), t.on(6, 1.4)                 # points to attach things to. They follow the policy

Leaves are numbered 0 to 26 from left to right, and WIN = 6. First moves (nodes) 0 to 8, and the best one is 2.
Room: every leaf owns a slot as wide as a fixed gap plus its own thickness, so the leaves make way when one grows, and no branch
ever covers its neighbour, whatever the policy. Thin twigs are never drawn thinner than MIN, so below about 1.5% thickness stops being exact.
"""
import pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = [p for p in [str(pathlib.Path(__file__).resolve().parents[3] / "tools")] if p not in sys.path]
from style import *

MOVES = [f"{b}{s}{a}" for a, b in ((3, 5), (3, 7), (5, 7)) for s in "+−×"]; STATES = ["8 7", "2 7", "15 7", "10 5", "4 5", "21 5", "12 3", "2 3", "35 3"]
LEAVES = [15, 1, 56, 9, 5, 14, 22, 8, 105, 15, 5, 50, 9, 1, 20, 26, 16, 105, 15, 9, 36, 5, 1, 6, 38, 32, 105]; WIN = 6
W, WIDE, MIN = 1.25, 13.3, .032            # the trunk's width, the crown's width, the thinnest twig
Y0, YT, Y1, Y2 = -2.95, -2.35, .05, 2.45   # foot of the trunk, first fork, nodes, leaves
UNIFORM = np.full(27, 1 / 27)
SOFT, NODE, EDGE, PANEL = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017"; TEAM = ThreadPoolExecutor(3)
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))


def tickets(wins):
    """The policy after so many wins, when each adds one strand to the winning path (5.4)."""
    p = np.ones(27); p[WIN] += wins; return p / p.sum()


# ---------------------------------------------------------------- painting with cairo (as in 3.4 and 5.2)
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.arc(x, y, r, 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def cross(c, x, y, r, a=1., w=.05): stroke(c, [(x - r, y - r), (x + r, y + r)], w, WRONG, a); stroke(c, [(x - r, y + r), (x + r, y - r)], w, WRONG, a)
def tick(c, x, y, r, a=1., w=.06, color=GOLD): stroke(c, [(x - r, y), (x - .3 * r, y - .8 * r), (x + r, y + .9 * r)], w, color, a)


class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). fn(m, c, v) paints on a cairo context whose y runs upwards."""
    def __init__(self, fn, live=True, start=0., z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = start, None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; v = {k: t.get_value() for k, t in self.v.items()}; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, v); s.flush()
        a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- where everything is, for any policy
_s = np.linspace(0, 1, 30); _S = _s ** 2 * (3 - 2 * _s); _D = 6 * _s * (1 - _s)
def layout(p):
    """Middles and half-widths of all strands, from left to right. A strand is the share of one leaf."""
    s0 = (WIDE - W) / 27; own = W * p; slot = s0 + own; left = np.r_[0, slot.cumsum()] - WIDE / 2; q = p.reshape(9, 3).sum(1); c = np.r_[0, own.cumsum()] - W / 2
    leaf = (left[:-1] + left[1:]) / 2; node = (left[0:27:3] + left[3:28:3]) / 2; root = (c[0:27:3] + c[3:28:3]) / 2      # middles of each node's share of the trunk
    lo = c[:-1] - np.repeat(root, 3); return dict(s0=s0, own=own, q=q * W, leaf=leaf, node=node, root=root, lo=lo, hi=lo + own)


def edges(L, j, stage, u=1.):
    """Left and right edge of strand j along the lower (0) or upper (1) half of the tree, up to the share u."""
    i = j // 3; n = max(2, int(30 * u)); s, S, D = (np.interp(np.linspace(0, u, n), _s, q) for q in (_s, _S, _D)); min_ = lambda h, on: np.maximum(h, MIN / 2 * min(1., on * 1500))
    if stage == 0: x0, x1, y0, y1, h, gap, on = L["root"][i], L["node"][i], YT, Y1, L["q"][i] / 2, 3 * L["s0"], L["q"][i]
    else: x0, x1, y0, y1, h, gap, on = L["node"][i] + (L["lo"][j] + L["hi"][j]) / 2 * _full(L, i), L["leaf"][j], Y1, Y2, L["own"][j] / 2, L["s0"], L["own"][j]
    x = x0 + (x1 - x0) * S; wide = np.sqrt(1 + ((x1 - x0) * D / (y1 - y0)) ** 2); room = .55 * gap * S      # as thick as it should look on a slope, if there's room
    g = np.maximum(h, min_(h, on) * (S if stage == 0 else 1)); more = g * (wide - 1); H = g + more * room / (more + room + 1e-9); y = y0 + (y1 - y0) * s
    if stage == 1: return x - H, x + H, y
    k = H / max(h, 1e-9); return x + L["lo"][j] * k, x + L["hi"][j] * k, y
def _full(L, i): return max(1., MIN / max(L["q"][i], 1e-9)) if L["q"][i] > 1e-6 else 1.


class Tree(Painted):
    """Dials, all from 0 to 1 unless noted:
        a       how visible it is             grow    0 to 2: first the nine branches, then the twigs, in a wave from the left
        gold    the winning path in gold      dim     how far everything but the winning path steps back
        strands thin lines between the strands, for close-ups      leaves  the dots at the ends
        path    lights one path: `lit` says which leaf, `path` how strongly (white halo; WRONG at its end if it isn't the winner)"""
    def __init__(self, policy=UNIFORM, extra=None, z=-3, **v):
        self.p0 = self.p1 = np.array(policy, float); self.shots, self.lit, self.extra = [], 2, extra
        super().__init__(Tree.paint, z=z, **(dict(mix=1., a=1., grow=2., gold=0., dim=0., strands=0., leaves=1., path=0.) | v))
    @property
    def p(self): m = self["mix"] if hasattr(self, "v") else 1.; return self.p0 + (self.p1 - self.p0) * m
    @property
    def L(self): return layout(self.p)
    def policy(self, p, **a):
        """Animate to another policy."""
        self.p0, self.p1 = self.p, np.array(p, float); self.v["mix"].set_value(0); return self.to("mix", 1., **a)
    def node(self, i): return A(self.L["node"][i], Y1)
    def leaf(self, j): return A(self.L["leaf"][j], Y2)
    def on(self, j, u, L=None):
        """A point on the way to leaf j: u = -0.25 at the foot, 0 at the first fork, 1 at the node, 2 at the leaf."""
        L = L or self.L; mid = (L["lo"][j] + L["hi"][j]) / 2; x0 = L["root"][j // 3] + mid
        if u <= 0: return A(x0, YT + 4 * u * (YT - Y0))
        k = 0 if u <= 1 else 1; a, b, y = edges(L, j, k); f = u - k; return A(np.interp(f, _s, (a + b) / 2), np.interp(f, _s, y))
    def shoot(self, when, seconds, leaf): self.shots.append((when, seconds, leaf)); return self

    def paint(self, c, v):
        a, g = v["a"], v["grow"]
        if a < .004: return
        L = self.L; white = rgb("#E8EBF3"); gold = rgb("#FFDF6B"); order = [j for j in range(27) if j != WIN] + [WIN]
        def poly(l, r, y): c.move_to(l[0], y[0]); [c.line_to(q, w) for q, w in zip(l[1:], y[1:])]; [c.line_to(q, w) for q, w in zip(r[::-1], y[::-1])]; c.close_path(); c.fill()
        grown = lambda i, n, k: float(np.clip((g - k) * 1.7 - .7 * i / n, 0, 1))
        for j in order:
            if L["own"][j] < 1e-6: continue
            i, win = j // 3, j == WIN; col = white + (gold - white) * (v["gold"] if win else 0); al = a * (1 if win else 1 - .78 * v["dim"]); x = L["root"][i]
            e = .004                                                          # neighbours overlap by a hair, so that no seam shows
            if win and v["gold"] > .02: ink(c, GOLD, .13 * v["gold"] * a); [(lambda l, r, y: poly(l - .09, r + .09, y))(*edges(L, j, k)) for k in (0, 1) if g > k + .99]
            ink(c, col, al); c.rectangle(x + L["lo"][j] - e, Y0, L["own"][j] + 2 * e, YT - Y0 + .01); c.fill()
            if (u := grown(i, 9, 0)) > .01: l, r, y = edges(L, j, 0, u); poly(l - e, r + e, y)
            if (u := grown(j, 27, 1)) > .01: poly(*edges(L, j, 1, u))
            if (f := grown(j, 27, 1) * v["leaves"]) > .9:
                x, y = L["leaf"][j], Y2; wide = L["own"][j] / 2
                if wide > .15: ink(c, col, al); c.save(); c.translate(x, y); c.scale(wide, .18); c.arc(0, 0, 1, 0, np.pi); c.restore(); c.fill(); continue
                glow(c, x, y, .42 if win and v["gold"] > .5 else .22, GOLD if win and v["gold"] > .5 else INK, .5 * al); disc(c, x, y, .10 + (.05 * v["gold"] if win else 0), col, al)
        if v["strands"] > .01:
            for j in range(1, 27):
                if j % 3: l, r, y = edges(L, j, 0); stroke(c, list(zip(l, y)), .010, BG, .8 * v["strands"] * a)
                x = L["root"][j // 3] + L["lo"][j]; stroke(c, [(x, Y0), (x, YT)], .010, BG, .8 * v["strands"] * a)
        if v["path"] > .01:
            j = self.lit; pts = [self.on(j, u, L)[:2] for u in np.linspace(-.25, 2, 60)]; stroke(c, pts, .20, INK, .22 * v["path"] * a); stroke(c, pts, .075, INK, v["path"] * a)
        now = self.time
        for t0, d, j in self.shots:
            if not 0 <= (q := now - t0) < d + .7: continue
            if q < d:
                u = -.25 + 2.25 * (q / d) ** .9
                for k in range(7): x, y, _ = self.on(j, max(-.25, u - .035 * k), L); disc(c, x, y, .10 * (1 - k / 8), GOLD, .5 * (1 - k / 7) * a)
                x, y, _ = self.on(j, u, L); glow(c, x, y, .42, GOLD, .7 * a); disc(c, x, y, .165, BG, .9 * a); disc(c, x, y, .125, "#FFFBEA" if j == WIN and v["gold"] > .5 else GOLD, a)
            else:
                f = 1 - (q - d) / .7; x, y, _ = self.on(j, 2, L)
                if j == WIN: glow(c, x, y, .6 + 1.0 * (1 - f), GOLD, .9 * f * a); ink(c, GOLD, f * a); c.set_line_width(.06); c.arc(x, y, .2 + .9 * (1 - f), 0, 7); c.stroke()
                else: cross(c, x, y, .13, f * a, .055)
        if self.extra: self.extra(self, c, v)

    # ---- labels. Each follows its leaf or branch by itself
    def follow(self, m, where):
        m.add_updater(lambda q: q.set_x(where(self.L))); return m.update()
    def numbers(self, size=44, secret=False):
        """The 27 numbers over the leaves, at two heights so that they stay large. The winner is gold and largest, unless it's still a secret."""
        out = VGroup()
        for j, n in enumerate(LEAVES):
            gold = j == WIN and not secret; m = label(str(n), 0, (2.74 if gold else 2.76) if j % 2 == 0 else 3.36, *((56, GOLD, "BOLD") if gold else (size if n < 100 else .82 * size, INK, "SEMIBOLD"))); out.add(self.follow(m, lambda L, j=j, d=-.10 * gold: L["leaf"][j] + d))
        return out.set_z_index(4)
    def plates(self, texts=MOVES, size=38, best=False):
        """A plate on every node, with the first move (MOVES) or the numbers left over (STATES)."""
        out = VGroup()
        for i, s in enumerate(texts):
            col = GOLD if best and i == 2 else INK; t = VGroup(*[label(w, 0, 0, size, col) for w in s.split()]).arrange(RIGHT, buff=.20); b = RoundedRectangle(width=t.width + .24, height=.60, corner_radius=.12, stroke_color=col if best and i == 2 else EDGE, stroke_width=2, fill_color=NODE, fill_opacity=1); out.add(self.follow(VGroup(b, t.move_to(b)).shift(UP * Y1), lambda L, i=i: L["node"][i]))
        return out.set_z_index(5)
    def tiles(self, ns=(3, 5, 7), y=-3.3): return VGroup(*[big(n, x, y, .74) for n, x in zip(ns, (-.92, 0, .92))]).set_z_index(6)
    def labels(self): return self.numbers(), self.plates(), self.tiles()


def big(n, x, y, h=1.6, color=INK):
    """A number on a tile."""
    t = words(str(n), 26 * h / .62, color, "BOLD"); return VGroup(RoundedRectangle(width=max(h, t.width + .35 * h), height=h, corner_radius=.16 * h, stroke_color=color, stroke_width=2 + 1.6 * h, fill_color=NODE, fill_opacity=1), t).move_to([x, y, 0])


class Show(Scene):
    """Still frames for a check:  manim -s countdown_tree.py Show"""
    def construct(self):
        import os; w = float(os.environ.get("WINS", 0)); t = Tree(tickets(w), gold=1., dim=float(os.environ.get("DIM", 0)), strands=float(os.environ.get("STR", 0))); t.shoot(-.5, 1., 20); self.add(t, *t.labels())
