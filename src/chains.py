from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser

from src.prompts import (
    PRODUCT_CONVERSATION_PROMPT,
    USE_CASE_GENERATION_PROMPT,
    PRD_GENERATION_PROMPT,
)
from src.schemas import UseCase, PRD


def respond_to_conversation(
    message: str,
    history: list[BaseMessage],
    model: BaseChatModel,
) -> AIMessage:
    """Respond to current conversation"""

    prompt = PRODUCT_CONVERSATION_PROMPT
    chain = prompt | model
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


def generate_technical_document(prd_markdown: str, preferences: str, context: str, llm):
    pass
