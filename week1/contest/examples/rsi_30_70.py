import numpy as np
import pandas as pd


def strategy(df: pd.DataFrame) -> pd.Series:
    close = df["Close"]
    d = close.diff()
    g = d.clip(lower=0).ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    l = (-d.clip(upper=0)).ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    rsi = 100 - 100 / (1 + g / l)
    sig = pd.Series(np.nan, index=df.index)
    sig[rsi < 30] = 1
    sig[rsi > 70] = 0
    return sig.ffill().fillna(0).astype(int)
