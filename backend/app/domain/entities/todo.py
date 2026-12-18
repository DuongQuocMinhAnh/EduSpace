from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class TodoStatus(StrEnum):
    """Workflow status of a workspace to-do task."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TodoPriority(StrEnum):
    """Priority level of a workspace to-do task."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class TodoTask:
    """Core domain entity representing an actionable task in a workspace."""

    workspace_id: UUID
    title: str
    created_by: UUID
    description: str | None = None
    status: TodoStatus = TodoStatus.TODO
    priority: TodoPriority = TodoPriority.MEDIUM
    assignee_id: UUID | None = None
    source_message_id: UUID | None = None
    due_date: datetime | None = None
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=_utc_now)
    updated_at: datetime = field(default_factory=_utc_now)

    def mark_done(self) -> None:
        self.status = TodoStatus.DONE
        self.updated_at = _utc_now()

    def assign_to(self, user_id: UUID) -> None:
        self.assignee_id = user_id
        self.updated_at = _utc_now()
