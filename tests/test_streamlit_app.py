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
