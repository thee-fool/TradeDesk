"""Week 1 contest entry. Copy this file to submissions/<your_name>.py and edit `strategy`.

Rules
- Use ONLY `df` (daily adjusted OHLCV for one stock). No downloads, no files, no hard-coded dates.
- Return one value per row of df: 1 = long, 0 = flat (-1 = short only if your mentor allows it).
- The value on day t must depend only on rows up to and including t. The scorer checks this by
  re-running your function on truncated data; any difference disqualifies the entry.
- pandas and numpy only (plus the `ta` library if you like). Must run in under a few seconds.
"""
import numpy as np
import pandas as pd


def strategy(df: pd.DataFrame) -> pd.Series:
    close = df["Close"]
    fast = close.rolling(20).mean()
    slow = close.rolling(100).mean()
    return (fast > slow).astype(int)
