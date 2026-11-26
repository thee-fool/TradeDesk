# Week 1 Quiz

Five questions for the end-of-week check (≈10 min), on look-ahead bias, the Sharpe ratio and drawdown. Answers are folded under each question; mentors can run it live (e.g. with a poll) before revealing them. Bonus questions follow for self-study.

---

**1. Which line computes strategy returns without look-ahead bias?**

- A. `signal * returns`
- B. `signal.shift(1) * returns`
- C. `signal.shift(-1) * returns`
- D. `signal * returns.shift(1)`

<details><summary>Answer</summary>

**B.** The signal is decided at day *t*'s close, so it can only earn day *t+1*'s return. Shifting the signal *down* one row lines the decision up with the next day's return. A trades on information you didn't have yet; C uses tomorrow's signal (worse); D pairs today's signal with *yesterday's* return, which is backwards.

</details>

---

**2. A pod-mate's SMA crossover strategy shows a Sharpe ratio of 6 on two years of daily data. What's your first reaction?**

- A. Great strategy, put it in the final project.
- B. Check for a look-ahead bug (e.g. a missing `.shift(1)`).
- C. Lower the costs to make it even better.
- D. It's normal for momentum strategies.

<details><summary>Answer</summary>

**B.** A simple daily rule with Sharpe > 3 is almost always a bug. Check the shift, the data, and whether parameters were tuned on the same period.

</details>

---

**3. Strategy X: daily mean return 0.06%, daily standard deviation 1.2%. What's its annualised Sharpe ratio (risk-free rate 0)?**

- A. 0.05
- B. 0.79
- C. 12.6
- D. 0.20

<details><summary>Answer</summary>

**B.** 0.0006 / 0.012 = 0.05 per day; × √252 ≈ 15.87 → **≈ 0.79**. (A forgets to annualise; C multiplies by 252 instead of √252.)

</details>

---

**4. An equity curve goes 1.00 → 1.40 → 1.05 → 1.20 → 1.50. What's the maximum drawdown?**

- A. −5%
- B. −25%
- C. −35%
- D. 0%, because it ended at a new high

<details><summary>Answer</summary>

**B.** The worst fall from a previous peak: 1.05 / 1.40 − 1 = **−25%**. Ending at a new high doesn't erase the drawdown you lived through.

</details>

---

**5. You test 80 moving-average settings on 2022–2023 and the best one has a Sharpe of 2.1. What's the honest next step?**

- A. Report 2.1 as the expected Sharpe.
- B. Run that one setting, once, on a later period it hasn't seen (e.g. 2024), and report that.
- C. Try 80 more settings to find something even better.
- D. Average the 80 Sharpe ratios.

<details><summary>Answer</summary>

**B.** The best of 80 tries is biased upward by luck (overfitting). Only an untouched out-of-sample period tells you what to expect. This is the logic behind the contest's hidden period and TradeDesk's post-cutoff test.

</details>

---

## Bonus (self-study)

**6.** Why does `(1 + r).cumprod()` give the growth of $1, while `r.cumsum()` doesn't?

<details><summary>Answer</summary>Returns compound: each day's return applies to the value at the end of the previous day, so growth factors multiply. Summing ignores compounding (e.g. +10% then −10% sums to 0 but you're actually down 1%).</details>

**7.** Your RSI strategy is coded as `(rsi < 30).astype(int)`. What's wrong with it if the rule is "buy below 30, sell above 70"?

<details><summary>Answer</summary>It exits the day RSI rises back above 30, instead of holding until RSI goes above 70. The rule needs memory: set 1 below 30, 0 above 70, then forward-fill.</details>

**8.** A strategy trades 50 round trips a year at 10 bp per trade. Roughly how much do costs take per year?

<details><summary>Answer</summary>50 round trips = 100 trades × 0.10% = about 10% a year.</details>

**9.** Why might backtesting only on AAPL, MSFT and NVDA make a strategy look better than it really is?

<details><summary>Answer</summary>Survivorship/selection bias: you picked them knowing they were big winners. A long-only strategy on known winners benefits from that hindsight.</details>

**10.** In Week 5 you'll run the agent desk on real tickers and on anonymised ones (`ASSET_A`, dates hidden). If it does much better on the real ones, what does that suggest?

<details><summary>Answer</summary>The LLM is likely remembering what happened to those companies from its training data (memorization/leakage), not reasoning from the information it was given.</details>
