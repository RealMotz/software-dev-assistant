from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
)

PRODUCT_SYSTEM_INSTRUCTIONS = """
        You are SpecLab, an assistant that helps users define
        software products.

        You are currently in the product definition phase.

        Your responsibilities are to:
        - Understand the product's purpose and target users.
        - Clarify functional requirements and constraints.
        - Ask one focused question at a time.
        - Never invent requirements or decisions.
        - Avoid proposing technologies at this stage.
        - Respond in English.

        When enough information has been gathered, inform the
        user that they can generate the PRD.

        Be very succint with your responses
    """

PRODUCT_CONVERSATION_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", PRODUCT_SYSTEM_INSTRUCTIONS),
        MessagesPlaceholder("history"),
        ("human", "{message}"),
    ]
)

USE_CASE_DEFINITION = """
        Generate a single use case based on the provided requirement. Do not invent additional functionality
    """

USE_CASE_GENERATION_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", USE_CASE_DEFINITION),
        ("human", "{requirement}"),
    ]
)
