# 5. From Rules to Signals, Backtesting, and Measuring Results

> **Session 3, parts 2–4 · ≈75 min** · Notebook: [`04_backtesting.ipynb`](../notebooks/04_backtesting.ipynb)

This is the most important page of Week 1. Everything in Weeks 4–5 (agents gating the quant signal, the memorization test) is only meaningful if the backtest underneath is honest.

---

## 5.1 The pipeline

```
prices ──► indicators ──► rule ──► signal ──► position ──► strategy returns ──► metrics
           (Theory 4)              (today)    (tomorrow)    (minus costs)
```

- **Signal** (decided at today's close): what the rule wants: `1` = be in the market, `0` = be out (`-1` = short, if you allow it).
- **Position** (held tomorrow): the signal, delayed by one day: `position = signal.shift(1)`.
- **Strategy return** = position × the asset's return that day, minus trading costs.

---

## 5.2 Turning rules into signals

### Moving-average crossover (momentum)

"Be long while the fast average is above the slow one."

```python
fast = close.rolling(20).mean()
slow = close.rolling(50).mean()
signal = (fast > slow).astype(int)          # 1 when fast > slow, else 0
```

The **crossover** is the day the signal flips. A "golden cross" is the fast SMA crossing above the slow; a "death cross" is the opposite. Comparisons with `NaN` during warm-up are `False`, so the signal is 0 there, which is the safe default.

### RSI thresholds (mean reversion)

"Buy when RSI drops below 30; sell when it rises above 70; otherwise keep doing what you were doing."

The "keep doing what you were doing" part means the signal has **memory**. In pandas:

```python
signal = pd.Series(np.nan, index=close.index)
signal[rsi < 30] = 1       # enter
signal[rsi > 70] = 0       # exit
signal = signal.ffill().fillna(0)    # hold the last decision; start flat
```

`ffill` carries the last decision forward, which only uses the past, so it's safe. (A loop over days gives the same answer and is easier to read; try both in the notebook.)

A common mistake is `signal = (rsi < 30).astype(int)`: that's in the market *only* on days RSI is below 30 and out the very next day it isn't. Different strategy, usually a bad one.

---

## 5.3 The backtest, in four lines

```python
returns   = close.pct_change()                  # asset return each day
position  = signal.shift(1).fillna(0)           # trade on yesterday's decision
gross     = position * returns                  # what the strategy earned
equity    = (1 + gross).cumprod()               # growth of $1
```

**Analogy:** a backtest is a time machine that only lets you use what you knew that day. You stand at today's close, look only at data up to today, decide, and *then* find out what tomorrow brings.

### Timing convention (write this down)

| When | What happens |
|---|---|
| Day *t* close | Prices up to *t* are known. Compute indicators and the signal. |
| Day *t* → *t+1* | Position = signal from day *t*. You earn return_{t+1} = Close_{t+1}/Close_t − 1. |

This assumes you can trade **at** day *t*'s close after seeing it. Real systems usually trade at the next open or a little later, which is slightly worse. Being explicit about the convention is what matters.

---

## 5.4 Look-ahead bias

**Look-ahead bias** = your backtest uses information that wasn't available at the time of the decision. It is the #1 reason backtests lie.

The classic version: forgetting `.shift(1)`.

```python
gross_buggy = signal * returns       # ← signal at t uses Close_t, and earns return_t
```

On day *t*, `returns_t` = Close_t / Close_{t−1} − 1 is the move **into** today's close. The signal on day *t* also used Close_t. So you're being paid for a move you only learned about after it happened. A big up day pushes the fast SMA up and makes `signal_t = 1` more likely, on exactly the day you get paid for that up move. The buggy backtest looks much better than the honest one, and the extreme case (`signal = returns > 0`) "earns" absurd returns.

Other ways the future sneaks in:

- `rolling(..., center=True)`, `bfill()`, `shift(-1)` in a feature.
- **Normalising with the full-period mean/std** (computed using future data).
- **Choosing parameters using the whole dataset** and then reporting results on the same data (see 5.7).
- **Using data that was published later than its date** (earnings revised months later, news timestamps that are off).
- **Survivorship bias**: testing only on companies that exist *today* skips the ones that went bust, so the universe looks better than it was. Picking "AAPL, MSFT, NVDA" for a backtest is a mild form of this: you picked them because you know they did well.

**Sanity check that catches most bugs:** if a simple daily strategy has a Sharpe above ~3 or never has a losing month, assume a bug until proven otherwise.

In the final project, every data loader takes an `as_of` date and refuses to return anything after it, and there are tests for it. Same idea, enforced in code.

---

## 5.5 Trading costs

Every time the position changes you pay **commission** (broker fee) and **slippage** (you trade at a slightly worse price than the one in your data, partly because of the bid-ask spread). We model both as a percentage of the amount traded, in **basis points** (1 bp = 0.01%):

```python
cost_bps = 10                                    # e.g. 5 commission + 5 slippage
trades   = position.diff().abs().fillna(position.abs())   # how much we traded each day
costs    = trades * cost_bps / 10_000
net      = gross - costs
```

Going from 0 to 1 is a trade of size 1; from 1 to 0 also 1; from 1 to −1 would be 2. At 10 bp, a round trip (in and out) costs 0.2%. A strategy that trades 100 round trips a year pays ~20% a year in costs, which kills most "edges".

**Turnover** (how much you trade) is a metric in its own right. Always report results **net of costs**.

---

## 5.6 Measuring results

Let `net` be daily net returns and `equity = (1 + net).cumprod()`.

| Metric | Formula | Meaning |
|---|---|---|
| **Total (cumulative) return** | `equity.iloc[-1] − 1` | how much $1 grew over the whole period |
| **Annualised return (CAGR)** | `equity.iloc[-1] ** (252 / n_days) − 1` | the yearly rate that gives the same total |
| **Annualised volatility** | `net.std() × √252` | how bumpy the ride is |
| **Sharpe ratio** | `net.mean() / net.std() × √252` | return per unit of risk (here with a 0% risk-free rate) |
| **Max drawdown** | `(equity / equity.cummax() − 1).min()` | worst peak-to-trough fall |
| **Number of trades** | count of days the position changed | activity |
| **Exposure** | `position.mean()` | fraction of days in the market |

### Sharpe ratio

```
Sharpe = (average daily return − risk-free daily return) / std of daily returns × √252
```

The √252 scales a daily ratio to a yearly one (mean scales with time, std with the square root of time). Example: average daily return 0.05%, daily std 1% → 0.0005 / 0.01 × √252 ≈ **0.79**.

Rough feel for daily strategies: < 0 = losing; 0–0.5 = weak; 0.5–1 = decent; 1–2 = very good; > 3 = check for bugs. We use a 0% risk-free rate in Week 1 to keep things simple; subtracting the T-bill rate is more correct.

### Maximum drawdown

The largest fall from a previous high. $100 → $150 → $90: drawdown = 90/150 − 1 = **−40%**. Drawdown is what makes people abandon a strategy, so it matters as much as return. Note the asymmetry: after −50% you need +100% to get back.

### Compare with a benchmark

A number by itself means nothing. Always compare with **buy-and-hold** of the same stock over the same period (and the same costs: one buy at the start). A strategy that returns +15% while buy-and-hold returned +40% *lost* to doing nothing, though it may still be interesting if its drawdown was much smaller.

Plot both equity curves on one chart. Every Week 1 assignment does this.

---

## 5.7 Overfitting: when the backtest is too good

Try enough rules and parameters on the same data and one of them will look amazing **by luck**. That's **overfitting** (also *data snooping*): your rule fits the noise of that particular period, not a real pattern.

The fix is to keep some data the strategy has never seen:

1. **In-sample** (e.g. 2022–2023): explore, tune parameters.
2. **Out-of-sample** (e.g. 2024): test the *one* chosen setting, once.

If performance collapses out of sample, you fitted noise. In the notebook you'll grid-search moving-average lengths until the in-sample result looks perfect, then watch it on the next year. That's why you always judge a strategy on a period you **didn't tune it on**.

Rules of thumb:

- Fewer parameters is better. Round numbers (20, 50) are better than suspiciously precise ones (37, 113).
- If the best setting is surrounded by bad ones, it's luck. Good settings have good neighbours.
- Count how many things you tried. Report it.

---

## 5.8 How this connects to TradeDesk

- Your Week 1 strategy becomes the **quant signal** in the final project (`LONG / FLAT`, maybe `SHORT`).
- Experiment **E1 (baselines)** is exactly this week's work: buy-and-hold, SMA crossover, RSI, MACD.
- Experiment **E2** asks whether letting agents *take, skip or resize* your signal beats the signal alone, measured with the same metrics, net of costs, out of sample.
- Experiment **E5** applies the overfitting lesson to LLMs: a model that has "seen" the test period in training is like a strategy tuned on its test set.

---

## 5.9 Check yourself

1. Write the line that turns a signal into a position without look-ahead.
2. Why does `signal * returns` (no shift) look better than it should?
3. A strategy flips in and out 60 times a year at 10 bp per trade. Roughly what do costs eat per year?
4. Daily mean return 0.04%, daily std 0.8%. Sharpe?
5. Equity goes 1.00 → 1.30 → 0.91 → 1.20. Max drawdown?
6. You tried 50 parameter combinations on 2022–2024 and report the best one's 2022–2024 Sharpe. What's wrong?

<details><summary>Answers</summary>

1. `position = signal.shift(1).fillna(0)`
2. The day-*t* signal is computed from Close_t, and is credited with return_t, which is the move into Close_t. You trade on a price move you only saw after it happened.
3. 60 changes × 0.1% ≈ 6% a year.
4. 0.0004 / 0.008 × √252 ≈ 0.79.
5. 0.91 / 1.30 − 1 = −30%.
6. The result is in-sample and selected from 50 tries, so it's biased upward. Test the chosen setting on a later period it never saw.

</details>
