# 4. Multi-Agent Patterns and the TradeDesk

> **Session 2, part 2 and Session 3 · ≈1.5 h** · Notebooks: [`03_analyst_team.ipynb`](../notebooks/03_analyst_team.ipynb), [`04_debate_and_risk.ipynb`](../notebooks/04_debate_and_risk.ipynb)

Once you can build one agent, the hard part is making several of them **work together** without losing information, looping forever or burning your quota. This page covers the common patterns and how the TradeDesk uses them.

---

## 4.1 Common patterns

| Pattern | Shape | Good for | On our desk |
|---|---|---|---|
| **Pipeline** | A → B → C | Steps that need the previous result | trader → risk → fund manager |
| **Parallel team** | fan-out → fan-in | Independent views of the same input | the three analysts |
| **Debate** | A ⇄ B for N rounds | Testing an idea from both sides | bull vs. bear |
| **Supervisor** | a boss LLM picks the next worker | Open-ended tasks | not used (too unpredictable, too many calls) |

Most real systems mix these. Ours is a pipeline whose first step is a parallel team and whose middle is a debate.

## 4.2 A shared output format

Agents talk through the **state**, so everything they write must be easy for the next agent (and for your code) to read. All three analysts return the same schema:

```python
class AnalystReport(BaseModel):
    analyst: str                                           # "technical", "news", "report"
    stance: Literal["bullish", "bearish", "neutral"]
    confidence: float = Field(ge=0, le=1)
    key_points: list[str] = Field(max_length=4)
    summary: str
```

One schema means the debate, the trader and your logs can treat every analyst the same way, and adding a fourth analyst later changes nothing downstream.

## 4.3 The analyst team

- **Technical analyst:** plain Python. SMA 20/50, RSI 14, 20-day return and volatility from prices **up to `as_of`**, turned into a stance by simple rules. Zero API calls.
- **News analyst:** LLM. Headlines up to `as_of` → `AnalystReport`. No headlines → no call, neutral, confidence 0.
- **Report analyst:** LLM + retrieval. Looks up the relevant parts of the annual report (Week 2's RAG, or a simple keyword lookup) and reports the fundamental risks and strengths.

They run in parallel and write into `reports: Annotated[dict, merge_dicts]`, keyed by analyst name.

**Failures:** if one analyst crashes (rate limit, bad JSON), the desk should still decide. Wrap each analyst so that an error becomes a neutral report with confidence 0 and the error in the summary. A missing opinion is information; a crashed desk is nothing.

## 4.4 The debate

The **bull** argues for the trade, the **bear** against it. Each round, each sees the analyst reports and everything said so far, and must answer the other side's strongest point.

```python
class DeskState(TypedDict):
    ...
    debate: Annotated[list[dict], operator.add]      # {"side": "bull", "round": 1, "text": "..."}
    round: int
```

Why a debate helps (when it does):
- It forces the **case against** to be written down. A single LLM asked "should I buy?" tends to agree with whatever the input leans towards.
- The trader gets both sides in a short, structured form instead of raw data.

Why it might not: both sides are the same model with the same information, so they can agree too easily or repeat themselves, and each round costs 2 requests. Whether the debate is worth its cost is exactly what you'll test in Week 5 (by switching it off).

Keep arguments short (a word limit in the prompt) and the number of rounds small (1–2).

## 4.5 Trader, risk manager, fund manager

**Trader** (LLM) → a `TradeProposal`:

```python
class TradeProposal(BaseModel):
    action: Literal["TAKE", "SKIP", "RESIZE"]
    size: float = Field(ge=0, le=0.2)     # fraction of the portfolio
    reasoning: str
```

with a validator that enforces "SKIP means size 0, TAKE/RESIZE means size > 0".

**Risk manager** (code, see the next page) → approve, cut the size, or **veto**.

**Fund manager** (LLM, only if not vetoed) → the final decision and a short explanation, **within** the size risk allows. If risk vetoed, the fund manager isn't even called: code already knows the answer is SKIP, so asking a model would waste a request and add a chance of error.

## 4.6 The decision record

Each run ends with one record, saved as a line of JSON:

```json
{"scenario": "S2", "as_of": "2026-04-07", "quant_signal": "BUY 5%",
 "reports": {"technical": "bullish 0.65", "news": "bearish 0.8", "report": "bearish 0.7"},
 "debate_rounds": 2, "proposal": "SKIP 0.0", "risk": "approved",
 "decision": "SKIP", "size": 0.0, "llm_calls": 8, "news_dates_seen": ["2026-03-12", "...", "2026-04-07"]}
```

This is how you'll audit the desk, compare runs, and in Week 5 check that no future data was used.

## 4.7 How TradingAgents does it

The [TradingAgents paper](https://arxiv.org/abs/2412.20138) has the same roles, plus a few more (a sentiment analyst reading social media, three risk debaters with different appetites). Two ideas worth stealing:
- **Structured reports between teams**, not chat transcripts, so each agent reads a short summary.
- **Different models for different jobs:** a cheap fast model for analysts, a stronger model for the final decision.

And one caution the paper itself discusses: LLMs may already *know* what happened to famous stocks on famous dates. A desk that "predicts" Apple in 2023 well might just be remembering. That's why our practice company is made up, and why Week 5 hides names and dates.

---

## 4.8 Check yourself

1. Which pattern fits "three independent views of the same input"? Which fits "argue both sides"?
2. Why do all analysts share one `AnalystReport` schema?
3. The news analyst crashes because of a rate limit. What should the desk do?
4. Why isn't the fund manager called when risk vetoes?
5. Name one reason a debate might *not* improve decisions.

<details><summary>Answers</summary>

1. Parallel team (fan-out/fan-in). Debate.
2. So every later step (debate, trader, logs) can read any analyst the same way, and new analysts can be added without changing them.
3. Carry on: record a neutral report with confidence 0 and the error, so the decision is made (and logged) with the information that is available.
4. The answer is already fixed (SKIP); a model call would cost a request and could only add a mistake.
5. Any of: both sides use the same model and information, so they may just agree or repeat themselves; it costs 2 requests per round; long debates bury the key facts.

</details>
