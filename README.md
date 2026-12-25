<p align="center">
  <img alt="hedge-funds-trading-algorithms: a pixel alpha sign marked 101 formulas, pixel candles marked 151 strategies and a pixel bull marked Tested with fees, above the name of the repo." src="assets/hero.png" width="100%">
</p>

<p align="center">
  <b>252 trading algorithms, one for every trading day of the year. Free, open and tested with fees: no account, no API key.</b><br>
  101 formulas that a hedge fund let a professor print, as working Python code, and 151 strategies from stocks to options in plain words. One command tests them on your tickers and shows what is left after fees.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square"></a>
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/python-3.10%2B-111111?style=flat-square">
  <img alt="Markets: crypto, stocks, options and more" src="https://img.shields.io/badge/markets-crypto%20%7C%20stocks%20%7C%20options-111111?style=flat-square">
  <a href="https://x.com/51bodila"><img alt="Follow @51bodila" src="https://img.shields.io/badge/Follow-%4051bodila-111111?style=flat-square&logo=x&logoColor=white"></a>
</p>

Most trading ideas online come without fees and without the losing years. Checking one yourself means finding the math, writing the code, getting the prices and testing it without looking into the future. `algo` does that part for you:

- It explains all 252 algorithms: what you do, when it wins and when it loses.
- It gets free daily prices from Binance or Yahoo and tests 123 of them on your tickers, with the fee of your exchange.
- It chooses on the first half of the history and judges on the second half, which had no part in the choice.

We ran it on 60 coins and 505 US stocks: **10 of the 123 made money after fees, and 2 of them did it in both markets.** All results are in this repo, the bad ones too.

| | This repo | [WorldQuant_alpha101_code](https://github.com/yli188/WorldQuant_alpha101_code) | [151-trading-strats](https://github.com/hemv-857/151-trading-strats) | [awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading) |
|---|---|---|---|---|
| The 101 hedge fund formulas | All 101 as code | 83 as code | No | No |
| The 151 strategies | 151 cards, 80 with code | No | 151 cards, 10 with a backtest | Its own list of strategies from papers |
| Options | 58 strategies with profit, loss and break-even | No | 14 ready structures and a builder | Links |
| Free prices built in | Crypto and US stocks | No | US stocks | On its website |
| How you use it | Terminal, Python or an AI agent | One Python file | Web page | A list of links and a website |

## Install

**macOS and Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/51bodila/hedge-funds-trading-algorithms/main/install.sh | bash
```

The installer puts everything in `~/.trading-algorithms`, adds the `algo` command and asks you two questions: what you trade and which tickers. It never uses sudo.

**Windows (PowerShell)**

```powershell
git clone https://github.com/51bodila/hedge-funds-trading-algorithms
cd hedge-funds-trading-algorithms
python -m pip install -e ".[stocks]"
python algo.py
```

On Windows, type `python algo.py` where this page says `algo`.

**Or use an AI agent.** Paste [the prompt](PROMPT.md) into Claude Code, Codex, Grok Bot or any other agent that can run Python. It follows [AGENTS.md](AGENTS.md): sets everything up, asks you two questions and gives you one honest verdict.

## On your phone

No computer needed. Download [algorithms.csv](algorithms.csv), upload it to the ChatGPT, Claude, Gemini or Grok app and paste the second prompt from [PROMPT.md](PROMPT.md). It picks 5 of the 252 for your market, your time and your account size, and tells you how each one can lose money.

## How it works

1. It downloads free daily prices for your tickers.
2. You choose: **A)** `algo best` tests 123 algorithms for you, or **B)** you read the cards with `algo list` and `algo show` and pick one yourself.
3. It trades the past day by day. The signal of today is traded at the open of tomorrow, and every dollar traded pays the fee.
4. You mix the ones that survived with `algo mix` and try the mix on a paper account.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/flow-light.png">
    <img alt="algo gets the prices, you choose A) pick for me or B) pick it yourself, then algo trades the past, takes the fees off, judges the choice on new days and mixes the best ones, so you can try them on a paper account." src="assets/flow-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="algo best --crypto tests 123 algorithms on 20 coins: 3 of them made money in both halves of the history" src="assets/demo-best.gif" width="100%">
</p>

<table>
  <tr>
    <td width="50%"><img alt="algo test 3.4 --crypto: 10.9% a year before fees and 9.8% after fees" src="assets/demo-test.png"></td>
    <td width="50%"><img alt="algo option 2.50 --price 100: an iron condor with its cost, max profit, max loss and break-even prices" src="assets/demo-option.png"></td>
  </tr>
  <tr>
    <td align="center"><sub><code>algo test</code>: one rule on 20 coins, before and after fees</sub></td>
    <td align="center"><sub><code>algo option</code>: what an iron condor can win and lose</sub></td>
  </tr>
</table>

<sub>Real output, drawn in a terminal frame. The typing and the progress line are sped up.</sub>

## Commands

| Command | What it does |
|---|---|
| `algo` | Asks what you trade, then tests 123 algorithms on it. |
| `algo list` | Shows all 252 by market. `algo list options`, `algo list stocks` or `algo list formulas` shows one group. |
| `algo show 42` | Explains one algorithm: the idea, the math or the card, and our test. It takes a number or a name, such as `algo show "covered call"`. |
| `algo best --crypto` | Tests 101 formulas and 22 price rules on 20 big coins. Add your own: `algo best --crypto BTC ETH SOL XRP BNB`. |
| `algo best --stocks` | The same for US stocks: `algo best --stocks AAPL MSFT NVDA AMZN META`. |
| `algo test 3.4 --crypto` | Tests one formula or price rule: return, worst fall and how much it trades. |
| `algo mix 3.4 8.1 10.4 --crypto` | Mixes several into one position and slows it down to 10 days. `algo mix all` mixes the 101 formulas. |
| `algo option 2.50 --price 100` | Prices one of the 58 options strategies. Set your own numbers with `--vol 25` and `--days 30`. |

Useful flags: `--fee 0.001` sets your fee (0.001 is 0.10%), `--start 2022-01` and `--end 2026-11` set the period, `--long-only` never shorts, and `--json` prints machine-readable output.

## What is inside

| Folder | What you get |
|---|---|
| [101 formulas](formulas/README.md) | Every formula with its idea in plain words, the original math and our result |
| [151 strategies](strategies/README.md) | Cards for 14 markets: what you do, when it wins and when it loses |
| [What still works in 2026](PROVEN.md) | Public rules that other people checked again later, two that faded, and tools that find new formulas |
| [Our results](results/README.md) | How we tested, what the test leaves out, and all numbers as CSV |
| [algorithms.csv](algorithms.csv) | All 252 in one table for any chatbot or spreadsheet |
| [algos](algos) | The code: formulas, options, price rules, price loaders and the backtest |

181 of the 252 have code: 101 formulas, 58 options strategies and 22 price rules. The other 71 are cards that your AI agent can turn into code.

| Market | Algorithms | | Market | Algorithms |
|---|---|---|---|---|
| Hedge fund formulas | 101 | | [Currencies](strategies/07-currencies.md) | 6 |
| [Options](strategies/01-options.md) | 58 | | [Commodities](strategies/08-commodities.md) | 6 |
| [Stocks](strategies/02-stocks.md) | 21 | | [Structured credit](strategies/10-structured-credit.md) | 6 |
| [Bonds](strategies/04-bonds.md) | 15 | | [Indexes](strategies/05-indexes.md) | 5 |
| [ETFs](strategies/03-etfs.md) | 8 | | [Inflation, weather, energy](strategies/12-inflation-weather-energy.md) | 4 |
| [Futures](strategies/09-futures.md) | 7 | | [Global macro](strategies/14-global-macro.md) | 4 |
| [Volatility](strategies/06-volatility.md) | 7 | | [Crypto](strategies/13-crypto.md) and [convertible bonds](strategies/11-convertible-bonds.md) | 4 |

## What is left after fees

We tested the 101 formulas and the 22 price rules on 60 coins (January 2023 to November 2026, 0.10% per trade) and on 505 US stocks (March 2014 to February 2018, 0.05% per trade).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chart-winners-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/chart-winners-light.png">
    <img alt="The 10 algorithms that made money after fees. Crypto: single moving average 18.4% a year, dual momentum 14.0%, low volatility 12.0%, moving averages with a noise filter 7.9%, trend following 4.4%, skewness premium 3.5%. US stocks: dual momentum 10.2%, multi-asset trend 9.1%, formula 42 2.5%, moving averages with a noise filter 1.0%, price momentum 0.5%, sector momentum 0.1%." src="assets/chart-winners-light.png" width="100%">
  </picture>
</p>

- **Two worked in both markets:** [dual momentum](strategies/03-etfs.md#412-dual-momentum) and [moving averages with a noise filter](strategies/07-currencies.md#81-moving-averages-with-a-noise-filter).
- **Of the 101 formulas, one was left:** formula 42, on stocks. Before fees 50 of them made money in crypto and 75 in stocks.
- **In stocks, holding was hard to beat:** all 505 with equal money made 10.5% a year. Dual momentum made 10.2%.
- **The result depends on your tickers:** the single moving average made 18.4% a year on 60 coins and lost 13.1% a year on the 20 big ones. That is why `algo` tests on yours.

This is one test of the past, and 10 out of 123 can partly be luck.

## The fee trap

A typical formula trades 70% of the account every day. At 0.10% per trade that is about $2,560 a year on $10,000, before the formula has earned anything. A slow rule pays about $130.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fee-trap-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/fee-trap-light.png">
    <img alt="On a $10,000 account, a typical formula that trades 70% of the account every day pays about $2,560 in fees a year, and a slow rule that trades 4% pays about $130." src="assets/fee-trap-light.png" width="100%">
  </picture>
</p>

The pattern holds for all 123. In crypto, no algorithm that traded more than 40% of the account per day made money after fees.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chart-speed-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/chart-speed-light.png">
    <img alt="Scatter of 123 algorithms by how much of the account they trade per day and their return per year after fees in crypto. The six that made money all trade less than 40% of the account per day." src="assets/chart-speed-light.png" width="100%">
  </picture>
</p>

## How funds really use them

The paper says that 80 of the 101 formulas were trading real money in 2015. It also says how: many formulas are mixed into one position, so opposite trades cancel out before anybody pays for them.

We mixed all 101 and slowed the mix down to 10 days:

| All 101 mixed | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +8.9% a year | +1.0% a year | 21% of the account |
| US stocks | +2.4% a year | -0.4% a year | 22% of the account |

So the mix cut the trading by 77% in crypto and got from a big loss to about zero. Funds also pay much lower fees than you do. Use the formulas as parts: find the few that fit your market, mix them and trade less often.

## Use it in Python

```python
from algos import data, alpha101, backtest

prices = data.from_binance(["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "DOGEUSDT"], start="2024-01", end="2026-11")
signal = alpha101.compute(12, prices)          # formula 12: bet against the move when volume grew
print(backtest.run(signal, prices, fee=0.001))  # yesterday's signal, today's trade, 0.10% per trade
```

Your own idea is a table with one row per day and one column per ticker. A higher number means buy more. Pass it to `backtest.run` and you get the same honest test.

## Safety

- It never places an order. There is no connection to a broker or an exchange account.
- It never asks for passwords or keys. The prices are public.
- The test never uses tomorrow's prices. 131 automatic tests check the code, and each formula gives the same answer when the future is cut off.
- It goes online only to download prices.

Nothing here is financial advice, and no result here is a promise. Start with a paper account.

## FAQ

**Is it free?**
Yes. The code and the texts are MIT licensed, and the prices are free. The 101 formulas belong to WorldQuant LLC and are quoted from the paper.

**Is it leaked?**
No. WorldQuant gave its permission to print the 101 formulas, and they are in a public paper on arXiv.

**Will it make me money?**
Nobody can promise that. It shows you quickly which ideas would have lost money on your tickers, and that alone can save you a lot.

**Which one should I start with?**
Run `algo best` on your tickers, then read the first three with `algo show`. If you don't want to run anything, read about [dual momentum](strategies/03-etfs.md#412-dual-momentum). It trades little and worked in both of our tests.

**Can my AI agent trade it for me?**
The prompt allows paper trading only. Keep it that way until you have seen a few months of results.

**How do I remove it?**
Delete the folder `~/.trading-algorithms` and the file `~/.local/bin/algo`.

## Credits

- The 101 formulas: Zura Kakushadze, [101 Formulaic Alphas](https://arxiv.org/abs/1601.00991), 2015. This repo is not connected to WorldQuant.
- The list of strategies: Zura Kakushadze and Juan Andrés Serur, [151 Trading Strategies](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3247865), 2018. The cards are written from scratch. We kept the 151 that you can trade and left out things like real estate and tax.
- Prices: the public archive of Binance for crypto. Our test on US stocks uses a public set of S&P 500 prices from 2013 to 2018.

## License

MIT. See [LICENSE](LICENSE).

---

<p align="center">
  Independently compiled. Not affiliated with any hedge fund.
</p>

<p align="center">
  <a href="https://x.com/51bodila"><img src="assets/51bodila.jpg" alt="@51bodila" width="64" height="64"></a><br>
  Made by <a href="https://x.com/51bodila">@51bodila</a><br>
  <sub>Follow on X for new algorithms and tests.</sub>
</p>
