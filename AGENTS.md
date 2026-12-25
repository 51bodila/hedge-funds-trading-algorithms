# AGENTS.md: how to use this repo for a person

These instructions are for any coding agent (Claude Code, Codex, Gemini CLI, Grok Bot, Cursor or any other).
The person gave you this repo and said something like "set it up" or "find me a strategy". Your job: show them which of
the 252 algorithms are worth a try on their market, after fees, and say it honestly when none of them is.

The person may be new to trading. Use short, plain sentences. Explain every term in a few words.

**Cannot run commands?** If you are a chat app without a terminal, ask for the file [algorithms.csv](algorithms.csv) and follow the second prompt in [PROMPT.md](PROMPT.md).

## How to run the tool

Run every command from the root of this repo. It needs Python 3.10 or newer.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[stocks,dev]"     # Windows: .venv\Scripts\python
.venv/bin/python -m pytest -q
.venv/bin/python algo.py list
```

If the installer already ran, the command `algo` does the same as `python algo.py`. Add `--json` to any command and read the numbers from there.
Do not run `algo` without a command: that mode asks questions and waits for a keyboard.

## The flow

1. **Ask two things only:** do they trade crypto or US stocks, and which tickers. If they don't know, use the 20 built-in ones.
2. **Ask for their real fee** and pass it with `--fee` (0.001 means 0.10%). If they don't know, keep the default and say so.
3. **Test everything:** `algo best --crypto BTC ETH SOL ... --json`. Trust only `judged_on`. Those are days that had no part in the choice.
4. **Explain the 3 best ones** with `algo show <number> --json`: what they buy, when they lose, how often they trade and what the fees take.
5. **Mix them:** `algo mix 3.4 8.1 10.4 --crypto --json`. Use the numbers from step 3. A mix trades less, so it pays less in fees.
6. **Options:** if the person trades options, use `algo list options` and `algo option <number> --price <price> --vol <percent> --days <days> --json`.
7. **Give one clear verdict:** worth trying on a paper account, or not. Compare it with `holding_everything`.

If a strategy is a card without code, write the code from the card in the style of `algos/rules.py`. Row t of a signal may use only rows up to t.
`algos/backtest.py` then trades it on the next day.

## Rules

- Paper trading only. Never place a real order, and never ask for passwords or keys in the chat.
- Never hide a bad result. If nothing survives the fees, say so in the first sentence.
- Never promise a return. A good past does not promise a good future.
- Never pick the best result after looking at `judged_on` and present it as a test. That is choosing with the answers open.
- Report the numbers of the tool, not your own guesses.
