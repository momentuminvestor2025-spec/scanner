create materialized view if not exists mv_latest_price_snapshot as
select distinct on (symbol)
  symbol, trade_date, close, sma20, sma50, sma100, sma150, sma200, ema10,
  atr14, rs_1w, rs_1m, rs_3m, rs_6m, rs_max, atr_rs, price_to_20d_range,
  distance_ath, distance_52w_high, volume_surge
from daily_price_snapshot
order by symbol, trade_date desc;

create materialized view if not exists mv_latest_fundamental_snapshot as
select distinct on (symbol)
  symbol, trade_date, market_cap_inr, ttm_eps, fy1_growth, fy2_growth, roe, operating_margin, net_margin, quality_score
from daily_fundamental_snapshot
order by symbol, trade_date desc;

create materialized view if not exists mv_scanner_dashboard as
select p.symbol, p.trade_date, p.close as price, p.rs_max, p.atr_rs, p.distance_ath, p.distance_52w_high, p.volume_surge,
       f.market_cap_inr, f.ttm_eps, f.fy1_growth, f.fy2_growth, f.roe, f.operating_margin, f.net_margin
from mv_latest_price_snapshot p
left join mv_latest_fundamental_snapshot f on p.symbol = f.symbol;
