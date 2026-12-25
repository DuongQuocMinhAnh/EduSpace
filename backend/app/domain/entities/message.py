from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4

from app.domain.entities.citation import Citation


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class SenderType(StrEnum):
    """Origin of a chat message in a workspace."""

    USER = "user"
    AI = "ai"
    SYSTEM = "system"


@dataclass
class Message:
    """Core domain entity representing a real-time chat message or AI RAG response."""

    workspace_id: UUID
    content: str
    sender_type: SenderType = SenderType.USER
    sender_id: UUID | None = None
    citations: list[Citation] = field(default_factory=list)
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=_utc_now)

    def mentions_ai(self) -> bool:
        return "@ai" in self.content.lower()
