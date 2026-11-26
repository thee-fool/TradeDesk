# Week 1: Python and Trading Basics

**≈8–9 hrs** (3 live sessions ≈ 5 hrs + assignment ≈ 3–4 hrs) · Learning environment: **Google Colab**

By the end of the week you'll have built and honestly tested a simple trading strategy. That strategy becomes the **quant signal** your AI trading desk filters in Weeks 4–5.

## Learning goals

After this week you can:

1. Write the Python the project needs: lists, dicts, loops, functions, a small class, and read tracebacks.
2. Explain OHLCV bars, candlesticks, adjusted prices, and long vs. short.
3. Download, clean, save and plot market data with `yfinance` and pandas.
4. Compute SMA, EMA, RSI and MACD from scratch and check them against the `ta` library.
5. Turn rules into signals and backtest them **without look-ahead**, **with costs**.
6. Measure total return, CAGR, Sharpe ratio and max drawdown, and compare with buy-and-hold.
7. Recognise overfitting and test on data the strategy hasn't seen.

## Path through the week

For each session: skim the **theory** before (≈15 min), work through the **notebook** during or after.

| # | Session | Theory | Notebook | Time |
|---|---|---|---|---|
| 1 | Python refresher | [01_python_refresher](theory/01_python_refresher.md) | [01_python_refresher.ipynb](notebooks/01_python_refresher.ipynb) | 1.5 h |
| 2 | Pandas and the stock market | [02_how_markets_work](theory/02_how_markets_work.md) · [03_pandas_for_market_data](theory/03_pandas_for_market_data.md) | [02_pandas_and_market_data.ipynb](notebooks/02_pandas_and_market_data.ipynb) | 1.5 h |
| 3a | Technical indicators | [04_technical_indicators](theory/04_technical_indicators.md) | [03_technical_indicators.ipynb](notebooks/03_technical_indicators.ipynb) | 35 min |
| 3b | Signals, backtesting, metrics | [05_signals_backtesting_metrics](theory/05_signals_backtesting_metrics.md) | [04_backtesting.ipynb](notebooks/04_backtesting.ipynb) | 75 min |
| 3c | Git and GitHub | [06_git_and_github](theory/06_git_and_github.md) | n/a | 10 min |
| ★ | **Assignment** | [assignment.md](assignment.md) | [05_week1_assignment.ipynb](notebooks/05_week1_assignment.ipynb) | 3–4 h |
| ★ | Contest (optional) | [contest/README.md](contest/README.md) | n/a | n/a |
| ✓ | End-of-week quiz | [quiz.md](quiz.md) | n/a | 10 min |

Stuck on a word? See the [glossary](theory/glossary.md).

## How the notebooks work

- **`notebooks/*.ipynb`** are fill-in-the-blank: replace each `None  # TODO` with your code.
- **Check cells** print ✅ (correct), ❌ (not right yet) or ⏳ (not done yet / crashed).
- **`notebooks/solutions/`** has complete versions. Try first, then compare. Copying without understanding will hurt in Week 3, when agents start calling these functions.
- No internet, or Yahoo is down? `load_prices` falls back to clearly-labelled **synthetic** prices so the code still runs. The numbers then mean nothing about real stocks; rerun with internet before drawing conclusions.
- Done = **Runtime → Restart session and run all** works top to bottom.

## Session plan (for mentors)

**Session 1: Python refresher (≈1.5 h)**
- 5-min demo of the finished thing: an equity-curve chart from notebook 04.
- Colab setup (10 min) → basics: types, lists, dicts, loops, `percent_change` (40) → `Portfolio` class (15) → reading errors + spot-the-bug (10) → biggest one-day jump (15).
- Quick poll to find Python beginners; pair them with stronger coders in pods of 3–4.

**Session 2: Pandas and the market (≈1.5 h)**
- How the market works (20) → `yf.download`, CSV save/reload (15) → pandas essentials: `.loc`, `.pct_change`, `.cumprod`, `.rolling`, `.shift` (35) → plotting and candlesticks (15) → hands-on: best/worst day for 3 stocks.
- Here and there: the 2010 Flash Crash story; the "up or down next?" hidden-chart game.

**Session 3: Indicators and backtesting (≈2 h)**
- Indicators from scratch, then `ta` (35) → rules to signals (20) → backtesting with live **spot the bug** on a backtest missing `.shift(1)` (30) → metrics vs. buy-and-hold (25).
- Here and there: the overfitting demo (grid search, then the next year); announce the contest; Git in 10 minutes.

**End of week:** 3–4 demos (5 min each) → 5-question quiz → contest results.

## Before Week 2

- Assignment pushed to your private repo.
- Create free accounts at [Groq](https://console.groq.com) and [Google AI Studio](https://aistudio.google.com). You'll need API keys in Session 1 of Week 2. **Never paste keys into notebooks you commit.**
- Optional: watch Andrej Karpathy's [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (1 hr).

## Further reading

- [Kaggle Learn: Python](https://www.kaggle.com/learn/python) and [Pandas](https://www.kaggle.com/learn/pandas)
- [Investopedia](https://www.investopedia.com) for any indicator or metric (search "Sharpe ratio", "RSI", "maximum drawdown")
- Library docs: [yfinance](https://github.com/ranaroussi/yfinance) · [ta](https://github.com/bukosabino/ta) · [mplfinance](https://github.com/matplotlib/mplfinance)
