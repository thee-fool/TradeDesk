# Week 3 Assignment: Your Trading Desk

**Time:** ≈3–4 hrs · **Notebook:** [`notebooks/05_week3_assignment.ipynb`](notebooks/05_week3_assignment.ipynb) · **Due:** before the end-of-week demos

You assemble the full desk from notebooks 03 and 04, make it yours, run it on the three practice decision days, and audit what it did. In Week 4 this desk runs inside a backtest.

## Core (required)

### Part A: The desk
0. **Bring your parts** from notebooks 03 and 04 (analysts, `safe`, `TradeProposal`, `risk_check`, routers, `build_desk`). The checks make sure they still work.
1. **Your own risk rule.** Write `my_risk_check`: everything `risk_check` does, plus **one rule of your own**, written in code, with a note when it fires. Explain the idea in a comment.
2. **Improve one prompt** (news, report, bull, bear, trader or fund manager). Write 2 lines: what you changed and why.
3. **Run the desk** with your live analysts on S1, S2 and S3. Save one decision record per scenario to `decisions.jsonl`. Each record includes the dates of the headlines the desk saw and the number of model calls.
4. Only then, look at **what happened next** (`what_happened`).

### Part B: The audit
Answer in the notebook:
1. For each scenario: did the desk match the expected decision? Which analyst or argument decided it? Quote the line from the record.
2. Did the debate add anything the reports didn't already say? Was round 2 new arguments or repetition?
3. How many calls per decision, and how many decisions per day does that allow on the free tier? What would you cut first, and what would you lose?
4. Did your risk rule fire? Would it have helped or hurt here?
5. Three scenarios prove nothing statistically. What would you need to run in Week 4 to know whether the desk beats the quant signal alone?

### Wrap up
- 3–4 lines of observations: what surprised you, and one thing you'd change before Week 4.

## Stretch (pick any)

- **S1. Human approval.** Add a step that calls `interrupt()` before the fund manager, so a person must approve every trade, and resume with `Command(resume=...)`.
- **S2. One round or two?** Run with `MAX_ROUNDS = 1`. Did any decision change? How many calls did you save?
- **S3. Real RAG.** Replace the keyword `report_lookup` with your Week 2 retrieval and compare the report analyst's key points.
- **S4. Two models.** A stronger model for the fund manager only, cheaper ones elsewhere.

## Rules

- **No future data.** Tools and prompts only see what was known on the decision day. The checks look for it.
- **Hard limits live in code**, including your own rule. A limit that exists only in a prompt doesn't count.
- **No API keys in the notebook.** Use Colab Secrets.
- Use AI chatbots to understand concepts, not to write the notebook. You'll build on this desk for the last two weeks.

## Submit

1. **Runtime → Restart session and run all.** No errors.
2. Push the notebook **with outputs**, plus `decisions.jsonl`, to your **private** GitHub repo.
3. Share the repo with your mentor.

## How it's reviewed

| Criterion | What we look for | Weight |
|---|---|---|
| Correctness | Desk runs end to end; checks pass; S3 is not traded; no future headline used; records saved | 40% |
| Guardrails | Your risk rule is real code, tested, and explained; invalid outputs fall back to SKIP; calls counted | 20% |
| Audit | Specific answers backed by quotes from the records; honest about what the desk got wrong | 25% |
| Clarity | Readable code and prompts; no copy-pasted variants of the same function | 15% |
| Stretch | Bonus, not required | + |

A desk that skips a good trade for a clearly logged reason scores higher than one that "got it right" for reasons nobody can trace.

## Common mistakes

- Filtering future headlines in the prompt ("ignore anything after today") instead of in the code.
- Writing the new risk rule as a sentence in the risk prompt.
- Giving the agents only the ticker. The model may "recognise" it and invent a different company (see notebook 04).
- Running *Restart and run all* ten times and running out of requests. Re-run single cells; the session cache makes repeats free.
- Reading `what_happened` first and then tuning prompts until the desk "gets it right": that's Week 1's overfitting trap in a new form.
