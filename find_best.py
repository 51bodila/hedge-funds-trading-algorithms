"""Test all 101 formulas on your own tickers and see which ones still work after fees.

  python find_best.py --crypto BTCUSDT ETHUSDT SOLUSDT BNBUSDT XRPUSDT DOGEUSDT ADAUSDT LINKUSDT
  python find_best.py --stocks AAPL MSFT NVDA AMZN GOOGL META TSLA AMD JPM XOM      (pip install yfinance)

The formulas are chosen on the first half of the history and judged on the second half,
which they have never seen. That second number is the honest one.
"""
import argparse

import pandas as pd

from algos import alpha101, backtest, data


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--crypto", nargs="+", metavar="PAIR", help="Binance pairs, free data, no key")
    p.add_argument("--stocks", nargs="+", metavar="TICKER", help="US tickers from Yahoo")
    p.add_argument("--start", default="2022-01", help="first month, for example 2022-01")
    p.add_argument("--end", default=None, help="last month, for example 2026-11")
    p.add_argument("--fee", type=float, default=0.001, help="cost per trade, 0.001 = 0.10%%")
    p.add_argument("--long-only", action="store_true", help="only buy the best 20%%, never short")
    p.add_argument("--out", default="my_results.csv")
    a = p.parse_args()
    if bool(a.crypto) == bool(a.stocks):
        p.error("choose --crypto or --stocks")

    if a.crypto:
        last = a.end or str(pd.Timestamp.today().to_period("M") - 1)
        d, days = data.from_binance(a.crypto, a.start, last), 365
    else:
        d, days = data.from_yahoo(a.stocks, a.start + "-01", a.end and a.end + "-28"), 252
    if d.close.shape[1] < 5:
        print("Warning: these formulas compare tickers with each other. Use at least 5, better 20 or more.")

    dates = d.close.index[min(260, len(d.close) // 3):]  # the first year only warms up the long averages
    middle = dates[len(dates) // 2]
    opts = dict(fee=a.fee, long_only=a.long_only, periods=days)
    rows = []
    for n in alpha101.FORMULAS:
        s = alpha101.compute(n, d)
        old = backtest.run(s, d, start=dates[0], end=middle, **opts)
        new = backtest.run(s, d, start=middle, **opts)
        rows.append({"formula": n, "chosen_on": old["return_after_fees"], "judged_on": new["return_after_fees"],
                     "sharpe_judged": new["sharpe_after_fees"], "worst_fall_judged": new["max_drawdown_after_fees"]})
    t = pd.DataFrame(rows).set_index("formula").sort_values("chosen_on", ascending=False)
    t.to_csv(a.out)
    hold = (d.open.loc[middle:].ffill().iloc[-1] / d.open.loc[middle:].bfill().iloc[0]).mean()
    hold = hold ** (days / len(d.open.loc[middle:])) - 1

    print(f"\n{d.close.shape[1]} tickers, {dates[0].date()} to {dates[-1].date()}, fee {a.fee:.2%} per trade")
    print(f"chosen_on = before {middle.date()}, judged_on = after it. Returns are per year, after fees.\n")
    print(t.head(10).to_string(float_format=lambda v: f"{v:.2f}"))
    both = ((t.chosen_on > 0) & (t.judged_on > 0)).sum()
    print(f"\n{both} of 101 formulas made money in both halves. Buying and holding everything: {hold:+.1%} a year.")
    print(f"All results: {a.out}. A good past does not promise a good future: use paper money first.")


if __name__ == "__main__":
    main()
