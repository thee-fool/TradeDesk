# 1. How LLMs Work (No Math)

> **Session 1, part 1 · ≈30 min** · Notebook: [`01_llm_basics_and_prompting.ipynb`](../notebooks/01_llm_basics_and_prompting.ipynb)

You don't need to know how a transformer works to build TradeDesk. You do need to know **what an LLM does, where it fails, and what it costs**, because every agent on your desk is an LLM.

---

## 1.1 What an LLM actually does

A large language model (LLM) does one thing: **given some text, predict the next piece of text.** It does that again and again, one piece at a time, until it decides to stop.

It learned to do this by reading a huge amount of text (web pages, books, code) and getting better and better at guessing what comes next. Everything else (answering questions, writing code, summarising news) is that one skill applied cleverly.

Two consequences matter for trading:

1. **It produces *plausible* text, not *true* text.** If a plausible-looking answer is "AAPL closed at $172.62", it will say that, whether or not it's true.
2. **Its knowledge stops at a training cutoff date.** It knows nothing after that date, and it has no live connection to the market unless you give it one (a **tool**, Session 2).

## 1.2 Tokens

Models don't read characters or words; they read **tokens**, chunks of text of about 4 characters. "Kestrel Robotics" might be 4 tokens; a 10-K annual report is about 60,000.

Rule of thumb for English: **1 token ≈ 4 characters ≈ ¾ of a word.**

Tokens matter because **everything is counted in tokens**:
- the **context window**, the most the model can read at once (prompt + answer), e.g. 128,000 tokens;
- **rate limits** on free tiers (tokens per minute, per day);
- **price**, on paid tiers.

Every response tells you its usage:

```python
response = llm.invoke("In one sentence, what is a stock?")
response.usage_metadata   # {'input_tokens': 17, 'output_tokens': 24, 'total_tokens': 41}
```

## 1.3 Temperature

At each step the model has a probability for every possible next token. **Temperature** controls how it picks:

| Temperature | Behaviour | Use it for |
|---|---|---|
| 0 – 0.3 | Nearly always the most likely token. Stable, repetitive. | Classification, JSON, **trading decisions** |
| 0.7 – 1.0 | More varied and creative. | Brainstorming, writing |

TradeDesk uses low temperature so the same inputs give (nearly) the same decision. Even at 0, outputs can differ slightly between runs, so in Week 5 every experiment is run several times and reported as mean ± std.

**Reasoning models.** Some models (like `gpt-oss`, our default on Groq) write hidden "thinking" before the answer. It often helps on multi-step problems, but it costs output tokens (`usage_metadata` shows them as `reasoning`), and with too much thinking the model can run out of room before answering at all. The notebooks set `reasoning_effort="low"` to keep it short. The thinking is also revealing: in notebook 01 you can watch a model write *"quick guess"* in its reasoning and then state the number with full confidence.

## 1.4 Why LLMs make things up ("hallucinate")

The model is always trying to produce a likely continuation. When it doesn't know, the most likely continuation is usually **a confident-sounding answer**, not "I don't know". So it invents:

- prices, dates and ratios ("Apple's P/E is 28.4"),
- quotes and sources ("according to Reuters…"),
- details of companies it has never heard of.

How TradeDesk defends against this:

| Defence | Where you learn it |
|---|---|
| Numbers come from **tools** (Python), never from the model | Session 2, notebook 03 |
| Facts come from **retrieved documents**, with citations | Session 3, notebook 04 |
| Output is **validated** against a schema, then sanity-checked | Session 2, notebook 02 |
| Prompt says "If you don't know, say so" | Session 1 |

## 1.5 Open vs. closed models

| | Closed (GPT, Claude, Gemini) | Open-weight (Llama, Qwen, gpt-oss, …) |
|---|---|---|
| Weights | Secret; use via the company's API | Downloadable |
| Run it yourself? | No | Yes (e.g. Ollama), if your computer is strong enough |
| Free access | Free tiers (e.g. Gemini in Google AI Studio) | Free hosted APIs (e.g. **Groq**) or your own machine |

We use **Groq** (fast, free tier, open-weight models) as the default and **Gemini** (free tier, long context) as the backup. Your code doesn't care which: LangChain gives both the same interface.

## 1.6 API keys and free tiers

An **API key** is a password that lets your code use your account.

- Get keys at [console.groq.com](https://console.groq.com) and [aistudio.google.com](https://aistudio.google.com).
- In Colab, store them in **Secrets** (🔑 icon on the left), never in a cell. On your laptop, use a `.env` file listed in `.gitignore`.
- **Never commit a key.** Bots scan GitHub for leaked keys within minutes. If you leak one, delete it in the console and make a new one.
- **Free tiers change often**: which models are offered, and the limits. Check the console before a big run.
- **Free tiers may use your prompts to improve their models.** Don't send anything private.

When you hit a limit you get an error like `429 Too Many Requests`. LangChain retries a few times automatically; if it keeps happening, wait, use a smaller model, or cache.

## 1.7 Cost of a trading desk

The final TradeDesk makes about 8 LLM calls per stock per trading day:

```
252 days × 5 stocks × 8 calls ≈ 10,000 calls  (× ~1,500 tokens ≈ 15 million tokens)
```

That's more than a free tier allows in a day. So:
- **cache every call** (same input → reuse the saved answer; you write this in notebook 01),
- test on a few days and one stock first,
- keep prompts short and send only the relevant document chunks (RAG).

---

## 1.8 Check yourself

1. An LLM tells you NVDA's closing price yesterday. Why shouldn't you trust it?
2. Roughly how many tokens is a 2,000-character news article?
3. Which temperature would you use for the trader agent's BUY/SELL/HOLD decision, and why?
4. Your notebook fails with `429 Too Many Requests`. Name two things you can do.
5. Where should your API key live in Colab?

<details><summary>Answers</summary>

1. It has no live market data and its knowledge stops at its training cutoff. It produces a *plausible* number, which may be invented.
2. About 500.
3. Low (0–0.3): the same inputs should give the same decision, so it can be tested and reproduced.
4. Wait and retry; cache answers so you don't repeat calls; use a smaller/faster model; send fewer tokens.
5. In Colab Secrets (🔑 icon), read with `userdata.get("GROQ_API_KEY")`. Never in a code cell.

</details>
