# 2. LangGraph Basics: State, Nodes, Edges

> **Session 1, part 2 · ≈70 min** · Notebook: [`01_langgraph_basics.ipynb`](../notebooks/01_langgraph_basics.ipynb)

Everything in LangGraph comes down to four ideas: a **state**, **nodes** that update it, **edges** that say what runs next, and **reducers** that say how updates are merged. The notebook for this page uses no LLM at all, so it costs no API calls.

---

## 2.1 State

The state is a dictionary that travels through the graph. You declare its keys with a `TypedDict`:

```python
from typing import TypedDict

class State(TypedDict):
    ticker: str
    prices: list[float]
    signal: str
```

Every node sees the **whole** state and returns **only the keys it changes**.

## 2.2 Nodes

A node is a plain function: state in, *partial update* out.

```python
def make_signal(state: State) -> dict:
    fast = sum(state["prices"][-5:]) / 5
    slow = sum(state["prices"][-20:]) / 20
    return {"signal": "BUY" if fast > slow else "HOLD"}
```

Don't modify `state` in place and don't return the whole state. Return a small dict of changes; LangGraph merges it in.

## 2.3 Edges, compile, invoke

```python
from langgraph.graph import StateGraph, START, END

g = StateGraph(State)
g.add_node("make_signal", make_signal)
g.add_edge(START, "make_signal")
g.add_edge("make_signal", END)
app = g.compile()                       # checks the graph and makes it runnable

result = app.invoke({"ticker": "KSTR", "prices": [...], "signal": ""})
result["signal"]
```

`START` and `END` are special nodes. `compile()` catches mistakes like a node nobody can reach. To see the graph:

```python
print(app.get_graph().draw_mermaid())   # text you can paste into mermaid.live
```

## 2.4 Conditional edges (branching)

A **router** function looks at the state and returns the *name* of the next node:

```python
def route_after_signal(state):
    return "size_position" if state["signal"] == "BUY" else END

g.add_conditional_edges("make_signal", route_after_signal)
```

Routers should be plain, fast Python: no LLM calls, no side effects.

## 2.5 Loops

An edge can point back to an earlier node. That's how the bull/bear debate repeats:

```python
def should_continue(state):
    return "bull" if state["round"] < MAX_ROUNDS else "trader"

g.add_edge("bull", "bear")
g.add_conditional_edges("bear", should_continue)
```

Every loop needs **something that changes** (a counter) and **an exit**. Without one, the graph runs until LangGraph stops it with a `GraphRecursionError` after `recursion_limit` steps. LangGraph's default limit is very high (about 10,000 in version 1.3), so set your own: `app.invoke(state, {"recursion_limit": 25})`. The limit is a safety net, not a plan: with an LLM in the loop, every one of those steps would have cost you a request.

## 2.6 Reducers: how updates are merged

By default, a node's value **replaces** the old one. That's right for `signal`, but wrong for a log, where every node wants to *add* a line:

```python
class State(TypedDict):
    log: list[str]                 # node A returns ["a"], node B returns ["b"]  →  log == ["b"]   😬
```

A **reducer** tells LangGraph how to combine the old value with an update. You attach it with `Annotated`:

```python
from typing import Annotated
import operator

class State(TypedDict):
    log: Annotated[list[str], operator.add]     # old + new  →  ["a", "b"]   ✅
```

A reducer is any function `(old, new) -> merged`. For dictionaries of reports, write your own:

```python
def merge_dicts(old, new):
    return {**old, **new}

class TeamState(TypedDict):
    reports: Annotated[dict, merge_dicts]
```

## 2.7 Parallel nodes (fan-out, fan-in)

Several edges from one node run the targets **in the same step**, in parallel:

```python
g.add_edge(START, "technical")
g.add_edge(START, "news")
g.add_edge(START, "report")
g.add_edge(["technical", "news", "report"], "combine")   # wait for all three
```

If two parallel nodes write the same key **without a reducer**, LangGraph refuses:

```
InvalidUpdateError: At key 'reports': Can receive only one value per step.
Use an Annotated key to handle multiple values.
```

That error is a friend: it stops one analyst from silently overwriting another. The fix is a reducer (`merge_dicts` above).

## 2.8 Streaming: watch it run

`invoke` returns only the final state. `stream` yields each node's update as it happens, which is how you debug a graph:

```python
for update in app.stream(initial_state, stream_mode="updates"):
    print(update)          # {'make_signal': {'signal': 'BUY'}}
```

---

## 2.9 Check yourself

1. What should a node function return?
2. What does a router passed to `add_conditional_edges` return?
3. Two nodes in a row both return `{"log": [...]}` and `log` is a plain `list`. What's in `log` at the end? How do you fix it?
4. A loop never ends. What happens, and what's the real fix?
5. Why does LangGraph raise `InvalidUpdateError` instead of just keeping the last value?

<details><summary>Answers</summary>

1. A dict with only the keys it changes (a partial update), not the whole state.
2. The name of the next node (or `END`).
3. Only the second node's list: each update replaced the previous one. Fix: `log: Annotated[list[str], operator.add]`.
4. LangGraph stops it with `GraphRecursionError` after `recursion_limit` steps. The real fix is a counter in the state and a router with an exit condition.
5. Parallel nodes run "at the same time", so there is no meaningful "last". Silently keeping one would lose data; the error forces you to say how to merge (a reducer).

</details>
