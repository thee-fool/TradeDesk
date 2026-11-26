# Week 1 Assignment: Your First Honest Backtest

**Time:** ≈3–4 hrs · **Notebook:** [`notebooks/05_week1_assignment.ipynb`](notebooks/05_week1_assignment.ipynb) · **Due:** before the end-of-week demos

This strategy becomes the **quant signal** of your TradeDesk in Week 4. Build it carefully.

## Core (required)

1. **Data.** Download 2 years of daily data (2023-01-01 to 2024-12-31) for **3 stocks** of your choice. Any market works (`RELIANCE.NS`, `TCS.NS` and `HDFCBANK.NS` are fine). Save to CSV and reload.
2. **Strategies.**
   - Moving-average crossover: long when SMA(fast) > SMA(slow), e.g. 20/50.
   - RSI: enter below 30, exit above 70, hold in between.
3. **Backtest honestly.** Position = `signal.shift(1)`. Costs of **10 bp per trade**.
4. **Compare with buy-and-hold** on **total return, Sharpe ratio and max drawdown** (a table for all 3 stocks × 3 strategies).
5. **One chart per stock** with the three equity curves.
6. **3–4 lines of observations** in a Markdown cell.

## Stretch (pick any)

- **A. Combine both rules** into one strategy and explain the logic.
- **B. Five moving-average lengths.** Pick the best on 2023–2024 only.
- **C. Unseen year.** Run the setting chosen in B on 2025 and compare Sharpe in-sample vs. out-of-sample.

## Contest (optional)

Submit one `strategy(df)` function, scored on a hidden period. See [`contest/README.md`](contest/README.md).

## Submit

1. **Runtime → Restart session and run all.** No errors.
2. Push the notebook **with outputs** to your **private** GitHub repo (Colab: *File → Save a copy in GitHub*).
3. Share the repo with your mentor.

## How it's reviewed

| Criterion | What we look for | Weight |
|---|---|---|
| Correctness | `.shift(1)` everywhere, costs applied, metrics computed correctly, notebook runs top to bottom | 40% |
| Comparison | Table and charts include buy-and-hold for every stock; numbers are net of costs | 25% |
| Observations | Honest, specific: which strategy won on which metric, and why you might not trust it | 20% |
| Clarity | Readable code, functions reused across stocks, no copy-pasted blocks per ticker | 15% |
| Stretch / contest | Bonus, not required | + |

A strategy that **loses** to buy-and-hold, analysed honestly, scores higher than a "great" result with a look-ahead bug.

## Common mistakes

- Multiplying `signal * returns` without `.shift(1)`.
- Using `(rsi < 30).astype(int)` instead of a hold-until-exit signal.
- Comparing with buy-and-hold over a **different** date range.
- Summing daily returns instead of compounding them.
- Choosing the best of many settings and reporting its in-sample result as if it were a forecast.
