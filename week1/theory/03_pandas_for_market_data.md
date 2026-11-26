# 3. Pandas for Market Data

> **Session 2, part 2 · ≈65 min** · Notebook: [`02_pandas_and_market_data.ipynb`](../notebooks/02_pandas_and_market_data.ipynb)

Pandas is the spreadsheet of Python. Every strategy, indicator and backtest in this course is a handful of pandas operations. Learn these eight and you can do all of Week 1: `yf.download`, `.loc`, `.pct_change()`, `.cumprod()`, `.rolling()`, `.shift()`, `.dropna()`, `.plot()`.

---

## 3.1 Getting data with yfinance

```python
import yfinance as yf

df = yf.download("AAPL", start="2023-01-01", end="2025-01-01", auto_adjust=True)
df.to_csv("AAPL.csv")                                   # save once…
df = pd.read_csv("AAPL.csv", index_col=0, parse_dates=True)   # …reload later
```

Things that trip people up:

- **`end` is exclusive.** `end="2025-01-01"` gives data up to 31 Dec 2024.
- **Column MultiIndex.** Recent `yfinance` versions return two-level column names like `("Close", "AAPL")`, even for one ticker. Flatten with `df.columns = df.columns.get_level_values(0)`, or pass `multi_level_index=False`.
- **Rate limits and outages.** Yahoo isn't an official API and sometimes blocks or returns empty data. **Save to CSV once and reload from disk**: it's faster, it's polite, and it makes your work reproducible. (This is the same idea as caching every API call in the final project.)
- **Always look at what you got:** `df.head()`, `df.tail()`, `df.shape`, `df.isna().sum()`.

---

## 3.2 DataFrame, Series, index

- A **DataFrame** is a table: rows × named columns.
- A **Series** is one column: `df["Close"]`.
- The **index** labels the rows. For price data it's a `DatetimeIndex`: each row is a date.

```python
close = df["Close"]          # Series
close.index[:3]              # DatetimeIndex(['2023-01-03', '2023-01-04', ...])
df[["Open", "Close"]]        # DataFrame with two columns
```

---

## 3.3 Selecting by date with `.loc`

```python
df.loc["2024-03-15"]                   # one day
df.loc["2024-03"]                      # all of March 2024
df.loc["2024-01-01":"2024-06-30"]      # a range: BOTH ends included with .loc
df[df["Volume"] > 1e8]                 # boolean filter: high-volume days
```

`df.iloc[0]` selects by *position* (first row); `df.loc[...]` selects by *label* (date). Mixing them up is a common bug.

---

## 3.4 Returns: `.pct_change()`

```python
returns = close.pct_change()      # Close_t / Close_{t-1} - 1
```

The first value is `NaN` (no previous day). That's correct; don't fill it with 0 and forget it's there.

Best and worst days:

```python
returns.idxmax(), returns.max()   # date and size of the best day
returns.idxmin(), returns.min()   # worst day
```

*(Aside: some people use **log returns**, `np.log(close).diff()`, because they add up over time instead of multiplying. For small daily moves they're nearly the same as simple returns. We use simple returns.)*

---

## 3.5 Growth of $1: `.cumprod()`

```python
growth = (1 + returns).cumprod()      # value of $1 invested at the start
growth.iloc[-1] - 1                   # total return over the period
```

`(1 + r)` turns each return into a growth factor (2% → 1.02); `cumprod` multiplies them along the way. This series is the **equity curve** of buy-and-hold.

---

## 3.6 Moving windows: `.rolling()`

```python
sma20 = close.rolling(20).mean()      # 20-day simple moving average
vol20 = returns.rolling(20).std()     # 20-day volatility
```

`rolling(20)` looks at the current row **and the 19 before it**. The first 19 values are `NaN` because there isn't a full window yet: this is the indicator's *warm-up period*. Note that `rolling` only looks **backwards**, so it doesn't leak future data. (`rolling(20, center=True)` *does* look forward. Never use it for trading.)

---

## 3.7 Moving through time: `.shift()`

`.shift(1)` moves every value **down one row**, so each row sees **yesterday's** value:

```
date        close   close.shift(1)
2024-01-02  100     NaN
2024-01-03  102     100
2024-01-04  101     102
```

`shift` is the single most important function in backtesting. A signal computed from today's close can only be traded **tomorrow**, so we always use `signal.shift(1)` as the position. Forgetting it is called **look-ahead bias**, and it makes terrible strategies look brilliant. (Full story in [Theory 5](05_signals_backtesting_metrics.md).)

`shift(-1)` moves values *up*, so each row sees *tomorrow*. That's useful for labelling data in research, and a bug in any strategy.

---

## 3.8 Missing values

- `df.isna().sum()`: count missing values per column.
- `df.dropna()`: drop rows with any `NaN`.
- `series.fillna(0)`: replace `NaN` with 0. Only do this when 0 is genuinely the right value (e.g. "no position" before a signal exists).
- `series.ffill()`: carry the last known value forward (useful for "hold until told otherwise" signals).

**Don't** use `bfill()` (backward fill) on anything a strategy uses: it copies future values into the past.

---

## 3.9 Plotting

```python
import matplotlib.pyplot as plt

ax = close.plot(figsize=(10, 4), title="AAPL close")
sma20.plot(ax=ax, label="SMA 20")
ax.legend(); plt.show()
```

Candlesticks with `mplfinance`:

```python
import mplfinance as mpf
mpf.plot(df.loc["2024-10":"2024-12"], type="candle", volume=True, mav=(20,))
```

Plot everything. Most bugs (wrong column, a missing shift, a stock split in raw prices) are obvious on a chart and invisible in a table.

---

## 3.10 Several stocks at once

```python
tickers = ["AAPL", "MSFT", "JPM"]
closes = pd.DataFrame({t: load(t)["Close"] for t in tickers})   # one column per stock
rets = closes.pct_change()
rets.max(), rets.idxmax()          # best day for each stock
(1 + rets).cumprod().plot()        # compare growth of $1
```

Pandas applies most operations column by column, so the same code works for 1 stock or 50.

---

## 3.11 Check yourself

1. `df.loc["2024-01-01":"2024-01-31"]`: is 31 January included?
2. Why is the first value of `close.pct_change()` `NaN`?
3. `close.rolling(50).mean()` has how many `NaN` values at the start?
4. What does `returns.shift(-1)` give you, and why is it dangerous?
5. Write the one line that turns a Series of daily returns into the growth of $1.

<details><summary>Answers</summary>

1. Yes. `.loc` slicing by label includes both ends (unlike Python lists and `yf.download`'s `end`).
2. There is no previous close to compare the first day with.
3. 49.
4. Tomorrow's return on today's row. In a strategy, that's using the future: look-ahead bias.
5. `(1 + returns).cumprod()`

</details>
