# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""HONEST: percentile rank of today's close within the past only."""

import numpy as np


def signal(df):
    pct = df["close"].expanding(50).rank(pct=True)
    return np.where(pct < 0.3, 1, 0)
