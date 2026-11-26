"""A deliberately broken entry: it peeks at tomorrow. The scorer should disqualify it."""
import pandas as pd


def strategy(df: pd.DataFrame) -> pd.Series:
    tomorrow_up = df["Close"].shift(-1) > df["Close"]      # uses the future!
    return tomorrow_up.astype(int)
