"""A beginner with other habits than the one in house.py, for race.py and street.py."""
import numpy as np
import house as h


def beginner(lit, early, main):
    """lit: pull of a lamp that's on. early: "good night" with lamps on. main: the main switch."""
    w = np.full((128, 8), -np.inf)
    for room in range(4):
        for lamps in range(16):
            for power in (0, 1):
                r = np.where(h.allowed(room), 0.0, -np.inf)
                r[h.LAMP] = lit if (lamps >> room & 1) and power else 0.0
                r[h.NIGHT] = 1.0 if (lamps == 0 or not power) else early
                if room == h.HALL:
                    r[h.MAIN] = main
                w[h.code(room, lamps, power)] = r
    return w
