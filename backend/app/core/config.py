from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Khóa JWT mặc định chỉ dùng cho môi trường dev local
DEFAULT_JWT_SECRET = "dev-insecure-jwt-secret-change-me-in-production"


class Settings(BaseSettings):
    """Đọc và kiểm tra các biến môi trường của ứng dụng từ file .env."""

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Thông tin chung của ứng dụng
    app_name: str = "EduSpace API"
    environment: str = "development"
    debug: bool = False

    # Chuỗi kết nối database (mặc định PostgreSQL, hỗ trợ SQLite khi dev/test)
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/eduspace"

    # Cấu hình JWT xác thực
    jwt_secret: str = DEFAULT_JWT_SECRET
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    # Danh sách domain Frontend được phép gọi API
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
    ]

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, value: str, info: object) -> str:
        # Yêu cầu khóa bí mật đủ dài và không dùng khóa mặc định khi chạy production
        if len(value) < 32:
            raise ValueError("JWT_SECRET must be at least 32 characters long")

        data = getattr(info, "data", {})
        environment = str(data.get("environment", "development")).lower()
        if environment in {"production", "prod"} and value == DEFAULT_JWT_SECRET:
            raise ValueError(
                "JWT_SECRET must be changed from the development default in production"
            )

        return value

    @property
    def is_sqlite(self) -> bool:
        return self.database_url.startswith("sqlite")


@lru_cache
def get_settings() -> Settings:
    """Trả về cấu hình dùng chung (cache một lần)."""
    return Settings()
