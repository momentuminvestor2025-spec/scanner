import streamlit as st
from components.styles import inject_global_styles
from components.auth import login_gate
from components.widgets import render_metrics
from components.charts import rs_bar, sector_strength, price_line
from components.tables import render_table
from services.sample_data import sample_scanner_df, sample_history
from services.exporters import to_csv_bytes, to_xlsx_bytes

st.set_page_config(page_title='Nifty500 Momentum Radar', page_icon='📈', layout='wide')
inject_global_styles()

if not login_gate():
    st.title('Nifty500 Momentum Radar')
    st.caption('Enter app password from Streamlit secrets to continue.')
    st.stop()

st.title('Nifty500 Momentum Radar')
st.caption('Institutional-style momentum scanner for Nifty 500 swing trading workflows.')

df = sample_scanner_df()
render_metrics([
    {'label':'Qualified Today','value':str(len(df)), 'sub':'Sample/live mix ready'},
    {'label':'Consensus Names','value':str((df['badges'].str.len() >= 2).sum()), 'sub':'Double and triple overlap'},
    {'label':'Average RS Max','value':f"{df['rs_max'].mean():.1f}", 'sub':'Leadership quality'},
    {'label':'Top Sector','value':df.groupby('sector')['rs_max'].mean().idxmax(), 'sub':'Current strength'}
])

c1, c2 = st.columns([1.35, 1])
with c1:
    st.plotly_chart(rs_bar(df), use_container_width=True)
with c2:
    st.plotly_chart(sector_strength(df), use_container_width=True)

st.markdown('### Scanner feed')
render_table(df)

col1, col2 = st.columns([1, 1])
with col1:
    st.download_button('Export CSV', to_csv_bytes(df), 'scanner_export.csv', 'text/csv', use_container_width=True)
with col2:
    st.download_button('Export Excel', to_xlsx_bytes(df), 'scanner_export.xlsx', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', use_container_width=True)

symbol = st.selectbox('Stock detail', df['symbol'].tolist())
hist = sample_history(symbol)
st.plotly_chart(price_line(hist, symbol), use_container_width=True)

with st.expander('How to use'):
    st.write('Qullamaggie emphasizes explosive relative strength and perfect MA alignment. Minervini emphasizes Stage 2 trend structure. O'Neil emphasizes earnings growth and business quality. Consensus overlap boosts conviction but still requires risk management.')
