from typing import Annotated, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

USE_CASE_ID_PATTERN = r"^UC-[0-9]{3}$"
USER_STORY_ID_PATTERN = r"^US-[0-9]{3}$"
NonEmptyString = Annotated[str, Field(min_length=1)]


class SpecLabBaseModel(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_assignment=True,
    )


class UserStory(SpecLabBaseModel):
    id: str = Field(
        description="Unique user story identifier, e.g. US-001.",
        pattern=USER_STORY_ID_PATTERN,
    )
    title: str = Field(
        description="Short, descriptive title of the user story.",
        min_length=1,
        max_length=100,
    )
    use_case_id: str = Field(
        description="Identifier of the related use case, e.g. UC-001.",
        pattern=USE_CASE_ID_PATTERN,
    )
    statement: str = Field(
        description=(
            "User story formulated as: "
            "As a [type of user], I want [action or capability], "
            "so that [benefit]."
        ),
        min_length=1,
    )
    acceptance_criteria: list[NonEmptyString] = Field(
        description="Conditions that must be met to accept the user story.",
        min_length=1,
    )


class UseCase(SpecLabBaseModel):
    id: Annotated[str, StringConstraints(strip_whitespace=False)] = Field(
        description="Unique use case identifier, e.g. UC-001.",
        pattern=USE_CASE_ID_PATTERN,
    )
    name: str = Field(
        description="Short, descriptive name of the use case.",
        min_length=1,
        max_length=100,
    )
    actor: str = Field(
        description="Primary actor interacting with the application.",
        min_length=1,
    )

    description: str = Field(
        description="Brief description of the use case.",
        min_length=1,
    )


class PRD(SpecLabBaseModel):
    """Product Requirement Document"""

    introduction: NonEmptyString = Field(
        description=(
            "Brief description of the product, its purpose " "and its intended users."
        ),
    )
    objectives: list[NonEmptyString] = Field(
        description="Expected outcomes of the product.",
        min_length=1,
    )
    use_cases: list[UseCase]
    user_stories: list[UserStory]
    pending_questions: list[str]

    @model_validator(mode="after")
    def validate_identifiers(self) -> Self:
        # 1. Use case identifiers must be unique.
        use_case_ids: set[str] = set()
        for use_case in self.use_cases:
            if use_case.id in use_case_ids:
                raise ValueError(f"Duplicate use case ID {use_case.id!r}")
            use_case_ids.add(use_case.id)

        # 2. User story identifiers must be unique.
        user_story_ids: set[str] = set()
        for user_story in self.user_stories:
            if user_story.id in user_story_ids:
                raise ValueError(f"Duplicate user story ID {user_story.id!r}")
            user_story_ids.add(user_story.id)
            # 3. Every user story must reference an existing use case.
            if user_story.use_case_id not in use_case_ids:
                raise ValueError(
                    f"User story {user_story.id!r} references unknown use case "
                    f"{user_story.use_case_id!r}"
                )

        return self
