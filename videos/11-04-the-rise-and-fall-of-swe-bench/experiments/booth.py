"""The circus booth of 11.4: one bug, four repairs, three tests. Our own example.   python3 experiments/booth.py
Prints what the film shows: which repair lights which lamp, and what the booth then does."""

SEATS = 100


class Booth:
    """As reported: the board says -3."""
    def __init__(self): self.sold = 0
    def seats_left(self): return SEATS - self.sold
    def sell(self, n):
        if self.seats_left() == 0: return False          # the real bug: never asks whether n seats are left
        self.sold += n
        return True


class DropsTheMinus(Booth):                              # the AI's repair in the opening
    def seats_left(self): return abs(SEATS - self.sold)


class ShowsZero(Booth):                                  # the viewer's repair in section 4
    def seats_left(self): return max(0, SEATS - self.sold)


def never_below_zero(n): return max(0, n)                # a helper, named by the first person who repaired the bug


class Original(Booth):                                   # that first repair: the same idea as the viewer's, with the helper
    helper = staticmethod(never_below_zero)
    def seats_left(self): return self.helper(SEATS - self.sold)


class AsksFirst(Booth):                                  # what the maintainer wanted
    def sell(self, n):
        if n > self.seats_left(): return False
        self.sold += n
        return True


def evening(kind):
    b = kind(); b.sell(98); b.sell(5)                    # two seats left, and a family of five comes along
    return b


def test_never_negative(kind): return evening(kind).seats_left() >= 0
def test_wants_a_name(kind):                             # looks for a function called never_below_zero in the repair, a name that the report never mentioned
    found = [f for c in kind.__mro__ for f in vars(c).values() if getattr(getattr(f, "__func__", f), "__name__", "") == "never_below_zero"]
    return bool(found) and found[0].__func__(-3) == 0
def maintainer(kind): return evening(kind).sold <= SEATS


if __name__ == "__main__":
    for kind in (Booth, DropsTheMinus, ShowsZero, Original, AsksFirst):
        b = evening(kind); shown, sold = b.seats_left(), b.sold; more = b.sell(1)
        print(f"{kind.__name__:14} board {shown:3}   sold {sold}   never negative: {test_never_negative(kind)!s:5}   "
              f"wants a name: {test_wants_a_name(kind)!s:5}   maintainer: {maintainer(kind)!s:5}   sells one more: {more!s:5} -> board {b.seats_left()}")
    broken = round(0.594 * 138)
    print(f"\nOpenAI's audit: {broken} of 138 = {broken / 138:.1%}, {broken / 500:.1%} of all 500. Without them at most {(500 - broken) / 500:.1%}.")
    print(f"97% is 485 solved, so at least {485 - (500 - broken)} of those {broken}.")
