"""A small, strict backtest: yesterday's signal, today's trade, fees on every trade."""
import numpy as np
import pandas as pd


def weights(signal, long_only=False):
    """Turn a signal table into positions that add up to 100% of the money.

    Default: buy the tickers above the daily average, short the ones below it, same dollars on both sides.
    """
    s = signal.replace([np.inf, -np.inf], np.nan)
    s = s.rank(axis=1, pct=True) if long_only else s.sub(s.mean(axis=1), axis=0)
    if long_only:
        s = (s >= 0.8).astype(float)
    return s.div(s.abs().sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0)


def run(signal, data, fee=0.001, long_only=False, start=None, end=None, periods=365):
    """The signal of day t is traded at the open of day t+1 and held to the open of day t+2.

    fee      cost per dollar traded, one way (0.001 = 0.10%)
    periods  trading days per year: 365 for crypto, 252 for stocks
    """
    w = weights(signal, long_only).shift(1)
    # returns that can't be real trades (a ticker that stops trading) count as zero
    r = (data.open.shift(-1) / data.open - 1)
    held = w.where(r.notna(), 0.0)
    gross = (held * r).sum(axis=1)
    turnover = held.diff().abs().sum(axis=1)
    net = gross - fee * turnover
    cut = slice(start, end)
    gross, net, turnover = gross.loc[cut].iloc[:-1], net.loc[cut].iloc[:-1], turnover.loc[cut].iloc[:-1]
    return {**_stats(gross, periods, "before_fees"), **_stats(net, periods, "after_fees"),
            "turnover_per_day": turnover.mean(), "days": len(net), "curve": (1 + net).cumprod()}


def _stats(r, periods, name):
    vol = r.std()
    curve = (1 + r).cumprod()
    return {
        f"return_{name}": curve.iloc[-1] ** (periods / len(r)) - 1 if curve.min() > 0 else -1.0,
        f"sharpe_{name}": r.mean() / vol * np.sqrt(periods) if vol > 0 else 0.0,
        f"max_drawdown_{name}": (curve / curve.cummax() - 1).min(),
    }


def table(signals, data, **kwargs):
    """Backtest many signals: {name: signal table} -> one row per name."""
    rows = {}
    for name, s in signals.items():
        res = run(s, data, **kwargs)
        res.pop("curve")
        rows[name] = res
    return pd.DataFrame(rows).T


def combine(signals, smooth=10):
    """Mix many formulas into one position, the way the paper says they are really traded.

    Opposite trades cancel out inside the mix, and averaging the last days cuts trading even more.
    signals = list of signal tables. Returns a signal table you can pass to run().
    """
    total = sum(weights(s) for s in signals) / len(signals)
    return total.rolling(smooth, min_periods=1).mean()
