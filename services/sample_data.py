import pandas as pd
from datetime import datetime, timedelta

def sample_scanner_df():
    return pd.DataFrame([
        ["BSE","BSE Ltd","Capital Markets",5421,4.1,9.6,99,82,1.8,3.0,350000000000,31,29,22,18,'QMO'],
        ["TRENT","Trent Ltd","Retail",6215,2.7,7.4,97,76,3.4,2.1,1800000000000,26,24,19,14,'QM'],
        ["POLYCAB","Polycab India","Cables",6840,2.9,6.8,97,71,4.2,1.8,1020000000000,27,28,24,17,'MO'],
        ["SOLARINDS","Solar Industries","Defence",13210,3.6,8.2,98,80,2.5,3.7,1190000000000,25,27,21,20,'QMO'],
    ], columns=['symbol','company_name','sector','price','daily_pct','weekly_pct','rs_max','atr_rs','distance_52w_high','volume_surge','market_cap_inr','fy1_growth','fy2_growth','roe','operating_margin','badges'])

def sample_history(symbol='BSE'):
    start = datetime.now() - timedelta(days=180)
    dates = pd.date_range(start=start, periods=180, freq='D')
    close = pd.Series(range(180)).apply(lambda x: 1000 + x*8 + ((x%9)-4)*12)
    return pd.DataFrame({'date': dates, 'close': close, 'symbol': symbol})
