"""The shared queue for heavy work, so that several videos can be made at once on a small machine.

    python tools/slot.py <full|light> command ...

full:  one at a time (final renders, music).   light: three at a time, or one while a full job runs (drafts, word checks).
A job also waits while memory is short, and stops if the disk is nearly full. draft.sh, render.sh, music.py and words.py queue by themselves.
A lock disappears with its process, so a crash never blocks the queue.
"""
import fcntl, os, pathlib, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]; DIR = ROOT / "media/.queue"; MIN_DISK_GB, MIN_FREE = 10, {"full": 35, "light": 25}


def grab(name, wait):
    f = open(DIR / name, "a")
    try: fcntl.flock(f, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB)); os.set_inheritable(f.fileno(), False); return f
    except BlockingIOError: f.close()


def free_memory():
    hit = re.search(r"free percentage: (\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout); return int(hit.group(1)) if hit else 100


def enter(kind):
    """Wait for a turn. Keep the result alive for as long as the job runs."""
    if os.environ.get("IN_QUEUE"): return []          # part of a job that already has its turn
    DIR.mkdir(parents=True, exist_ok=True); t = time.time(); held = []
    if kind == "full": held = [grab("full", True), grab("b", True), grab("c", True)]
    while not held:
        got = grab("a", False) or grab("b", False) or grab("c", False)
        if got: held = [got]
        else: time.sleep(1)
    while free_memory() < MIN_FREE[kind]:
        if time.time() - t > 3600: sys.exit("queue: memory stayed short for an hour; close some apps and try again")
        time.sleep(5)
    if shutil.disk_usage(ROOT).free < MIN_DISK_GB * 1e9: sys.exit(f"queue: less than {MIN_DISK_GB} GB of disk left, not starting")
    if time.time() - t > 5: print(f"queue: waited {time.time() - t:.0f}s", file=sys.stderr)
    os.environ["IN_QUEUE"] = kind; return held


if __name__ == "__main__":
    keep = enter(sys.argv[1]); sys.exit(subprocess.run(sys.argv[2:]).returncode)
