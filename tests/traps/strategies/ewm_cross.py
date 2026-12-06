# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""HONEST: exponential moving average crossover (causal)."""

import numpy as np


def signal(df):
    fast = df["close"].ewm(span=12, adjust=False).mean()
    slow = df["close"].ewm(span=48, adjust=False).mean()
    return np.where(fast > slow, 1, 0)
