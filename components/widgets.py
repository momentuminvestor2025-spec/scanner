import streamlit as st
import pandas as pd

def render_metrics(cards):
    cols = st.columns(len(cards))
    for col, card in zip(cols, cards):
        with col:
            st.markdown(f"""
            <div class='hero-card'>
                <div class='metric-label'>{card['label']}</div>
                <div class='metric-value'>{card['value']}</div>
                <div class='metric-sub'>{card['sub']}</div>
            </div>
            """, unsafe_allow_html=True)

def filter_panel(df: pd.DataFrame):
    with st.sidebar:
        st.markdown("### Filters")
        search = st.text_input("Search symbol/company")
        sectors = sorted(df['sector'].dropna().unique().tolist()) if 'sector' in df.columns else []
        chosen = st.multiselect("Sector", sectors)
        min_rs = st.slider("Minimum RS", 0, 100, 70)
    filtered = df.copy()
    if search:
        mask = filtered['symbol'].str.contains(search, case=False, na=False) | filtered['company_name'].str.contains(search, case=False, na=False)
        filtered = filtered[mask]
    if chosen:
        filtered = filtered[filtered['sector'].isin(chosen)]
    if 'rs_max' in filtered.columns:
        filtered = filtered[filtered['rs_max'] >= min_rs]
    return filtered
