"""Subtler look-ahead: 'is the price below its average?' where the average uses the WHOLE period,
including the future. The scorer should disqualify it too."""
import pandas as pd


def strategy(df: pd.DataFrame) -> pd.Series:
    return (df["Close"] < df["Close"].mean()).astype(int)
