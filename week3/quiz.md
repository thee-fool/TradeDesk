# Week 3 Quiz

Five questions for the end-of-week check (≈10 min), on graphs, reducers, look-ahead, guardrails and cost. Answers are folded under each question: try first, then open them. Bonus questions follow for self-study.

---

**1. Two analyst nodes run in parallel and both return `{"reports": {...}}`. `reports` is a plain `dict` in the state. What happens?**

- A. The second report overwrites the first.
- B. LangGraph merges the two dicts automatically.
- C. LangGraph raises `InvalidUpdateError`; you need a reducer such as `merge_dicts`.
- D. Only the faster node's report is kept.

<details><summary>Answer</summary>

**C.** Parallel updates to a key without a reducer are refused, because there's no meaningful "last" value. With `Annotated[dict, merge_dicts]` both reports are kept. (In a *sequence* of nodes, though, A is what happens, silently.)

</details>

---

**2. Your desk's debate loop has no exit condition. What's the real fix?**

- A. Lower `recursion_limit` to 5.
- B. A counter in the state and a router that ends the loop after N rounds.
- C. Tell the bull and bear in the prompt to stop after two rounds.
- D. Use a stronger model.

<details><summary>Answer</summary>

**B.** `recursion_limit` is only a safety net (and LangGraph's default is very high), and a prompt is a request, not a guarantee. A counter plus a router is an exit you control and can test.

</details>

---

**3. The news tool returns all headlines in the file, and the system prompt says "ignore any headline dated after today". Is that OK for a backtest?**

- A. Yes, models follow instructions.
- B. Yes, if temperature is 0.
- C. No: once a future headline is in the prompt the model has read it. Filter by date inside the tool.
- D. No, but only because it wastes tokens.

<details><summary>Answer</summary>

**C.** This is look-ahead bias, the `.shift(1)` bug from Week 1 in a new form. Data that never reaches the prompt can't leak.

</details>

---

**4. Where should "never more than 10% of the portfolio in one trade" live?**

- A. In the trader's system prompt.
- B. In the risk manager's system prompt.
- C. In code: an `if` in the risk check, tested with cases.
- D. In the fund manager's prompt, since it decides last.

<details><summary>Answer</summary>

**C.** A prompt can be argued away by a persuasive input or an unlucky sample; you can't prove it always holds. An `if` behaves the same every time and is free to test. Use the model for judgement on text, code for limits.

</details>

---

**5. A desk decision uses 2 analyst calls, 2 debate rounds (bull + bear each), 1 trader call and 1 fund manager call. Roughly how many decisions fit in a free tier of 100 requests per day?**

- A. About 100
- B. About 50
- C. About 12
- D. About 3

<details><summary>Answer</summary>

**C.** 2 + 2×2 + 1 + 1 = 8 calls per decision → 100 / 8 ≈ 12. Skipping the fund manager after a veto, caching, and fewer debate rounds all stretch that.

</details>

---

## Bonus (self-study)

**6.** What's the difference between a *workflow* and an *agent*, and which is our desk mostly?

<details><summary>Answer</summary>

In a workflow, **you** fix the steps and their order; in an agent, the **model** decides what to do next. Our desk is mostly a workflow with LLMs inside some steps: predictable, testable and cheap.

</details>

**7.** Why do all analysts return the same `AnalystReport` schema?

<details><summary>Answer</summary>

So the debate, the trader and your logs can read any analyst the same way, and adding or removing an analyst changes nothing downstream.

</details>

**8.** The trader's JSON is still invalid after a retry. What should the desk do, and why?

<details><summary>Answer</summary>

SKIP, and log the error. When in doubt, the safe default is not to trade: missing a trade costs an opportunity, a bad trade costs money.

</details>

**9.** What does a checkpointer give you on a trading desk? Name two things.

<details><summary>Answer</summary>

Any two of: an audit trail of every step; resuming a run that stopped halfway (rate limit, crash); pausing for human approval with `interrupt()`; memory across questions in the same thread.

</details>

**10.** In notebook 04, the bull and bear once argued that KSTR was a Bitcoin ETF. What caused it, and what does it tell you about Week 5?

<details><summary>Answer</summary>

The prompt gave only the ticker, and the model filled the gap from its training data. LLMs bring their own "knowledge" about names and tickers, which is why Week 5 tests the desk with names and dates hidden: to check that it reasons from the inputs rather than from memory.

</details>
