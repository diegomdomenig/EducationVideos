"""Lets a machine without our font draw our scenes: Manim turns text into shape files and reuses any that exist.

    python tools/shapes.py collect <folder> scene.py Class [fps]     # here: walk through the scene without drawing, saving every text shape
    python tools/shapes.py <manim arguments>                         # there: run manim, but stop if a shape is missing instead of using another font
"""
import sys


def missing(*a, **k): raise SystemExit(f"TEXT SHAPE MISSING, nothing drawn: {[x for x in a if isinstance(x, str)][-1][:80]!r}")


if __name__ == "__main__":
    from manim.__main__ import main
    if sys.argv[1] == "collect":
        from manim.camera.camera import Camera
        Camera.capture_mobjects = lambda *a, **k: None        # updaters still run, so counters pass through every value they show
        from manim.mobject.types.image_mobject import AbstractImageMobject
        AbstractImageMobject.update = lambda self, *a, **k: self        # painted pictures hold no text, and painting them takes most of the time
        folder, scene, cls = sys.argv[2:5]; fps = sys.argv[5] if len(sys.argv) > 5 else "30"
        sys.argv = ["manim", "render", "--dry_run", "-r", "1920,1080", "--fps", fps, "--disable_caching", "-v", "ERROR", "--progress_bar", "none", "--media_dir", folder, scene, cls]
    else:
        import manimpango, manim.mobject.text.text_mobject as t, manim.utils.tex_file_writing as x
        manimpango.text2svg = missing; t.MarkupUtils.text2svg = missing; x.compile_tex = missing
    main()
