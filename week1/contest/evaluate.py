"""Week 1 strategy contest scorer (for mentors).

Each submission is a .py file in a folder that defines

    def strategy(df: pd.DataFrame) -> pd.Series

`df` has daily adjusted OHLCV (columns Open, High, Low, Close, Volume, DatetimeIndex).
The function returns one position per day (0/1, or -1/0/1 if shorting is allowed), decided at
that day's close. The scorer shifts it by one day, so a signal on day t earns day t+1's return.

Scoring, per ticker, on the HIDDEN period [--test-start, --test-end):
    net daily return = position_{t-1} * return_t - |change in position| * cost_bps / 10,000
    Sharpe = mean / std * sqrt(252)
Final score = average Sharpe across tickers. Ties broken by average max drawdown (smaller wins).

The function receives history from --history-start so indicators can warm up, but only the test
period is scored. Look-ahead check: for --lookahead-samples random test dates d, we call
strategy(df.loc[:d]) and require its last value to equal the full-run value on d. Any mismatch
means the function used future data, and the submission is disqualified.

Usage:
    python evaluate.py --submissions submissions/ --tickers AAPL MSFT JPM NVDA XOM \\
        --history-start 2024-01-01 --test-start 2025-01-01 --test-end 2025-11-01

    # dry run without internet (fake prices; for testing the scorer only):
    python evaluate.py --submissions submissions/ --synthetic
"""
import argparse
import importlib.util
import os
import sys
import traceback
import zlib

import numpy as np
import pandas as pd


# ----------------------------------------------------------------------------- data
def load_prices(ticker, start, end, cache_dir, synthetic=False):
    if synthetic:
        dates = pd.bdate_range("2000-01-03", "2030-12-31")
        rng = np.random.default_rng(zlib.crc32(ticker.encode()))
        n = len(dates)
        drift = np.repeat(rng.normal(0.0004, 0.0015, n // 60 + 1), 60)[:n]
        close = 100 * np.exp(np.cumsum(drift + rng.normal(0, 0.017, n)))
        prev = np.r_[100.0, close[:-1]]
        open_ = prev * np.exp(rng.normal(0, 0.004, n))
        df = pd.DataFrame({"Open": open_,
                           "High": np.maximum(open_, close) * np.exp(np.abs(rng.normal(0, 0.008, n))),
                           "Low": np.minimum(open_, close) * np.exp(-np.abs(rng.normal(0, 0.008, n))),
                           "Close": close, "Volume": rng.lognormal(17, 0.4, n).round()},
                          index=pd.DatetimeIndex(dates, name="Date"))
        return df.loc[start:pd.Timestamp(end) - pd.Timedelta(days=1)]

    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, f"{ticker}_{start}_{end}.csv")
    if os.path.exists(path):
        return pd.read_csv(path, index_col=0, parse_dates=True)
    import yfinance as yf
    df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
    if df.empty:
        raise RuntimeError(f"no data for {ticker}; refusing to score on missing data")
    df.index = pd.DatetimeIndex(df.index.tz_localize(None) if df.index.tz else df.index, name="Date")
    df.to_csv(path)
    return df


# ----------------------------------------------------------------------------- scoring
def load_strategy(path):
    spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(path))[0], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "strategy"):
        raise AttributeError("file does not define strategy(df)")
    return mod.strategy


def clean_signal(sig, index, allow_short):
    if not isinstance(sig, pd.Series):
        raise TypeError(f"strategy must return a pd.Series, got {type(sig).__name__}")
    if not sig.index.equals(index):
        raise ValueError("signal index must equal df.index (one value per day)")
    sig = sig.astype(float).fillna(0.0)
    lo = -1.0 if allow_short else 0.0
    if ((sig < lo - 1e-9) | (sig > 1 + 1e-9)).any():
        raise ValueError(f"signal values must be in [{lo:g}, 1]")
    return sig


def score_one(strategy, df, test_start, test_end, cost_bps, allow_short, n_checks, rng):
    full = clean_signal(strategy(df.copy()), df.index, allow_short)

    test_days = df.loc[test_start:pd.Timestamp(test_end) - pd.Timedelta(days=1)].index
    if len(test_days) < 20:
        raise ValueError("test period has fewer than 20 days of data")
    for d in rng.choice(test_days, size=min(n_checks, len(test_days)), replace=False):
        part = df.loc[:d]
        v = clean_signal(strategy(part.copy()), part.index, allow_short).iloc[-1]
        if abs(v - full.loc[d]) > 1e-9:
            raise RuntimeError(f"LOOK-AHEAD: signal on {pd.Timestamp(d).date()} changes when future data "
                               f"is removed ({full.loc[d]} with future vs {v} without)")

    ret = df["Close"].pct_change().fillna(0)
    pos = full.shift(1).fillna(0)
    net = pos * ret - pos.diff().abs().fillna(pos.abs()) * cost_bps / 10_000
    net = net.loc[test_days]
    eq = (1 + net).cumprod()
    sd = net.std()
    return {
        "sharpe": 0.0 if sd == 0 else float(net.mean() / sd * np.sqrt(252)),
        "total_return": float(eq.iloc[-1] - 1),
        "max_drawdown": float((eq / eq.cummax() - 1).min()),
        "n_trades": int((pos.loc[test_days].diff().abs() > 0).sum()),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--submissions", default="submissions")
    ap.add_argument("--tickers", nargs="+", default=["AAPL", "MSFT", "JPM", "NVDA", "XOM"])
    ap.add_argument("--history-start", default="2024-01-01")
    ap.add_argument("--test-start", default="2025-01-01")
    ap.add_argument("--test-end", default="2025-11-01")
    ap.add_argument("--cost-bps", type=float, default=10)
    ap.add_argument("--allow-short", action="store_true")
    ap.add_argument("--lookahead-samples", type=int, default=15)
    ap.add_argument("--cache-dir", default="data")
    ap.add_argument("--synthetic", action="store_true", help="fake prices, for testing the scorer offline")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="leaderboard.md")
    args = ap.parse_args()

    data = {t: load_prices(t, args.history_start, args.test_end, args.cache_dir, args.synthetic)
            for t in args.tickers}
    files = sorted(f for f in os.listdir(args.submissions) if f.endswith(".py") and not f.startswith("_"))
    if not files:
        sys.exit(f"no .py submissions found in {args.submissions}")

    # Benchmark: buy and hold, scored the same way.
    class _BH:
        @staticmethod
        def strategy(df):
            return pd.Series(1, index=df.index)

    entries = [("(benchmark) buy_and_hold", _BH.strategy)]
    errors = {}
    for f in files:
        try:
            entries.append((os.path.splitext(f)[0], load_strategy(os.path.join(args.submissions, f))))
        except Exception as e:
            errors[os.path.splitext(f)[0]] = f"import failed: {e}"

    rows = []
    for name, strat in entries:
        rng = np.random.default_rng(args.seed)
        try:
            per = [score_one(strat, data[t], args.test_start, args.test_end, args.cost_bps,
                             args.allow_short, args.lookahead_samples, rng) for t in args.tickers]
            rows.append({"name": name,
                         "score (avg Sharpe)": np.mean([p["sharpe"] for p in per]),
                         "avg return": np.mean([p["total_return"] for p in per]),
                         "avg max DD": np.mean([p["max_drawdown"] for p in per]),
                         "avg trades": np.mean([p["n_trades"] for p in per])})
        except Exception as e:
            errors[name] = f"{type(e).__name__}: {e}"
            traceback.print_exc(limit=1)

    board = pd.DataFrame(rows).sort_values(["score (avg Sharpe)", "avg max DD"], ascending=[False, False])
    board.insert(0, "rank", range(1, len(board) + 1))
    header = (f"# Week 1 contest leaderboard\n\nTickers: {', '.join(args.tickers)} · "
              f"test period: {args.test_start} to {args.test_end} (end exclusive) · costs: {args.cost_bps:g} bp"
              f"{' · SYNTHETIC DATA (dry run)' if args.synthetic else ''}\n\n")
    fmt = board.copy()
    for c in ["score (avg Sharpe)", "avg trades"]:
        fmt[c] = fmt[c].map("{:.2f}".format)
    for c in ["avg return", "avg max DD"]:
        fmt[c] = fmt[c].map("{:.1%}".format)
    body = fmt.to_markdown(index=False) if _has_tabulate() else fmt.to_string(index=False)
    if errors:
        body += "\n\n## Disqualified / errors\n\n" + "\n".join(f"- **{k}**: {v}" for k, v in errors.items())
    with open(args.out, "w") as fh:
        fh.write(header + body + "\n")
    print(header + body)


def _has_tabulate():
    return importlib.util.find_spec("tabulate") is not None


if __name__ == "__main__":
    main()
