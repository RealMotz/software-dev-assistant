import os

from langchain.chat_models import init_chat_model
from langchain_core.exceptions import ModelError
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage

from src.chains import generate_prd, generate_use_case, respond_to_conversation
from src.state import ApplicationState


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


def main_loop(model: BaseChatModel):
    print(
        "Welcome to SpecLab. Type '/prd' to generate a PRD. "
        "Type 'exit' or 'quit' or 'q' to quit."
    )

    state = ApplicationState()
    while True:
        message = input("You: ")

        if not message:
            continue

        if message.lower() in ("exit", "quit", "q"):
            print("Exiting...")
            break

        if message.strip().lower() == "/prd":
            try:
                candidate = generate_prd(state.history, model)
                print(candidate.model_dump_json(indent=2))
            except Exception as exc:
                print(f"Failed to generate PRD: {exc}")
            else:
                state.update_prd(candidate)
            continue

        try:
            response: AIMessage = respond_to_conversation(
                message, state.history, model, state.phase
            )
        except ModelError:
            print("The model couldn't respond. Please try again.")
            continue

        state.add_turn(HumanMessage(content=message), response)

        print("SpecLab: " + response.text)


def main():
    model = init_chat_model(
        model=os.environ["LLM_MODEL"],
        model_provider=os.environ["LLM_PROVIDER"],
    )

    main_loop(model)
