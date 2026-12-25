"""Price tables for the formulas, plus loaders for stocks and crypto."""
import io
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import numpy as np
import pandas as pd

FIELDS = ["open", "high", "low", "close", "volume"]


class Data:
    """Daily prices: every field is a table with one row per day and one column per ticker.

    vwap         daily average traded price. If you don't have it, (high + low + close) / 3 is used.
    cap          market cap (only formula 56 needs it). If missing, 60-day average dollar volume is used.
    sector ...   dict {ticker: group}. If missing, the average of all tickers is used instead.
    """

    def __init__(self, open, high, low, close, volume, vwap=None, cap=None,
                 sector=None, industry=None, subindustry=None):
        self.close = close.astype(float)
        same = dict(index=self.close.index, columns=self.close.columns)
        self.open, self.high, self.low, self.volume = (
            x.astype(float).reindex(**same) for x in (open, high, low, volume))
        self.vwap = ((self.high + self.low + self.close) / 3 if vwap is None
                     else vwap.astype(float).reindex(**same))
        self.returns = self.close.pct_change(fill_method=None)
        self._cap = cap
        self.sector = sector
        self.industry = industry or sector
        self.subindustry = subindustry or industry or sector
        self._adv = lru_cache(maxsize=None)(
            lambda d: (self.volume * self.vwap).rolling(d).mean())

    def adv(self, d):
        """Average daily dollar volume of the last d days."""
        return self._adv(int(d))

    @property
    def cap(self):
        return self.adv(60) if self._cap is None else self._cap


def from_yahoo(tickers, start="2020-01-01", end=None, **groups):
    """US stocks and ETFs. Needs: pip install yfinance"""
    import yfinance as yf

    raw = yf.download(list(tickers), start=start, end=end, auto_adjust=True, progress=False)
    return Data(*(raw[f.capitalize()] for f in FIELDS), **groups)


BINANCE = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/spot/monthly/klines"


def _binance_month(symbol, month):
    url = f"{BINANCE}/{symbol}/1d/{symbol}-1d-{month}.zip"
    for attempt in range(5):
        try:
            raw = urllib.request.urlopen(url, timeout=30).read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:  # the coin was not listed in that month
                return None
            error = e
        except OSError as e:  # a dropped connection, try again
            error = e
        time.sleep(1 + attempt)
    else:
        raise error
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        return parse_binance(z.read(z.namelist()[0]))


def parse_binance(csv_bytes):
    df = pd.read_csv(io.BytesIO(csv_bytes), header=None)
    df = df[pd.to_numeric(df[0], errors="coerce").notna()].astype(float)
    # Binance switched from milliseconds to microseconds in 2025
    ms = np.where(df[0] > 1e14, df[0] / 1000, df[0])
    out = df[[1, 2, 3, 4, 5, 7]].copy()
    out.columns = FIELDS + ["dollars"]
    out.index = pd.to_datetime(ms, unit="ms").normalize()
    return out


def from_binance(symbols, start="2022-01", end="2026-11", **groups):
    """Free daily crypto candles from Binance's public archive. No API key."""
    months = [str(m) for m in pd.period_range(start, end, freq="M")]
    jobs = [(s, m) for s in symbols for m in months]
    with ThreadPoolExecutor(12) as pool:
        parts = list(pool.map(lambda j: _binance_month(*j), jobs))
    frames = {}
    for (s, _), p in zip(jobs, parts):
        if p is not None:
            frames.setdefault(s, []).append(p)
    return from_frames({s: pd.concat(p) for s, p in frames.items()}, **groups)


def from_frames(frames, **groups):
    """frames = {ticker: table with open, high, low, close, volume and optional dollars}"""
    frames = {s: f[~f.index.duplicated()].sort_index() for s, f in frames.items()}
    wide = {c: pd.DataFrame({s: f[c] for s, f in frames.items()}) for c in FIELDS}
    vwap = None
    if all("dollars" in f for f in frames.values()):
        dollars = pd.DataFrame({s: f["dollars"] for s, f in frames.items()})
        vwap = dollars / wide["volume"].replace(0, np.nan)
    return Data(**wide, vwap=vwap, **groups)
