import streamlit as st
from langchain.chat_models import BaseChatModel
from langchain_core.exceptions import ModelError
from langchain_core.messages import AIMessage, HumanMessage

from src.chains import respond_to_conversation
from src.state import ApplicationState, ConversationPhase


def render_conversation(
    state: ApplicationState, model: BaseChatModel, *, enabled: bool
) -> None:
    title_col, phase_col = st.columns([2, 1], vertical_alignment="center")
    title_col.subheader("Conversation")
    phase = phase_col.segmented_control(
        "Conversation phase",
        list(ConversationPhase),
        default=state.phase,
        required=True,
        format_func=str.capitalize,
        key="conversation_phase",
        disabled=not state.has_prd,
    )
    if not state.has_prd:
        phase_col.caption("Generate a PRD to unlock the technical phase.")
    if isinstance(phase, ConversationPhase):
        state.change_phase(phase)

    conversation = st.container(key="conversation", height=450, border=True)
    with conversation:
        with st.chat_message("assistant"):
            st.markdown("Welcome to SpecLab! What application would you like to build?")

        # Render conversation history.
        for turn in state.history:
            role = "user" if isinstance(turn, HumanMessage) else "assistant"
            with st.chat_message(role):
                st.markdown(turn.text)

    # Receive user input.
    message = st.chat_input(
        "Describe your product or ask a question...",
        disabled=not enabled,
    )

    if message and message.strip():
        with conversation.chat_message("user"):
            st.markdown(message)

        try:
            with st.spinner("Generating a response…"):
                response: AIMessage = respond_to_conversation(
                    message, state.history, model, state.phase, state.current_prd
                )
        except ModelError:
            st.error("The model couldn't respond. Please try again.")
            return

        state.add_turn(
            HumanMessage(content=message),
            response,
        )
        with conversation.chat_message("assistant"):
            st.markdown(response.text)
