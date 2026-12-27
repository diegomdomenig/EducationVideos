"""Every size in the video, worked out from published settings, plus the small sum of section 7. Nothing is trained or timed.
Run: python3 experiments/notes.py   -> data/notes.json"""
import json, pathlib, random

ROOM, WEIGHTS, BOOK, BYTES = 80e9, 16e9, 120_000, 2       # the pantry, the model and the book of 10.1
FLOORS, HEADS, HEAD, RIVER = 32, 32, 128, 4096            # Llama 3.1 8B, config.json


def shelf(numbers):                                       # numbers kept for one token on one floor
    token = numbers * FLOORS * BYTES
    return dict(numbers_per_floor=numbers, numbers_per_token=numbers * FLOORS, bytes_per_token=token,
                book_gb=token * BOOK / 1e9, readers=int((ROOM - WEIGHTS) / (token * BOOK)))


ours = {"a card for every head": shelf(2 * HEADS * HEAD), "eight cards (as published)": shelf(2 * 8 * HEAD), "one card": shelf(2 * HEAD),
        "only the river": shelf(RIVER), "summary of 512 and 64 (only the size)": shelf(512 + 64)}

# DeepSeek-V2: 60 floors, 128 heads of 128 numbers, river of 5,120, summary of 512 and 64 numbers for the place
v2 = dict(full_per_floor=2 * 128 * 128, river=5120, kept_per_floor=576, times_smaller=2 * 128 * 128 / 576, notes_over_river=2 * 128 * 128 / 5120,
          same_as_shared_cards=576 / 256, full_per_token=2 * 128 * 128 * 60, kept_per_token=576 * 60, their_test_small=110.6 / 15.6, their_test_large=860.2 / 34.6)

# The curriculum's example, Llama 3.1 70B: 80 floors, 64 heads of 128 numbers, 131,072 tokens
big = {f"{sets} cards": 2 * 80 * sets * 128 * BYTES * 131_072 / 1e9 for sets in (64, 8, 1)}

# Section 7: unpack every summary, or translate the question once
dot = lambda x, y: sum(i * j for i, j in zip(x, y))
unpack, summary, question = [[1, 1], [1, -1]], [3, 2], [2, 1]
key = [dot(row, summary) for row in unpack]
translated = [dot(question, column) for column in zip(*unpack)]
toy = dict(key=key, score=dot(question, key), translated=translated, score_translated=dot(translated, summary))
assert toy["score"] == toy["score_translated"] == 11

rng = random.Random(5)                                    # the same with random numbers at real size: 512 in the summary, 128 in the key
U = [[rng.gauss(0, 1) for _ in range(512)] for _ in range(128)]
q, c = [rng.gauss(0, 1) for _ in range(128)], [rng.gauss(0, 1) for _ in range(512)]
a, b = dot(q, [dot(row, c) for row in U]), dot([dot(q, col) for col in zip(*U)], c)
assert abs(a - b) < 1e-6 * max(1, abs(a))

meta = dict(full=[71.0, 79.3, 48.2, 75.1, 71.2, 43.0, 12.4, 44.7, 28.0, 4.9, 7.9], one=[70.6, 79.0, 47.9, 74.5, 71.6, 41.9, 14.5, 42.8, 26.5, 4.8, 7.3],
            eight=[69.4, 78.8, 48.6, 75.4, 72.1, 42.5, 14.0, 46.2, 26.9, 5.3, 7.9])          # Llama 2, Table 18
out = dict(ours=ours, deepseek_v2=v2, llama_70b_gb=big, toy=toy, meta_means={k: round(sum(v) / len(v), 2) for k, v in meta.items()})
out = json.loads(json.dumps(out), parse_float=lambda x: float(f"{float(x):.4g}"))
pathlib.Path(__file__).resolve().parents[1].joinpath("data/notes.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))

# Section 7, the two columns: one reader with a book, one word, at the chip's best (chip and model of 10.1)
OPS, DOOR = 989e12, 3.35e12
def trip(cards_gb, width):                                # width: numbers compared, and blended, for each head and note
    look = 4 * width * HEADS * FLOORS * BOOK; ms = (WEIGHTS + cards_gb * 1e9) / DOOR * 1e3; return dict(door_gb=WEIGHTS / 1e9 + cards_gb, trip_ms=ms, look_back_ops=look, chef_busy=(16e9 + look) / OPS * 1e3 / ms)
out["columns"] = {"eight cards": trip(15.73, 128), "summary": trip(4.424, 576)}
pathlib.Path(__file__).resolve().parents[1].joinpath("data/notes.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out["columns"], indent=1))
