# TradeDesk Course: Build Your Own AI Trading Firm with Multi-Agent LLMs

Learning materials for the **TradeDesk** guided project: 3 weeks of concepts, then 2 weeks building a multi-agent LLM trading desk in LangGraph, on free APIs and free data.


## The course

| Week | Topic | Status |
|---|---|---|
| **1** | **[Python and trading basics](week1/)**: Python refresher, how markets work, pandas, indicators, honest backtesting, metrics, overfitting | ✅ ready |
| **2** | **[LLMs and LangChain](week2/)**: prompting, structured output, tool calling, RAG over company reports | ✅ ready |
| **3** | **[AI agents with LangGraph](week3/)**: state, nodes, edges, analyst team, bull vs. bear debate, risk veto | ✅ ready |
| 4–5 | Final project: the TradeDesk (quant signal + agent desk), ablations, memorization test | planned |

The end goal: a desk where a **rule-based strategy** (built in Week 1) suggests trades, and a team of LLM agents (analysts, bull and bear researchers, trader, risk team, fund manager) decides whether to **take, skip or resize** each one. Then two honest questions: does the agent layer beat the plain strategy, and does it still work when company names and dates are hidden (or is the LLM just remembering)?

It builds on [TradingAgents](https://arxiv.org/abs/2412.20138) (Xiao, Sun, Luo and Wang, 2024; [code](https://github.com/TauricResearch/TradingAgents)).

## Start here

1. Open the week's README ([Week 1](week1/README.md), [Week 2](week2/README.md), [Week 3](week3/README.md)) for the path through it.
2. For each session: read the **theory** page, then open the **notebook** in Colab with its badge, or from Colab: *File → Open notebook → GitHub*, and paste this repo's URL.
3. Fill in the `# TODO` cells until every check shows ✅.
4. Do the [assignment](week1/assignment.md) and push it to **your own private repo**.

Prerequisites: you can write a basic Python program. No finance or AI background needed.

## Run locally (optional)

Python 3.10+:

```bash
git clone https://github.com/thee-fool/TradeDesk.git
cd TradeDesk
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Repository layout

```
TradeDesk/
├── README.md
├── LICENSE                       # MIT (code)
├── LICENSE-CONTENT.md            # CC BY 4.0 (written material)
├── requirements.txt
├── week1/
│   ├── README.md                 # path through the week, check-ins, links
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
│   │   └── solutions/            # complete versions: try first, then compare
│   ├── assignment.md
│   ├── quiz.md
│   └── videos.md                 # reference YouTube videos
├── week2/                        # same layout, plus data/ (made-up headlines and annual report)
└── week3/                        # same layout, plus data/ (made-up prices and decision days)
```

## License

- **Code** (Python files and the code cells in the notebooks) is under the [MIT License](LICENSE).
- **Written material** (theory pages, READMEs, assignment, quiz and the text in the notebooks) is under [CC BY 4.0](LICENSE-CONTENT.md).

© 2026 Aditya Patel. You're welcome to reuse and adapt it with credit.

## Citation

```bibtex
@article{xiao2024tradingagents,
  title   = {TradingAgents: Multi-Agents LLM Financial Trading Framework},
  author  = {Xiao, Yijia and Sun, Edward and Luo, Di and Wang, Wei},
  journal = {arXiv preprint arXiv:2412.20138},
  year    = {2024}
}
```
