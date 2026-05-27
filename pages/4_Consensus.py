import streamlit as st
from components.styles import inject_global_styles
from components.tables import render_table
from services.sample_data import sample_scanner_df

inject_global_styles()
st.title('Consensus Scanner')
df = sample_scanner_df()
df = df[df['badges'].str.len() >= 2].sort_values(['badges','rs_max'], ascending=[False, False])
render_table(df)
