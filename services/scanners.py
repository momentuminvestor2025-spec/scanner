import pandas as pd

def latest_row(df: pd.DataFrame) -> pd.Series:
    return df.dropna().iloc[-1]

def qullamaggie_pass(r: pd.Series) -> bool:
    return all([
        r.get('rs_max', 0) >= 97,
        r.get('close', 0) >= r.get('ema10', 0) >= r.get('sma20', 0) >= r.get('sma50', 0) >= r.get('sma100', 0) >= r.get('sma200', 0),
        r.get('atr_rs', 0) >= 50,
        r.get('price_to_20d_range', 0) >= 50,
        r.get('market_cap_inr', 0) >= 83_000_000_000,
    ])

def minervini_pass(r: pd.Series, df: pd.DataFrame) -> bool:
    sma200_up = df['sma200'].dropna().tail(21)
    uptrend = len(sma200_up) >= 21 and sma200_up.iloc[-1] > sma200_up.iloc[0]
    green = r.get('daily_pct', -1) >= 0
    return all([
        r.get('close', 0) > r.get('sma50', 0),
        r.get('close', 0) > r.get('sma150', 0),
        r.get('close', 0) > r.get('sma200', 0),
        r.get('sma50', 0) > r.get('sma150', 0),
        r.get('sma150', 0) > r.get('sma200', 0),
        uptrend,
        r.get('distance_52w_high', 999) <= 25,
        r.get('rs_max', 0) > 70,
        green,
        r.get('market_cap_inr', 0) >= 83_000_000_000,
    ])

def oneil_pass(r: pd.Series) -> bool:
    return all([
        r.get('ttm_eps', 0) > 0,
        (r.get('fy1_growth', 0) >= 25) or (r.get('fy2_growth', 0) >= 25),
        r.get('roe', 0) > 0,
        r.get('net_margin', 0) > 0,
        (r.get('roe', 0) + r.get('operating_margin', 0)) >= 25,
        r.get('market_cap_inr', 0) >= 83_000_000_000,
    ])

def build_scanners(stock_frames: list[tuple[str, pd.DataFrame]]) -> pd.DataFrame:
    rows = []
    for symbol, df in stock_frames:
        r = latest_row(df)
        q = qullamaggie_pass(r)
        m = minervini_pass(r, df)
        o = oneil_pass(r)
        badges = ''.join([b for b, ok in [('Q', q), ('M', m), ('O', o)] if ok])
        overlap_count = sum([q, m, o])
        tier = 'Tier 1' if overlap_count == 3 else ('Tier 2' if overlap_count == 2 else None)
        rows.append({
            'symbol': symbol,
            'company_name': r.get('company_name', symbol),
            'sector': r.get('sector', 'Unknown'),
            'price': round(r.get('close', 0), 2),
            'daily_pct': round(r.get('daily_pct', 0), 2),
            'weekly_pct': round(r.get('weekly_pct', 0), 2),
            'rs_max': round(r.get('rs_max', 0), 2),
            'atr_rs': round(r.get('atr_rs', 0), 2),
            'distance_ath': round(r.get('distance_ath', 0), 2),
            'distance_52w_high': round(r.get('distance_52w_high', 0), 2),
            'volume_surge': round(r.get('volume_surge', 0), 2),
            'market_cap_inr': r.get('market_cap_inr', 0),
            'fy1_growth': r.get('fy1_growth', 0),
            'fy2_growth': r.get('fy2_growth', 0),
            'roe': r.get('roe', 0),
            'operating_margin': r.get('operating_margin', 0),
            'net_margin': r.get('net_margin', 0),
            'q_pass': q,
            'm_pass': m,
            'o_pass': o,
            'badges': badges,
            'tier': tier,
        })
    return pd.DataFrame(rows)
