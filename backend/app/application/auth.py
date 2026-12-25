from collections.abc import Callable
from dataclasses import dataclass
from uuid import UUID

from anyio import to_thread

from app.domain.entities import User
from app.domain.interfaces.repositories import UserRepository


class EmailTaken(Exception):
    pass


class InvalidCredentials(Exception):
    pass


@dataclass
class AuthService:
    users: UserRepository
    hash_password: Callable[[str], str]
    verify_password: Callable[[str, str], bool]
    issue_token: Callable[[str], str]

    async def register(self, email: str, name: str, password: str) -> User:
        if await self.users.get_by_email(email):
            raise EmailTaken
        hashed = await to_thread.run_sync(self.hash_password, password)
        return await self.users.create(User(email=email, full_name=name, hashed_password=hashed))

    async def login(self, email: str, password: str) -> str:
        user = await self.users.get_by_email(email)
        if not user or not user.is_active or not await to_thread.run_sync(
            self.verify_password, password, user.hashed_password
        ):
            raise InvalidCredentials
        return self.issue_token(str(user.id))

    async def current_user(self, user_id: UUID) -> User:
        user = await self.users.get_by_id(user_id)
        if not user or not user.is_active:
            raise InvalidCredentials
        return user
