from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class WorkspaceRole(StrEnum):
    """Role of a member inside a study workspace."""

    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"


@dataclass
class WorkspaceMember:
    """Core domain entity representing membership of a user in a workspace."""

    workspace_id: UUID
    user_id: UUID
    role: WorkspaceRole = WorkspaceRole.MEMBER
    id: UUID = field(default_factory=uuid4)
    joined_at: datetime = field(default_factory=_utc_now)

    def can_manage_workspace(self) -> bool:
        return self.role in {WorkspaceRole.OWNER, WorkspaceRole.ADMIN}
