# 2. How the Stock Market Works

> **Session 2, part 1 · ≈20 min** · Notebook: [`02_pandas_and_market_data.ipynb`](../notebooks/02_pandas_and_market_data.ipynb)

You don't need any finance background for this course. This page gives you just enough to understand the data you'll download and the decisions your agents will make.

---

## 2.1 What a stock is

A **stock** (or *share*) is a small piece of ownership in a company. If Apple has about 15 billion shares and you own 10, you own a tiny slice of Apple. Shares trade on **exchanges** (NYSE, Nasdaq in the US; NSE, BSE in India), and each company has a short code called a **ticker**: `AAPL`, `MSFT`, `JPM`. (On Yahoo Finance, Indian stocks carry a suffix: `RELIANCE.NS` for NSE.)

Why do prices move? Every trade needs a buyer and a seller. Buyers post the most they'll pay (**bid**), sellers post the least they'll accept (**ask**), and a trade happens when they meet. The gap between them is the **spread**. When more people want to buy than sell at the current price, the price rises until enough sellers appear, and vice versa. News, earnings, interest rates, and plain mood all shift that balance.

An **index** (S&P 500, Nifty 50) is a basket of stocks used to measure "the market". An **ETF** (like `SPY`) is a fund that trades like a single stock and tracks an index.

---

## 2.2 A day of trading as five numbers: OHLCV

Most free data comes as **daily bars**. Each trading day is summarised by:

| Field | Meaning |
|---|---|
| **Open** | price of the first trade of the day |
| **High** | highest price during the day |
| **Low** | lowest price during the day |
| **Close** | price of the last trade of the day |
| **Volume** | number of shares traded that day |

Always true: `Low ≤ Open, Close ≤ High`. If your data breaks this, it's broken.

There are about **252 trading days a year** (weekends and exchange holidays are skipped), so your data has gaps on weekends. That's expected, not missing data.

### Adjusted prices

Companies **split** shares (Apple did a 4-for-1 split in August 2020: one $400 share became four ~$100 shares) and pay **dividends** (cash to shareholders, after which the price drops by about that amount). Neither is a real gain or loss, but both show up as jumps in the raw price.

**Adjusted** prices rewrite history to remove those jumps, so returns computed from them are correct. In `yfinance`, `auto_adjust=True` (the default in current versions) gives you adjusted Open/High/Low/Close. **Use adjusted prices for backtests.**

---

## 2.3 Candlesticks

A **candlestick chart** draws each day's OHLC as one candle:

```
        │   ← upper wick: up to the High
      ┌─┴─┐
      │   │ ← body: between Open and Close
      │   │    green/hollow = Close > Open (up day)
      └─┬─┘    red/filled   = Close < Open (down day)
        │   ← lower wick: down to the Low
```

- A long body = the price moved a lot from open to close.
- Long wicks = the price swung far during the day but came back.
- A tiny body with long wicks = indecision.

Traders read patterns into candles. We'll *plot* them because they're a great way to see the data, but we won't trade on candle patterns.

---

## 2.4 Long and short

- **Long** = you buy, hoping the price goes **up**. Worst case: the stock goes to 0 and you lose 100%.
- **Short** = you borrow shares, sell them now, and buy them back later, hoping the price goes **down**. If the price rises instead, you lose, and because a price can rise without limit, **losses on a short are unlimited in theory**. Shorting also has borrowing fees.
- **Flat** = no position. Your money sits in cash.

In code we'll write a position as a number: `1` = long, `0` = flat, `-1` = short. Week 1 strategies are **long/flat only** (1 or 0). The final project's quant signal can emit `LONG`, `SHORT` or `FLAT`.

---

## 2.5 Returns: the language of trading

A **return** is the percentage change in value:

```
daily return_t = Close_t / Close_{t-1} − 1
```

Close goes 100 → 102: return = +2%. Returns are better than raw prices for comparing stocks: a $2 move means a lot more on a $20 stock than on a $500 one.

Returns **compound**. If you earn r₁, r₂, …, rₙ, your money grows to:

```
growth = (1 + r₁) × (1 + r₂) × … × (1 + rₙ)
```

That's why we use `.cumprod()` (cumulative product) on `1 + returns` in pandas, not `.cumsum()`.

---

## 2.6 Why is this hard? (and why we're careful)

- **Prices are noisy.** Most of the day-to-day move is close to random. A strategy that's right 52% of the time can be great; one that's right 50% of the time is a coin flip with costs.
- **Lots of people are already looking.** Obvious patterns tend to get traded away. This is the idea behind the *efficient market hypothesis*: prices already reflect public information, so beating the market consistently is hard.
- **The past only rhymes.** A rule that worked in 2021 may fail in 2024 because the market *regime* changed (calm vs. volatile, rising vs. falling rates).
- **Rare events matter a lot.** On **6 May 2010** (the *Flash Crash*), the Dow Jones index fell close to 1,000 points, about 9%, in minutes, and then recovered most of the drop within roughly half an hour. Some individual stocks briefly traded for a penny and others for $100,000. A backtest on daily closes barely sees this; a live system with automatic orders could have been wrecked by it.

This is why the whole course keeps asking one question: **"Would this really have worked, using only what we knew at the time?"**

### Classroom game: up or down next?

Your mentor will show you a price chart with the dates and the ticker hidden and ask: *will it go up or down next?* Most people do about as well as a coin. Keep this in mind for Week 5: an LLM that "knows" what Apple did in 2023 isn't predicting, it's *remembering*. That's exactly what TradeDesk's anonymisation test checks.

---

## 2.7 Check yourself

1. A stock's High is lower than its Close. What do you conclude?
2. Why use adjusted prices for a backtest?
3. What's the maximum you can lose on a long position? On a short?
4. Returns of +5%, −5%, +5%, −5%. Are you up, down or flat overall?
5. Roughly how many rows does 2 years of daily data have per stock?

<details><summary>Answers</summary>

1. The data is wrong (or the columns are mislabelled). Check before using it.
2. Splits and dividends create fake jumps in raw prices; adjusted prices remove them so returns are real.
3. Long: 100% of what you put in. Short: in theory unlimited, because the price can keep rising.
4. Down: 1.05 × 0.95 × 1.05 × 0.95 ≈ 0.995, about −0.5%.
5. About 2 × 252 ≈ 504.

</details>
