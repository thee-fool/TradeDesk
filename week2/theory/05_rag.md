# 5. RAG: Retrieval-Augmented Generation

> **Session 3 · ≈2 hrs** · Notebook: [`04_rag.ipynb`](../notebooks/04_rag.ipynb)

**RAG is an open-book exam.** Instead of hoping the model *remembers* a fact, you find the right pages and hand them to it with the question. It answers from those pages and says which page each fact came from.

For TradeDesk this matters twice:
- the **Fundamentals analyst** must answer from the actual annual report, with citations a human can check;
- answers grounded in documents are the opposite of **memorization**, the thing Week 5 tests for.

---

## 5.1 The pipeline

```
INDEX (once per document)                      ASK (every question)
document                                       question
  → split into sections                          → embed it
  → cut into chunks                              → find the k most similar chunks
  → embed each chunk                             → prompt = rules + numbered chunks + question
  → store the vectors                            → answer with citations [1] [2]
```

## 5.2 Why not paste the whole document?

For one short report, you could. But a real 10-K is around 60,000 tokens:
- you'd pay for (and wait for) all of them on **every** question;
- free tiers cap tokens per minute;
- models get worse at finding one fact buried in a huge prompt;
- with many documents (10 companies × 5 years), it simply doesn't fit.

RAG sends only the few chunks that matter: cheaper, faster, and easy to cite.

## 5.3 Splitting and chunking

1. **Split by structure first.** Annual reports have sections (`Item 1. Business`, `Item 1A. Risk Factors`, `Item 7. MD&A`…). Keep the section title with each chunk: it's the perfect citation.
2. **Then cut into chunks** of a few hundred to ~1,000 characters, with some **overlap** (e.g. 150 characters) so a sentence cut at a boundary appears whole in one chunk.

Chunk size is a trade-off:

| Too small | Too large |
|---|---|
| A fact and its context land in different chunks | Each chunk covers many topics, so matching is fuzzy |
| You need a large `k` to get enough context | Fewer chunks fit in the prompt; more tokens per question |

There's no perfect value: you tune it, and the Week 1 overfitting warning applies.

## 5.4 Embeddings, in plain words

An **embedding model** turns a piece of text into a list of numbers (a **vector**, e.g. 384 numbers) so that **texts with similar meaning get similar vectors**, even with different words:

- "Revenue increased 18% compared with the prior year"
- "The company's sales grew strongly last year"

These share almost no words but get very similar vectors. Keyword search would miss that.

We compare vectors with **cosine similarity**:

```
cosine(a, b) = (a · b) / (|a| × |b|)        1 = same meaning direction, 0 = unrelated
```

If you **normalise** vectors to length 1 first, cosine similarity is just the dot product, so `chunk_matrix @ question_vector` scores every chunk at once.

We use `all-MiniLM-L6-v2` from **sentence-transformers**: small, free, runs on a laptop or Colab CPU, so no API key and no rate limit for embeddings.

## 5.5 Vector stores

Storing vectors in a NumPy array and taking a dot product is fine for hundreds of chunks. A **vector database** (Chroma, FAISS, …) does the same at scale: stores vectors with their text and metadata, saves them to disk, and searches millions of them quickly. The idea is identical; you'll use **Chroma** in the notebook.

## 5.6 Prompting for grounded answers

The generation prompt does three jobs:

```
Answer the question using ONLY the numbered sources below.
- After each fact, cite its source number in square brackets, like [2].
- If the sources don't contain the answer, reply exactly: Not in the document.
- Do not use outside knowledge. Do not calculate new numbers; quote the ones in the sources.

Sources:
[1] (Item 7. Management's Discussion and Analysis)
Total revenue grew 18.0% to $412.6 million ...
[2] (Item 1A. Risk Factors)
...
Question: ...
```

- **"Only the sources"** fights hallucination.
- **Citations** let a human (or code) check every fact.
- **"Not in the document."** gives the model an honest way out, and gives your code a fixed string to detect.

## 5.7 How RAG fails

| Failure | What you see | Fix |
|---|---|---|
| Retrieval misses the right chunk | "Not in the document." although it is | Better chunking, larger `k`, rephrase the question |
| Right chunk, wrong reading | Wrong number, correctly cited | Check citations; ask it to quote |
| Model ignores the sources | Facts from memory, no or fake citations | Stricter rules; check that every `[n]` exists |
| Chunk splits a table or a sentence | Half an answer | Overlap; split by section first |

Always look at **what was retrieved**, not just the final answer. Most RAG bugs are retrieval bugs.

## 5.8 Where the data comes from

- **SEC EDGAR** (sec.gov) has every US-listed company's filings: 10-K (annual), 10-Q (quarterly), 8-K (events). Free, no key; you must send a `User-Agent` with your name and email.
- This week's teaching report, **Kestrel Robotics**, is fictional. The model can't have memorised it, so a correct answer proves the retrieval worked.

---

## 5.9 Check yourself

1. In one sentence, why is RAG like an open-book exam?
2. Why split by section before chunking?
3. Two sentences share no words. Can their embeddings still be close? Why?
4. Why is "Not in the document." a fixed string rather than "Sorry, I couldn't find that"?
5. Your RAG bot answers a revenue question wrongly but cites [2]. What do you check first?

<details><summary>Answers</summary>

1. Instead of answering from memory, the model is handed the relevant pages and answers from them, citing where each fact came from.
2. Sections are natural topic boundaries, and the section title makes a clear citation.
3. Yes: embeddings capture meaning, not exact words.
4. Code can detect it reliably (e.g. to count unanswerable questions or skip a decision).
5. Read chunk [2]: is the right number there (model misread it), or was the wrong chunk retrieved (retrieval bug)?

</details>
