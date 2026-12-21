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
| ✓ | End-of-week quiz | [quiz.md](quiz.md) | n/a | 10 min |

Stuck on a word? See the [glossary](theory/glossary.md). Stuck on a concept? See the [reference videos](videos.md).

## How the notebooks work

- **`notebooks/*.ipynb`** are fill-in-the-blank: replace each `None  # TODO` with your code.
- **Check cells** print ✅ (correct), ❌ (not right yet) or ⏳ (not done yet / crashed).
- **`notebooks/solutions/`** has complete versions. Try first, then compare. Copying without understanding will hurt in Week 3, when agents start calling these functions.
- No internet, or Yahoo is down? `load_prices` falls back to clearly-labelled **synthetic** prices so the code still runs. The numbers then mean nothing about real stocks; rerun with internet before drawing conclusions.
- Done = **Runtime → Restart session and run all** works top to bottom.

## Check-ins

**End of week:** a few of you demo your strategy (5 min each), then everyone takes the 5-question [quiz](quiz.md).

## Before Week 2

- Assignment pushed to your private repo.
- Create free accounts at [Groq](https://console.groq.com) and [Google AI Studio](https://aistudio.google.com). You'll need API keys in Session 1 of Week 2. **Never paste keys into notebooks you commit.**
- Optional: watch Andrej Karpathy's [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (1 hr).

## Further reading

- [Reference videos](videos.md) for each Week 1 topic
- [Kaggle Learn: Python](https://www.kaggle.com/learn/python) and [Pandas](https://www.kaggle.com/learn/pandas)
- [Investopedia](https://www.investopedia.com) for any indicator or metric (search "Sharpe ratio", "RSI", "maximum drawdown")
- Library docs: [yfinance](https://github.com/ranaroussi/yfinance) · [ta](https://github.com/bukosabino/ta) · [mplfinance](https://github.com/matplotlib/mplfinance)
