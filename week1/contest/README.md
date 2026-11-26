# Week 1 Mini Contest: Beat the Hidden Period

Optional, for fun, and the best lesson of the week: **a strategy is only as good as its result on data it has never seen.**

## The task

Write one function:

```python
def strategy(df: pd.DataFrame) -> pd.Series:
    ...
```

- **Input:** daily adjusted OHLCV for one stock (`Open, High, Low, Close, Volume`, date index).
- **Output:** one value per row: `1` = long, `0` = flat (`-1` = short, only if your mentor turns shorting on).
- The value on day *t* is your decision **at day t's close**. The scorer applies `.shift(1)` for you.

Start from [`strategy_template.py`](strategy_template.py).

## Rules

1. Use only `df`. No downloads, no reading files, no hard-coded dates or tickers.
2. **No look-ahead.** The value on day *t* may depend only on rows up to *t*. The scorer re-runs your function on data cut off at random test dates; if any value changes, you're disqualified. (Try it: [`examples/cheater_lookahead.py`](examples/cheater_lookahead.py) and [`examples/cheater_full_sample.py`](examples/cheater_full_sample.py) both get caught.)
3. pandas, numpy and `ta` only. It must run in a few seconds.
4. One submission per person. You may tune on any data you like **before** the deadline, but you won't know the test period or the tickers.

## Scoring

- Tickers and test period are chosen by the mentors and kept secret until results day.
- Your function gets extra history before the test period so indicators can warm up; only the test period is scored.
- **Score = average Sharpe ratio across the tickers, net of 10 bp per trade.** Ties go to the smaller average max drawdown.
- Buy-and-hold is on the leaderboard as a benchmark. Beating it is harder than it sounds.

## How to submit

Save your function as `submissions/<your_name>.py` and open a pull request to the course repo (or send the file to your mentor, whichever they prefer).

## For mentors: running the scorer

```bash
cd week1/contest
python evaluate.py --submissions submissions/ \
    --tickers AAPL MSFT JPM NVDA XOM \
    --history-start 2024-01-01 --test-start 2025-01-01 --test-end 2025-11-01
```

- Pick a test period students haven't been working on (the assignment uses 2023–2024 and 2025 as its unseen year, so consider a different universe, a recent window, or both).
- Writes `leaderboard.md`. `--allow-short` allows −1 signals; `--cost-bps` changes costs.
- `--synthetic` runs on fake prices for a dry run without internet: `python evaluate.py --submissions examples/ --synthetic`.
- The look-ahead check samples dates (`--lookahead-samples`, default 15 per ticker), so it catches most but not every possible trick. Read the top entries' code before announcing winners.

**Discussion for results day:** compare each entry's in-sample Sharpe (what the student saw while tuning) with its hidden-period Sharpe. The most-tuned strategies usually fall the furthest.
