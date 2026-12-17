from dataclasses import dataclass, field
from enum import StrEnum

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

from src.schemas import PRD


class ConversationPhase(StrEnum):
    PRODUCT = "product"
    TECHNICAL = "technical"


@dataclass
class ApplicationState:
    history: list[BaseMessage] = field(default_factory=list)
    current_prd: PRD | None = None
    prd_version: int = 0
    phase: ConversationPhase = ConversationPhase.PRODUCT
    technical_document: str = ""

    def add_turn(
        self,
        message: HumanMessage,
        response: AIMessage,
    ) -> None:
        self.history.append(message)
        self.history.append(response)

    def update_prd(self, prd: PRD) -> None:
        self.current_prd = prd
        self.prd_version += 1
        self.technical_document = ""

    def change_phase(self, phase: ConversationPhase) -> None:
        if phase is ConversationPhase.PRODUCT or self.has_prd:
            self.phase = phase

    @property
    def has_prd(self) -> bool:
        return self.current_prd is not None
