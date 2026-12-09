import os

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage


def main():
    system_prompt = """
    System prompt: You are an expert software engineer. Your job is to translate vague software product idea into two formal documents:
        - Product Requirement Document (PRD)
        - Technical document that describes technologies and criteria behind these chosen technologies
    """
    human_message = input("Human message: ")

    model = init_chat_model(
        model=os.environ["LLM_MODEL"],
        model_provider=os.environ["LLM_PROVIDER"],
    )
    response = model.invoke(
        [SystemMessage(content=system_prompt), HumanMessage(content=human_message)]
    )
    print(response.text)


if __name__ == "__main__":
    main()
