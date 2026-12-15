from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt import InvalidTokenError
from uuid import UUID
from sqlalchemy.orm import Session

from app.infrastructure.db.models import User
from app.infrastructure.db.session import get_db
from app.infrastructure.security import tokens

# Đọc Bearer token từ header Authorization
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# Lỗi chuẩn trả về khi token thiếu, sai hoặc hết hạn
_credentials_error = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """Xác thực Bearer token và trả về người dùng tương ứng trong database."""
    try:
        payload = tokens.decode_access_token(token)
    except (InvalidTokenError, ValueError):
        raise _credentials_error
    subject = payload.get("sub")
    if not subject:
        raise _credentials_error
    try:
        user_id = UUID(subject)
    except (TypeError, ValueError):
        raise _credentials_error
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise _credentials_error
    return user
