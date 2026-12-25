![252 trading algorithms](assets/banner.png)

# Hedge Funds Trading Algorithms

**252 trading algorithms, one for every trading day of the year.**

- **101 formulas from a hedge fund.** WorldQuant let a professor print them in 2015. The paper says 80 of them were trading real money at that moment. Here they are as working Python code.
- **151 strategies in plain words.** Stocks, options, bonds, futures, crypto, currencies and volatility. Each card says what you do, when it wins and when it loses.
- **One prompt for your AI agent.** It tests everything on your tickers, with fees, and tells you honestly what is left.

181 of the 252 come with code. The other 71 are cards your AI agent can turn into code.

## Start here

Copy [the prompt](PROMPT.md) into Claude Code, Codex, Grok Bot or any other AI agent. It installs everything and asks you two questions.

Or do it yourself:

```bash
git clone https://github.com/51bodila/hedge-funds-trading-algorithms
cd hedge-funds-trading-algorithms
pip install -e ".[stocks]"

python find_best.py --crypto BTCUSDT ETHUSDT SOLUSDT BNBUSDT XRPUSDT DOGEUSDT ADAUSDT LINKUSDT
python find_best.py --stocks AAPL MSFT NVDA AMZN GOOGL META TSLA AMD JPM XOM
```

`find_best.py` picks formulas on the first half of the history and judges them on the second half, which they have never seen. No API keys are needed.

## What is inside

| Folder | What you get |
|---|---|
| [formulas](formulas/README.md) | All 101 formulas: the idea in plain words, the original math and the result after fees |
| [strategies](strategies/README.md) | 151 strategy cards in 14 markets |
| [algos](algos) | The code: formulas, 58 options strategies, 22 price rules, a strict backtest and free data loaders |
| [algorithms.csv](algorithms.csv) | All 252 in one table. Upload it to any chatbot. |
| [PROVEN.md](PROVEN.md) | Public rules that somebody checked again later, two that faded, and tools that find new formulas |
| [results](results/README.md) | Our tests of all 101 formulas on crypto and US stocks |

## One formula in 5 lines

```python
from algos import data, alpha101, backtest

prices = data.from_binance(["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "DOGEUSDT"], start="2024-01", end="2026-11")
signal = alpha101.compute(12, prices)          # formula 12: bet against the move when volume grew
print(backtest.run(signal, prices, fee=0.001))  # yesterday's signal, today's trade, 0.10% per trade
```

And an options strategy:

```python
from algos.options import summary

print(summary("2.50", spot=100, vol=0.25, days=30))  # iron condor: cost, max profit, max loss, break-even prices
```

## Read this before you trade

We ran all 101 formulas on real prices, and one formula alone is not a money machine.

![Every formula alone, before and after fees](assets/chart.png)

- **Crypto, 60 coins, January 2023 to November 2026:** 50 of the 101 made money before fees. After a fee of 0.10% per trade, none did.
- **US stocks, 505 companies, March 2014 to February 2018:** 75 made money before fees. After 0.05% per trade, one did: formula 42.
- **Why:** they trade a lot. A typical formula trades about 70% of the account every day.

Funds don't trade them one by one. The paper says they mix many formulas into one position, so opposite trades cancel out. We mixed all 101 and slowed the mix down to 10 days: trading fell by 77% in crypto. That took the result from a big loss to about zero after fees, so the mix alone was not enough either.

What this means for you: use the formulas as parts. Look for the few that fit your market, mix them, trade less often, pay lower fees, and test on data the formulas have never seen. That is what the prompt does.

Nothing here is financial advice, and no result here is a promise. Start with paper money.

## Credits

- The 101 formulas: Zura Kakushadze, [101 Formulaic Alphas](https://arxiv.org/abs/1601.00991), 2015. The formulas belong to WorldQuant LLC and were printed with its permission. This repo is not connected to WorldQuant.
- The list of strategies: Zura Kakushadze and Juan Andrés Serur, [151 Trading Strategies](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3247865), 2018. The cards here are written from scratch. The book lists a few more ideas if you count every variant. We kept 151 that you can trade and left out things like real estate, tax tricks and, yes, a section about money laundering.
- Prices: Binance public archive for crypto. For US stocks, a public set of S&P 500 prices from 2013 to 2018.

Made by [@51bodila](https://x.com/51bodila)
