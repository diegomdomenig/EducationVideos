"""A real loop around a real, tiny project. Only the model is missing:
its replies are written by hand, in REPLIES. The commands do run, in a
throwaway copy of cinema/, and every result in the transcript is genuine.

    python3 replay.py        writes ../data/transcript.json
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TASK = "The poster shows wrong closing times for late films, and a test fails. Fix it."

# Our example, written by hand: (what it says, the command it asks for)
REPLIES = [
    ("Let me see the failure first.",
     "python3 test_poster.py"),
    ("The line is put together in poster.py, so I'll look there.",
     "cat poster.py"),
    ("After midnight, 24 should read 00. I'll replace it here.",
     "sed -i.bak 's/minutes)$/minutes).replace(\"24:\", \"00:\")/' poster.py"),
    ("Now the test should pass.",
     "python3 test_poster.py"),
    ("26:10. So it isn't about 24. The hours never wrap round. "
     "I'll undo my change and look at where the time is worked out.",
     "mv poster.py.bak poster.py && cat times.py"),
    ("The hours need to start again after 24.",
     "sed -i.bak 's|total // 60:|total // 60 % 24:|' times.py"),
    ("Let me check.",
     "python3 test_poster.py"),
    ("The test passes, and poster.py is as it was.",
     "done"),
]


def model(transcript):
    """Stands in for the model: hands out the next reply."""
    return REPLIES[sum(entry["who"] == "model" for entry in transcript)]


def run(command, folder):
    # -B: no cached bytecode, or an edit within the same second could go unnoticed
    command = command.replace("python3", f'"{sys.executable}" -B')
    result = subprocess.run(command, shell=True, cwd=folder, capture_output=True, text=True)
    output = (result.stdout + result.stderr).strip()
    output = output.replace(str(pathlib.Path(folder).resolve()) + "/", "").replace(str(folder) + "/", "")
    return re.sub(r"in \d+\.\d+s", "in 0.0s", output) or "(no output)"


def loop(folder, limit=20):
    transcript = [{"who": "task", "text": TASK}]
    for turn in range(limit):                                 # a rule for stopping
        thought, command = model(transcript)                  # ask the model
        transcript.append({"who": "model", "text": thought, "command": command})
        if command == "done":                                 # the other rule
            break
        transcript.append({"who": "computer", "text": run(command, folder)})
    return transcript


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        folder = pathlib.Path(tmp) / "cinema"
        shutil.copytree(HERE / "cinema", folder, ignore=shutil.ignore_patterns("__pycache__"))
        transcript = loop(folder)
        fixed = (folder / "times.py").read_text()
        poster_untouched = (folder / "poster.py").read_text() == (HERE / "cinema/poster.py").read_text()
    out = HERE.parent / "data" / "transcript.json"
    out.write_text(json.dumps(transcript, indent=2) + "\n")
    for entry in transcript:
        print(f"[{entry['who']}] {entry['text']}" + (f"\n  $ {entry['command']}" if "command" in entry else ""))
    print("\ntimes.py now:\n" + fixed + f"\nposter.py as before: {poster_untouched}")
