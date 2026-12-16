import os

import streamlit as st


def render_sidebar() -> tuple[bool, bool]:
    with st.sidebar:
        st.header("Configuration")

        key = os.environ.get("GOOGLE_API_KEY", "")
        api_key = st.text_input(
            "Google API key", type="password", key="api_key", value=key
        )
        st.selectbox("Model", options=["gemini-flash-latest"], key="model")
        st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.2,
            step=0.1,
            key="temperature",
        )
        st.number_input(
            "Retrieved documents (K)",
            min_value=1,
            max_value=10,
            value=3,
            step=1,
            key="retrieval_k",
            help="Number of documents retrieved by RAG.",
        )

        st.divider()
        st.subheader("Session")

        reset_requested = st.button(
            "Reset session",
            icon=":material/restart_alt:",
            width="stretch",
        )

    return bool(api_key), reset_requested
