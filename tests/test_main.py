from unittest.mock import Mock

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

import main


def test_main_sends_system_and_human_messages(monkeypatch, capsys):
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_PROVIDER", "test-provider")
    inputs = iter(["Be helpful", "Hello"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    model = Mock()
    model.invoke.return_value = AIMessage(content="Hi!")
    init_model = Mock(return_value=model)
    monkeypatch.setattr(main, "init_chat_model", init_model)

    main.main()

    init_model.assert_called_once_with(model="test-model", model_provider="test-provider")
    model.invoke.assert_called_once_with(
        [SystemMessage(content="Be helpful"), HumanMessage(content="Hello")]
    )
    assert capsys.readouterr().out == "Hi!\n"
