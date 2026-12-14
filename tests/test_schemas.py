import pytest
from pydantic import ValidationError

from src.schemas import PRD, UseCase, UserStory


@pytest.fixture
def use_case_data():
    return {
        "id": "UC-001",
        "name": "Sign in",
        "actor": "Customer",
        "description": "The customer signs in.",
    }


def test_use_case_accepts_id_with_uc_prefix_and_three_digits(use_case_data):
    # Arrange
    expected_id = "UC-001"

    # Act
    use_case = UseCase.model_validate(use_case_data)

    # Assert
    assert use_case.id == expected_id


@pytest.mark.parametrize(
    "use_case_id",
    ["US-001", "uc-001", "UC-01", "UC-0001", "UC-１２３", "prefix-UC-001", "UC-001\n"],
)
def test_use_case_rejects_invalid_id(use_case_data, use_case_id):
    # Arrange
    use_case_data["id"] = use_case_id

    # Act
    with pytest.raises(ValidationError) as error:
        UseCase.model_validate(use_case_data)

    # Assert
    assert error.value.errors()[0]["loc"] == ("id",)


@pytest.fixture
def user_story_data():
    return {
        "id": "US-001",
        "title": "Sign in",
        "use_case_id": "UC-001",
        "statement": "As a customer, I want to sign in to my account.",
        "acceptance_criteria": ["Valid credentials grant access."],
    }


@pytest.mark.parametrize(
    ("field", "invalid_value", "location"),
    [
        pytest.param("id", "UC-001", ("id",), id="invalid-user-story-id"),
        ("use_case_id", "US-001", ("use_case_id",)),
        ("statement", "  ", ("statement",)),
        pytest.param(
            "acceptance_criteria",
            [],
            ("acceptance_criteria",),
            id="empty-criteria-list",
        ),
        pytest.param(
            "acceptance_criteria",
            [""],
            ("acceptance_criteria", 0),
            id="empty-criterion",
        ),
        (
            "acceptance_criteria",
            ["Valid credentials grant access.", "  "],
            ("acceptance_criteria", 1),
        ),
    ],
)
def test_user_story_rejects_invalid_field(
    user_story_data, field, invalid_value, location
):
    # Arrange
    user_story_data[field] = invalid_value

    # Act
    with pytest.raises(ValidationError) as error:
        UserStory.model_validate(user_story_data)

    # Assert
    assert error.value.errors()[0]["loc"] == location


@pytest.fixture
def prd_data(use_case_data, user_story_data):
    return {
        "introduction": "A customer portal.",
        "objectives": ["Give customers access to their accounts."],
        "use_cases": [use_case_data],
        "user_stories": [user_story_data],
        "pending_questions": [],
    }


def test_prd_allows_distinct_user_stories_to_share_a_use_case(prd_data):
    # Arrange
    prd_data["user_stories"].append(
        {**prd_data["user_stories"][0], "id": "US-002", "title": "Stay signed in"}
    )

    # Act
    prd = PRD.model_validate(prd_data)

    # Assert
    assert [(story.id, story.use_case_id) for story in prd.user_stories] == [
        ("US-001", "UC-001"),
        ("US-002", "UC-001"),
    ]


def test_prd_rejects_duplicate_use_case_ids(prd_data):
    # Arrange
    prd_data["use_cases"].append({**prd_data["use_cases"][0], "name": "Sign in again"})

    # Act
    with pytest.raises(ValidationError) as error:
        PRD.model_validate(prd_data)

    # Assert
    error.match("Duplicate use case ID 'UC-001'")


def test_prd_rejects_duplicate_user_story_ids(prd_data):
    # Arrange
    prd_data["user_stories"].append(
        {**prd_data["user_stories"][0], "title": "Sign in again"}
    )

    # Act
    with pytest.raises(ValidationError) as error:
        PRD.model_validate(prd_data)

    # Assert
    error.match("Duplicate user story ID 'US-001'")


def test_prd_rejects_user_story_referencing_missing_use_case(prd_data):
    # Arrange
    prd_data["user_stories"][0]["use_case_id"] = "UC-002"

    # Act
    with pytest.raises(ValidationError) as error:
        PRD.model_validate(prd_data)

    # Assert
    error.match("User story 'US-001' references unknown use case 'UC-002'")


@pytest.fixture
def valid_prd_data() -> dict:
    return {
        "introduction": "An online dessert store.",
        "objectives": ["Allow customers to purchase desserts online."],
        "use_cases": [
            {
                "id": "UC-001",
                "name": "Guest checkout",
                "actor": "Customer",
                "description": "Purchase without registering.",
            }
        ],
        "user_stories": [
            {
                "id": "US-001",
                "title": "Purchase without an account",
                "use_case_id": "UC-001",
                "statement": (
                    "As a customer, I want to purchase without "
                    "registering, so that I can check out quickly."
                ),
                "acceptance_criteria": [
                    "Customers can access checkout without logging in."
                ],
            }
        ],
        "pending_questions": [],
    }


def test_valid_prd(valid_prd_data):
    # Act
    prd = PRD.model_validate(valid_prd_data)

    # Assert
    assert isinstance(prd, PRD)
    assert len(prd.use_cases) == 1
    assert len(prd.user_stories) == 1


def test_prd_rejects_unexpected_field(valid_prd_data):
    # Arrange
    valid_prd_data["unexpected"] = "Additional information"

    # Act
    with pytest.raises(ValidationError) as error:
        PRD.model_validate(valid_prd_data)

    # Assert
    assert error.value.errors()[0]["loc"] == ("unexpected",)
    assert error.value.errors()[0]["type"] == "extra_forbidden"


def test_unknown_use_case_reference(valid_prd_data):
    # Arrange
    valid_prd_data["user_stories"][0]["use_case_id"] = "UC-999"

    # Act
    with pytest.raises(ValidationError) as error:
        PRD.model_validate(valid_prd_data)

    # Assert
    error.match("references unknown use case")


def test_prd_serializes_to_dictionary(valid_prd_data):
    # Arrange
    prd = PRD.model_validate(valid_prd_data)

    # Act
    serialized_prd = prd.model_dump()

    # Assert
    assert serialized_prd == valid_prd_data


def test_prd_round_trips_through_json_without_data_loss(valid_prd_data):
    # Arrange
    valid_prd_data["pending_questions"] = ["Which payment methods are supported?"]
    prd = PRD.model_validate(valid_prd_data)

    # Act
    restored_prd = PRD.model_validate_json(prd.model_dump_json())

    # Assert
    assert restored_prd.model_dump() == valid_prd_data
