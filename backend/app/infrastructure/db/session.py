from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings

settings = get_settings()

# SQLite cần check_same_thread=False khi dùng nhiều luồng trong FastAPI
connect_args = {"check_same_thread": False} if settings.is_sqlite else {}

# Khởi tạo kết nối DB chính và factory tạo session
engine = create_engine(
    settings.database_url,
    echo=settings.debug,
    hide_parameters=True,
    pool_pre_ping=True,
    connect_args=connect_args,
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    """Dependency cấp phát DB session cho mỗi request và tự đóng sau khi xong."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
