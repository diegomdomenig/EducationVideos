"""Tells iCloud to skip this project's working files: drafts, single scenes, frame sheets and installed tools.  python tools/icloud.py [--list] [path ...]

Finished videos, code and voice recordings keep syncing. Nothing is moved or deleted on this computer; a mark on each item is all there is.
New files start without the mark, so cloud.py and build.sh run this again. To undo it for an item:  xattr -d 'com.apple.fileprovider.ignore#P' <item>
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]; MEDIA = ROOT / "media"; MARK = "com.apple.fileprovider.ignore#P"
SOUND = {".wav", ".mp3", ".flac", ".m4a", ".aac"}
KEEP = {"finished", "voice", "voice-samples", "voice-test", "voice-4.3-repair", "music-options"}


def working():
    """The items to skip. A video's folder itself stays, because its narration files do."""
    yield from (p for p in ROOT.glob(".venv*") if p.is_dir())
    for p in MEDIA.iterdir() if MEDIA.exists() else []:
        if p.name in KEEP or p.is_symlink(): continue
        inside = [p] if not (p.is_dir() and (ROOT / "videos" / p.name).is_dir()) else list(p.iterdir())
        for q in inside:
            if q.is_symlink() or q.name == ".DS_Store" or q.suffix.lower() in SOUND: continue
            if q.is_dir() and any(f.suffix.lower() in SOUND for f in q.rglob("*")): print(f"left alone, it holds recordings: {q.relative_to(ROOT)}"); continue
            yield q


if __name__ == "__main__":
    if sys.platform != "darwin": sys.exit()
    args = [a for a in sys.argv[1:] if a != "--list"]; items = [str(p) for p in working()]
    if args: items = [i for i in items if any(pathlib.Path(a).resolve() in (pathlib.Path(i), *pathlib.Path(i).parents) for a in args)]
    if "--list" in sys.argv: print("\n".join(items)); sys.exit()
    for i in range(0, len(items), 200): subprocess.run(["xattr", "-w", MARK, "1", *items[i:i + 200]], stderr=subprocess.DEVNULL)      # a file that vanished meanwhile is fine
    print(f"iCloud skips {len(items)} working items")
