from datetime import timezone
from uuid import UUID

from anyio import to_thread
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.application.auth import EmailTaken
from app.domain.entities import User
from app.domain.interfaces.repositories import UserRepository
from app.infrastructure.db.models import User as Row


def _entity(row: Row | None) -> User | None:
    if row is None:
        return None
    # SQLite returns naive timestamps for UTC columns.
    return User(
        id=row.id, email=row.email, full_name=row.full_name,
        hashed_password=row.password_hash, avatar_url=row.avatar_url,
        is_active=row.is_active,
        created_at=row.created_at if row.created_at.tzinfo else row.created_at.replace(tzinfo=timezone.utc),
        updated_at=row.updated_at if row.updated_at.tzinfo else row.updated_at.replace(tzinfo=timezone.utc),
    )


class SqlUserRepository(UserRepository):
    """Run synchronous SQLAlchemy operations sequentially off the event loop."""

    def __init__(self, session: Session):
        self.session = session

    async def get_by_id(self, user_id: UUID) -> User | None:
        return await to_thread.run_sync(lambda: _entity(self.session.get(Row, user_id)))

    async def get_by_email(self, email: str) -> User | None:
        return await to_thread.run_sync(lambda: _entity(self._find(email)))

    def _find(self, email: str) -> Row | None:
        return self.session.scalar(select(Row).where(Row.email == email))

    async def create(self, user: User) -> User:
        return await to_thread.run_sync(self._save, user, True)

    async def update(self, user: User) -> User:
        return await to_thread.run_sync(self._save, user, False)

    def _save(self, user: User, create: bool) -> User:
        if create:
            row = Row(id=user.id, created_at=user.created_at)
            self.session.add(row)
        else:
            row = self.session.get(Row, user.id)
            if row is None:
                raise LookupError(user.id)
        row.email = user.email
        row.full_name = user.full_name
        row.password_hash = user.hashed_password
        row.avatar_url = user.avatar_url
        row.is_active = user.is_active
        row.updated_at = user.updated_at
        try:
            self.session.commit()
        except IntegrityError as exc:
            self.session.rollback()
            existing = self._find(user.email)
            if existing and existing.id != user.id:
                raise EmailTaken from exc
            raise
        return user
