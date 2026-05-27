import streamlit as st
from components.styles import inject_global_styles
from services.sample_data import sample_scanner_df

inject_global_styles()
st.title('Custom Scanner Builder')
df = sample_scanner_df()
min_rs = st.slider('RS Min', 0, 100, 90)
min_atr = st.slider('ATR RS Min', 0, 100, 50)
min_roe = st.slider('ROE Min', 0, 50, 10)
result = df[(df['rs_max'] >= min_rs) & (df['atr_rs'] >= min_atr) & (df['roe'] >= min_roe)]
st.dataframe(result, use_container_width=True)
