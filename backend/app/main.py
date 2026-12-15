from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.api.auth import router as auth_router


def create_app() -> FastAPI:
    """Khởi tạo ứng dụng FastAPI, cấu hình CORS và đăng ký các router."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        debug=settings.debug,
    )

    # Cho phép Frontend gọi API theo danh sách domain cấu hình trong .env
    if settings.cors_origins:
        application.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    # Đăng ký router xác thực (/auth/*)
    application.include_router(auth_router)

    # Endpoint kiểm tra trạng thái sống của server
    @application.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
