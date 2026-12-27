"""Every count in the video. Nothing is timed: the dots are the most the roof allows, worked out from sizes.
Run: python3 experiments/roofline.py   -> data/roofline.json"""
import json, pathlib

OPS, BYTES = 989e12, 3.35e12          # H100 SXM: 16-bit matrix arithmetic without sparsity, memory bandwidth (NVIDIA)
ridge = OPS / BYTES
two = 2                               # bytes in a 16-bit number


def roof(x): return min(OPS, x * BYTES)


def product(rows, inner, cols):       # (rows x inner) times (inner x cols): fetch both, write the result back
    ops = 2 * rows * inner * cols     # one multiplication and one addition per small cube
    moved = rows * inner + inner * cols + rows * cols
    x = ops / (two * moved)
    return dict(multiplications=ops // 2, numbers_moved=moved, ops_per_byte=round(x, 2), at_most_share_of_peak=round(roof(x) / OPS, 4))


out = dict(ridge_ops_per_byte=round(ridge, 1), ridge_ops_per_16bit_number=round(2 * ridge), busy_at_one_op_per_byte=round(1 / ridge, 5))
out["cubes"] = {n: product(n, n, n) for n in (2, 4, 8, 16)}
out["cube_side_at_ridge"] = round(3 * ridge)                                       # intensity of an n-cube is n/3
out["add_two_lists_ops_per_byte"] = round(1 / (3 * two), 3)                       # two numbers in, one out, one addition
out["gpt2_square"] = {f"{w} words": product(w, 768, 768) for w in (1, 13, 1024, 8192)}
out["gpt2_square_limit"] = 768 / 2
out["queries_times_keys"] = product(1024, 64, 1024)
out["attention_table"] = dict(bytes=2 * 1024 ** 2, scores=1024 ** 2, one_list=1024 * 64, ratio=1024 / 64)
f = dict(gflops=(66.6, 75.2), gb=(40.3, 4.4), ms=(41.7, 7.3))                      # Dao et al. 2022, Fig. 2, left
out["flash"] = dict(extra_arithmetic=round(f["gflops"][1] / f["gflops"][0] - 1, 3), less_traffic=round(f["gb"][0] / f["gb"][1], 2),
                    speedup=round(f["ms"][0] / f["ms"][1], 2),
                    move_right=round((f["gflops"][1] / f["gb"][1]) / (f["gflops"][0] / f["gb"][0]), 1),
                    move_up=round((f["gflops"][1] / f["ms"][1]) / (f["gflops"][0] / f["ms"][0]), 1))
out["memory_wall"] = dict(compute=round(3.0 ** 10), memory=round(1.6 ** 10), quoted_ratio=60000 / 100)
p = pathlib.Path(__file__).parents[1] / "data" / "roofline.json"
p.write_text(json.dumps(out, indent=1)); print(p.read_text())
