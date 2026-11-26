# 1. Python Refresher

> **Session 1 · ≈1.5 hrs** · Notebook: [`01_python_refresher.ipynb`](../notebooks/01_python_refresher.ipynb)

This is the Python you need for the whole project, and nothing more. If you already write Python comfortably, skim the headings, do the exercises in the notebook, and help your pod-mates.

---

## 1.1 Working in Google Colab

Colab is a Jupyter notebook that runs on Google's computers, so you don't need to install anything.

- A notebook is a list of **cells**. *Code cells* run Python; *text cells* hold notes (Markdown).
- Run a cell with **Shift + Enter**. The number in `[ ]` next to a cell shows the order cells were run in.
- Variables live in the **runtime** (the Python process behind the notebook). If you run cells out of order, the runtime may hold values that the code on screen no longer explains. When things get weird: **Runtime → Restart session**, then **Run all**.
- Install a package with `%pip install yfinance` in a cell. Packages vanish when the runtime resets, so keep install lines at the top of the notebook.
- Files you save in Colab (`/content/...`) also vanish on reset. Save anything you want to keep to Google Drive or download it.

**Rule of thumb:** a notebook is "done" only when *Restart → Run all* works from top to bottom.

---

## 1.2 Data types

| Type | Example | Used for |
|---|---|---|
| `int` | `100` | counts, number of shares |
| `float` | `189.84` | prices, returns |
| `str` | `"AAPL"` | tickers, names |
| `bool` | `True` | "is the signal on?" |
| `None` | `None` | "no value yet" |

```python
price = 189.84          # float
shares = 10             # int
ticker = "AAPL"         # str
in_market = True        # bool
type(price)             # <class 'float'>
```

Floats are approximate: `0.1 + 0.2` is `0.30000000000000004`. That's normal; compare floats with a tolerance (`abs(a - b) < 1e-9`) rather than `==`.

---

## 1.3 Lists: an ordered sequence

A week of closing prices is a natural list:

```python
prices = [190.0, 192.5, 191.0, 195.2, 194.8]

prices[0]        # 190.0   first item (Python counts from 0)
prices[-1]       # 194.8   last item
prices[1:3]      # [192.5, 191.0]  slice: start included, end excluded
len(prices)      # 5
prices.append(196.1)
max(prices), min(prices), sum(prices) / len(prices)
```

A **list comprehension** builds a new list in one line:

```python
doubled = [p * 2 for p in prices]
above_192 = [p for p in prices if p > 192]
```

---

## 1.4 Dictionaries: look things up by name

```python
last_price = {"AAPL": 190.0, "MSFT": 420.0}

last_price["AAPL"]              # 190.0
last_price["NVDA"] = 130.0      # add a key
"MSFT" in last_price            # True
last_price.get("TSLA")          # None instead of an error
last_price.get("TSLA", 0.0)     # 0.0 default

for ticker, price in last_price.items():
    print(ticker, price)
```

Later, every agent in TradeDesk writes its report into a shared dictionary-like *state*. Dictionaries are everywhere.

---

## 1.5 Loops and if/else

```python
for i in range(1, len(prices)):
    change = prices[i] - prices[i - 1]
    if change > 0:
        print(f"Day {i}: up {change:.2f}")
    elif change < 0:
        print(f"Day {i}: down {abs(change):.2f}")
    else:
        print(f"Day {i}: flat")
```

- `range(1, n)` gives `1, 2, …, n-1`.
- `f"{x:.2f}"` is an *f-string*: it formats `x` with 2 decimals.
- `enumerate(prices)` gives `(index, value)` pairs; `zip(a, b)` walks two lists together.

```python
for yesterday, today in zip(prices[:-1], prices[1:]):
    ...
```

---

## 1.6 Functions

A function packages a calculation you'll reuse:

```python
def percent_change(old, new):
    """Return the percentage change from old to new, e.g. 100 -> 110 gives 10.0."""
    if old == 0:
        raise ValueError("old price cannot be zero")
    return (new - old) / old * 100
```

- The text in triple quotes is a **docstring**: it explains what the function does.
- `return` sends a value back. A function without `return` returns `None` (a classic bug).
- **Percent change is not symmetric.** Up 10% then down 10% leaves you at 99, not 100: `100 × 1.10 × 0.90 = 99`. Returns *multiply*; they don't add. We'll use this a lot.

---

## 1.7 Classes: the bare minimum

A class bundles data (*attributes*) with the functions that change it (*methods*). A portfolio is a good example: it has cash and holdings, and you can buy and sell.

```python
class Portfolio:
    def __init__(self, cash):
        self.cash = cash
        self.holdings = {}           # ticker -> number of shares

    def buy(self, ticker, shares, price):
        cost = shares * price
        if cost > self.cash:
            raise ValueError("not enough cash")
        self.cash -= cost
        self.holdings[ticker] = self.holdings.get(ticker, 0) + shares

    def sell(self, ticker, shares, price):
        if self.holdings.get(ticker, 0) < shares:
            raise ValueError("not enough shares")
        self.holdings[ticker] -= shares
        self.cash += shares * price

    def value(self, prices):
        return self.cash + sum(n * prices[t] for t, n in self.holdings.items())
```

- `__init__` runs when you create the object: `p = Portfolio(10_000)`.
- `self` is "this particular portfolio". `p.buy("AAPL", 5, 190)` calls `buy` with `self = p`.

That's all the object-oriented programming this course needs. In Weeks 2–3 you'll mostly *use* classes from libraries (LangChain models, Pydantic schemas), not write big ones.

---

## 1.8 Reading errors

When something breaks, Python prints a **traceback**. Read it **bottom-up**:

```
Traceback (most recent call last):
  File "<ipython-input-3>", line 4, in <module>
    total = value_of(portfolio)
  File "<ipython-input-2>", line 2, in value_of
    return holdings["NVDA"] * prices["NVDA"]
KeyError: 'NVDA'
```

1. **Last line** = what went wrong: `KeyError: 'NVDA'` (asked a dict for a key it doesn't have).
2. **The line above it** = where: inside `value_of`, the `return` line.
3. Lines higher up = how the program got there.

The three errors you'll meet most:

| Error | Meaning | Typical cause |
|---|---|---|
| `KeyError` | dict/DataFrame has no such key or column | typo in a ticker or column name (`"close"` vs `"Close"`) |
| `IndexError` | list position out of range | `prices[10]` on a 10-item list (last index is 9) |
| `TypeError` | wrong type for the operation | `"190" + 5`, or calling something that is `None` |

Also common: `NameError` (variable not defined: often a cell you didn't run), `ValueError` (right type, bad value), `AttributeError` (object has no such method: e.g. calling `.append` on a DataFrame).

`try` / `except` lets you handle an error on purpose:

```python
try:
    p.sell("AAPL", 1_000, 190)
except ValueError as e:
    print("Trade rejected:", e)
```

Use it when you *expect* a failure and know what to do (a risk check rejects a trade, an API is down). Don't wrap everything in `try` to make errors disappear; a hidden error is worse than a loud one.

### Using an LLM to explain errors

Pasting a traceback into an LLM is fine, and often fast. But **read the explanation and understand the fix before you apply it.** If you can't say in one sentence why the fix works, you'll hit the same bug next week. (In Week 2 we'll see that LLMs also confidently make things up, which is exactly why reading matters.)

---

## 1.9 Check yourself

1. What does `prices[-2]` return for `[1, 2, 3, 4]`?
2. Why does `percent_change(100, 110)` followed by `percent_change(110, 99)` not "cancel out"?
3. What does a function return if it has no `return` statement?
4. You see `KeyError: 'Close'` but the DataFrame clearly has prices. What's the first thing you check?
5. When would you deliberately use `try`/`except` in a trading system?

<details><summary>Answers</summary>

1. `3`.
2. +10% then −10% gives 0.99× the start: percentages apply to different bases, so returns compound (multiply) rather than add.
3. `None`.
4. The exact column names (`df.columns`): case, spaces, or a MultiIndex from yfinance.
5. When you expect a specific failure and have a sensible fallback: a rejected order, a missing data day, a rate-limited API.

</details>
