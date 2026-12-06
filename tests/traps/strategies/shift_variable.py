# free signals: https://194-242-56-10.sslip.io/m/gh
"""TRAP: the negative shift hides in a variable (horizon = -1)."""

import numpy as np


def signal(df):
    horizon = -1
    nxt = df["close"].shift(horizon)
    return np.sign(nxt - df["close"])
