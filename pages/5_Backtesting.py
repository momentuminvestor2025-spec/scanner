import streamlit as st
from components.styles import inject_global_styles
from services.sample_data import sample_history
from services.backtest import breakout_backtest

inject_global_styles()
st.title('Backtesting')
symbol = st.text_input('Symbol', 'BSE')
hold_days = st.slider('Hold days', 5, 60, 20)
hist = sample_history(symbol)
trades, metrics = breakout_backtest(hist, hold_days)
col1, col2, col3 = st.columns(3)
col1.metric('Trades', metrics['trades'])
col2.metric('Win rate', f"{metrics['win_rate']}%")
col3.metric('Average return', f"{metrics['avg_return']}%")
st.dataframe(trades, use_container_width=True)
