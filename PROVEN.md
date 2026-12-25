# Which public rules still work after they were published?

Thousands of rules look great in a paper. We looked for ones that somebody else checked later, on new data or with real money. These are the ones where we opened the source.

| Rule | How it works | What happened later |
|---|---|---|
| Trend following on many futures | Buy what has been rising, short what has been falling, and size every position by its volatility. | From December 1999 to June 2026 three versions had a Sharpe ratio of 0.47 to 0.55 after costs. The SG Trend Index, which tracks large real trend funds, had 0.47. [Sepp and Lucic, 2026](https://arxiv.org/abs/2607.19497) |
| 10-month moving average | At the end of the month hold the S&P 500 if it is above its 10-month average. If not, hold cash. | From 2007 to September 2026 the worst fall was 19%, against 51% for holding. Counting dividends since 1950, it earned a bit less than holding. [Replication](https://github.com/lotushansstudio-maker/sp500-trend-filter-backtest) |
| Volatility-managed market | Hold less when last month was wild and more when it was calm. | It worked over the long history. Since 2015 the improvement is too small to prove. [Replication](https://github.com/ochofer/volatility-managed-portfolios) |

And two famous ones that faded:

| Rule | In the paper | On new data |
|---|---|---|
| SPY intraday momentum (2024) | Sharpe ratio 1.33 | Sharpe ratio 0.39 from May 2024 to March 2026. [Replication](https://github.com/PazSheimy/spy-intraday-momentum-oos) |
| Opening range breakout on stocks in play | +1,637% from 2016 to 2023 | No edge before costs from 2024 to October 2026. [Replication](https://github.com/OMV0601/ORB) |

The pattern: simple, slow rules on many markets last the longest. Fast rules on one market fade first.

The replications on GitHub were made by single authors and were not peer reviewed.

# Tools that find new formulas for you

| Tool | What it does | You need |
|---|---|---|
| [minihellboy/factorminer](https://github.com/minihellboy/factorminer) | An AI writes formulas, tests them and remembers what worked. It ships a catalog of 110 formulas. | Python 3.12. An AI key for real mining. |
| [microsoft/RD-Agent](https://github.com/microsoft/RD-Agent) | AI agents propose, code and test trading ideas in a loop. | Linux, Docker and an AI key |
| [Miasyster/QuantGPT](https://github.com/Miasyster/QuantGPT) | Lets Claude Code or Codex invent, test and score formulas. It is built for Chinese stocks. | An AI agent. The docs are mostly in Chinese. |
| [marketcalls/vectorbt-backtesting-skills](https://github.com/marketcalls/vectorbt-backtesting-skills) | Adds backtest commands with realistic fees to your AI agent. | One install command |
| [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading) | A big list of strategies, papers and libraries. | Nothing |

We read their documentation. We did not run these tools.
