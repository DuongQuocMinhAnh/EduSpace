from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.infrastructure.db.models import User
from app.infrastructure.db.session import get_db
from app.infrastructure.security import tokens

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

_credentials_error = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    try:
        payload = tokens.decode_access_token(token)
    except JWTError:
        raise _credentials_error
    subject = payload.get("sub")
    if not subject:
        raise _credentials_error
    user = db.query(User).filter(User.id == subject).first()
    if user is None:
        try:
            user = db.query(User).filter(User.id == int(subject)).first()
        except (TypeError, ValueError):
            user = None
    if user is None:
        raise _credentials_error
    return user
