from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class User:
    """Core domain entity representing an EduSpace user."""

    email: str
    full_name: str
    hashed_password: str
    id: UUID = field(default_factory=uuid4)
    avatar_url: str | None = None
    is_active: bool = True
    created_at: datetime = field(default_factory=_utc_now)
    updated_at: datetime = field(default_factory=_utc_now)

    def deactivate(self) -> None:
        self.is_active = False
        self.updated_at = _utc_now()

    def update_profile(self, full_name: str | None = None, avatar_url: str | None = None) -> None:
        if full_name is not None:
            self.full_name = full_name
        if avatar_url is not None:
            self.avatar_url = avatar_url
        self.updated_at = _utc_now()
