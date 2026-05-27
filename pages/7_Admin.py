import streamlit as st
from components.styles import inject_global_styles
from services.repository import repo

inject_global_styles()
st.title('Admin Panel')
st.write('Use this page for scan refresh operations, API health checks, and data pipeline diagnostics.')
st.success('Supabase connected' if repo.healthy() else 'Supabase not configured; running in local/sample mode')
st.button('Force refresh scan')
st.button('Run health checks')
st.button('Rebuild materialized views')
