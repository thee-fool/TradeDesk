# 1. Agents, and Why We Build Them as Graphs

> **Session 1, part 1 · ≈20 min** · Notebook: [`01_langgraph_basics.ipynb`](../notebooks/01_langgraph_basics.ipynb)

In Week 2 you built two single agents: a News analyst and a Report analyst. This week you connect several agents into a **desk**: a team that looks at one trade proposal and decides what to do with it. This page explains what we mean by "agent" and why we wire them together as a **graph**.

---

## 1.1 What is an agent?

The word is used loosely. In this course:

> An **agent** is an LLM with a **role**, some **inputs** (and maybe tools), and a **fixed output format**.

| Agent | Role | Input | Output |
|---|---|---|---|
| News analyst | judge recent news | headlines up to today | `AnalystReport` |
| Bull researcher | argue *for* the trade | analyst reports, the debate so far | a short argument |
| Trader | propose what to do | reports + debate + the quant signal | `TradeProposal` |

Some "agents" on our desk aren't LLMs at all. The technical analyst is plain Python (indicators from Week 1), and the risk manager is mostly plain Python rules. That's on purpose: **use the model only where judgement on text is needed**. Code is free, instant, and does the same thing every time.

## 1.2 Why not one big prompt?

You could paste everything into one prompt: *"Here are prices, headlines and a 10-K. Should I buy?"* It sometimes works. But:

- **You can't see why.** One blob of text in, one answer out. Which part of the input changed its mind?
- **You can't test parts.** You can't check the news judgement apart from the risk judgement.
- **Long prompts get skimmed.** Models pay less attention to details buried in a long context.
- **Rules can be argued away.** "Never exceed 10%" inside a prompt is a request, not a guarantee (session 3).
- **You can't compare.** Weeks 4–5 ask *"does the debate help?"*. You can only answer that if the debate is a separate part you can switch off.

Splitting the work into roles gives you small, testable, replaceable pieces, and a **log** of what each piece said.

## 1.3 Why a graph?

A desk is a set of steps with an order:

```
                 ┌─ technical ─┐
quant signal ──► ├─ news ──────┤──► bull ⇄ bear ──► trader ──► risk ──► fund manager ──► decision
                 └─ report ────┘     (N rounds)                  │
                                                                 └── veto ──► SKIP
```

Some steps run **in parallel** (the three analysts don't need each other), some **loop** (the debate), some **branch** (if risk vetoes, skip the fund manager). A **graph** describes exactly that:

- **Nodes** are the steps (Python functions).
- **Edges** say what runs next.
- **Conditional edges** choose the next step based on the current state.
- **State** is the shared notebook every node reads from and writes to.

**LangGraph** is a library for building such graphs on top of LangChain. It runs the nodes in the right order, merges their outputs into the state, can save the state after every step, and lets you stream or draw the whole thing.

## 1.4 Workflows vs. agents

There is a spectrum:

| Workflow | ←→ | Autonomous agent |
|---|---|---|
| **You** decide the steps and their order | | The **model** decides what to do next |
| Predictable, testable, cheap | | Flexible, but can wander, loop or overspend |
| Our desk (mostly) | | The tool loop from Week 2 |

Our desk is mostly a **workflow** with LLMs inside some steps. Only small parts (like a tool-calling analyst) let the model choose. For money decisions you want the structure fixed and visible, and the free tier's ~100 requests a day makes wandering agents expensive anyway.

## 1.5 The TradeDesk you'll build

Inspired by the [TradingAgents paper](https://arxiv.org/abs/2412.20138) (Xiao et al., 2024), which models a real trading firm:

1. **Quant signal.** Your Week 1 strategy proposes a trade, e.g. *BUY KSTR, 5% of the portfolio*.
2. **Analyst team.** Technical (code), News (LLM), Report (LLM + retrieval) each write an `AnalystReport`.
3. **Research debate.** A bull and a bear argue for N rounds, using only the reports.
4. **Trader.** Reads everything and proposes `TAKE`, `SKIP` or `RESIZE` with a size.
5. **Risk manager.** Hard rules in code: position limit, no new trades right before earnings, smaller trades during a drawdown. It can **veto**.
6. **Fund manager.** Makes the final call within the limits risk allows, and explains it.

Everything is written to a **decision record**, so a human can audit any decision later.

The big question of Weeks 4–5: does this desk make *better* decisions than the quant signal alone? This week you build it; next week you measure it.

---

## 1.6 Check yourself

1. In this course, what three things make an LLM call an "agent"?
2. Give two reasons to split a decision into several agents instead of one prompt.
3. Why is the technical analyst plain Python instead of an LLM?
4. Which parts of the desk run in parallel, which loop, and which branch?

<details><summary>Answers</summary>

1. A role, its inputs (and maybe tools), and a fixed output format.
2. Any two of: you can see and log what each part said; you can test parts separately; shorter prompts are read more carefully; you can switch parts off to measure whether they help; rules can live in code instead of prompts.
3. Indicators are exact calculations. Code does them for free, instantly and correctly; an LLM would be slower, cost quota and might get the maths wrong (Week 2, notebook 03).
4. Parallel: the three analysts. Loop: the bull/bear debate. Branch: after the risk check (veto → skip, otherwise → fund manager).

</details>
