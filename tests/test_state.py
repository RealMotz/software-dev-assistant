import pytest
from langchain_core.messages import AIMessage, HumanMessage

from src.schemas import PRD
from src.state import ApplicationState, ConversationPhase


@pytest.fixture
def prd(valid_prd_data):
    return PRD.model_validate(valid_prd_data)


def test_initial_state_has_empty_history():
    # Act
    state = ApplicationState()

    # Assert
    assert state.history == []


def test_initial_state_has_no_prd_and_version_zero():
    # Act
    state = ApplicationState()

    # Assert
    assert state.current_prd is None
    assert state.prd_version == 0


def test_application_states_have_independent_histories():
    # Arrange
    first_state = ApplicationState()
    second_state = ApplicationState()
    message = HumanMessage(content="Draft a PRD.")
    response = AIMessage(content="Here is the draft.")

    # Act
    first_state.add_turn(message, response)

    # Assert
    assert first_state.history == [message, response]
    assert second_state.history == []


def test_add_turn_stores_message_types_and_content_in_order():
    # Arrange
    state = ApplicationState()
    prompt = "Draft a PRD."
    reply = "Here is the draft."

    # Act
    state.add_turn(HumanMessage(content=prompt), AIMessage(content=reply))

    # Assert
    message, response = state.history
    assert isinstance(message, HumanMessage)
    assert message.content == prompt
    assert isinstance(response, AIMessage)
    assert response.content == reply


def test_update_prd_stores_document_and_increments_version(prd):
    # Arrange
    state = ApplicationState()

    # Act
    state.update_prd(prd)

    # Assert
    assert state.current_prd == prd
    assert state.prd_version == 1


def test_replacing_prd_stores_replacement_and_increments_version_again(prd):
    # Arrange
    state = ApplicationState()
    state.update_prd(prd)
    replacement = prd.model_copy(update={"introduction": "An account dashboard."})

    # Act
    state.update_prd(replacement)

    # Assert
    assert state.current_prd == replacement
    assert state.prd_version == 2


def test_has_prd_is_false_before_generation_and_true_afterward(prd):
    # Arrange
    state = ApplicationState()

    # Act
    has_prd_before_generation = state.has_prd
    state.update_prd(prd)
    has_prd_after_generation = state.has_prd

    # Assert
    assert has_prd_before_generation is False
    assert has_prd_after_generation is True


def test_technical_phase_requires_a_prd():
    # Arrange
    state = ApplicationState()

    # Act
    initial_phase = state.phase
    state.change_phase(ConversationPhase.TECHNICAL)

    # Assert
    assert initial_phase is ConversationPhase.PRODUCT
    assert state.phase is ConversationPhase.PRODUCT


def test_can_switch_to_technical_and_back_with_the_same_conversation(prd):
    # Arrange
    state = ApplicationState()
    message = HumanMessage(content="Build a dessert store.")
    response = AIMessage(content="Let's start with guest checkout.")
    state.add_turn(message, response)
    state.update_prd(prd)

    # Act
    state.change_phase(ConversationPhase.TECHNICAL)
    technical_phase = state.phase
    state.change_phase(ConversationPhase.PRODUCT)

    # Assert
    assert technical_phase is ConversationPhase.TECHNICAL
    assert state.phase is ConversationPhase.PRODUCT
    assert state.history == [message, response]
    assert state.current_prd == prd
    assert state.prd_version == 1
