# Week 3: AI Agents with LangGraph

**≈8–9 hrs** (3 live sessions ≈ 5 hrs + assignment ≈ 3–4 hrs) · Learning environment: **Google Colab** · Needs your free **Groq** API key from Week 2

This week you connect agents into a **trading desk**. A quant signal from Week 1 proposes a trade; a team of analysts reports on it, a bull and a bear debate it, a trader proposes what to do, a risk manager enforces hard limits, and a fund manager makes the final call. You build it as a **LangGraph** graph, test it on three made-up decision days, and keep a record of every decision.

## Learning goals

After this week you can:

1. Explain what an agent is, and why a desk of small agents beats one big prompt.
2. Build LangGraph graphs: state, nodes, edges, branches, loops with an exit, parallel nodes with reducers.
3. Rebuild the tool loop as a graph, use `create_agent`, and give agents memory with checkpoints.
4. Write tools and prompts that never see data from after the decision day.
5. Build an analyst team that shares one report format and survives a crashing member.
6. Run a bull vs. bear debate, get a validated trade proposal, and enforce risk limits **in code**.
7. Count, cap and save model calls, and log every decision so it can be audited.

## Before Session 1

- Your `GROQ_API_KEY` is still in Colab Secrets from Week 2 (🔑 icon, *Notebook access* on). Nothing new to sign up for.
- Skim the [TradingAgents paper](https://arxiv.org/abs/2412.20138), sections 1–3 (≈20 min). This week's desk is a small version of it.

## Path through the week

For each session: skim the **theory** before (≈15 min), work through the **notebook** during or after.

| # | Session | Theory | Notebook | Time |
|---|---|---|---|---|
| 1 | LangGraph basics (no API calls) | [01_agents_and_graphs](theory/01_agents_and_graphs.md) · [02_langgraph_basics](theory/02_langgraph_basics.md) | [01_langgraph_basics.ipynb](notebooks/01_langgraph_basics.ipynb) | 1.5 h |
| 2a | Agents with tools and memory | [03_tools_memory_checkpoints](theory/03_tools_memory_checkpoints.md) | [02_agents_tools_memory.ipynb](notebooks/02_agents_tools_memory.ipynb) | 50 min |
| 2b | The analyst team | [04_multi_agent_desk](theory/04_multi_agent_desk.md) (4.1–4.3) | [03_analyst_team.ipynb](notebooks/03_analyst_team.ipynb) | 50 min |
| 3 | Debate, trader and risk | [04_multi_agent_desk](theory/04_multi_agent_desk.md) (4.4–4.7) · [05_guardrails](theory/05_guardrails.md) | [04_debate_and_risk.ipynb](notebooks/04_debate_and_risk.ipynb) | 2 h |
| ★ | **Assignment** | [assignment.md](assignment.md) | [05_week3_assignment.ipynb](notebooks/05_week3_assignment.ipynb) | 3–4 h |
| ✓ | End-of-week quiz | [quiz.md](quiz.md) | n/a | 10 min |

Stuck on a word? See the [glossary](theory/glossary.md). Stuck on a concept? See the [reference videos](videos.md).

## How the notebooks work

- Same as before: replace each `None  # TODO` (or `return ...  # TODO`) with your code; **check cells** print ✅, ❌ or ⏳.
- **Most checks use a fake scripted model**, so they cost nothing and give the same result every time. Notebook 01 uses no model at all.
- Each notebook says how many real requests it uses. Roughly: 01 → 0, 02 → 5, 03 → 5, 04 → 10, assignment → 25.
- **Free limits:** about **100 requests per day per model** on Groq's free plan. Re-run single cells rather than *Run all* (answers are cached for the session). Out of requests? Each model has its own limit: set `GROQ_MODEL = "openai/gpt-oss-120b"` or `"qwen/qwen3.8-27b"` in the setup cell, or `PROVIDER = "gemini"`.
- **Data:** `data/scenarios.json` (three decision days) and `data/kstr_prices.json` are **made up**, for the same fictional Kestrel Robotics as Week 2. Each scenario also contains headlines and prices from *after* its decision day, on purpose: your tools must never show them to the desk.
- Done = **Runtime → Restart session and run all** works top to bottom.

## Check-ins

- **Mid-week:** show your analyst team's three reports for S2, and the debate from notebook 04.
- **End of week:** a few of you demo your desk (5 min each): the three decisions, and the line in the record that decided each one. Then everyone takes the 5-question [quiz](quiz.md).

## Before Week 4

- Assignment pushed to your private repo, with `decisions.jsonl` (and without keys!).
- Keep your desk code. In Week 4 it runs inside a **backtest**: only on the days your Week 1 strategy signals a trade, with every tool limited to data before that day.
- Note your desk's calls per decision. It decides how many trades you can afford to test per day.

## Further reading

- [Reference videos](videos.md) for each Week 3 topic
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic): workflows vs. agents, and when simple is better
- Docs: [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) · [LangChain](https://python.langchain.com) · [Pydantic](https://docs.pydantic.dev)
- The paper behind the project: [TradingAgents](https://arxiv.org/abs/2412.20138) and its [code](https://github.com/TauricResearch/TradingAgents)
