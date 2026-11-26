# 4. Technical Indicators

> **Session 3, part 1 · ≈35 min** · Notebook: [`03_technical_indicators.ipynb`](../notebooks/03_technical_indicators.ipynb)

An **indicator** is a number computed from past prices (and sometimes volume) that summarises something about the recent market: the trend, momentum, how stretched the price is, how volatile it's been. Indicators are **features**, not predictions. A rule turns them into a signal; a backtest tells you whether the rule was any good.

In the final project, the **Technical analyst** agent reads these values. It never computes them itself: Python computes them, and the agent interprets. ("The LLM never does arithmetic.")

We'll code each one from scratch first (so you know exactly what it is), then compare with the [`ta`](https://github.com/bukosabino/ta) library.

---

## 4.1 Simple Moving Average (SMA)

The average of the last *n* closes:

```
SMA_n(t) = (Close_t + Close_{t-1} + … + Close_{t-n+1}) / n
```

```python
sma = close.rolling(n).mean()
```

- Smooths out daily noise so the trend is easier to see.
- **Lags** the price: a 50-day SMA reacts slowly; a 10-day SMA reacts fast but is noisier.
- Common lengths: 20 (≈ a month), 50 (≈ a quarter), 200 (≈ a year).

## 4.2 Exponential Moving Average (EMA)

Like an SMA, but recent prices count more:

```
EMA(t) = α · Close_t + (1 − α) · EMA(t−1),     α = 2 / (n + 1)
```

```python
ema = close.ewm(span=n, adjust=False).mean()
```

- Reacts faster than an SMA of the same length, with less lag.
- Each value depends on *all* earlier prices (with shrinking weights), so the first few values depend on where the data starts. Give EMAs a warm-up period before trusting them.

**SMA vs. EMA in one sentence:** the SMA weights the last *n* days equally and forgets everything older; the EMA weights every past day, with weights fading exponentially.

---

## 4.3 Relative Strength Index (RSI)

Measures how strong recent up-moves are compared with recent down-moves, on a 0–100 scale. Developed by J. Welles Wilder (1978); the standard length is 14 days.

```
change_t = Close_t − Close_{t−1}
gain_t   = max(change_t, 0)
loss_t   = max(−change_t, 0)

avg_gain = Wilder-smoothed average of gains     (EMA with α = 1/n)
avg_loss = Wilder-smoothed average of losses

RS  = avg_gain / avg_loss
RSI = 100 − 100 / (1 + RS)
```

```python
delta = close.diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)
avg_gain = gain.ewm(alpha=1/n, min_periods=n, adjust=False).mean()
avg_loss = loss.ewm(alpha=1/n, min_periods=n, adjust=False).mean()
rsi = 100 - 100 / (1 + avg_gain / avg_loss)
```

How to read it:

- **RSI > 70**: "overbought": the price has risen fast; some traders expect a pullback.
- **RSI < 30**: "oversold": the price has fallen fast; some traders expect a bounce.
- Only up days → RSI near 100; only down days → near 0.

Careful: "overbought" is not "will fall". In a strong uptrend RSI can sit above 70 for weeks. RSI rules are **mean-reversion** bets ("what went down too fast will come back"); moving-average crossovers are **momentum/trend** bets ("what's going up keeps going up"). These two families often disagree, which is a useful thing for a bull/bear debate.

---

## 4.4 MACD (Moving Average Convergence Divergence)

```
MACD line   = EMA_12(Close) − EMA_26(Close)
Signal line = EMA_9(MACD line)
Histogram   = MACD line − Signal line
```

- MACD > 0: the short-term trend is above the longer-term trend (upward momentum).
- MACD crossing **above** its signal line is a common "buy" trigger; crossing below, "sell".
- The histogram shows how far apart they are: growing bars = strengthening momentum.

MACD is just a fancier moving-average crossover, so it lags too.

---

## 4.5 Bollinger Bands (optional)

```
Middle = SMA_20
Upper  = SMA_20 + 2 × rolling std (20)
Lower  = SMA_20 − 2 × rolling std (20)
```

- Bands widen when the market is volatile and narrow when it's calm.
- Price touching the lower band is sometimes read as "cheap" (mean reversion), a break above the upper band as "breakout" (momentum). Yes, the same signal is read both ways, which tells you how much judgement is involved.
- `%B = (Close − Lower) / (Upper − Lower)` puts the price on a 0–1 scale within the bands.

The `ta` library uses the population standard deviation (`ddof=0`); pandas' `.std()` defaults to the sample one (`ddof=1`). Small difference, but it's why your numbers might not match a library exactly.

## 4.6 Average True Range (ATR, optional)

A volatility measure in **price units**:

```
True Range_t = max(High_t − Low_t, |High_t − Close_{t−1}|, |Low_t − Close_{t−1}|)
ATR = Wilder-smoothed average of True Range (n = 14)
```

ATR doesn't say anything about direction. It's used for **risk**: e.g. "place the stop-loss 2 × ATR below the entry price", or "trade smaller when ATR is high". The final project's Trader produces a stop-loss and the Risk team caps volatility, so ATR will come back.

---

## 4.7 Four things that are true of every indicator

1. **Warm-up.** An *n*-day indicator has no valid value for the first ≈ *n* days. Drop those rows or don't trade on them.
2. **Lag.** Smoothing = delay. Every indicator tells you about the past.
3. **Uses only past data** (if built with `rolling`, `ewm`, `diff`, `shift(+k)`). Build them that way and you can't leak the future at the indicator step. Look-ahead creeps in later, when you **trade** on them (see Theory 5).
4. **Parameters invite overfitting.** "14-day RSI with thresholds 30/70" are conventions, not laws. If you try 200 combinations and keep the best, the best one is probably lucky.

---

## 4.8 The `ta` library

```python
import ta
rsi_ta  = ta.momentum.RSIIndicator(close, window=14).rsi()
macd    = ta.trend.MACD(close)                       # .macd(), .macd_signal(), .macd_diff()
bb      = ta.volatility.BollingerBands(close, window=20, window_dev=2)
atr     = ta.volatility.AverageTrueRange(high, low, close, window=14).average_true_range()
```

Use a library in real projects (fewer bugs, well tested). Write them yourself once so you know what the numbers mean, and so you can sanity-check the library.

---

## 4.9 Check yourself

1. Why does a 200-day SMA react more slowly than a 20-day SMA?
2. What's α for a 9-day EMA?
3. A stock went up every day for 14 days. What's its 14-day RSI, roughly?
4. Is an RSI-below-30 rule a momentum bet or a mean-reversion bet?
5. ATR is high. Does that tell you the price is about to rise?

<details><summary>Answers</summary>

1. Each new price is only 1/200 of the average, so it takes many days of change to move it.
2. 2 / (9 + 1) = 0.2.
3. Close to 100 (no losses, so RS is very large).
4. Mean reversion: it bets that a sharp fall will bounce back.
5. No. ATR measures how much the price moves, not which way.

</details>
