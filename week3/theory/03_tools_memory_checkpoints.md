# 3. Agents with Tools, Memory and Checkpoints

> **Session 2, part 1 · ≈50 min** · Notebook: [`02_agents_tools_memory.ipynb`](../notebooks/02_agents_tools_memory.ipynb)

In Week 2 you wrote the tool loop by hand: call the model, run the tools it asks for, call it again. In LangGraph that loop is just a small graph with two nodes. This page also covers **checkpoints** (saving the state after every step), which give you memory between questions and a full history of a run.

---

## 3.1 The tool loop as a graph

```
START ──► agent ──(tool calls?)──► tools
            ▲          │no            │
            │          ▼              │
            │         END             │
            └─────────────────────────┘
```

```python
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition

model_with_tools = llm.bind_tools(tools)

def call_model(state: MessagesState):
    return {"messages": [model_with_tools.invoke(state["messages"])]}

g = StateGraph(MessagesState)
g.add_node("agent", call_model)
g.add_node("tools", ToolNode(tools))         # runs every tool call, returns ToolMessages
g.add_edge(START, "agent")
g.add_conditional_edges("agent", tools_condition)   # → "tools" if the reply has tool calls, else END
g.add_edge("tools", "agent")
app = g.compile()
```

- **`MessagesState`** is a ready-made state with one key, `messages`, and a reducer that *appends* new messages.
- **`ToolNode`** does what your Week 2 loop did by hand: looks up each requested tool, runs it, and wraps the result in a `ToolMessage` with the right `tool_call_id`.
- **`tools_condition`** is a ready-made router.

## 3.2 The one-line version

Because this pattern is so common, LangChain ships it ready-made:

```python
from langchain.agents import create_agent

agent = create_agent(llm, tools, system_prompt="You are a market data assistant...")
agent.invoke({"messages": [("user", "What's KSTR's RSI?")]})
```

It builds (almost) the graph above for you. Build it by hand once so you know what's inside, then use the short version when it fits.

## 3.3 Tools and look-ahead, again

A backtest replays the past one day at a time. On each day the desk may only see what was known **that day**. In Week 2 your tools took an `AS_OF` date; this week every scenario has an `as_of` date and the data files deliberately contain **later** prices and headlines.

Rules for desk tools:

- Every tool filters by date: `date <= as_of`. Filter *inside the tool*, never trust the model to ignore future rows.
- Return small results (an RSI value, 5 headlines), not whole tables.
- Analysts' tools only **read**. Nothing on the desk can place orders.

One leaked headline like *"shares fall 18%"* makes a backtest look brilliant and is worthless. It's the `.shift(1)` bug from Week 1 in a new form.

## 3.4 Checkpoints and memory

Compile a graph with a **checkpointer** and LangGraph saves the state after every step:

```python
from langgraph.checkpoint.memory import InMemorySaver

app = g.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "kstr-2026-03-06"}}

app.invoke({"messages": [("user", "What's KSTR's RSI?")]}, config)
app.invoke({"messages": [("user", "Is that overbought?")]}, config)   # remembers the first answer
```

- A **thread** is one conversation (or one desk run). Same `thread_id` = same saved state.
- `app.get_state(config)` shows the latest saved state; `app.get_state_history(config)` shows every step.
- `InMemorySaver` forgets everything when the runtime restarts. LangGraph has savers for SQLite and Postgres when you need it to persist.

Why this matters for a trading desk:

- **Audit:** you can replay exactly what every agent saw and said, step by step.
- **Resume:** if a run stops halfway (rate limit, crash), it can continue from the last checkpoint instead of starting over. You'll need this in Week 4.
- **Human approval:** with `interrupt()` a graph can pause before a step, wait for a person to approve, and resume (a stretch task this week).

## 3.5 Counting calls

Every node that calls the model costs one request out of your ~100 a day. Before you run anything big, count:

```python
desk_calls = 2 analysts + 2 × rounds (bull + bear) + trader + fund manager
           = 2 + 2×2 + 1 + 1 = 8 per decision
```

The notebooks give you a `CallCounter` to measure it for real. Make it a habit: **know what a run costs before you press run.**

---

## 3.6 Check yourself

1. What does `ToolNode` do that you did by hand in Week 2?
2. What decides whether the graph goes from `agent` to `tools` or to `END`?
3. Two `invoke` calls use the same `thread_id`. What do they share? And with different ids?
4. Why must a tool filter by date itself instead of asking the model to ignore later data?
5. Give two reasons a trading desk wants checkpoints.

<details><summary>Answers</summary>

1. Runs each tool the model asked for, with its arguments, and returns a `ToolMessage` per call with the matching `tool_call_id`.
2. `tools_condition`: if the last AI message has tool calls → `tools`, otherwise → `END`.
3. Same id: the saved state, so the second call sees the first conversation. Different ids: nothing; each starts fresh.
4. The model has already read the data once it's in the prompt; "ignore it" isn't reliable. Data the tool never returns can't leak.
5. Any two of: an audit trail of every step; resuming a run that stopped; pausing for human approval; debugging by looking at the state after each node.

</details>
