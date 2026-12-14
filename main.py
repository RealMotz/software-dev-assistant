import os

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

from src.chains import generate_prd, generate_use_case, respond_to_conversation


def main_loop(model: BaseChatModel):
    print(
        "Welcome to SpecLab. Type '/prd' to generate a PRD. "
        "Type 'exit' or 'quit' or 'q' to quit."
    )

    history: list[BaseMessage] = []
    while True:
        message = input("You: ")

        if not message:
            continue

        if message.lower() in ("exit", "quit", "q"):
            print("Exiting...")
            break

        if message.strip().lower() == "/prd":
            prd = generate_prd(history, model)
            print(prd.model_dump_json(indent=2))
            continue

        response: AIMessage = respond_to_conversation(message, history, model)
        history.append(HumanMessage(content=message))
        history.append(response)

        print("SpecLab: " + response.text)


def use_case_example(model: BaseChatModel):
    requirement = (
        "Customers must be able to purchase products without creating an account."
    )
    result = generate_use_case(requirement, model)
    print(result)
    print(type(result))
    print(result.name)
    print(result.model_dump())
    print(result.model_dump_json(indent=2))


def main():
    model = init_chat_model(
        model=os.environ["LLM_MODEL"],
        model_provider=os.environ["LLM_PROVIDER"],
    )

    main_loop(model)
    # use_case_example(model)


if __name__ == "__main__":
    main()
