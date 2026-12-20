# 3. Structured Output: JSON and Pydantic

> **Session 2, part 1 · ≈40 min** · Notebook: [`02_structured_output.ipynb`](../notebooks/02_structured_output.ipynb)

A human can act on *"I'd probably buy a little, but I'm not too sure."* A program can't. Every agent on the TradeDesk hands its work to the next agent or to the backtester, so its output must have a **fixed, checkable shape**:

```json
{"action": "BUY", "size": 0.10, "confidence": 0.62, "stop_loss": 0.05, "reason": "..."}
```

---

## 3.1 JSON in one minute

JSON is the standard text format for structured data. It maps directly onto Python:

| JSON | Python |
|---|---|
| `{"a": 1}` object | `dict` |
| `[1, 2]` array | `list` |
| `"text"` | `str` |
| `1.5`, `3` | `float`, `int` |
| `true` / `false` / `null` | `True` / `False` / `None` |

```python
import json
data = json.loads('{"ticker": "KSTR", "confidence": 0.7}')   # text → dict
text = json.dumps(data)                                       # dict → text
```

## 3.2 Pydantic: write the shape down once

A **Pydantic model** is a class that lists the fields, their types and their limits:

```python
from typing import Literal
from pydantic import BaseModel, Field

class NewsReport(BaseModel):
    ticker: str = Field(description="The ticker the report is about")
    sentiment: Literal["positive", "negative", "neutral"]
    key_events: list[str] = Field(max_length=5, description="Up to 5 events from the headlines")
    confidence: float = Field(ge=0, le=1, description="0 = no idea, 1 = certain")
    summary: str
```

`NewsReport.model_validate(some_dict)` either returns a checked object (`report.confidence`) or raises a `ValidationError` that says exactly what's wrong:

```
sentiment: Input should be 'positive', 'negative' or 'neutral' [input_value='bullish']
confidence: Input should be less than or equal to 1 [input_value=1.4]
```

The same class gives you a **JSON schema** (`NewsReport.model_json_schema()`) that you can send to the model as instructions. The `description=` texts end up in it, so write them as if you're talking to the model.

## 3.3 Three ways to get JSON from a model

**1. Ask nicely, parse yourself.** Put the schema in the prompt, then extract and validate. Models often wrap the JSON in a code fence or add a chatty sentence, so take the text from the first `{` to the last `}`.

**2. Validate and retry.** If validation fails, send the model its own answer plus the error message and ask again. This fixes most problems in one retry:

```
attempt 1 → invalid → "That reply was not valid: <error>. Reply again with ONLY the corrected JSON."
attempt 2 → valid ✔
```

Always set a maximum number of attempts, then fail loudly. Never loop forever, and never silently use a broken answer.

**3. Let the provider enforce it.** Most APIs can constrain the output to a schema (JSON mode, "structured outputs", or a forced tool call). LangChain wraps all of these in one method:

```python
structured_llm = llm.with_structured_output(NewsReport)
report = structured_llm.invoke(prompt)        # a NewsReport object, already validated
```

Use 3 in practice; understand 1 and 2, because they're what you fall back on when a model or provider doesn't support it.

## 3.4 Valid ≠ true

A schema checks the **shape**, not the **truth**. A model asked to report on a ticker with *no* headlines may still return perfectly valid JSON with invented "key events" and `confidence: 0.9`.

So add **sanity rules** that Pydantic can't express, and check them in code:
- no input → no events, low confidence;
- high confidence needs several pieces of evidence;
- every number in the output must appear in the input (Week 3);
- the `ticker` in the output must be the ticker you asked about.

In Week 3 these rules feed the **risk check**: the trader's decision must be well formed *and* sensible before it's executed.

## 3.5 Where this goes in TradeDesk

| Agent | Output schema |
|---|---|
| News analyst | `NewsReport` (this week's assignment) |
| Technical analyst | indicators + a view, all numbers from tools |
| Trader | `action`, `size`, `confidence`, `stop_loss`, `reason` |
| Risk manager | `approve` / `resize` / `veto`, with the rule that triggered it |

---

## 3.6 Check yourself

1. Why can't the backtester use a free-text answer from the trader agent?
2. What does `Field(ge=0, le=1)` do?
3. The model replies ```` ```json {"a": 1} ``` ````. Why does `json.loads` fail, and how do you fix it?
4. What should happen after the 3rd invalid reply in a retry loop?
5. A `NewsReport` validates fine but lists 4 key events for a ticker that had no headlines. What check catches it?

<details><summary>Answers</summary>

1. It needs exact fields (action, size, …) it can read with code; prose is ambiguous and unparseable.
2. Requires the number to be ≥ 0 and ≤ 1; anything else raises a ValidationError.
3. The code fence isn't JSON. Extract from the first `{` to the last `}` before parsing (or use structured output).
4. Stop and raise an error (and log it), never continue with a broken answer.
5. A sanity rule: "no headlines → no key events and low confidence".

</details>
