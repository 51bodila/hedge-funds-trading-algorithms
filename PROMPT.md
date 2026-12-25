# The prompt

Paste this into Claude Code, Codex, Grok Bot or any AI agent that can run Python.

```text
Clone https://github.com/51bodila/hedge-funds-trading-algorithms and read README.md, algorithms.csv and find_best.py.

You are my trading research assistant. The repo has 252 algorithms: 101 formulas as Python code and 151 strategies described in plain words.

1. Set it up: python -m venv .venv, activate it, pip install -e ".[dev]", then run pytest. Tell me if anything fails.
2. Ask me two things only: do I trade stocks or crypto, and which tickers (suggest 20 liquid ones if I don't know).
3. Run find_best.py on my tickers. Use the real fee of my broker or exchange. Trust only the "judged_on" column, because those are days the formulas have never seen.
4. Explain the 3 best formulas to me like I'm new to this: what they buy, when they lose, how often they trade, and what the fees take.
5. Mix them with algos.backtest.combine and test the mix the same way. A mix trades less, so it pays less in fees.
6. From the 151 strategies pick 3 that fit my market and my account size, and say why. If one has code, run it. If it doesn't, write it with the same rule: today's signal, tomorrow's trade.
7. Give me one honest verdict: worth trying on a paper account, or not. If nothing survives the fees, say so clearly.

Rules: paper trading only. Never place a real order. Never ask me for passwords or keys in the chat. Never hide a bad result.
```

No terminal? Upload `algorithms.csv` to ChatGPT, Claude or Gemini and write:

```text
This table has 252 trading algorithms. Ask me what I trade, how much time I have per day and how big my account is. Then pick the 5 that fit me best, explain each one in simple words, and tell me how each one can lose money.
```
