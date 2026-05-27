import pandas as pd
import numpy as np

def sma(s: pd.Series, n: int):
    return s.rolling(n).mean()

def ema(s: pd.Series, n: int):
    return s.ewm(span=n, adjust=False).mean()

def atr(df: pd.DataFrame, n: int = 14):
    high_low = df['high'] - df['low']
    high_close = (df['high'] - df['close'].shift()).abs()
    low_close = (df['low'] - df['close'].shift()).abs()
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return tr.rolling(n).mean()

def add_indicators(df: pd.DataFrame):
    out = df.copy()
    out['sma20'] = sma(out['close'], 20)
    out['sma50'] = sma(out['close'], 50)
    out['sma100'] = sma(out['close'], 100)
    out['sma150'] = sma(out['close'], 150)
    out['sma200'] = sma(out['close'], 200)
    out['ema10'] = ema(out['close'], 10)
    out['atr14'] = atr(out, 14)
    out['52w_high'] = out['close'].rolling(252).max()
    out['52w_low'] = out['close'].rolling(252).min()
    out['20d_high'] = out['high'].rolling(20).max()
    out['20d_low'] = out['low'].rolling(20).min()
    out['price_to_20d_range'] = ((out['close'] - out['20d_low']) / (out['20d_high'] - out['20d_low']).replace(0, np.nan)) * 100
    out['distance_52w_high'] = ((out['52w_high'] - out['close']) / out['52w_high']) * 100
    out['distance_ath'] = out['distance_52w_high']
    out['daily_pct'] = out['close'].pct_change() * 100
    out['weekly_pct'] = out['close'].pct_change(5) * 100
    out['rs_1w'] = out['close'].pct_change(5).rank(pct=True) * 100
    out['rs_1m'] = out['close'].pct_change(21).rank(pct=True) * 100
    out['rs_3m'] = out['close'].pct_change(63).rank(pct=True) * 100
    out['rs_6m'] = out['close'].pct_change(126).rank(pct=True) * 100
    out['rs_max'] = out[['rs_1w','rs_1m','rs_3m','rs_6m']].max(axis=1)
    out['atr_rs'] = out['atr14'].rank(pct=True) * 100
    out['volume_surge'] = out['volume'] / out['volume'].rolling(20).mean()
    return out
