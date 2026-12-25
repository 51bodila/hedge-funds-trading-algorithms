"""The `algo` command: read, test and mix the 252 algorithms from the terminal."""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import textwrap
from pathlib import Path

import numpy as np
import pandas as pd

from . import alpha101, backtest, data, options, rules

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
CRYPTO = ("BTCUSDT ETHUSDT BNBUSDT SOLUSDT XRPUSDT DOGEUSDT ADAUSDT TRXUSDT LINKUSDT AVAXUSDT "
          "LTCUSDT DOTUSDT UNIUSDT NEARUSDT ATOMUSDT FILUSDT AAVEUSDT ETCUSDT XLMUSDT HBARUSDT").split()
BUY_ONLY = {"4.1.2", "4.6"}  # these two rules never short
STOCKS = "AAPL MSFT NVDA AMZN GOOGL META TSLA AVGO JPM LLY V XOM UNH JNJ WMT PG HD KO COST AMD".split()

if os.name == "nt":
    os.system("")  # turns on colors in the Windows console
COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR") or os.environ.get("FORCE_COLOR")


def paint(text, code):
    return f"\033[{code}m{text}\033[0m" if COLOR else str(text)


def bold(t): return paint(t, "1")
def dim(t): return paint(t, "2")
def pct(v, width=0):
    v = round(v, 3)
    return paint((f"{v:+.1%}" if v else "0.0%").rjust(width), "32" if v > 0 else "31" if v < 0 else "0")


def say(*lines): print(*lines, sep="\n", flush=True)
def note(text): print(dim(text), file=sys.stderr, flush=True)


def wrap(text, indent="  "):
    return textwrap.fill(text, 88, initial_indent=indent, subsequent_indent=indent)


# --- the catalog -------------------------------------------------------------
def catalog():
    with open(ROOT / "algorithms.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cards():
    out = {}
    for name in ("options", "price_rules", "other_markets"):
        for c in json.loads((ROOT / "strategies" / "src" / f"{name}.json").read_text(encoding="utf-8")):
            out[c["id"]] = c
    return out


def find(query):
    """42 -> formula 42, 2.50 -> strategy 2.50, "iron condor" -> every name that contains it."""
    q = " ".join(query) if isinstance(query, list) else str(query)
    q = q.strip().lower()
    rows = catalog()
    for r in rows:
        if q in (r["id"], r["id"].split("-", 1)[1], r["name"].lower()):
            return [r]
    return [r for r in rows if all(w in r["name"].lower() for w in q.split())]


def pick_one(query):
    hits = find(query)
    if len(hits) == 1:
        return hits[0]
    if not hits:
        sys.exit(f'Nothing found for "{" ".join(query)}". Try: algo list')
    say(f"{len(hits)} algorithms match. Pick one by its number:", "")
    for r in hits:
        say(f"  {bold(short(r).ljust(7))} {r['name']}  {dim(r['market'])}")
    sys.exit(1)


def short(row):
    return row["id"].split("-", 1)[1]


def our_results(row):
    """What our own test says about a formula or a price rule."""
    out, rule = {}, row["market"] != "Price and volume"
    for key, file in (("crypto", "crypto_2023_2026"), ("stocks", "us_stocks_2014_2018")):
        t = pd.read_csv(ROOT / "results" / f"{'rules_' * rule}{file}.csv", index_col=0, dtype={0: str})
        if short(row) not in t.index:
            continue
        r = t.loc[short(row)]
        out[key] = {"before_fees": r.return_per_year_before_fees, "after_fees": r.return_per_year_after_fees,
                    "traded_per_day": r.traded_per_day}
    return out


# --- prices ------------------------------------------------------------------
def prices(a):
    """Load the tickers of the request. Downloads are kept for the day, so the next command is fast."""
    if a.stocks is not None and a.crypto is not None:
        sys.exit("Choose --crypto or --stocks, not both.")
    stocks = a.stocks is not None
    tickers = [t.upper() for t in ((a.stocks or STOCKS) if stocks else (a.crypto or CRYPTO))]
    today = pd.Timestamp.today()
    if stocks:
        args = (a.start + "-01", a.end and str(pd.Period(a.end, "M").end_time.date()))
    else:
        tickers = [t if t.endswith(("USDT", "USDC", "BTC")) and t != "BTC" else t + "USDT" for t in tickers]
        args = (a.start, a.end or str(today.to_period("M") - 1))
    key = hashlib.sha1(repr((stocks, tickers, args, today.date())).encode()).hexdigest()[:16]
    file = CACHE / f"{key}.pkl"
    if file.exists():
        frames = pd.read_pickle(file)
    else:
        note(f"Downloading daily prices of {len(tickers)} {'stocks from Yahoo' if stocks else 'coins from Binance'}...")
        try:
            d = data.from_yahoo(tickers, *args) if stocks else data.from_binance(tickers, *args)
        except ImportError:
            sys.exit("Stocks need one more package: pip install yfinance")
        except Exception as e:
            sys.exit(f"The prices could not be downloaded: {e}")
        frames = {k: getattr(d, k) for k in data.FIELDS + ["vwap"]}
        CACHE.mkdir(exist_ok=True)
        pd.to_pickle(frames, file)
    frames = {k: v.dropna(axis=1, how="all") if k == "close" else v for k, v in frames.items()}
    d = data.Data(**frames)
    if len(d.close) < 120:
        sys.exit("There is less than 120 days of history for these tickers. Use an earlier --start.")
    if d.close.shape[1] < 5:
        note("These formulas compare tickers with each other. Use at least 5, better 20.")
    d.days, d.kind = (252, "stocks") if stocks else (365, "coins")
    d.fee = a.fee if a.fee is not None else (0.0005 if stocks else 0.001)
    return d


def signal(row, d):
    if row["code"].startswith(("algos.alpha101.", "algos.rules.")):
        return compute(short(row), d)
    if row["market"] == "Options":
        sys.exit(f'{row["name"]} is an options strategy. Try: algo option {short(row)} --price 100')
    sys.exit(f'{row["name"]} is a card without code. Read it with: algo show {short(row)}\n'
             "Your AI agent can write the code from the card, see PROMPT.md.")


def compute(i, d):
    """Signal of a formula ("42") or a price rule ("10.4")."""
    return rules.RULES[i](d) if i in rules.RULES else alpha101.compute(int(i), d)


def window(d):
    """The first year only warms up the long averages."""
    return d.close.index[min(260, len(d.close) // 3):]


def holding(d, start):
    o = d.open.loc[start:]
    return (o.ffill().iloc[-1] / o.bfill().iloc[0]).mean() ** (d.days / len(o)) - 1


def header(d, dates):
    say(f"{d.close.shape[1]} {d.kind}, {dates[0]:%b %Y} to {dates[-1]:%b %Y}, fee {d.fee:.2%} per trade")


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, np.generic):
        x = x.item()
    if isinstance(x, float):
        return round(x, 6) if np.isfinite(x) else ("unlimited" if x > 0 else None)
    return x


def dump(x):
    print(json.dumps(clean(x), indent=2, ensure_ascii=False))


# --- commands ----------------------------------------------------------------
def cmd_list(a):
    rows = catalog()
    if a.market:
        q = " ".join(a.market).lower()
        rows = [r for r in rows if q in ("formulas", "formula") and r["market"] == "Price and volume"
                or q in r["market"].lower() or q == "code" and r["code"]]
        if not rows:
            sys.exit("Markets: formulas, " + ", ".join(dict.fromkeys(
                r["market"].lower() for r in catalog() if r["market"] != "Price and volume")) + ", code")
        if a.json:
            return dump(rows)
        for r in rows:
            say(f"  {bold(short(r).ljust(7))} {r['name']}{'' if r['code'] else dim('  card only')}")
        return say("", dim(f"{len(rows)} algorithms. Read one: algo show {short(rows[0])}"))
    if a.json:
        return dump(rows)
    say(bold("252 trading algorithms"), "")
    t = pd.DataFrame(rows)
    for m, g in t.groupby("market", sort=False):
        name = "Hedge fund formulas" if m == "Price and volume" else m
        say(f"  {name.ljust(28)}{str(len(g)).rjust(4)}   {dim(f'{(g.code != '').sum()} with code')}")
    say("", dim('Next: algo list options, algo show 42, algo show "iron condor"'))


def cmd_show(a):
    row = pick_one(a.query)
    if row["market"] == "Price and volume":
        n = int(short(row))
        math = alpha101.FORMULAS[n].__doc__
        if a.json:
            return dump({**row, "formula": math, "our_test": our_results(row)})
        say(bold(row["name"]) + dim("  WorldQuant, printed in 101 Formulaic Alphas"), "", wrap(row["idea"]), "",
            paint(textwrap.fill(math, 88, initial_indent="  ", subsequent_indent="  "), "33"), "")
        show_results(row)
        return say("", dim(f"  Test it on your tickers: algo test {n} --crypto"))
    c, tested = cards()[short(row)], row["code"].startswith("algos.rules.")
    if a.json:
        return dump({**row, "wins": c["wins"], "loses": c["loses"], "you_need": c["data"],
                     "our_test": our_results(row) if tested else None})
    say(f"{bold(c['id'] + ' ' + c['name'])}{dim('  ' + c['market'])}", "", wrap(c["how"]), "",
        paint("  Wins when", "32"), wrap(c["wins"], "    "), paint("  Loses when", "31"), wrap(c["loses"], "    "),
        dim("  You need"), wrap(c["data"], "    "))
    if row["market"] == "Options":
        say("", dim(f"  Price it: algo option {c['id']} --price 100"))
    elif tested:
        say("")
        show_results(row)
        say("", dim(f"  Test it on your tickers: algo test {c['id']} --crypto"))


def show_results(row):
    say("  Traded alone, per year      before fees   after fees")
    res = our_results(row)
    for name, k in (("60 coins, 2023 to 2026", "crypto"), ("505 US stocks, 2014 to 2018", "stocks")):
        say(f"  {name.ljust(28)}" + (f"{pct(res[k]['before_fees'], 11)}{pct(res[k]['after_fees'], 13)}" if k in res
                                     else dim("needs a longer history")))


def cmd_option(a):
    row = pick_one(a.query)
    if row["market"] != "Options":
        sys.exit(f'{row["name"]} is not an options strategy. Try: algo list options')
    i, vol = short(row), a.vol / 100
    k = options.example_strikes(i, a.price)
    s = options.summary(i, a.price, vol=vol, days=a.days)
    points = [a.price * m for m in (0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15)]
    result = options.payoff(i, points, k, s["net_cost"], a.price, vol)
    if a.json:
        return dump({"id": i, **s, "strikes": k, "at_expiry": dict(zip([f"{p:g}" for p in points], result.tolist()))})
    money = lambda v: "unlimited" if np.isinf(v) else f"{v:.2f}"
    cost = s["net_cost"]
    say(bold(f"{i} {row['name']}") + dim(f"  price {a.price:g}, volatility {a.vol:g}%, {a.days} days"), "",
        "  Strikes       " + ", ".join(f"{v:g}" for v in k.values()),
        f"  You {'pay' if cost >= 0 else 'receive'}".ljust(16) + f"{abs(cost):.2f} per share",
        f"  Max profit    {paint(money(s['max_profit']), '32')}", f"  Max loss      {paint(money(s['max_loss']), '31')}",
        "  Break-even    " + (", ".join(f"{b:.2f}" for b in s["break_evens"]) or "none"), "",
        "  Price at the end   profit or loss")
    top = max(abs(result)) or 1
    for p, v in zip(points, result):
        say(f"  {p:>16.2f}{paint(f'{v:+.2f}'.rjust(12), '32' if v > 0 else '31')}  "
            + paint("█" * max(1, round(abs(v) / top * 24)), "32" if v > 0 else "31"))
    say("", dim("  Black-Scholes prices without fees and spreads. A real broker quotes other numbers."))


def cmd_test(a):
    row, d = pick_one(a.query), prices(a)
    long_only = a.long_only or short(row) in BUY_ONLY
    dates = window(d)
    r = backtest.run(signal(row, d), d, d.fee, long_only, start=dates[0], periods=d.days)
    r.pop("curve")
    hold = holding(d, dates[0])
    if a.json:
        return dump({"algorithm": row["name"], **r, "fee": d.fee, "holding_everything": hold})
    say(bold(f"{short(row)} {row['name']}" if "." in short(row) else row["name"]))
    header(d, dates)
    say("", "                        before fees   after fees",
        f"  Return per year     {pct(r['return_before_fees'], 13)}{pct(r['return_after_fees'], 13)}",
        f"  Sharpe ratio        {r['sharpe_before_fees']:>13.2f}{r['sharpe_after_fees']:>13.2f}",
        f"  Worst fall          {r['max_drawdown_before_fees']:>13.1%}{r['max_drawdown_after_fees']:>13.1%}", "",
        f"  Traded per day        {r['turnover_per_day']:.0%} of the account",
        f"  Holding everything    {pct(hold)} per year")
    verdict(r["return_after_fees"])


def verdict(after):
    say("", "  It made money here. Now try it on a paper account." if after > 0
        else "  Fees and losses ate it. Try another one, mix several or trade less often.")


def cmd_mix(a):
    if a.numbers == ["all"]:
        numbers = [str(n) for n in alpha101.FORMULAS]
    else:
        numbers = a.numbers
        wrong = [n for n in numbers if n not in rules.RULES and not (n.isdigit() and 1 <= int(n) <= 101)]
        if wrong:
            sys.exit(f"{', '.join(wrong)}: not a formula (1 to 101) or a price rule with code (see: algo list code).\n"
                     "Example: algo mix 3.4 8.1 10.4 --crypto")
    d = prices(a)
    dates = window(d)
    kw = dict(fee=d.fee, long_only=a.long_only, start=dates[0], periods=d.days)
    signals = [compute(n, d) for n in numbers]
    out = {"mix": backtest.run(backtest.combine(signals, 1), d, **kw),
           "slow": backtest.run(backtest.combine(signals, a.smooth), d, **kw)}
    for r in out.values():
        r.pop("curve")
    hold = holding(d, dates[0])
    if a.json:
        return dump({"algorithms": numbers, "mix": out["mix"], f"mix_smoothed_{a.smooth}_days": out["slow"],
                     "holding_everything": hold})
    say(bold(f"{len(numbers)} algorithms mixed into one position"))
    header(d, dates)
    say("", "                         before fees   after fees   traded per day")
    for name, r in (("Rebalanced daily", out["mix"]), (f"Slowed to {a.smooth} days", out["slow"])):
        say(f"  {name.ljust(21)}{pct(r['return_before_fees'], 13)}{pct(r['return_after_fees'], 13)}"
            f"{r['turnover_per_day']:>17.0%}")
    say("", f"  Holding everything    {pct(hold)} per year")
    verdict(out["slow"]["return_after_fees"])


def cmd_best(a):
    d = prices(a)
    dates = window(d)
    middle = dates[len(dates) // 2]
    opts, rows = dict(fee=d.fee, periods=d.days), []
    names = {short(r): r["name"] for r in catalog()}
    everything = [str(n) for n in alpha101.FORMULAS] + list(rules.RULES)
    for k, n in enumerate(everything, 1):
        if sys.stderr.isatty():
            print(f"\rTesting {k} of {len(everything)}", end="", file=sys.stderr, flush=True)
        s = compute(n, d)
        opts["long_only"] = a.long_only or n in BUY_ONLY
        old = backtest.run(s, d, start=dates[0], end=middle, **opts)
        new = backtest.run(s, d, start=middle, **opts)
        rows.append({"algorithm": n, "name": names[n], "chosen_on": old["return_after_fees"], "judged_on": new["return_after_fees"],
                     "sharpe_judged": new["sharpe_after_fees"], "worst_fall_judged": new["max_drawdown_after_fees"]})
    if sys.stderr.isatty():
        print("\r" + " " * 30 + "\r", end="", file=sys.stderr)
    t = pd.DataFrame(rows).set_index("algorithm").sort_values("chosen_on", ascending=False)
    t.to_csv(a.out)
    both = int(((t.chosen_on > 0) & (t.judged_on > 0)).sum())
    hold = holding(d, middle)
    if a.json:
        return dump({"tickers": list(d.close.columns), "fee": d.fee, "split": str(middle.date()), "both_halves": both,
                     "holding_everything": hold, "top": t.head(10).reset_index().to_dict("records")})
    header(d, dates)
    say(dim(f"Chosen on the days before {middle:%b %Y}, judged on the days after it. Per year, after fees."), "",
        "  algorithm                                         chosen on   judged on   worst fall")
    for n, r in t.head(10).iterrows():
        label = names[n] if n.isdigit() else f"{n} {names[n]}"
        say(f"  {bold(label.ljust(47))}{pct(r.chosen_on, 12)}{pct(r.judged_on, 12)}{r.worst_fall_judged:>13.1%}")
    say("", f"  {bold(both)} of {len(t)} algorithms made money in both halves.",
        f"  Holding everything in the second half: {pct(hold)} per year.",
        "", dim(f"  All results: {a.out}. A good past does not promise a good future: use paper money first."))


def cmd_start(a):
    """`algo` without a command: ask two questions, then find the best algorithms."""
    if not sys.stdin.isatty():
        return cmd_list(argparse.Namespace(market=[], json=False))
    say(bold("252 trading algorithms"), "Two questions, then 123 of them are tested on your tickers with fees.", "")
    stocks = input("What do you trade? 1) crypto  2) US stocks  [1] ").strip() == "2"
    usual = STOCKS if stocks else CRYPTO
    typed = re.split(r"[,\s]+", input(f"Which tickers? Press Enter for these 20: {' '.join(usual)}\n> ").strip())
    typed = [t for t in typed if t]
    say("")
    extra = ["--stocks" if stocks else "--crypto", *typed]
    main(["best", *extra])
    say("", 'Next: algo show <number>, algo mix <numbers> --' + ("stocks" if stocks else "crypto"))


def parser():
    p = argparse.ArgumentParser(prog="algo", description="252 trading algorithms: read them, test them with fees, mix them.")
    sub = p.add_subparsers(dest="command", metavar="command")
    base = argparse.ArgumentParser(add_help=False)
    base.add_argument("--json", action="store_true", help="machine-readable output")
    market = argparse.ArgumentParser(add_help=False)
    market.add_argument("--crypto", nargs="*", metavar="COIN", help="coins from Binance, no key (no names = 20 big ones)")
    market.add_argument("--stocks", nargs="*", metavar="TICKER", help="US stocks from Yahoo (no names = 20 big ones)")
    market.add_argument("--start", default="2022-01", help="first month, for example 2022-01")
    market.add_argument("--end", help="last month, for example 2026-11")
    market.add_argument("--fee", type=float, help="cost per trade, 0.001 = 0.10%% (default 0.10%% crypto, 0.05%% stocks)")
    market.add_argument("--long-only", action="store_true", help="only buy the best 20%%, never short")

    s = sub.add_parser("list", parents=[base], help="all 252, or one market")
    s.add_argument("market", nargs="*")
    s.set_defaults(run=cmd_list)
    s = sub.add_parser("show", parents=[base], help="one algorithm in plain words")
    s.add_argument("query", nargs="+", metavar="number or name")
    s.set_defaults(run=cmd_show)
    s = sub.add_parser("best", parents=[base, market], help="test 123 algorithms on your tickers")
    s.add_argument("--out", default="my_results.csv")
    s.set_defaults(run=cmd_best)
    s = sub.add_parser("test", parents=[base, market], help="test one formula or price rule")
    s.add_argument("query", nargs="+", metavar="number or name")
    s.set_defaults(run=cmd_test)
    s = sub.add_parser("mix", parents=[base, market], help="mix several algorithms into one position")
    s.add_argument("numbers", nargs="+", help='numbers like 42 or 10.4, or "all" for the 101 formulas')
    s.add_argument("--smooth", type=int, default=10, help="average the position over this many days")
    s.set_defaults(run=cmd_mix)
    s = sub.add_parser("option", parents=[base], help="price one of the 58 options strategies")
    s.add_argument("query", nargs="+", metavar="number or name")
    s.add_argument("--price", type=float, default=100)
    s.add_argument("--vol", type=float, default=25, help="volatility per year in %%")
    s.add_argument("--days", type=int, default=30)
    s.set_defaults(run=cmd_option)
    return p


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")  # old Windows consoles
    a = parser().parse_args(argv)
    try:
        (a.run if a.command else cmd_start)(a)
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nStopped.")
    except BrokenPipeError:  # the output was cut, for example by `| head`
        os._exit(0)


if __name__ == "__main__":
    main()
