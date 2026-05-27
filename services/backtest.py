import pandas as pd

def breakout_backtest(df: pd.DataFrame, hold_days: int = 20):
    x = df.copy().dropna().reset_index(drop=True)
    x['entry'] = x['close'] > x['close'].rolling(20).max().shift(1)
    trades = []
    for i, row in x.iterrows():
        if row['entry'] and i + hold_days < len(x):
            entry = row['close']
            exit_price = x.loc[i + hold_days, 'close']
            ret = (exit_price / entry - 1) * 100
            trades.append({'entry_date': row.get('date'), 'entry_price': entry, 'exit_price': exit_price, 'return_pct': round(ret, 2)})
    trades_df = pd.DataFrame(trades)
    if trades_df.empty:
        return trades_df, {'trades': 0, 'win_rate': 0, 'avg_return': 0}
    metrics = {
        'trades': int(len(trades_df)),
        'win_rate': round((trades_df['return_pct'] > 0).mean() * 100, 2),
        'avg_return': round(trades_df['return_pct'].mean(), 2),
    }
    return trades_df, metrics
