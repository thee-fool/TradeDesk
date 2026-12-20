# Week 2 Glossary

| Term | Meaning |
|---|---|
| **API key** | A password that lets your code use your account at a provider. Keep it in Colab Secrets or a `.env` file, never in code. |
| **Chain** | Steps joined with `\|` in LangChain, e.g. `prompt \| llm \| parser`; each step's output feeds the next. |
| **Chunk** | A short piece of a document (a few hundred characters) that is embedded and retrieved on its own. |
| **Chunk overlap** | Characters shared by consecutive chunks, so text cut at a boundary still appears whole once. |
| **Citation** | A pointer like `[2]` from a fact in the answer to the source chunk it came from. |
| **Context window** | The maximum number of tokens a model can read at once (prompt + answer). |
| **Cosine similarity** | How closely two vectors point the same way: 1 = same, 0 = unrelated. Used to compare embeddings. |
| **Embedding** | A list of numbers representing a text's meaning; similar meanings get similar vectors. |
| **Few-shot prompt** | A prompt that includes a few worked examples of input → desired output. |
| **Hallucination** | A confident but made-up answer: invented numbers, facts or sources. |
| **JSON** | Text format for structured data (`{"key": "value"}`); maps to Python dicts and lists. |
| **JSON schema** | A description of what a JSON object must look like (fields, types, limits). Pydantic can generate one. |
| **LangChain** | Python library with a common interface to LLM providers, plus prompts, parsers and tools. |
| **LangGraph** | Library built on LangChain for connecting agents into a graph (Week 3). |
| **LLM** | Large language model: predicts the next token of text, one at a time. |
| **Open-weight model** | A model whose weights are published (e.g. Llama), so anyone can run it. |
| **Prompt** | Everything you send to the model: system message, examples, user input. |
| **Prompt injection** | Text inside a document that tries to give the model instructions ("ignore your rules…"). |
| **Pydantic** | Python library for defining and validating data shapes (`BaseModel`). |
| **RAG** | Retrieval-augmented generation: retrieve relevant chunks, put them in the prompt, answer with citations. |
| **Rate limit** | Maximum requests or tokens per minute/day on an API. Exceeding it gives error 429. |
| **ReAct** | The agent loop: reason → act (call a tool) → observe the result → repeat. |
| **Retrieval** | Finding the chunks most relevant to a question, usually by embedding similarity. |
| **Structured output** | Making the model's answer follow a schema (e.g. `with_structured_output(Model)`). |
| **System message** | The instructions that define an agent's role, rules and output format. |
| **Temperature** | Randomness of the model's token choices: 0 = most predictable, 1 = more varied. |
| **Token** | The unit models read and write, about 4 characters of English. Limits and prices are counted in tokens. |
| **Tool** | A Python function the model may ask to call; the result is sent back as a `ToolMessage`. |
| **Tool calling** | The model replying with a request (`tool_calls`) to run a named tool with arguments. |
| **Training cutoff** | The date after which the model has no knowledge. |
| **Vector store / database** | Storage that holds embeddings with their text and finds the most similar ones quickly (Chroma, FAISS). |
| **10-K** | A US company's annual report filed with the SEC; available free on EDGAR. |
