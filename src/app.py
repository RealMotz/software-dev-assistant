import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from src.state import ApplicationState

st.set_page_config(
    page_title="SpecLab",
    page_icon=":material/description:",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "app_state" not in st.session_state:
    st.session_state.app_state = ApplicationState()

state: ApplicationState = st.session_state.app_state

# Configuration sidebar
with st.sidebar:
    st.header("Configuration")

    api_key = st.text_input(
        "Google API key",
        type="password",
        key="api_key",
    )

    model = st.selectbox(
        "Model",
        options=["gemini-flash-latest"],
        key="model",
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.1,
        key="temperature",
    )

    retrieval_k = st.number_input(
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

    if st.button(
        "Reset session",
        icon=":material/restart_alt:",
        width="stretch",
    ):
        st.session_state.app_state = ApplicationState()
        st.rerun()


# Application header
st.header("101 SpecLab", divider="gray")

chat_col, documents_col = st.columns(
    [2, 1],
    gap="medium",
)

# Conversation
with chat_col:
    title_col, phase_col = st.columns(
        [2, 1],
        vertical_alignment="center",
    )

    with title_col:
        st.subheader("Conversation")

    with phase_col:
        st.caption("Phase: Discovery")

    history = st.container(
        height=450,
        width="stretch",
        border=True,
    )

    with history:
        if not state.history:
            with st.chat_message("assistant"):
                st.markdown(
                    "Welcome to SpecLab! " "What application would you like to build?"
                )

        for turn in state.history:
            role = "user" if isinstance(turn, HumanMessage) else "assistant"

            with st.chat_message(role):
                st.markdown(turn.text)

    message = st.chat_input(
        "Describe your product or ask a question...",
        disabled=not api_key,
    )

    if message and message.strip():
        response = "Thanks for sharing your idea!"

        state.add_turn(
            HumanMessage(content=message),
            AIMessage(content=response),
        )

        st.rerun()


def render_document_card(
    title: str,
    status: str,
    key: str,
    filename: str,
    data: str | None = None,
    can_generate: bool = False,
) -> bool:
    with st.container(border=True):
        st.markdown(f"**{title}**")
        st.caption(status)

        generate_col, download_col = st.columns(
            [4, 1],
            gap="small",
        )

        with generate_col:
            generate = st.button(
                "Generate",
                key=f"generate_{key}",
                disabled=not can_generate,
                width="stretch",
            )

        with download_col:
            st.download_button(
                label="",
                icon=":material/download:",
                data=data or "",
                file_name=filename,
                key=f"download_{key}",
                mime="text/markdown",
                disabled=data is None,
                help=f"Download {title}",
                width="stretch",
            )

    return generate


# Deliverables
with documents_col:
    st.subheader("Deliverables")

    generate_prd = render_document_card(
        title="Product Requirements (PRD)",
        status="Not generated",
        key="prd",
        filename="prd.md",
    )

    generate_technical = render_document_card(
        title="Technical specification",
        status="Requires PRD",
        key="technical",
        filename="technical_spec.md",
    )

    with st.container(border=True):
        st.markdown("**User stories**")

        st.download_button(
            "Download CSV",
            data="",
            file_name="user_stories.csv",
            icon=":material/download:",
            disabled=True,
            width="stretch",
        )

    st.subheader("Retrieved sources", divider="gray")
    st.caption("No documents retrieved yet.")


def render_document_card(
    title: str,
    status: str,
    key: str,
    filename: str,
    data: str | None = None,
    can_generate: bool = False,
) -> bool:
    with st.container(border=True):
        st.markdown(f"**{title}**")
        st.caption(status)

        generate_col, download_col = st.columns(
            [4, 1],
            gap="small",
        )

        with generate_col:
            generate = st.button(
                "Generate",
                key=f"generate_{key}",
                disabled=not can_generate,
                width="stretch",
            )

        with download_col:
            st.download_button(
                label="",
                icon=":material/download:",
                data=data or "",
                file_name=filename,
                key=f"download_{key}",
                mime="text/markdown",
                disabled=data is None,
                help=f"Download {title}",
                width="stretch",
            )

    return generate
