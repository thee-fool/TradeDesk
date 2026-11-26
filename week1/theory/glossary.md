# Week 1 Glossary

| Term | Meaning |
|---|---|
| **Adjusted price** | Price history rewritten to remove the effect of splits and dividends, so returns are real. |
| **Annualised return (CAGR)** | The constant yearly return that would produce the same total return. |
| **Ask / Bid** | Lowest price a seller will accept / highest price a buyer will pay. |
| **Backtest** | Simulating a strategy on historical data, using only what was known each day. |
| **Basis point (bp)** | 0.01%. 10 bp = 0.1%. |
| **Benchmark** | What you compare against; in Week 1, buy-and-hold of the same stock. |
| **Bollinger Bands** | SMA ± k standard deviations; a volatility envelope around the price. |
| **Buy-and-hold** | Buy at the start, never sell. The baseline every strategy must beat. |
| **Candlestick** | Chart of one bar: body from open to close, wicks to high and low. |
| **Crossover** | The day one line crosses another (e.g. fast SMA crosses slow SMA). |
| **Drawdown** | Fall from the previous peak of the equity curve. **Max drawdown** is the worst one. |
| **EMA** | Exponential moving average; weights recent prices more. |
| **Equity curve** | Value of $1 (or your portfolio) over time: `(1 + returns).cumprod()`. |
| **Exposure** | Fraction of time the strategy holds a position. |
| **Flat** | No position; in cash. |
| **In-sample / Out-of-sample** | Data used to build/tune a strategy / data held back to test it. |
| **Long** | Owning the asset; profits when the price rises. |
| **Look-ahead bias** | Using information in a backtest that wasn't available at decision time. |
| **MACD** | EMA₁₂ − EMA₂₆, plus a 9-day EMA "signal line" of it. |
| **Mean reversion** | Bet that prices that moved far from normal will come back. |
| **Momentum / trend following** | Bet that prices keep moving in the same direction. |
| **OHLCV** | Open, High, Low, Close, Volume: a daily bar. |
| **Overfitting** | Tuning a strategy to past noise, so it fails on new data. |
| **Position** | What you actually hold each day (`1`, `0`, `-1`); the signal shifted by one day. |
| **Regime** | A market "mood" lasting months: trending, choppy, calm, volatile. |
| **Return** | Percentage change in value: `P_t / P_{t-1} − 1`. |
| **RSI** | Relative Strength Index, 0–100; compares average gains to average losses. |
| **Sharpe ratio** | Annualised average return divided by annualised volatility. |
| **Short** | Borrowing and selling an asset; profits when the price falls. Unlimited loss in theory. |
| **Signal** | What the rule wants, decided at today's close. |
| **Slippage** | Getting a worse price than expected when trading. |
| **SMA** | Simple moving average of the last *n* closes. |
| **Spread** | Ask minus bid. |
| **Survivorship bias** | Testing only on things that survived to today, which makes the past look better. |
| **Ticker** | A stock's short code (AAPL, MSFT, RELIANCE.NS). |
| **Turnover** | How much a strategy trades; drives costs. |
| **Volatility** | Standard deviation of returns; how bumpy the price is. |
| **Warm-up period** | The first rows where an indicator has no valid value yet. |
