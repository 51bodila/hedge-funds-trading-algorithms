# Crypto: 2 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 18.2 | [Bitcoin neural network](#182-bitcoin-neural-network) | Card only |
| 18.3 | [Bitcoin tweet sentiment](#183-bitcoin-tweet-sentiment) | Card only |

### 18.2 Bitcoin neural network

Train a neural network on Bitcoin's returns, moving averages, volatility and RSI (a momentum measure), perhaps every 15 minutes. Buy when the top return group is most likely, and sell when the bottom is.

- **Wins when:** Patterns from the training data repeat in new data.
- **Loses when:** The model memorized noise, or frequent trading fees exceed the gains.
- **You need:** Intraday Bitcoin prices

### 18.3 Bitcoin tweet sentiment

Collect tweets that contain chosen keywords, and remove duplicates and filler words. A simple probability model (naive Bayes) learns which words came before rises or falls. Buy or sell Bitcoin on its forecast.

- **Wins when:** Words in tweets really do come before price moves.
- **Loses when:** Bots flood the feed, or prices move before you can trade.
- **You need:** Tweets and Bitcoin prices
