"""The toy server of video 10.2. Nothing is trained or timed: it only counts trips and cells.   python3 experiments/wall.py

The wall is the memory for notes: 96 cells, one cell for the notes of one word. A chat may grow to 24 cells.
Every chat starts with the same 4 words of instructions, then its own question, then its reply.
One trip writes one word for everybody on board. A question is read in the trip in which its chat gets on, which
also writes its first word. After k trips a chat holds (instructions + question + k) cells. All chats wait from the start.

  bus      four chats, each with 24 cells reserved; nobody gets off before the last one is done
  stops    the same reservations, but whoever is done gets off and the next one gets on
  pages    pages of 4 cells, handed out when needed, anywhere on the wall
  shared   the same, and the page with the instructions exists only once
"""
import json, pathlib

WALL, MOST, PAGE, HEAD = 96, 24, 4, 4
SPARE = 2                                    # pages that stay free when a new chat gets on
QUESTION = [3, 2, 5, 4, 2, 6, 3, 4, 1, 5, 2, 3, 4, 2, 6, 3, 1, 4, 2, 5]
REPLY = [3, 5, 12, 2, 4, 7, 1, 9, 3, 6, 14, 2, 5, 3, 8, 4, 10, 2, 6, 4]
N = len(REPLY)
pages = lambda cells: -(-cells // PAGE)


def run(kind):
    waiting, on, log, done = list(range(N)), {}, [], {}
    while waiting or on:
        before = dict(on)
        if kind == "bus":
            if not on: on = {c: 0 for c in waiting[:4]}; waiting = waiting[4:]
        elif kind == "stops":
            while waiting and len(on) < WALL // MOST: on[waiting.pop(0)] = 0
        else:
            own = lambda c, k: pages(HEAD + QUESTION[c] + k) - (kind == "shared")
            free = WALL // PAGE - (kind == "shared")
            # what everybody on board needs for the coming trip, then new chats while there's room
            need = sum(own(c, k + 1) for c, k in on.items())
            while waiting and need + own(waiting[0], 1) + SPARE <= free:
                need += own(waiting[0], 1); on[waiting.pop(0)] = 0
            assert need <= free, "the wall is full: somebody would have to step aside"
        for c in on: on[c] += 1
        busy = [c for c, k in on.items() if k <= REPLY[c]]
        for c in busy:
            if on[c] == REPLY[c]: done[c] = len(log) + 1
        size = {c: HEAD + QUESTION[c] + min(k, REPLY[c]) for c, k in on.items()}
        held = sum(size.values()) - (HEAD * (len(on) - 1) if kind == "shared" else 0)
        taken = MOST * len(on) if kind in ("bus", "stops") else PAGE * (sum(pages(s) for s in size.values()) - (len(on) - 1 if kind == "shared" else 0))
        log.append({"on": {str(c): size[c] for c in on}, "writing": busy, "held": held, "taken": taken, "new": [c for c in on if c not in before or on[c] == 1]})
        if kind == "bus":
            if all(k >= REPLY[c] for c, k in on.items()): on = {}
        else: on = {c: k for c, k in on.items() if k < REPLY[c]}
    return log, done


out = {"question": QUESTION, "reply": REPLY}
for kind in ("bus", "stops", "pages", "shared"):
    log, done = run(kind); t = len(log); words = sum(len(x["writing"]) for x in log)
    assert words == sum(REPLY)
    out[kind] = {"trips": t, "log": log, "done": done}
    print(f"{kind:7} {t:3} trips   {words / t:4.1f} words a trip   most on board {max(len(x['on']) for x in log):2}   "
          f"seats that write {words / sum(len(x['on']) for x in log):4.0%}   taken cells that hold notes {sum(x['held'] for x in log) / sum(x['taken'] for x in log):4.0%}   "
          f"wall that holds notes {sum(x['held'] for x in log) / (WALL * t):4.0%}   mean trip of the last word {sum(done.values()) / N:4.1f}")
b = out["bus"]["log"]
print("first bus: replies", REPLY[:4], "trips", max(REPLY[:4]), "seat-trips", 4 * max(REPLY[:4]), "that write", sum(REPLY[:4]))
for i in (0, 1, 2, 4, 11): print("  bus after trip", i + 1, b[i]["on"], "held", b[i]["held"])
print("reply words", sum(REPLY), "  read without sharing", sum(QUESTION) + HEAD * N, "  with", sum(QUESTION) + HEAD)
for k in ("stops", "pages", "shared"): print(k, "on board per trip", [len(x["on"]) for x in out[k]["log"]], "held", [x["held"] for x in out[k]["log"]], "taken", [x["taken"] for x in out[k]["log"]])
pathlib.Path(__file__).parents[1].joinpath("data/wall.json").write_text(json.dumps(out))
