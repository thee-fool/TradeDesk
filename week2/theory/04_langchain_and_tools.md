# 4. LangChain Basics and Tool Calling

> **Session 2, part 2 · ≈50 min** · Notebook: [`03_langchain_and_tools.ipynb`](../notebooks/03_langchain_and_tools.ipynb)

**LangChain** is a Python library that gives every LLM provider the same interface and provides the building blocks you need again and again: messages, prompt templates, output parsers, tools. **LangGraph** (Week 3) is built on it and connects many such pieces into the TradeDesk.

---

## 4.1 Chat models

```python
from langchain_groq import ChatGroq
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2, api_key=...)

reply = llm.invoke("Hello")          # an AIMessage
reply.content                        # the text
reply.usage_metadata                 # token counts
```

Switching to Gemini changes one line (`ChatGoogleGenerativeAI(model=..., ...)`); the rest of your code stays the same. In the notebooks, `get_llm()` hides this and reads the key from Colab Secrets.

## 4.2 Prompt templates

A template is a prompt with `{blanks}`, written once and filled for each stock and day:

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a news analyst. Use only the headlines given."),
    ("human", "Ticker: {ticker}\nHeadlines:\n{headlines}"),
])
prompt.input_variables                       # ['headlines', 'ticker']
prompt.invoke({"ticker": "KSTR", "headlines": "- ..."})
```

## 4.3 Chains with `|`

The `|` operator connects steps: each step's output is the next step's input.

```python
from langchain_core.output_parsers import StrOutputParser

chain = prompt | llm | StrOutputParser()     # dict → messages → AIMessage → str
chain.invoke({"ticker": "KSTR", "headlines": "- ..."})
chain.batch([{...}, {...}])                  # several inputs, run in parallel
```

Every piece (prompt, model, parser, chain) has the same methods: `.invoke`, `.batch`, `.stream`. That's what makes them snap together.

## 4.4 Why the LLM must not do maths

Give a model 30 prices and ask for RSI(14). You'll get a confident number that is sometimes close and sometimes far off, and you can't tell which without computing it yourself. LLMs predict text; they don't execute arithmetic.

**TradeDesk rule #1: the LLM never does arithmetic. It decides *what* to compute; Python computes it.**

## 4.5 Tools

A **tool** is a Python function the model is allowed to ask for. The `@tool` decorator turns the function's **name, type hints and docstring** into a description the model reads:

```python
from langchain_core.tools import tool

@tool
def get_rsi(ticker: str, window: int = 14) -> float:
    """Relative Strength Index (0-100) of a ticker for the latest day.
    Above 70 is usually called overbought, below 30 oversold."""
    close = load_prices(ticker, "2024-01-01", AS_OF)["Close"]
    return round(float(rsi(close, window).iloc[-1]), 1)
```

The docstring **is the instruction**: a vague docstring makes the model call the wrong tool or pass bad arguments.

**No look-ahead in tools.** A tool used on 31 December 2024 must only see data up to that date (`AS_OF`). A tool that quietly returns today's price during a 2024 backtest leaks the future, the Week 1 bug in a new form.

## 4.6 The tool loop

`llm.bind_tools([...])` tells the model which tools exist. The model then **asks** for a tool; it never runs anything itself:

```
1. You:    [system, "Is AAPL overbought?"]
2. Model:  AIMessage(content="", tool_calls=[{"name": "get_rsi", "args": {"ticker": "AAPL"}, "id": "call_1"}])
3. You:    run get_rsi(ticker="AAPL") → 71.3
           append ToolMessage(content="71.3", tool_call_id="call_1")
4. Model:  AIMessage("AAPL's 14-day RSI is 71.3, just above 70, so it's often called overbought.")
```

Repeat steps 2–3 until the model answers without asking for a tool. Always cap the number of steps so a confused model can't loop forever (and burn your quota).

This "think → act (call tool) → observe (read result) → repeat" pattern is called **ReAct**, and it's how almost every agent works. In Week 3, LangGraph runs this loop for you.

## 4.7 Good tools, bad tools

| Good tool | Bad tool |
|---|---|
| Does one clear thing (`get_rsi`) | Does everything (`analyse_stock`) |
| Clear docstring with units and ranges | No docstring |
| Simple arguments (`ticker: str`) | Complex nested objects |
| Returns a small result (a number, a short dict) | Returns 5,000 rows of prices (wastes tokens) |
| Respects `AS_OF` | Peeks at the future |
| Read-only for analysts | Can place real orders |

---

## 4.8 Check yourself

1. What does `prompt | llm | StrOutputParser()` return when you `.invoke` it?
2. Where does the model get the description of a `@tool` from?
3. After `bind_tools`, the model replies with `tool_calls` and empty content. What do you do next?
4. Why does a tool need an `AS_OF` date in a backtest?
5. Why cap the number of steps in the tool loop?

<details><summary>Answers</summary>

1. A plain string (the model's text).
2. The function name, its type hints and its docstring.
3. Run each requested tool with its arguments, append a `ToolMessage` per call (with the matching `tool_call_id`), and call the model again.
4. So it can't return data from after the simulated decision day (look-ahead bias).
5. A confused model could keep calling tools forever, wasting time and API quota.

</details>
