from time import sleep
from unittest.mock import Mock

import pytest
from langchain_core.exceptions import ModelAPIError
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
from langchain_google_genai.chat_models import GoogleAPIError
from streamlit.testing.v1 import AppTest

from src.schemas import PRD
from src.state import ConversationPhase


@pytest.mark.parametrize("model_fails", [False, True])
def test_chat_shows_a_spinner_until_the_model_finishes(monkeypatch, model_fails):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")

    def respond(*args):
        # Streamlit delays showing the spinner to avoid flicker on fast replies.
        sleep(0.75)
        if model_fails:
            raise ModelAPIError("Model unavailable")
        return AIMessage(content="Let's start with the catalog.")

    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: None)
    monkeypatch.setattr("src.ui.conversation.respond_to_conversation", respond)
    app = AppTest.from_file("../main.py").run()

    app.chat_input[0].set_value("Build a store").run()

    # AppTest's final element tree omits transient UI. Check the messages
    # Streamlit sends to the frontend to see the spinner appear and clear.
    spinner_updates = [
        [element.spinner.text for element in msg.delta.new_transient.elements]
        for msg in app._last_run_msgs
        if msg.delta.HasField("new_transient")
    ]
    assert spinner_updates == [["Generating a response…"], []]
    assert not app.exception
    if model_fails:
        assert "try again" in app.error[0].value.lower()
    else:
        assert app.chat_message[-1].markdown[0].value == "Let's start with the catalog."


def test_chat_requires_an_api_key_and_reset_clears_the_conversation(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: None)
    monkeypatch.setattr(
        "src.ui.conversation.respond_to_conversation",
        lambda *args: AIMessage(content="Thanks for sharing your idea!"),
    )
    app = AppTest.from_file("../main.py")
    welcome = "Welcome to SpecLab! What application would you like to build?"
    message = "I'd like to build a dessert store."

    app.run()

    assert not app.exception
    assert app.chat_input[0].disabled
    assert app.chat_message[0].markdown[0].value == welcome
    assert app.button(key="generate_prd").disabled
    assert app.button(key="generate_technical").disabled

    app.sidebar.text_input(key="api_key").set_value("test-key").run()

    assert not app.exception
    assert not app.chat_input[0].disabled

    app.chat_input[0].set_value(message).run()

    assert not app.exception
    assert [turn.markdown[0].value for turn in app.chat_message] == [
        welcome,
        message,
        "Thanks for sharing your idea!",
    ]

    app.sidebar.button[0].click().run()

    assert not app.exception
    assert [turn.markdown[0].value for turn in app.chat_message] == [welcome]
    assert not app.chat_input[0].disabled


def test_chat_recovers_after_model_unavailability(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: None)
    unavailable = GoogleAPIError(
        code=503,
        response_json={"error": {"code": 503, "status": "UNAVAILABLE"}},
    )
    respond = Mock(
        side_effect=[
            AIMessage(content="Let's start with the catalog."),
            unavailable,
            AIMessage(content="We can add payments next."),
        ]
    )
    monkeypatch.setattr("src.ui.conversation.respond_to_conversation", respond)
    app = AppTest.from_file("../main.py").run()
    app.chat_input[0].set_value("Build a store").run()

    app.chat_input[0].set_value("Add payments").run()

    assert not app.exception
    assert "try again" in app.error[0].value.lower()
    assert not app.chat_input[0].disabled
    conversation = app.get_by_key("conversation")
    assert [turn.markdown[0].value for turn in conversation.chat_message] == [
        "Welcome to SpecLab! What application would you like to build?",
        "Build a store",
        "Let's start with the catalog.",
        "Add payments",
    ]

    app.chat_input[0].set_value("Add payments").run()

    assert not app.exception
    assert not app.error
    assert [turn.markdown[0].value for turn in app.chat_message] == [
        "Welcome to SpecLab! What application would you like to build?",
        "Build a store",
        "Let's start with the catalog.",
        "Add payments",
        "We can add payments next.",
    ]


def test_generate_prd_from_conversation(monkeypatch, valid_prd_data):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    model = FakeMessagesListChatModel(
        responses=[AIMessage(content="Let's start with guest checkout.")]
    )
    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: model)

    def respond_with_prd(prompt):
        assert [message.text for message in prompt.to_messages()[1:-1]] == [
            "Build a dessert store",
            "Let's start with guest checkout.",
        ]
        return PRD.model_validate(valid_prd_data)

    monkeypatch.setattr(
        FakeMessagesListChatModel,
        "with_structured_output",
        lambda self, schema: RunnableLambda(respond_with_prd),
    )
    app = AppTest.from_file("../main.py").run()
    assert app.button(key="generate_prd").disabled
    app.chat_input[0].set_value("Build a dessert store").run()

    assert not app.button(key="generate_prd").disabled
    app.button(key="generate_prd").click().run()

    assert not app.exception
    assert not app.error
    assert "Generated (v1)" in [caption.value for caption in app.caption]
    download = app.get_by_key("download_prd")
    assert not download.proto.disabled
    assert download.proto.url.endswith(".md")

    app.run()

    assert "Generated (v1)" in [caption.value for caption in app.caption]

    app.sidebar.button[0].click().run()

    assert app.button(key="generate_prd").disabled
    assert app.get_by_key("download_prd").proto.disabled


def test_conversation_switches_phases_after_prd_generation(monkeypatch, valid_prd_data):
    # Arrange
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    model_inputs = []

    def reply(prompt):
        model_inputs.append([message.text for message in prompt.to_messages()])
        return AIMessage(content=f"Reply {len(model_inputs)}")

    model = RunnableLambda(reply)
    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: model)
    monkeypatch.setattr(
        "src.ui.deliverables.generate_prd",
        lambda history, model: PRD.model_validate(valid_prd_data),
    )

    # Act
    app = AppTest.from_file("../main.py").run()
    phase = app.segmented_control(key="conversation_phase")
    initially_disabled = phase.disabled
    initial_phase = phase.value
    app.chat_input[0].set_value("Build a dessert store").run()
    app.button(key="generate_prd").click().run()
    phase = app.segmented_control(key="conversation_phase")
    enabled_after_generation = not phase.disabled
    phase.select(ConversationPhase.TECHNICAL).run()
    app.chat_input[0].set_value("How should we store orders?").run()
    app.segmented_control(key="conversation_phase").select(
        ConversationPhase.PRODUCT
    ).run()
    history = [turn.markdown[0].value for turn in app.chat_message]
    app.chat_input[0].set_value("Who can place an order?").run()
    app.segmented_control(key="conversation_phase").select(
        ConversationPhase.TECHNICAL
    ).run()
    app.sidebar.button[0].click().run()

    # Assert
    assert initially_disabled
    assert initial_phase is ConversationPhase.PRODUCT
    assert enabled_after_generation
    assert "product definition phase" in model_inputs[0][0]
    assert "technical definition phase" in model_inputs[1][0]
    assert "Respond in English" in model_inputs[1][0]
    assert model_inputs[1][1:3] == ["Build a dessert store", "Reply 1"]
    assert valid_prd_data["introduction"] in model_inputs[1][-1]
    assert model_inputs[1][-1].endswith("How should we store orders?")
    assert history[1:] == [
        "Build a dessert store",
        "Reply 1",
        "How should we store orders?",
        "Reply 2",
    ]
    assert "product definition phase" in model_inputs[2][0]
    assert model_inputs[2][1:] == [*history[1:], "Who can place an order?"]
    assert not app.exception
    assert (
        app.segmented_control(key="conversation_phase").value
        is ConversationPhase.PRODUCT
    )
    assert app.segmented_control(key="conversation_phase").disabled
    assert len(app.chat_message) == 1


def test_generate_technical_specification_from_prd_and_conversation(
    monkeypatch, valid_prd_data
):
    # Arrange
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    preference = "Use PostgreSQL for orders."
    specification = "# Technical specification\n\nStore orders in PostgreSQL."
    model = FakeMessagesListChatModel(
        responses=[
            AIMessage(content="Let's start with guest checkout."),
            AIMessage(content="PostgreSQL can store orders."),
            AIMessage(content=specification),
        ]
    )
    monkeypatch.setattr("langchain.chat_models.init_chat_model", lambda **kwargs: model)
    monkeypatch.setattr(
        FakeMessagesListChatModel,
        "with_structured_output",
        lambda self, schema: RunnableLambda(
            lambda _: PRD.model_validate(valid_prd_data)
        ),
    )
    invoke = FakeMessagesListChatModel.invoke

    def check_generation_inputs(self, prompt, *args, **kwargs):
        if self.i == 2:
            messages = [message.text for message in prompt.to_messages()]
            assert any(valid_prd_data["introduction"] in text for text in messages)
            assert preference in messages
        return invoke(self, prompt, *args, **kwargs)

    monkeypatch.setattr(FakeMessagesListChatModel, "invoke", check_generation_inputs)
    app = AppTest.from_file("../main.py").run()
    initially_disabled = app.button(key="generate_technical").disabled

    # Act
    app.chat_input[0].set_value("Build a dessert store").run()
    app.button(key="generate_prd").click().run()
    app.segmented_control(key="conversation_phase").select(
        ConversationPhase.TECHNICAL
    ).run()
    app.chat_input[0].set_value(preference).run()
    app.button(key="generate_technical").click().run()
    app.run()
    download = app.get_by_key("download_technical").proto
    app.button(key="generate_prd").click().run()

    # Assert
    assert initially_disabled
    assert not download.disabled
    assert download.url.endswith(".md")
    assert app.get_by_key("download_technical").proto.disabled
    assert not app.exception
    assert not app.error
