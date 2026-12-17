import streamlit as st
from langchain_core.exceptions import ModelError, OutputParserException
from langchain_core.language_models import BaseChatModel
from pydantic import ValidationError

from src.chains import generate_prd, generate_technical_document
from src.schemas import PRD
from src.state import ApplicationState


def _prd_markdown(prd: PRD) -> str:
    lines = [
        "# Product Requirements Document",
        "",
        "## Introduction",
        prd.introduction,
        "",
        "## Objectives",
    ]
    lines.extend(f"- {objective}" for objective in prd.objectives)

    if prd.use_cases:
        lines.extend(["", "## Use Cases"])
        for use_case in prd.use_cases:
            lines.extend(
                [
                    "",
                    f"### {use_case.id} {use_case.name}",
                    f"**Actor**: {use_case.actor}",
                    "",
                    use_case.description,
                ]
            )

    if prd.user_stories:
        lines.extend(["", "## User Stories"])
        for story in prd.user_stories:
            lines.extend(
                [
                    "",
                    f"### {story.id} {story.title}",
                    f"**Use case**: {story.use_case_id}",
                    "",
                    story.statement,
                    "",
                    "**Acceptance criteria**",
                ]
            )
            lines.extend(f"- {criterion}" for criterion in story.acceptance_criteria)

    if prd.pending_questions:
        lines.extend(["", "## Pending Questions"])
        lines.extend(f"- {question}" for question in prd.pending_questions)

    return "\n".join(lines) + "\n"


def _render_document_card(
    title: str,
    status: str,
    key: str,
    filename: str,
    *,
    can_generate: bool = False,
    content: str = "",
) -> bool:
    with st.container(border=True):
        st.markdown(f"**{title}**")
        st.caption(status)

        generate_col, download_col = st.columns([4, 1], gap="small")
        generate_requested = generate_col.button(
            "Generate",
            key=f"generate_{key}",
            disabled=not can_generate,
            width="stretch",
        )
        download_col.download_button(
            label="",
            icon=":material/download:",
            data=content,
            file_name=filename,
            key=f"download_{key}",
            mime="text/markdown",
            disabled=not content,
            help=f"Download {title}",
            on_click="ignore",
            width="stretch",
        )
    return generate_requested


def render_deliverables(state: ApplicationState, model: BaseChatModel | None) -> None:
    st.subheader("Deliverables")

    prd = state.current_prd
    prd_markdown = _prd_markdown(prd) if prd else ""
    generate_requested = _render_document_card(
        title="Product Requirements (PRD)",
        status=f"Generated (v{state.prd_version})" if prd else "Not generated",
        key="prd",
        filename="prd.md",
        can_generate=model is not None and bool(state.history),
        content=prd_markdown,
    )
    if generate_requested and model is not None and state.history:
        try:
            with st.spinner("Generating PRD…"):
                candidate = generate_prd(state.history, model)
        except ModelError, OutputParserException, ValidationError:
            st.error("The PRD couldn't be generated. Please try again.")
        else:
            state.update_prd(candidate)
            st.rerun()

    technical_status = "Not generated" if prd else "Requires PRD"
    if state.technical_document:
        technical_status = "Generated"
    generate_requested = _render_document_card(
        title="Technical specification",
        status=technical_status,
        key="technical",
        filename="technical_spec.md",
        can_generate=model is not None and prd is not None,
        content=state.technical_document,
    )
    if generate_requested and model is not None and prd is not None:
        try:
            with st.spinner("Generating technical specification…"):
                document = generate_technical_document(
                    prd_markdown, state.history, model
                )
        except ModelError, OutputParserException, ValidationError:
            st.error(
                "The technical specification couldn't be generated. Please try again."
            )
        else:
            state.technical_document = document
            st.rerun()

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
