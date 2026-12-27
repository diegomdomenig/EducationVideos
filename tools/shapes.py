"""Lets a machine without our font draw our scenes: Manim turns text into shape files and reuses any that exist.

    python tools/shapes.py collect <folder> scene.py Class [fps]     # here: go through the scene without drawing, saving every text shape
    python tools/shapes.py <manim arguments>                         # there: run manim, but stop if a shape is missing instead of using another font
"""
import pathlib, re, sys


STEP = 8        # frames between two looks at an animation in which no text changes


def walk():
    """Walk through animations in large steps, and frame by frame wherever text changes, such as a counter. Drawing nothing and skipping the frames between
    makes this many times faster than a full walk. If a shape is missed after all, the scene stops when it's drawn, and cloud.py asks for a full walk (FULL_WALK) next time."""
    import os
    from manim import Scene
    from manim.mobject.text.text_mobject import MarkupText, Text
    now = []      # the texts asked for at the frame being looked at
    for c in (Text, MarkupText):
        def noted(self, *a, _was=c._text2svg, **k): name = _was(self, *a, **k); now.append(str(name)); return name
        c._text2svg = noted
    normal = Scene.play_internal

    def play_internal(self, skip_rendering=False):
        if self.stop_condition is not None or os.environ.get("FULL_WALK"): return normal(self, skip_rendering)
        self.duration = self.get_run_time(self.animations); self.time_progression = self._get_animation_time_progression(self.animations, self.duration); times = list(self.time_progression); self.time_progression.close()
        n, last, busy, i, clock = len(times), -1, False, 0, [self.renderer.time]; at = lambda k: setattr(self.renderer, "time", clock[k]); now.clear()
        for _ in times: clock.append(clock[-1] + 1 * (1 / self.camera.frame_rate))        # added up step by step, as Manim does: a rounding difference can shift a wait by a frame

        def again(k): self.last_t = times[k]; at(k); self.update_to_time(times[k])        # look at a frame without letting time pass
        while i < n:
            before = list(now); now.clear(); at(i); self.update_to_time(times[i])
            if now != before and i > 0 and not busy:                                       # also when every text was seen earlier: a counter can run back over old values
                busy = True
                if i - last > 1: [again(k) for k in range(last + 1, i)]; again(i)
            last = i; i = n if i == n - 1 else min(i + (1 if busy else STEP), n - 1)
        at(n)
        for a in self.animations: a.finish(); a.clean_up_from_scene(self)
        self.update_mobjects(0); self.renderer.static_image = None
    Scene.play_internal = play_internal


def missing(*a, **k): raise SystemExit(f"TEXT SHAPE MISSING, nothing drawn: {[x for x in a if isinstance(x, str)][-1][:80]!r}")


def fit(svg, n):
    """The same drawing with n visible letters: the last ones are left out, or the last one is repeated."""
    drawn = {i for i, body in re.findall(r'<g id="(glyph-[\w-]+)">(.*?)</g>', svg, re.S) if re.search(r'<path d="[^"]', body)}
    uses = [m for m in re.finditer(r'<use xlink:href="#(glyph-[\w-]+)" x="([\d.-]+)"[^>]*/>\n?', svg) if m[1] in drawn]
    if not uses or len(uses) == n: return svg
    if len(uses) > n:
        for m in reversed(uses[n:]): svg = svg[:m.start()] + svg[m.end():]
        return svg
    a = uses[-1]; x = float(a[2]); step = x - float(uses[-2][2]) if len(uses) > 1 else 10.; more = "".join(a[0].replace(f'x="{a[2]}"', f'x="{x + step * k:.3f}"', 1) for k in range(1, n - len(uses) + 1))
    return svg[:a.end()] + more + svg[a.end():]


def lenient():
    """For drafts. They run at 10 frames a second and the shapes were collected at 30, so a counter can land on a value nobody collected.
    Such a text borrows the shapes of the last text of the same or the nearest length, with letters left out or repeated so that the number is right.
    Final renders never do this: they stop."""
    import os, shutil
    from manim.mobject.text.text_mobject import MarkupText, Text
    last = {}; current = []; size = lambda m: len("".join(m.text.split()))
    for c in (Text, MarkupText):
        def noted(self, *a, _was=c._text2svg, **k): current[:] = [self]; name = _was(self, *a, **k); last[size(self)] = str(name); return name
        c._text2svg = noted

    def borrow(*a, **k):
        n = size(current[0]) if current else 0; near = min(last, key=lambda k: (abs(k - n), -k)) if last and n else None; target = next((x for x in a if isinstance(x, (str, os.PathLike)) and str(x).endswith(".svg")), None)
        if not near or not target: return missing(*a, **k)
        print(f"draft: borrowed a shape for {current[0].text!r}"); pathlib.Path(target).write_text(fit(pathlib.Path(last[near]).read_text(), n)); return str(target)
    return borrow


if __name__ == "__main__":
    from manim.__main__ import main
    if sys.argv[1] == "collect":
        from manim.camera.camera import Camera
        Camera.capture_mobjects = lambda *a, **k: None        # updaters still run, so counters pass through every value they show
        from manim.mobject.types.image_mobject import AbstractImageMobject
        AbstractImageMobject.update = lambda self, *a, **k: self        # painted pictures hold no text, and painting them takes most of the time
        walk(); folder, scene, cls = sys.argv[2:5]; fps = sys.argv[5] if len(sys.argv) > 5 else "30"
        sys.argv = ["manim", "render", "--dry_run", "-r", "1920,1080", "--fps", fps, "--disable_caching", "-v", "ERROR", "--progress_bar", "none", "--media_dir", folder, scene, cls]
    else:
        import manimpango, manim.mobject.text.text_mobject as t, manim.utils.tex_file_writing as x
        text = lenient() if sys.argv[sys.argv.index("--fps") + 1:][:1] == ["10"] else missing
        manimpango.text2svg = text; t.MarkupUtils.text2svg = text; x.compile_tex = missing
    main()
