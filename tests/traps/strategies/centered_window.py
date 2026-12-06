# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""TRAP: centered rolling mean includes future bars."""


def signal(df):
    mid = df["close"].rolling(21, center=True).mean()
    return (df["close"] < mid).astype(int)
