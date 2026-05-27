import streamlit as st

def login_gate():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    with st.sidebar:
        st.markdown("### Access")
        if st.session_state.authenticated:
            st.success("Authenticated")
            if st.button("Logout", use_container_width=True):
                st.session_state.authenticated = False
                st.rerun()
            return True

        password = st.text_input("App password", type="password")
        if st.button("Login", use_container_width=True):
            if password == st.secrets.get("APP_PASSWORD", "change-me"):
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Invalid password")
        return False
