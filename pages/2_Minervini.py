import streamlit as st
from components.styles import inject_global_styles
from components.tables import render_table
from components.widgets import filter_panel
from services.sample_data import sample_scanner_df

inject_global_styles()
st.title('Minervini Trend Template')
df = sample_scanner_df()
df = df[df['badges'].str.contains('M')]
filtered = filter_panel(df)
render_table(filtered)
