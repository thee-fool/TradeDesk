# Week 2: LLMs and LangChain

**≈8–9 hrs** (3 live sessions ≈ 5 hrs + assignment ≈ 3–4 hrs) · Learning environment: **Google Colab** · Needs a free **Groq** API key

This week you learn to talk to an LLM from code, and to make it *useful to a program*: answers in a fixed format, numbers from tools instead of its memory, and facts from documents with citations. You finish the week with two agents for your TradeDesk: a **News analyst** and a **Report analyst**.

## Learning goals

After this week you can:

1. Explain tokens, context windows, temperature and why LLMs make things up.
2. Call a free LLM (Groq, Gemini) from Python with the key kept safe in Colab Secrets.
3. Write system prompts and few-shot prompts, and **measure** which one works better.
4. Get **validated JSON** out of a model with Pydantic, with retries, and know that valid ≠ true.
5. Build LangChain prompt templates and chains.
6. Turn Python functions into **tools** and run the tool loop, so the LLM never does the maths.
7. Build a **RAG** pipeline: chunk, embed, retrieve, answer with citations, say "Not in the document."
8. **Cache** every call so runs are free to repeat and fully reproducible.

## Before Session 1 (10 min)

1. Create a free account at [console.groq.com](https://console.groq.com) → **API Keys** → **Create API key**. Copy it.
2. Open any Week 2 notebook in Colab → click the **🔑 Secrets** icon on the left → **Add new secret**: name `GROQ_API_KEY`, value = your key → switch on **Notebook access**.
3. Optional backup: a Gemini key from [aistudio.google.com](https://aistudio.google.com) as `GEMINI_API_KEY`.
4. For the assignment: add `SEC_USER_AGENT` = `Your Name your.email@example.com` (SEC EDGAR asks every program to identify itself).

**Never paste a key into a notebook cell.** Notebooks get shared and pushed to GitHub, and leaked keys get abused within minutes. If it happens, delete the key in the console and make a new one.

## Path through the week

For each session: skim the **theory** before (≈15 min), work through the **notebook** during or after.

| # | Session | Theory | Notebook | Time |
|---|---|---|---|---|
| 1 | Talking to an LLM, prompting | [01_how_llms_work](theory/01_how_llms_work.md) · [02_prompting](theory/02_prompting.md) | [01_llm_basics_and_prompting.ipynb](notebooks/01_llm_basics_and_prompting.ipynb) | 1.5 h |
| 2a | Structured output (JSON + Pydantic) | [03_structured_output](theory/03_structured_output.md) | [02_structured_output.ipynb](notebooks/02_structured_output.ipynb) | 40 min |
| 2b | LangChain chains and tool calling | [04_langchain_and_tools](theory/04_langchain_and_tools.md) | [03_langchain_and_tools.ipynb](notebooks/03_langchain_and_tools.ipynb) | 50 min |
| 3 | RAG over an annual report | [05_rag](theory/05_rag.md) | [04_rag.ipynb](notebooks/04_rag.ipynb) | 2 h |
| ★ | **Assignment** | [assignment.md](assignment.md) | [05_week2_assignment.ipynb](notebooks/05_week2_assignment.ipynb) | 3–4 h |
| ✓ | End-of-week quiz | [quiz.md](quiz.md) | n/a | 10 min |

Stuck on a word? See the [glossary](theory/glossary.md). Stuck on a concept? See the [reference videos](videos.md).

## How the notebooks work

- Same as Week 1: replace each `None  # TODO` with your code; **check cells** print ✅, ❌ or ⏳.
- **Most checks don't use the model.** They test your code with fixed inputs or a fake "scripted" model, so they're free, instant and give the same result every time. Cells that call the real model need your key.
- LLM answers vary from run to run, so your outputs won't match a classmate's word for word. That's expected; the checks test structure, not wording.
- The model is chosen in **one place**, the setup cell (`PROVIDER`, `GROQ_MODEL`, `GEMINI_MODEL`). Free models change often: if you get a "model not found" or "decommissioned" error, pick a current one from [console.groq.com/docs/models](https://console.groq.com/docs/models) and change that line.
- **Free limits are tight:** on Groq's free plan, `openai/gpt-oss-20b` allows about **100 requests per day** (December 2026). Working through all five notebooks once takes roughly 70. So:
  - re-run single cells, not *Run all* over and over (the setup cell caches answers for the session, so re-running a cell is free until you restart);
  - hit `429 ... requests per day (RPD)`? Each model has its **own** daily limit: set `GROQ_MODEL = "openai/gpt-oss-120b"` or `"qwen/qwen3.8-27b"` in the setup cell, or `PROVIDER = "gemini"`;
  - hit a per-*minute* limit? Wait a minute and run the cell again.
- **Data:** `data/headlines.json` and `data/kestrel_annual_report.md` are **made up** on purpose: everyone gets the same input, and the model can't have memorised a fictional company. The assignment then uses live headlines and a real 10-K.
- Done = **Runtime → Restart session and run all** works top to bottom.

## Session plan (for mentors)

**Session 1: Talking to an LLM, prompting (≈1.5 h)**
- 5-min demo of the finished thing: the RAG bot answering a Kestrel question with citations, then "Not in the document." for the CEO's salary.
- How LLMs work, no math (20) → key setup in Colab Secrets, everyone gets `✅ Model ready` (10) → first call, tokens, budget maths (10) → temperature (10) → 🐞 **spot the bug: the made-up price** (10) → system/user messages, zero-shot vs. few-shot, measured on labelled headlines (25) → caching (10) → fix-a-bad-prompt in pods (10).
- Here and there: run the same prompt on two models (Groq vs. Gemini) and compare.

**Session 2: Structured output, LangChain and tools (≈1.5 h)**
- Pydantic and `NewsReport` (10) → `extract_json` and validate-and-retry (15) → `with_structured_output` (5) → 🐞 **valid JSON, invented content** (10) → templates and chains (15) → 🐞 **the model does RSI in its head** (5) → tools, `AS_OF` and the tool loop (30).
- Here and there: connect `AS_OF` back to Week 1's `.shift(1)`; count the API calls a 1-year, 5-stock backtest would need.

**Session 3: RAG (≈2 h)**
- Closed-book question first (5) → sections and chunking (20) → embeddings and cosine similarity (15) → retrieval (15) → prompts with citations and "Not in the document." (20) → Chroma (10) → 🐞 **retrieval misses** with tiny chunks (10) → start the assignment together, 10-K download working for everyone (15).
- Here and there: open the cited chunk and check one answer by hand, live.

**Mid-week check-in (≈30 min):** everyone shows their `news_analyst` output for KSTR and one 10-K answer with its citation.

**End of week:** 3–4 demos (5 min each) → 5-question quiz.

## Before Week 3

- Assignment pushed to your private repo (without keys!).
- Keep your `NewsReport`, `news_analyst` and `ask_10k`. In Week 3 they become nodes in a **LangGraph** graph, alongside the technical analyst built from your Week 1 indicators.
- Optional: DeepLearning.AI's free [AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) or LangChain Academy's [Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph).

## Further reading

- [Reference videos](videos.md) for each Week 2 topic
- Docs: [LangChain](https://python.langchain.com) · [Groq](https://console.groq.com/docs) · [Gemini API](https://ai.google.dev) · [Pydantic](https://docs.pydantic.dev) · [sentence-transformers](https://sbert.net) · [Chroma](https://docs.trychroma.com) · [SEC EDGAR](https://www.sec.gov/edgar)
- The paper behind the project: [TradingAgents](https://arxiv.org/abs/2412.20138). Skim sections 1–3 before Week 3.
