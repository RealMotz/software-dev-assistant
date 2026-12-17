import os

import streamlit as st
from langchain.chat_models import BaseChatModel, init_chat_model

from src.state import ApplicationState
from src.ui.conversation import render_conversation
from src.ui.deliverables import render_deliverables
from src.ui.sidebar import render_sidebar

st.set_page_config(
    page_title="SpecLab",
    page_icon=":material/description:",
    layout="wide",
    initial_sidebar_state="expanded",
)

chat_enabled, reset_requested = render_sidebar()

st.header("101 SpecLab", divider="gray")
chat_col, documents_col = st.columns([2, 1], gap="medium")

if reset_requested or "app_state" not in st.session_state:
    st.session_state.app_state = ApplicationState()
    st.session_state.pop("conversation_phase", None)

state: ApplicationState = st.session_state.app_state

model: BaseChatModel = None
if chat_enabled:
    model = init_chat_model(
        model=os.environ["LLM_MODEL"],
        model_provider=os.environ["LLM_PROVIDER"],
    )

with chat_col:
    render_conversation(state, model, enabled=chat_enabled)

with documents_col:
    render_deliverables(state, model)
