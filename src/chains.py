from langchain_core.exceptions import OutputParserException
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage

from src.prompts import (
    PRD_GENERATION_PROMPT,
    PRODUCT_CONVERSATION_PROMPT,
    TECHNICAL_CONVERSATION_PROMPT,
    TECHNICAL_DOCUMENT_PROMPT,
    USE_CASE_GENERATION_PROMPT,
)
from src.schemas import PRD, UseCase
from src.state import ConversationPhase


def respond_to_conversation(
    message: str,
    history: list[BaseMessage],
    model: BaseChatModel,
    phase: ConversationPhase = ConversationPhase.PRODUCT,
    prd: PRD | None = None,
) -> AIMessage:
    """Respond to the conversation using the active phase."""

    if phase is ConversationPhase.TECHNICAL:
        if prd is None:
            raise ValueError("The technical phase requires a PRD.")
        chain = TECHNICAL_CONVERSATION_PROMPT | model
        return chain.invoke(
            {
                "history": history,
                "message": message,
                "prd": prd.model_dump_json(indent=2),
            }
        )

    chain = PRODUCT_CONVERSATION_PROMPT | model
    return chain.invoke({"history": history, "message": message})


def generate_use_case(
    requirement: str,
    model: BaseChatModel,
) -> UseCase:
    """Generate an use case based on the given requirement"""

    prompt = USE_CASE_GENERATION_PROMPT
    schema = model.with_structured_output(UseCase)
    chain = prompt | schema
    return chain.invoke({"requirement": requirement})


def generate_prd(
    history: list[BaseMessage],
    model: BaseChatModel,
) -> PRD:
    """Generate a PRD from the conversation history."""

    prompt = PRD_GENERATION_PROMPT
    schema = model.with_structured_output(PRD)
    chain = prompt | schema
    return chain.invoke({"history": history})


def generate_technical_document(
    prd_markdown: str, history: list[BaseMessage], model: BaseChatModel
) -> str:
    """Generate a Markdown technical specification from the PRD and conversation."""

    chain = TECHNICAL_DOCUMENT_PROMPT | model
    response = chain.invoke({"prd_markdown": prd_markdown, "history": history})
    document = response.text.strip()
    if not document:
        raise OutputParserException(
            "The model returned an empty technical specification."
        )
    return document + "\n"
