import pandas as pd


def strategy(df: pd.DataFrame) -> pd.Series:
    close = df["Close"]
    return (close.rolling(20).mean() > close.rolling(50).mean()).astype(int)
