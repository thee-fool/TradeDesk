# TradeDesk Course: Build Your Own AI Trading Firm with Multi-Agent LLMs

Learning materials for the **TradeDesk** guided project: 3 weeks of concepts, then 2 weeks building a multi-agent LLM trading desk in LangGraph, on free APIs and free data.

> ⚠️ Research and education only. Everything here is backtests and paper trading. Not financial advice; no real money.

## The course

| Week | Topic | Status |
|---|---|---|
| **1** | **[Python and trading basics](week1/)**: Python refresher, how markets work, pandas, indicators, honest backtesting, metrics, overfitting | ✅ ready |
| 2 | LLMs and LangChain: prompting, structured output, tool calling, RAG over company reports | planned |
| 3 | AI agents with LangGraph: state, nodes, edges, bull vs. bear debate, risk veto | planned |
| 4–5 | Final project: the TradeDesk (quant signal + agent desk), ablations, memorization test | planned |

The end goal: a desk where a **rule-based strategy** (built in Week 1) suggests trades, and a team of LLM agents (analysts, bull and bear researchers, trader, risk team, fund manager) decides whether to **take, skip or resize** each one. Then two honest questions: does the agent layer beat the plain strategy, and does it still work when company names and dates are hidden (or is the LLM just remembering)?

It builds on [TradingAgents](https://arxiv.org/abs/2412.20138) (Xiao, Sun, Luo and Wang, 2024; [code](https://github.com/TauricResearch/TradingAgents)).

## Start here (mentees)

1. Open [`week1/README.md`](week1/README.md) for the week's path.
2. For each session: read the **theory** page, then open the **notebook** in Colab with its badge, or from Colab: *File → Open notebook → GitHub*, and paste this repo's URL.
3. Fill in the `# TODO` cells until every check shows ✅.
4. Do the [assignment](week1/assignment.md) and push it to **your own private repo**.

Prerequisites: you can write a basic Python program. No finance or AI background needed.

## Run locally (optional)

Python 3.10+:

```bash
git clone https://github.com/YOUR-GITHUB-USER/tradedesk-course.git
cd tradedesk-course
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Repository layout

```
tradedesk-course/
├── README.md
├── requirements.txt
├── week1/
│   ├── README.md                 # path through the week, session plan, links
│   ├── theory/                   # read before each session
│   │   ├── 01_python_refresher.md
│   │   ├── 02_how_markets_work.md
│   │   ├── 03_pandas_for_market_data.md
│   │   ├── 04_technical_indicators.md
│   │   ├── 05_signals_backtesting_metrics.md
│   │   ├── 06_git_and_github.md
│   │   └── glossary.md
│   ├── notebooks/                # fill-in-the-blank (# TODO) versions: open these
│   │   ├── 01_python_refresher.ipynb
│   │   ├── 02_pandas_and_market_data.ipynb
│   │   ├── 03_technical_indicators.ipynb
│   │   ├── 04_backtesting.ipynb
│   │   ├── 05_week1_assignment.ipynb
│   │   └── solutions/            # complete versions (source of truth)
│   ├── assignment.md
│   ├── quiz.md
│   └── contest/                  # optional strategy contest + scorer
├── tools/
│   ├── make_student_versions.py  # solutions -> TODO notebooks
│   └── set_github_user.py        # fix the Colab badge links
└── .github/workflows/notebooks.yml
```

## For mentors

**First-time setup.** Create the repo on GitHub, then point the Colab badges at it:

```bash
python tools/set_github_user.py <your-github-user-or-org>
git add -A && git commit -m "Set Colab links" && git push
```

The repo must be **public** for Colab badges to open without sign-in. If you keep it private, mentees need access and open notebooks via Colab's GitHub tab with "include private repos" ticked.

**Editing notebooks.** Edit only `week*/notebooks/solutions/*.ipynb`. Wrap answers in markers:

```python
# TODO: daily returns
# BEGIN SOLUTION: returns = None
returns = close.pct_change()
# END SOLUTION
```

then regenerate the student notebooks:

```bash
python tools/make_student_versions.py
```

CI checks that student notebooks are in sync, that every solution notebook runs top to bottom, and that the contest scorer works.

**Data.** Notebooks download with `yfinance` and cache CSVs in `data/` (gitignored). If a download fails they fall back to labelled synthetic prices, so a session never stalls on Yahoo being down. Tell mentees to rerun with internet before trusting any number.

**Teaching approach.** Start each session with a 5-minute demo of the finished thing; live-code instead of slides and make mistakes out loud; one running example (AAPL) all week; a "spot the bug" segment every session; pods of 3–4 mixing stronger and weaker coders; core task + stretch goal in every assignment.

## License

Add a license before making the repository public (e.g. MIT for code and CC BY 4.0 for the written material).

## Citation

```bibtex
@article{xiao2024tradingagents,
  title   = {TradingAgents: Multi-Agents LLM Financial Trading Framework},
  author  = {Xiao, Yijia and Sun, Edward and Luo, Di and Wang, Wei},
  journal = {arXiv preprint arXiv:2412.20138},
  year    = {2024}
}
```
