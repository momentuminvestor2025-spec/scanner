create extension if not exists pgcrypto;

create table if not exists stock_universe (
  id uuid primary key default gen_random_uuid(),
  symbol text unique not null,
  company_name text not null,
  sector text,
  exchange text default 'NSE',
  nifty_500 boolean default true,
  active boolean default true,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create table if not exists daily_price_snapshot (
  id uuid primary key default gen_random_uuid(),
  symbol text not null,
  trade_date date not null,
  open numeric(18,4),
  high numeric(18,4),
  low numeric(18,4),
  close numeric(18,4),
  volume bigint,
  sma20 numeric(18,4),
  sma50 numeric(18,4),
  sma100 numeric(18,4),
  sma150 numeric(18,4),
  sma200 numeric(18,4),
  ema10 numeric(18,4),
  atr14 numeric(18,4),
  rs_1w numeric(8,2),
  rs_1m numeric(8,2),
  rs_3m numeric(8,2),
  rs_6m numeric(8,2),
  rs_max numeric(8,2),
  atr_rs numeric(8,2),
  price_to_20d_range numeric(8,2),
  distance_ath numeric(8,2),
  distance_52w_high numeric(8,2),
  volume_surge numeric(8,2),
  unique(symbol, trade_date)
);

create table if not exists daily_fundamental_snapshot (
  id uuid primary key default gen_random_uuid(),
  symbol text not null,
  trade_date date not null,
  market_cap_inr numeric(20,2),
  ttm_eps numeric(18,4),
  fy1_growth numeric(8,2),
  fy2_growth numeric(8,2),
  roe numeric(8,2),
  operating_margin numeric(8,2),
  net_margin numeric(8,2),
  quality_score numeric(8,2),
  unique(symbol, trade_date)
);

create table if not exists scanner_result (
  id uuid primary key default gen_random_uuid(),
  symbol text not null,
  trade_date date not null,
  scanner_name text not null,
  qualified boolean not null,
  rank_position integer,
  tier text,
  badges text,
  score numeric(8,2),
  unique(symbol, trade_date, scanner_name)
);

create table if not exists alert_rule (
  id uuid primary key default gen_random_uuid(),
  user_name text not null,
  symbol text,
  rule_type text not null,
  channel text not null,
  threshold numeric(8,2),
  active boolean default true,
  created_at timestamptz default now()
);
