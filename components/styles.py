import streamlit as st

def inject_global_styles():
    st.markdown("""
    <style>
    .stApp {
        background:
            radial-gradient(circle at top right, rgba(56,189,248,.12), transparent 25%),
            radial-gradient(circle at top left, rgba(16,185,129,.10), transparent 22%),
            linear-gradient(180deg, #071019 0%, #08131d 100%);
    }
    .hero-card, .panel-card {
        background: rgba(17,24,39,0.72);
        border: 1px solid rgba(148,163,184,0.14);
        border-radius: 22px;
        backdrop-filter: blur(18px);
        padding: 1.1rem 1.2rem;
        box-shadow: 0 18px 40px rgba(0,0,0,0.25);
    }
    .metric-label { color:#8ba0b8; font-size:0.78rem; text-transform:uppercase; letter-spacing:.12em; }
    .metric-value { color:#f8fafc; font-size:1.9rem; font-weight:700; }
    .metric-sub { color:#94a3b8; font-size:0.82rem; }
    .badge {
        display:inline-block; padding:0.28rem 0.55rem; border-radius:999px;
        background:rgba(16,185,129,.10); color:#86efac; border:1px solid rgba(16,185,129,.22);
        font-size:0.74rem; font-weight:700; letter-spacing:.08em;
    }
    .section-title { font-size:1.2rem; font-weight:700; color:#e5eef9; margin-bottom:.45rem; }
    .muted { color:#94a3b8; }
    </style>
    """, unsafe_allow_html=True)
