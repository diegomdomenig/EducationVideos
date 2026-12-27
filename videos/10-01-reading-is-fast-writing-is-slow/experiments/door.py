"""Every time in the video, worked out from sizes. Nothing is timed: these are the best the chip could do.
Run: python3 experiments/door.py   -> data/door.json"""
import json, pathlib

OPS, DOOR, ROOM = 989e12, 3.35e12, 80e9        # H100 SXM: 16-bit arithmetic without sparsity, bytes a second, bytes (NVIDIA)
WEIGHTS, BYTES = 8e9, 2
LAYERS, KV_HEADS, HEADS, HEAD = 32, 8, 32, 128  # Llama 3.1 8B, config.json
note = 2 * LAYERS * KV_HEADS * HEAD * BYTES      # key and value of one token, in bytes
fetch = WEIGHTS * BYTES / DOOR * 1e3             # ms for all the weights
chop = 2 * WEIGHTS / OPS * 1e3                   # ms of arithmetic for one token


def look_back(tokens):                           # queries x keys and scores x values while reading, half of it masked, in ms
    return 4 * tokens ** 2 * HEADS * HEAD * LAYERS / 2 / OPS * 1e3


def trip(people, tokens=1000):                   # one step of writing (Austin et al., Part 7: notes, plus the larger of weights and arithmetic)
    notes, work = people * tokens * note / DOOR * 1e3, people * chop
    step = max(fetch, work) + notes
    return dict(notes_gb=people * tokens * note / 1e9, notes_ms=notes, arithmetic_ms=work, step_ms=step, chef_busy=work / step, fits=WEIGHTS * BYTES + people * tokens * note <= ROOM,
                per_word_ms=step / people, times_a_word_read=step / people / chop)


book = 120_000
out = dict(fetch_ms=fetch, chop_ms=chop, chef_busy_alone=chop / fetch, ratio=fetch / chop, page_read_ms=1000 * chop, page_written_s=fetch,
           page_look_back_ms=look_back(1000), note_bytes=note, trips={n: trip(n) for n in (1, 60, 64, 100, 120, 200, 295, 1000)},
           book=dict(notes_gb=book * note / 1e9, notes_ms=book * note / DOOR * 1e3, read_weights_s=book * chop / 1e3,
                     read_look_back_s=look_back(book) / 1e3, readers_that_fit=(ROOM - WEIGHTS * BYTES) / (book * note)),
           palm=dict(per_text=(1.82 / 64) / (0.29 / 2048), chip_time_per_token=(1.82 / 64 / 64) / (0.29 / 2048), used=0.43 / 0.14))
out = json.loads(json.dumps(out), parse_float=lambda x: float(f"{float(x):.4g}"))
pathlib.Path(__file__).resolve().parents[1].joinpath("data/door.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
