"""Test 123 algorithms on your own tickers. The same as `python algo.py best`.

  python find_best.py --crypto BTCUSDT ETHUSDT SOLUSDT BNBUSDT XRPUSDT
  python find_best.py --stocks AAPL MSFT NVDA AMZN GOOGL
"""
import sys

from algos.cli import main

if __name__ == "__main__":
    main(["best", *sys.argv[1:]])
