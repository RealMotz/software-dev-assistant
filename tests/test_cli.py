from unittest.mock import Mock

from langchain_core.exceptions import ModelAPIError
from langchain_core.messages import AIMessage

from src.cli.app import main


def test_cli_keeps_accepting_messages_after_model_error(monkeypatch, capsys):
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "google_genai")
    monkeypatch.setattr("src.cli.app.init_chat_model", lambda **kwargs: None)
    messages = iter(["Build a store", "Build a store", "quit"])
    monkeypatch.setattr("builtins.input", lambda _: next(messages))
    respond = Mock(
        side_effect=[
            ModelAPIError("503 UNAVAILABLE"),
            AIMessage(content="Let's start."),
        ]
    )
    monkeypatch.setattr("src.cli.app.respond_to_conversation", respond)

    main()

    output = capsys.readouterr().out
    assert "Please try again" in output
    assert "SpecLab: Let's start." in output
    assert "Exiting..." in output
