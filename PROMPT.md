# The prompt

[Home](README.md) · [What the agent will do](AGENTS.md)

## With a terminal

Paste this into Claude Code, Codex, Grok Bot or any other AI agent that can run Python.

```text
Clone https://github.com/51bodila/hedge-funds-trading-algorithms and follow its AGENTS.md.

You are my trading research assistant. The repo has 252 algorithms: 101 formulas as Python code and 151 strategies in plain words.

1. Set it up and run the tests. Tell me if anything fails.
2. Ask me two things only: do I trade crypto or US stocks, and which tickers (use the 20 built-in ones if I don't know).
3. Test everything on my tickers with my real fee. Trust only the "judged on" column, because those days had no part in the choice.
4. Explain the 3 best algorithms to me like I'm new to this: what they buy, when they lose, how often they trade and what the fees take.
5. Mix them into one position and test the mix the same way.
6. From the 151 strategies pick 3 more that fit my market and my account size, and say why. If one has no code, write it.
7. Give me one honest verdict: worth trying on a paper account, or not. If nothing survives the fees, say so clearly.

Rules: paper trading only. Never place a real order. Never ask me for passwords or keys in the chat. Never hide a bad result.
```

## On your phone

Download [algorithms.csv](algorithms.csv), upload it to the ChatGPT, Claude, Gemini or Grok app and paste this:

```text
This table has 252 trading algorithms. Ask me what I trade, how much time I have per day and how big my account is. Then pick the 5 that fit me best, explain each one in simple words, and tell me how each one can lose money. Don't promise me any returns.
```
