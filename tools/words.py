"""Words with their start times, for one or more recordings, as JSON. Runs offline:  .venv-asr/bin/python tools/words.py a.wav b.wav > words.json
(Setup: python3 -m venv .venv-asr && .venv-asr/bin/pip install faster-whisper. Separate because its video library clashes with Manim's.)
"""
import json, sys
import numpy as np
from faster_whisper.audio import decode_audio
from faster_whisper import WhisperModel
import slot; turn = slot.enter("light")
m = WhisperModel("base.en", compute_type="int8", cpu_threads=4); out = {}   # silence around each recording keeps the model from inventing a last word
for f in sys.argv[1:]:
    out[f] = [(w.word.strip(), round(float(w.start) - .25, 3), round(float(w.end) - .25, 3)) for s in m.transcribe(np.pad(decode_audio(f), (4000, 24000)), beam_size=3, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
json.dump(out, sys.stdout)
