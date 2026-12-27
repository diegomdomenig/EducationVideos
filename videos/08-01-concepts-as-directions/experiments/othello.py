"""The rules of Othello, and the one game that runs through video 8.1.

Nothing here is a model. The game is our own, made of legal moves. The script
checks every move, and works out which moves are legal before and after one disc
is turned over by hand. Usual notation: letters are columns from left to right,
numbers are rows from top to bottom, and black moves first.

    python experiments/othello.py            checks the game, writes data/game.json
    python experiments/othello.py --search   how the game was picked
"""
import json
import random
import sys
from pathlib import Path

DIRS = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
GAME = "D3 C5 F6 F5 C6 G7 B5 C2".split()
EDIT = "E4"


def name(square):
    return "ABCDEFGH"[square[0]] + str(square[1] + 1)


def square(text):
    return "ABCDEFGH".index(text[0]), int(text[1]) - 1


def start():
    return {square("D4"): "W", square("E5"): "W", square("E4"): "B", square("D5"): "B"}


def other(player):
    return "W" if player == "B" else "B"


def flips(board, sq, player):
    if sq in board:
        return []
    out = []
    for dx, dy in DIRS:
        x, y = sq[0] + dx, sq[1] + dy
        run = []
        while board.get((x, y)) == other(player):
            run.append((x, y))
            x, y = x + dx, y + dy
        if run and board.get((x, y)) == player:
            out += run
    return out


def legal(board, player):
    return sorted(name((x, y)) for x in range(8) for y in range(8) if flips(board, (x, y), player))


def play(board, sq, player):
    turned = flips(board, sq, player)
    assert turned, f"{name(sq)} is not legal for {player}"
    board = dict(board)
    for s in turned + [sq]:
        board[s] = player
    return board, [name(s) for s in turned]


def run(moves):
    """Boards after every move. Assumes that nobody has to pass."""
    board, player, steps = start(), "B", []
    for move in moves:
        board, turned = play(board, square(move), player)
        steps.append({"move": move, "by": player, "turned": turned,
                      "board": {name(s): c for s, c in sorted(board.items())}})
        player = other(player)
    return board, player, steps


def changes(board, player):
    """For every disc: the legal moves once that single disc is turned over."""
    before = set(legal(board, player))
    for sq, colour in board.items():
        after = set(legal({**board, sq: other(colour)}, player))
        yield name(sq), sorted(before - after), sorted(after - before), sorted(before & after)


if __name__ == "__main__":
    if "--search" in sys.argv:
        random.seed(81)
        found = []
        for _ in range(4000):
            board, player, _s = run(GAME[:3])
            moves = list(GAME[:3])
            for _i in range(random.choice([5, 6, 7])):
                options = legal(board, player)
                if not options:
                    break
                m = random.choice(options)
                board, _t = play(board, square(m), player)
                moves.append(m)
                player = other(player)
            for sq, lost, won, kept in changes(board, player):
                if board[square(sq)] != player and len(lost) >= 2 and len(won) >= 2 and 4 <= len(lost) + len(kept) <= 7:
                    found.append((abs(len(lost) - 3) + abs(len(won) - 3), " ".join(moves), player, sq, lost, won, kept))
        for f in sorted(found, key=lambda f: f[0])[:14]:
            print(f)
        sys.exit()

    board, player, steps = run(GAME)
    before = legal(board, player)
    edited = {**board, square(EDIT): other(board[square(EDIT)])}
    after = legal(edited, player)

    # Can any legal game of the same length reach the edited board?
    seen = {(frozenset(start().items()), "B")}
    for _ in GAME:
        seen = {(frozenset(play(dict(b), square(m), p)[0].items()), other(p)) for b, p in seen for m in legal(dict(b), p)}
    reachable = (frozenset(edited.items()), player) in seen

    def draw(b, moves=()):
        for y in range(8):
            print(y + 1, " ".join("*" if name((x, y)) in moves else b.get((x, y), ".") for x in range(8)))
        print("  A B C D E F G H")

    for st in steps:
        print(st["move"], st["by"], "turns", st["turned"])
    print("to move:", player, "\nbefore:", before)
    draw(board, before)
    print(EDIT, "turned over by hand. after:", after)
    draw(edited, after)
    print("lost", sorted(set(before) - set(after)), "won", sorted(set(after) - set(before)))
    print("boards after", len(GAME), "moves:", len(seen), "- edited board among them:", reachable)
    out = Path(__file__).resolve().parent.parent / "data" / "game.json"
    out.write_text(json.dumps({"moves": GAME, "to_move": player, "steps": steps, "legal_before": before,
                               "edited_disc": EDIT, "legal_after": after,
                               "edited_board_reachable": reachable}, indent=1))

    # A handful of the legal positions, for the sea of small boards in section 5: 64 squares each, 0 empty, 1 black, 2 white
    import numpy as np
    pick = np.random.default_rng(81).choice(len(seen), 420, replace=False); some = sorted((sorted((name(s), c) for s, c in b) for b, _p in seen))
    grid = np.zeros((len(pick), 8, 8), np.uint8)
    for i, k in enumerate(pick):
        for s, c in some[k]: grid[i, square(s)[1], square(s)[0]] = 1 if c == "B" else 2
    np.savez_compressed(out.with_name("boards.npz"), grid=grid, count=len(seen))
