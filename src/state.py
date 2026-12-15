from dataclasses import dataclass, field

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

from src.schemas import PRD


@dataclass
class ApplicationState:
    history: list[BaseMessage] = field(default_factory=list)
    current_prd: PRD | None = None
    prd_version: int = 0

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

    @property
    def has_prd(self) -> bool:
        return self.current_prd is not None
