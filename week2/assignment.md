# Week 2 Assignment: Two Agents for Your TradeDesk

**Time:** ≈3–4 hrs · **Notebook:** [`notebooks/05_week2_assignment.ipynb`](notebooks/05_week2_assignment.ipynb) · **Due:** before the end-of-week demos

You build the first two members of your trading firm. Both join the desk in Week 3.

## Core (required)

### Part A: News analyst
1. Get headlines for **3 tickers**: KSTR (the made-up practice headlines) plus 2 real tickers (live from Yahoo Finance). **Save** the headlines you used to `news_used.json` so the run can be reproduced.
2. Define a `NewsReport` Pydantic schema: `ticker`, `sentiment`, `key_events` (max 5), `confidence` (0–1), `summary`, **plus one field you choose** that a trader would find useful. Explain the choice in a comment.
3. Write `news_analyst(ticker, headlines)` that returns a validated `NewsReport`:
   - uses only the headlines given (no invented facts or numbers);
   - with **no headlines**, returns a neutral, zero-confidence report **without calling the model**.
4. Run it 3 times on KSTR and write 2 lines on how consistent it was.

### Part B: Report analyst (RAG on a real 10-K)
1. Download a real company's latest **10-K** from SEC EDGAR (`load_10k` is given; set `SEC_USER_AGENT` to your name and email).
2. Chunk it, embed it once, and write `retrieve_10k(question, k=5)`.
3. Write `ask_10k(question)` that answers **only from the retrieved chunks**, with citations like `[2]`, or exactly `Not in the document.`. All calls go through your cache.
4. Ask **5 questions**: 3 factual, 1 about risks, 1 the 10-K can't answer.
5. **Verify two answers by hand** against the cited chunks or the filing, and write what you found.

### Wrap up
- 3–4 lines of observations: what worked, what didn't, and one thing you'd change before these agents join the desk.

## Stretch (pick any)

- **S1. Two models.** Run Part A or B with a second model (Gemini, or another Groq model). Where do they disagree?
- **S2. Tools in the analyst.** Give the news analyst `get_last_close` and `get_rsi` (notebook 03) so its summary can include real numbers, fetched by tools.
- **S3. Retrieval quality.** Write 5 questions where you know which section holds the answer and measure how often that section is in the top 5. Try 2–3 chunk sizes. (Careful: tuning on 5 questions is the Week 1 overfitting trap.)

## Rules

- **Numbers come from documents or tools, never from the model's memory.**
- **No API keys in the notebook.** Use Colab Secrets. A pushed key gets you a 0 for correctness *and* a dead key.
- Use AI chatbots to understand concepts, not to write the notebook. You'll build on this code for the next three weeks.

## Submit

1. **Runtime → Restart session and run all.** No errors.
2. Push the notebook **with outputs**, plus `news_used.json`, to your **private** GitHub repo.
3. Share the repo with your mentor.

## How it's reviewed

| Criterion | What we look for | Weight |
|---|---|---|
| Correctness | Schema validates; empty-news case handled; answers cite real retrieved chunks; cache used; notebook runs top to bottom | 40% |
| Grounding | No invented numbers; "Not in the document." used correctly; hand verification done honestly | 25% |
| Observations | Specific and honest: what failed, how consistent the agent was, what you'd change | 20% |
| Clarity | Readable code; functions reused, not copy-pasted per ticker; good docstrings and prompts | 15% |
| Stretch | Bonus, not required | + |

An agent that sometimes says "Not in the document." scores higher than one that always answers confidently and is sometimes wrong.

## Common mistakes

- Putting the API key in a cell "just for now", then pushing it.
- Validating the JSON but never checking that it makes sense (events invented for a ticker with no news).
- Retrieving chunks but not checking what was retrieved when the answer is wrong.
- Re-embedding the whole 10-K for every question (embed once, reuse).
- Not caching, then running out of free quota the night before the deadline.
- Reporting your best run out of five as "the" result.
