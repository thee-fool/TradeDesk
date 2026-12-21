# Week 3 Glossary

| Term | Meaning |
|---|---|
| **Agent** | In this course: an LLM (or code) with a role, inputs, and a fixed output format. |
| **AnalystReport** | The shared schema every analyst returns: stance, confidence, key points, summary. |
| **`as_of` date** | The simulated "today" of a decision. Tools only return data dated on or before it. |
| **Checkpoint** | A saved copy of the graph's state after a step. Lets you resume, replay and audit runs. |
| **Checkpointer** | The object that stores checkpoints, e.g. `InMemorySaver`. Passed to `compile()`. |
| **Compile** | `graph.compile()`: checks the graph and turns it into something you can `invoke` or `stream`. |
| **Conditional edge** | An edge whose target is chosen at run time by a router function. |
| **Debate** | Two agents (bull and bear) arguing for and against a trade for a fixed number of rounds. |
| **Decision record** | One JSON line per desk run with inputs, every agent's output, the risk notes and the final decision. |
| **Drawdown** | How far the portfolio is below its highest value so far, in %. |
| **Earnings blackout** | A rule against opening positions shortly before a company reports results. |
| **Edge** | A link in the graph saying which node runs next. |
| **Fan-out / fan-in** | Running several nodes in parallel from one point, then waiting for all of them before the next step. |
| **Fund manager** | The last agent: makes the final call within the limits risk allows. |
| **`GraphRecursionError`** | LangGraph's error when a run takes more steps than `recursion_limit`, usually a loop with no exit. |
| **Guardrail** | Anything that limits damage when an agent is wrong: rules in code, budgets, safe defaults, logs. |
| **`interrupt()`** | Pauses a graph so a human can approve or change something, then resume. |
| **`InvalidUpdateError`** | LangGraph's error when parallel nodes write the same key without a reducer. |
| **LangGraph** | A library for building LLM applications as graphs of nodes over a shared state. |
| **`MessagesState`** | A ready-made state with a `messages` list that appends new messages. |
| **Node** | A step in the graph: a function that takes the state and returns a partial update. |
| **Prompt injection** | Text inside the input (a headline, a document) that tries to give the model instructions. |
| **Reducer** | A function `(old, new) -> merged` that says how updates to one state key are combined, e.g. `operator.add`. |
| **Risk manager** | The agent that enforces limits. On our desk: rules in code, with the power to veto. |
| **Router** | A function that looks at the state and returns the name of the next node. |
| **State** | The shared dictionary that flows through the graph; declared with a `TypedDict`. |
| **Stream** | Running a graph step by step and seeing each node's update as it happens. |
| **Supervisor** | A pattern where one LLM decides which agent runs next. |
| **Thread** | One conversation or run, identified by `thread_id`, whose state the checkpointer keeps. |
| **`ToolNode`** | A ready-made LangGraph node that runs the tools an AI message asked for. |
| **TradeProposal** | The trader's output: TAKE, SKIP or RESIZE, a size, and the reasoning. |
| **Veto** | The risk manager blocking a trade outright, whatever the other agents said. |
| **Workflow** | A system where you fix the steps and their order, as opposed to an agent choosing them. |
