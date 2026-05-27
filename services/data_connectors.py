import pandas as pd
import yfinance as yf
from services.universe import get_universe

def to_yahoo_symbol(symbol: str) -> str:
    return f"{symbol}.NS"

def fetch_ohlcv(symbol: str, period: str = '1y', interval: str = '1d') -> pd.DataFrame:
    ticker = yf.Ticker(to_yahoo_symbol(symbol))
    hist = ticker.history(period=period, interval=interval, auto_adjust=False)
    if hist.empty:
        raise ValueError(f'No data for {symbol}')
    hist = hist.reset_index().rename(columns=str.lower)
    hist.columns = [c.lower().replace(' ', '_') for c in hist.columns]
    return hist

def fetch_info(symbol: str) -> dict:
    ticker = yf.Ticker(to_yahoo_symbol(symbol))
    info = ticker.info or {}
    return {
        'market_cap_inr': info.get('marketCap', 0),
        'roe': (info.get('returnOnEquity') or 0) * 100 if info.get('returnOnEquity') is not None else 0,
        'operating_margin': (info.get('operatingMargins') or 0) * 100 if info.get('operatingMargins') is not None else 0,
        'net_margin': (info.get('profitMargins') or 0) * 100 if info.get('profitMargins') is not None else 0,
        'ttm_eps': info.get('trailingEps', 0) or 0,
        'fy1_growth': 25,
        'fy2_growth': 28,
        'sector': info.get('sector', 'Unknown'),
        'longName': info.get('longName', symbol)
    }

def fetch_all_live(limit: int | None = None):
    universe = get_universe()
    if limit:
        universe = universe.head(limit)
    payload = []
    for _, row in universe.iterrows():
        try:
            hist = fetch_ohlcv(row.symbol)
            info = fetch_info(row.symbol)
            payload.append((row, hist, info))
        except Exception:
            continue
    return payload
