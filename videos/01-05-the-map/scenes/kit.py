"""Pieces shared by the scenes of 1.5: the wheel, the question strip, the rings, answers typed as they are spoken, and discs drawn to scale."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
from city import RINGS, SQUARE

QUESTION = "How many days ago did people first land on the Moon?"
OLD = "The Moon is a very small planet, about the size of Earth. It is about the size of a small island. It is about the size of a small island."
NEW = "As of December 26, 2026, humans first landed on the Moon 20,978 days ago, on July 20, 1969, during NASA’s Apollo 11 mission."
STAGES = ("base model", "feedback", "thinking", "tools"); PANEL, EDGE = "#1B1F2B", "#4A5268"
HEARD = json.loads((DATA / "word_times.json").read_text()) if (DATA / "word_times.json").exists() else {}
A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def tile(s, x, y, color=INK, size=30, h=.72, w=None, fill=PANEL):
    """A word tile, as in 1.1, 1.3 and 1.4."""
    t = label(s, x, y - size * .0034, size, color) if s else VGroup(); w = w or (t.width + .44 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, x, y, size=30, gap=.13, h=.72, gold=(), center=False):
    g = VGroup()
    for s in ws: t = tile(s, 0, y, GOLD if s in gold else INK, size, h); t.shift(RIGHT * (x - t.get_left()[0])); x = t.get_right()[0] + gap; g.add(t)
    return g.shift(LEFT * g.get_center()[0]) if center else g


def card(w, h, x, y, color=EDGE, width=2, fill=PANEL): return RoundedRectangle(width=w, height=h, corner_radius=.16, stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1).move_to([x, y, 0])


def passage(text, x, y, width, size=32, gap=.62, color=INK, gold=()):
    """Words flowing over lines from the left edge x. One part per word."""
    g, cx, row = VGroup(), x, 0; space = size * .0056
    for w in text.split():
        make = lambda: typed([w], 0, y - row * gap, size, 0, GOLD if w in gold else color)[0]; t = make()
        if cx + t.width > x + width: cx, row = x, row + 1; t = make()
        g.add(t.shift(RIGHT * (cx - t.get_left()[0]))); cx += t.width + space
    return g


def spoken(scene, T, keys, n):
    """The moment each of n words is heard, spread evenly where the match is uneven."""
    ts = [T[k] + t for k in keys for _, t in HEARD[scene][k]]; return list(np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(ts)), ts))


def reveal(scene, g, times, before=.08, fade=.14):
    real = [scene.real(t) - before for t in times]
    for w in g: w.set_opacity(0)
    done = set()
    def step(m, dt=0):
        now = scene.renderer.time
        for k, (w, t) in enumerate(zip(g, real)):
            if now >= t and k not in done: w.set_opacity(float(ease(t, t + fade, now))); now > t + fade and done.add(k)
    g.add_updater(step); return g


class Wheel(VGroup):
    """Predict, choose, add, with a light running round, as at the end of 1.4. small: three knots instead of words."""
    def __init__(self, scene, x, y, r=1.5, small=False, speed=1.9):
        super().__init__(); self.speed, self.angle = speed, 0.
        self.rim = Circle(r, stroke_color=EDGE if not small else "#B9C0D0", stroke_width=4 if not small else max(2, r * 9)).move_to([x, y, 0]); self.light = glow_dot([x, y + r, 0], .13 if not small else max(.045, r * .15), GOLD); th = lambda k: PI / 2 - TAU * k / 3
        self.steps = VGroup(*[tile(s, x + r * np.cos(th(k)), y + r * np.sin(th(k)), INK, 24, .60) if not small else Circle(r * .19, stroke_width=0, fill_color="#D6DAE4", fill_opacity=1).move_to([x + r * np.cos(th(k)), y + r * np.sin(th(k)), 0]) for k, s in enumerate(("predict", "choose", "add"))])
        self.add(self.rim, *((self.light, self.steps) if not small else (self.steps, self.light))); self.add_updater(Wheel.turn)

    def turn(self, dt=0):
        self.angle += self.speed * dt; c, r = self.rim.get_center(), self.rim.width / 2; self.light.move_to(c + r * np.array([np.sin(self.angle), np.cos(self.angle), 0]))


def ring(k, x, y, u, color=INK, names=True, lit=False):
    """Ring k (0 to 3) around the wheel, u screen units per unit of the city's plan."""
    a, b = RINGS[k]; g = VGroup(AnnularSector(a * u, b * u, TAU, 0, stroke_width=0, fill_color=GOLD if lit else "#76819B", fill_opacity=.30 if lit else .16).move_arc_center_to([x, y, 0]), Circle((b + .05) * u, stroke_color=GOLD if lit else "#C9CEDB", stroke_width=max(2, 3.6 * u)).move_to([x, y, 0]))
    return g


def rings(scene, n, x, y, u, lit=None):
    """The wheel with its first n rings. lit: the ring that's being talked about."""
    return VGroup(*[ring(k, x, y, u, lit=k == lit) for k in range(n)]), Wheel(scene, x, y, .36 * u, True)


def grow(k, x, y, u, t=1.4):
    """A ring draws itself like a wall going up."""
    g = ring(k, x, y, u, lit=True); g[1].rotate(PI / 2); return g, AnimationGroup(FadeIn(g[0], scale=.8), Create(g[1]), run_time=t)


def corner(scene, k):
    """Small rings at the upper left as a reminder of the stage. Parts: rings, wheel, name."""
    u = .30; x, y = -5.75, 2.75; R, W = rings(scene, k + 1, x, y, u, lit=k); return VGroup(R, W)


def out(scene, *keep, t=.45): scene.play(*[FadeOut(o) for o in scene.mobjects if o not in keep and not isinstance(o, ValueTracker)], run_time=t)
