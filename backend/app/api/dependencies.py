from uuid import UUID

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import InvalidTokenError
from sqlalchemy.orm import Session

from app.application.auth import AuthService, InvalidCredentials
from app.domain.entities import User
from app.infrastructure.db.session import get_db
from app.infrastructure.db.users import SqlUserRepository
from app.infrastructure.security.passwords import hash_password, verify_password
from app.infrastructure.security.tokens import create_access_token, decode_access_token


def get_auth(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(SqlUserRepository(db), hash_password, verify_password, create_access_token)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(HTTPBearer(auto_error=False)),
    auth: AuthService = Depends(get_auth),
) -> User:
    try:
        if credentials is None:
            raise InvalidCredentials
        subject = decode_access_token(credentials.credentials)["sub"]
        if not isinstance(subject, str):
            raise InvalidCredentials
        user_id = UUID(subject)
    except (InvalidTokenError, InvalidCredentials, ValueError):
        raise HTTPException(401, "Could not validate credentials",
                            headers={"WWW-Authenticate": "Bearer"}) from None
    try:
        return await auth.current_user(user_id)
    except InvalidCredentials:
        raise HTTPException(401, "Could not validate credentials",
                            headers={"WWW-Authenticate": "Bearer"}) from None
